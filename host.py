import argparse
import functools
import http.client
import http.server
import json
import lzma
import os
import re
import shutil
import signal
import socket
import ssl
import subprocess
import sys
import tempfile
import threading
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(ROOT, "certs", "localhost.pem")
DUMP_DIR = os.path.join(ROOT, "dump")
CONFIG_DIR = os.path.join(ROOT, "config")
# Use user-writable path for dns.conf to avoid permission issues
DNS_CONF = os.path.join(tempfile.gettempdir(), "galberik_dns.conf")
DNS_SCRIPT = os.path.join(ROOT, "scripts", "fakedns.py")
AUTO_HEN_DEFAULT = os.path.join(ROOT, "artifacts", "aniketoshen-1400", "bootstrapper.elf")
PS5_IP = os.environ.get("PS5_IP", "192.168.1.185")
AUTO_HEN = True
AUTO_HEN_CLI = AUTO_HEN_DEFAULT
AUTO_HEN_ON_SUCCESS = False
AUTO_JAILBREAK = False
_AUTO_HEN_LOCK = threading.Lock()
_AUTO_HEN_STARTED = False
_HEN_STATUS_LOCK = threading.Lock()
_HEN_STATUS = {"state": "idle", "message": "HEN has not been requested yet.", "updated": 0}
_STATE_LOCK = threading.Lock()
_STATE_CACHE = {"time": 0.0, "data": None}
ACTIVE_PROBE = os.environ.get("KRAKEN_PROBE_SCRIPT", "")


def set_hen_status(state, message):
    with _HEN_STATUS_LOCK:
        _HEN_STATUS.update({
            "state": state,
            "message": message,
            "updated": int(time.time()),
        })


def hen_status_snapshot():
    with _HEN_STATUS_LOCK:
        status = dict(_HEN_STATUS)
    # TLG's offline tile can load HEN without this host process sending the
    # bootstrapper, so the worker status alone may be stale after a reboot.
    # Refresh the public status from the console ports before serving it.
    try:
        live = console_state(force=True)
        if live.get("shellui") and live.get("hen_running"):
            status.update({
                "state": "live",
                "message": "HEN live (console reports ShellUI and HEN services).",
                "updated": int(time.time()),
            })
        elif not live.get("jailbroken"):
            status.update({
                "state": "idle",
                "message": "Console is not jailbroken yet.",
                "updated": int(time.time()),
            })
    except Exception:
        pass
    return status


def port_open(host, port, timeout=0.5):
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
        sock.close()
        return True
    except OSError:
        return False


def fetch_json(port, path, timeout=0.8):
    conn = http.client.HTTPConnection(PS5_IP, port, timeout=timeout)
    try:
        conn.request("GET", path, headers={"Connection": "close"})
        response = conn.getresponse()
        if response.status != 200:
            return None
        return json.loads(response.read(8192).decode("utf-8", "replace"))
    except Exception:
        return None
    finally:
        try:
            conn.close()
        except Exception:
            pass


def console_state(force=False):
    """Best-effort view of the console from the host side.

    9021 is elfldr/socksrv (the jailbreak process stays alive after the probe);
    5055 is the HEN HTTP API and 9048 is its control listener.  The public
    /api/v1/health endpoint reports whether ShellUI/Toolbox is actually
    connected, which distinguishes a healthy HEN from a half-started one.
    """
    now = time.time()
    with _STATE_LOCK:
        if not force and _STATE_CACHE["data"] and now - _STATE_CACHE["time"] < 1.0:
            return dict(_STATE_CACHE["data"])
    ports = {port: port_open(PS5_IP, port, 0.25) for port in (9021, 5055, 9048)}
    health = fetch_json(5055, "/api/v1/health", 0.8) if ports[5055] else None
    health_data = health.get("data") if isinstance(health, dict) else None
    if not isinstance(health_data, dict):
        health_data = {}
    shellui = bool(health_data.get("shellui"))
    hen_http = bool(health_data)
    hen_running = bool(ports[5055] or ports[9048] or hen_http)
    jailbroken = bool(ports[9021])
    if jailbroken and shellui:
        label = "jailbroken + HEN healthy"
    elif jailbroken and hen_running:
        label = "jailbroken, HEN daemon up (ShellUI not connected)"
    elif jailbroken:
        label = "jailbroken, HEN not running"
    else:
        label = "not jailbroken"
    data = {
        "jailbroken": jailbroken,
        "hen_running": hen_running,
        "hen_http": hen_http,
        "shellui": shellui,
        "hen_version": str(health_data.get("version", "")) if health_data else "",
        "ports": {str(k): bool(v) for k, v in ports.items()},
        "label": label,
        "updated": int(now),
    }
    with _STATE_LOCK:
        _STATE_CACHE["time"] = now
        _STATE_CACHE["data"] = data
    return dict(data)


def wait_port(host, port, seconds):
    end = time.time() + seconds
    while time.time() < end:
        if port_open(host, port, 0.3):
            return True
        time.sleep(0.2)
    return port_open(host, port, 0.3)


def resolve_bootstrapper(path):
    """Return the bootstrapper path, decompressing the bundled .lzma on first use."""
    if os.path.isfile(path):
        return path
    archive = path + ".lzma"
    if os.path.isfile(archive):
        tmp = path + ".tmp"
        print("[LOG] unpacking bundled bootstrapper (%s -> %s)..." %
              (os.path.basename(archive), os.path.basename(path)), flush=True)
        with lzma.open(archive, "rb") as src, open(tmp, "wb") as dst:
            shutil.copyfileobj(src, dst)
        os.replace(tmp, path)
        try:
            os.chmod(path, 0o755)
        except OSError:
            pass
        print("[LOG] bootstrapper ready: %s" % path, flush=True)
    return path


def auto_hen_worker(force=False):
    global _AUTO_HEN_STARTED
    try:
        set_hen_status("waiting", "Waiting for socksrv on TCP 9021...")
        if not wait_port(PS5_IP, 9021, 25):
            print("[LOG] AUTO-HEN: TCP 9021 did not open", flush=True)
            set_hen_status("failed", "TCP 9021 did not open; is the jailbreak ready?")
            return
        if not force and wait_port(PS5_IP, 9048, 0.3):
            print("[LOG] AUTO-HEN: HEN already running (9048 open)", flush=True)
            set_hen_status("live", "HEN already running (TCP 9048 open).")
            return
        if AUTO_HEN:
            resolve_bootstrapper(AUTO_HEN_CLI)
        if not AUTO_HEN or not os.path.isfile(AUTO_HEN_CLI):
            print("[LOG] AUTO-HEN: bootstrapper missing: %s" % AUTO_HEN_CLI, flush=True)
            set_hen_status("failed", "bootstrapper missing on host: %s" % AUTO_HEN_CLI)
            return
        with open(AUTO_HEN_CLI, "rb") as fp:
            data = fp.read()
        print("[LOG] AUTO-HEN: sending %s (%d bytes) to %s:9021" %
              (os.path.basename(AUTO_HEN_CLI), len(data), PS5_IP), flush=True)
        set_hen_status("sending", "Sending %s (%d MB) to the PS5..." %
                       (os.path.basename(AUTO_HEN_CLI), len(data) // (1024 * 1024)))
        sock = socket.create_connection((PS5_IP, 9021), timeout=10)
        sock.settimeout(60)
        t0 = time.time()
        sock.sendall(data)
        sent_s = time.time() - t0
        print("[LOG] AUTO-HEN: sent in %.2fs; back out to Home so HEN can inject the Toolbox; reading boot logs" % sent_s, flush=True)
        set_hen_status("sent", "Bootstrapper sent in %.2fs — back out to Home now so HEN can inject the Toolbox." % sent_s)
        sock.settimeout(1.0)
        deadline = time.time() + 100
        buf = b""
        while time.time() < deadline:
            try:
                chunk = sock.recv(4096)
                if not chunk:
                    break
                buf += chunk
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    txt = line.decode("utf-8", "replace").strip()
                    if txt:
                        print("[LOG] HEN: " + txt, flush=True)
                        set_hen_status("booting", txt[:200])
            except socket.timeout:
                continue
        sock.close()
        if wait_port(PS5_IP, 9048, 30):
            print("[LOG] AUTO-HEN: HEN_LIVE (TCP 9048 open)", flush=True)
            set_hen_status("live", "HEN live (TCP 9048 open).")
        else:
            print("[LOG] AUTO-HEN: sent but TCP 9048 did not open", flush=True)
            set_hen_status("stalled", "Bootstrapper sent, but TCP 9048 did not open. Press Load HEN to retry.")
    except Exception as exc:
        print("[LOG] AUTO-HEN: failed: %s" % exc, flush=True)
        set_hen_status("failed", "HEN send failed: %s" % exc)
    finally:
        with _AUTO_HEN_LOCK:
            _AUTO_HEN_STARTED = False


def start_auto_hen(force=False):
    global _AUTO_HEN_STARTED
    if not AUTO_HEN:
        return
    with _AUTO_HEN_LOCK:
        if _AUTO_HEN_STARTED:
            return
        _AUTO_HEN_STARTED = True
    threading.Thread(target=auto_hen_worker, args=(force,), daemon=True).start()


class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_request(self, code="-", size="-"):
        if not self.path.startswith("/beacon/"):
            print("[LOG] %s %s %s" % (self.command, self.path, code), flush=True)

    def log_error(self, fmt, *args):
        print("[LOG][ERR] " + (fmt % args), flush=True)

    def replace_locale(self):
        self.path = re.sub(r"^\/document\/(\w{2})\/ps5", "/document/en/ps5", self.path)

    def serve_inkjet_index(self):
        path = os.path.join(ROOT, "document", "en", "ps5", "index.html")
        with open(path, "r", encoding="utf-8") as fp:
            html = fp.read()
        cfg = []
        if AUTO_JAILBREAK:
            cfg.append("window.AUTO_JAILBREAK = true;")
        probe = ACTIVE_PROBE.strip()
        if probe and re.match(r"^[A-Za-z0-9._-]+\.js$", probe):
            cfg.append("window.POC_SCRIPT = %s;" % json.dumps(probe))
        if cfg:
            inject = "<script>\n" + "\n".join(cfg) + "\n</script>\n"
            html = html.replace("</head>", inject + "</head>", 1)
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/document/en/ps5/index.html") and "frame=1" in self.path:
            self.path = "/document/en/ps5/frame_probe.html"
        self.replace_locale()
        path_only = self.path.split("?", 1)[0]
        if path_only == "/hen/status":
            body = json.dumps(hen_status_snapshot()).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return None
        if path_only == "/inkjet/status":
            state = console_state()
            state["hen_status"] = hen_status_snapshot()
            body = json.dumps(state).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return None
        if path_only in ("/document/en/ps5/index.html", "/document/en/ps5/"):
            if "frame=1" not in self.path:
                return self.serve_inkjet_index()
        if self.path.startswith("/docs/") or self.path.startswith("/tools/"):
            self.send_error(404)
            return None
        return super().do_GET()

    def do_POST(self):
        self.replace_locale()
        if self.path.startswith("/beacon/"):
            return self.beacon()

        tn = self.path.lstrip("/document/en/ps5/")
        print("!POST!: tn:\n" + tn)
        fn = tn
        if not tn.startswith("T_"):
            if fn != "a.bin":
                print("!POST!: INFO: " + str(self.rfile.read(int(self.headers["Content-length"]))), "utf-8")
                return
            fn = time.strftime("%Y%m%d-%H%M%S") + ".bin"

        os.makedirs(DUMP_DIR, exist_ok=True)
        out_path = os.path.join(DUMP_DIR, os.path.basename(fn))
        print("!POST!: " + self.path + " -->> " + out_path)
        print("test: %d" % int(self.headers["Content-length"]))
        data = self.rfile.read(int(self.headers["Content-length"]))
        with open(out_path, "wb") as f:
            f.write(data)

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

    def beacon(self):
        tag = self.path[len("/beacon/"):]
        data = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode("utf-8", "replace")
        print("[LOG] beacon %s %s" % (tag, data), flush=True)
        if tag == "HEN_LOAD":
            forced = ("force=1" in data) or ("retry=1" in data)
            start_auto_hen(force=forced)
        elif AUTO_HEN_ON_SUCCESS and tag in ("P756$", "P1410$") and "verifyOk=1" in data and "rootFinal=1" in data:
            start_auto_hen()
        self.send_response(204)
        self.end_headers()


def stop(signum, frame):
    raise KeyboardInterrupt


def local_ip():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("1.1.1.1", 80))
        return sock.getsockname()[0]
    except OSError:
        return None
    finally:
        sock.close()


def ensure_cert():
    if os.path.isfile(CERT):
        return True

    os.makedirs(os.path.dirname(CERT), exist_ok=True)
    key = os.path.join(ROOT, "certs", "key.pem")
    crt = os.path.join(ROOT, "certs", "cert.pem")
    result = subprocess.run(
        [
            "openssl",
            "req",
            "-x509",
            "-newkey",
            "rsa:2048",
            "-nodes",
            "-keyout",
            key,
            "-out",
            crt,
            "-days",
            "3650",
            "-subj",
            "/CN=manuals.playstation.net",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if result.returncode != 0:
        print("[LOG][ERR] failed to generate " + CERT, flush=True)
        return False

    with open(crt, "rb") as cert_file, open(key, "rb") as key_file:
        data = cert_file.read() + key_file.read()
    with open(CERT, "wb") as out:
        out.write(data)
    os.remove(key)
    os.remove(crt)
    print("[LOG] generated self-signed certificate: " + CERT, flush=True)
    return True


def start_dns(ip, port):
    os.makedirs(CONFIG_DIR, exist_ok=True)
    with open(DNS_CONF, "w") as f:
        f.write("A manuals.playstation.net %s\n" % ip)

    process = subprocess.Popen(
        [sys.executable, "-u", DNS_SCRIPT, "-c", DNS_CONF, "-p", str(port)],
    )
    time.sleep(1)
    if process.poll() is not None:
        return None
    return process


def main():
    global PS5_IP, AUTO_HEN_CLI, AUTO_HEN, AUTO_HEN_ON_SUCCESS, AUTO_JAILBREAK, ACTIVE_PROBE
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default=os.environ.get("PS5_HOST_PORT", "443"))
    parser.add_argument("--dns-port", default=os.environ.get("PS5_DNS_PORT", "53"))
    parser.add_argument("--ip", default=os.environ.get("PS5_IP", ""))
    parser.add_argument("--no-dns", action="store_true")
    parser.add_argument("--ps5", default=PS5_IP)
    parser.add_argument("--auto-hen", default=AUTO_HEN_DEFAULT,
                        help="bootstrapper.elf sent when the Inkjet Load HEN button is pressed")
    parser.add_argument("--no-auto-hen", action="store_true")
    parser.add_argument("--auto-hen-on-success", action="store_true",
                        help="host sends bootstrapper immediately on successful probe verdict")
    parser.add_argument("--auto-jailbreak", action="store_true",
                        help="Inkjet page auto-presses Jailbreak when User's Guide opens")
    parser.add_argument("--probe-script", default=os.environ.get("KRAKEN_PROBE_SCRIPT", ""),
                        help="override the payload filename loaded by Inkjet (e.g. payload.probe757.exp.js)")
    args = parser.parse_args()
    ACTIVE_PROBE = args.probe_script
    PS5_IP = args.ps5
    AUTO_HEN_CLI = args.auto_hen
    AUTO_HEN = not args.no_auto_hen
    AUTO_HEN_ON_SUCCESS = args.auto_hen_on_success
    AUTO_JAILBREAK = args.auto_jailbreak

    try:
        port = int(args.port)
        dns_port = int(args.dns_port)
    except ValueError:
        print("[LOG][ERR] invalid port", flush=True)
        return 1

    ip = args.ip or local_ip()
    if not ip:
        print("[LOG][ERR] cannot detect local IP, use --ip", flush=True)
        return 1

    if not ensure_cert():
        return 1

    dns_process = None
    if not args.no_dns:
        dns_process = start_dns(ip, dns_port)
        if dns_process is None:
            print("[LOG][ERR] dns failed on port %d" % dns_port, flush=True)
            return 1

    os.makedirs(DUMP_DIR, exist_ok=True)

    handler = functools.partial(RequestHandler, directory=ROOT)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=CERT)
    try:
        httpd = http.server.ThreadingHTTPServer(("0.0.0.0", port), handler)
        httpd.daemon_threads = True
    except OSError as error:
        print("[LOG][ERR] cannot bind port %d: %s" % (port, error), flush=True)
        if dns_process is not None:
            dns_process.terminate()
        return 1

    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
    signal.signal(signal.SIGTERM, stop)
    print("[LOG] serving[%s]:%d" % (ip, port), flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
        if dns_process is not None:
            dns_process.terminate()
            try:
                dns_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                dns_process.kill()
            print("[LOG] dns stopped", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

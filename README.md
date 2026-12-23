<div align="center">

<img src="assets/kraken-banner.jpg" alt="KRAKEN" width="100%">

# 🦑 INKJET

### PS5 14.00–14.10 Jailbreak

**Kraken Jailbreak Chain · Web Launcher · AniketosHEN**

<img src="assets/inkjet-1-start.jpg" alt="Inkjet launcher ready screen" width="820">

</div>

## What is this?

**Inkjet** is the friendly web launcher for the **Kraken** PS5 jailbreak chain.

Open **User's Guide** on a PS5 on firmware **14.00 or 14.10**, press **Jailbreak**,
then press **Load HEN**:

1. **Jailbreak** runs the exploit (`probe757` on 14.00, `probe1410` on 14.10).
2. **Load HEN** starts **AniketosHEN 2.1** (`util`, `daemon`, ShellUI Toolbox
   and the Home-screen overlay).

No terminal commands on the PS5, no Android app, and no YouTube video needed.

Kraken also gathers the tested package stack used on retail **PS5 14.00**:

- **kstuff-ng no-TF P3** — sent automatically before HEN on Load HEN
- **AniketosHEN 2.1** — 14.00 port with ShellUI watchdog
- **ShadowMountPlus 1.7beta13** — 14.00 retail-kit fallback + on-demand app mounting
- **Orbit Store 1.9.7** — 14.00 service patch + `0777` extractor fix
- **Global fakelib** (`ampr_emu`, `pgo_stub`, `dlc_emu`) — shared folder-game dependencies
- **RetroArch PS5 v4.7.0-beta-4** — optional folder build

Everything above is documented and downloadable from this repo/releases. See
[**PACKAGES**](#packages-in-this-kraken-build) for what each piece does, what we
changed, and what was verified; see
[**How to send packages to the console**](#how-to-send-packages-to-the-console)
for installation.

> Verified on retail **PS5 14.00** only. The 14.10 probe is included, but the
> package stack and patched builds have not been tested on 14.10. See
> [Known limitations & alpha warning](#known-limitations--alpha-warning) near
> the bottom.

---

## Proof on a retail PS5 14.00

AniketosHEN **2.1** live overlay on the PS5 Home screen, alongside **Orbit Store**,
Everlune, Alisa and the other installed apps (created and tested on retail
14.00):

<p align="center">
  <img src="assets/proof-hen-home-14.00-hen21.jpg" alt="AniketosHEN 2.1 overlay live on the PS5 14.00 Home screen with Orbit Store selected" width="760">
  <br>
  <em>AniketosHEN 2.1 overlay live on the retail PS5 14.00 Home screen — Shell FPS, CPU/SoC temperatures, fan, RAM/disk, <code>PS5 firmware: 14.00</code></em>
</p>

<p align="center">
  <img src="assets/proof-aniketoshen-toolbox.jpg" alt="AniketosHEN Toolbox menu on PS5 14.00" width="760">
  <br>
  <em>★AniketosHEN Toolbox running live: HEN Update Manager &amp; Launcher, Payload Manager, Connect from PC &amp; Phone, Content Install &amp; Management, Game Tools, Account &amp; Remote Play, x5Guard™</em>
</p>

---

## Probe Progression

Kraken tracks probe attempts from both development logs — the earlier
`galberik-userland/host.log` plus the current Kraken `host.log` — with
`probe_tracker.py`. Attempts without any probe metadata/result (plain
BOOT/exploit attempts that never reached a probe payload) are **excluded** from
probe statistics rather than counted as probe failures. The latest snapshot is
stored in [`probe_history.jsonl`](probe_history.jsonl) and rendered below.

<p align="center">
  <img src="assets/probe-progression.svg" alt="Kraken Probe Progression — probe attempts with probe data, tail/FD outcomes by era, legacy diagnostic probes and current hit rate" width="100%">
</p>

**Snapshot (2026-12-23):** 2,849 logged BOOT attempts total, of which **1,386 had
no probe data** and are excluded. **1,463 probe attempts** had probe
metadata/result:

- **P184–P672 diagnostic micro-probes (legacy VERDICT/result):** 488 attempts —
  475 legacy OK, 2 failed, 11 aborted. These use the old numeric `VERDICT`
  model, not the tail/FD outcome model, so they are shown separately and are
  **not** counted in hit-rate denominators.
- **Tail/FD probe era (P673+):** 975 attempts, **927 resolved** —
  **151 hits (16.3%)**, 597 tail misses (64.4%), 162 FD-table misses (17.5%)
  and 17 other failures (1.8%). **48 tail/FD attempts aborted** (plus 11 early
  diagnostic aborts), for **59 aborted probe attempts total** that remain in the
  attempt totals.

Probe progression by era (tail/FD rates use resolved attempts):

- Early diagnostic micro-probes P184–P672: 488 attempts — 475 legacy OK,
  2 failed, 11 aborted (diagnostic only, not scored as hit/tail/FD)
- Tail/FD probes P673–P710: **19.2% hit** — 103 attempts, 99 resolved, 4 aborted
- Tail/FD probes P711–P755: **18.7% hit** — 213 attempts, 198 resolved, 15 aborted
- P756 / probe757 before smart-close: **11.7% hit** — 581 attempts, 557 resolved, 24 aborted
- **Current P756 / probe757 + smart appcache fd detection/close (`r116`): 41.1% hit** — 78 attempts, 73 resolved, 30 hits, 32 tail misses (43.8%), 9 FD misses (12.3%), 2 other (2.7%), 5 aborted.

**Aborted / interrupted probes** are attempts where probe data was seen, then
the probe stopped before a result. OOM, “Something went wrong with the system
software”, browser crash, console crash, User's Guide close/reload and host
restart all remain counted as aborted probe attempts (the historical logs rarely
name the exact cause; they mostly show a page reload before the next attempt).
The full report shows the observed abort transitions and last probe stage.

Every probe modification appends a new revision row/band: P756/P1410 metadata
changes, smart-close detection changes, or the probe JS SHA-256 changing even
with identical metadata. Open the full interactive report in a browser:
[`probe_tracker.html`](probe_tracker.html) (or while `host.py` is running:
`https://<host-ip>/probe/tracker`, with the graph at
`/probe/progression.svg` and JSON at `/probe/stats.json`).

To refresh the committed snapshot from both logs:

```sh
python3 probe_tracker.py --import-log --replace \
  --log ../galberik-userland/host.log --log host.log \
  --history probe_history.jsonl --report probe_tracker.html \
  --svg assets/probe-progression.svg --json probe_stats.json --compact-json
```

Details, outcome definitions and abort evidence rules:
[`PROBE_TRACKER.md`](PROBE_TRACKER.md).

---

## Quick start

### 1. Download

On a computer on the **same Wi-Fi/LAN as the PS5**:

- Click **Code → Download ZIP**, unzip it, and open the folder, **or**
  `git clone https://github.com/MotoSquid/PS5-Kraken-Jailbreak.git`
- Stay in the folder that contains `host.py`.

### 2. Start the host on your computer

Find your computer's LAN IP (for example `192.168.1.50`) **and your PS5's LAN IP**
(Settings → Network → Connection Status), then run:

```sh
# macOS / Linux
sudo python3 host.py --ip <YOUR-PC-IP> --ps5 <YOUR-PS5-IP> --auto-jailbreak --auto-hen-on-success
```

```powershell
# Windows (open PowerShell as Administrator if port 443 needs elevation)
py host.py --ip <YOUR-PC-IP> --ps5 <YOUR-PS5-IP> --auto-jailbreak --auto-hen-on-success
```

`--ps5` is optional: if omitted, `host.py` auto-detects the PS5 IP from its
first HTTPS/beacon request and uses it for status checks, **Load HEN** (TCP 9021)
and ShellUI reset. You can still pass `--ps5 <YOUR-PS5-IP>` to pin it explicitly.

Keep this terminal open. It serves the exploit page and fake DNS to your PS5.
On the first **Load HEN**, it automatically unpacks the bundled 7.7 MB
`bootstrapper.elf.lzma` into the 43 MB AniketosHEN 2.1 bootstrapper (if
`bootstrapper.elf` is not already present) and sends the P3 kstuff ELF first.

> If your firewall asks, allow Python on your private/LAN network.
> Ports needed: **UDP 53** (DNS) and **TCP 443** (HTTPS page).

### 3. Point the PS5 DNS at your computer

On the PS5:

1. **Settings → Network → Settings → Set Up Internet Connection**
2. Select your network → **Options** → **Advanced Settings**
3. **DNS Settings → Manual**
   - **Primary DNS:** `<YOUR-PC-IP>`
   - **Secondary DNS:** `0.0.0.0` (or leave blank)
4. Save.

### 4. Open User's Guide

On the PS5: **Settings → Guide & Tips, Health & Safety, and Other Information → User's Guide**.

Accept the self-signed certificate prompt once if it appears.

You will see the **Inkjet** screen:

<img src="assets/inkjet-1-start.jpg" alt="Inkjet ready — press Jailbreak" width="720">

### 5. Press **Jailbreak**

Select **Jailbreak** and wait. Keep User's Guide open while it runs.

<img src="assets/inkjet-2-running.jpg" alt="Inkjet running the jailbreak exploit" width="720">

After 20–60 seconds the status turns green:

> `Jailbreak complete — ready to load HEN (pid ...)`

> If instead you see `Jailbreak failed (...)`, that is a normal **tail miss** —
> close/reopen User's Guide and press **Jailbreak** again (see below).

<img src="assets/inkjet-3-load-hen-banner.jpg" alt="Jailbreak complete — press Load HEN" width="720">

### 6. Press **Load HEN**

Select **Load HEN**. Inkjet asks User’s Guide to close itself, and the host
waits for the Guide to close/hide before sending the bootstrapper. On 14.x the
host first sends the P3 kstuff ELF over TCP 9021 (waiting up to ~12 seconds for
installation), then waits for User’s Guide to go away before sending the
AniketosHEN 2.1 bootstrapper (about 3–4 seconds). The host status changes to:

> `P3 kstuff ready — waiting for User’s Guide to close (back out to Home if it stays open)...`

If User’s Guide stays open after pressing Load HEN, press **Circle or PS → Home**
— the host sends the bootstrapper as soon as the Guide is hidden/closed (with a
20-second fallback if the page cannot be closed). After it is sent the status
changes to:

> `Bootstrapper sent in ... — stay on Home while HEN injects the Toolbox.`

Wait a few seconds on the Home screen — you should see the AniketosHEN 2.1
overlay and the Toolbox menu appear. Staying in User’s Guide while HEN injects
can make SceShellUI restart with a “Something went wrong with the system
software” message; the 2.1 daemon’s ShellUI watchdog re-injects HEN after a
restart (~15 s), so if the Guide does not close automatically, back out to Home
before the fallback timeout. If the overlay/Toolbox is still missing, check
`/api/v1/health` or reload HEN without re-jailbreaking while TCP 9021 is alive.

After HEN is running open **Settings → ★Debug Settings** from Home.

### 7. Make the packages available

On the first setup, upload the two autostart payloads (`shadowmountplus.elf`,
`orbit-store.elf`) and copy the app files as described in
[**How to send packages to the console**](#how-to-send-packages-to-the-console).
Once installed, they persist: on later boots just **Jailbreak → Load HEN** and
ShadowMountPlus/Orbit start automatically; RetroArch is **optional** and only
needed if you want it.

---

## How to send packages to the console

There are two ways packages reach the PS5: **automatically from `host.py`** for
the exploit-stage files, and **manually through HEN's Web UI** for the optional
autostart payloads/app files.

### Automatic (already handled by `host.py`)

On every **Load HEN**, `host.py` sends:

1. `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf` to TCP `9021`
2. `artifacts/aniketoshen-1400/bootstrapper.elf` (AniketosHEN 2.1)

No manual upload is needed for those two. `--no-kstuff` disables the P3 send.

### Manual via HEN Web UI (one-time setup)

Open HEN's Web UI from a computer on the same LAN:

```text
http://<PS5-IP>:5055
```

If a PIN is set, enter it. The UI has **Payloads** (install/run/autostart) and
**Files** (browse/upload/unzip to `/data`, including internal storage and USB).
The same operations work through the HEN API on port `5055`.

#### A. Install the autostart payloads

In **Payloads** (or the Payload Manager in HEN Toolbox):

1. Upload `artifacts/shadowmountplus/shadowmountplus.elf` as
   `shadowmountplus.elf`.
   - Enable **Autostart**
   - Set **delay** `3` seconds, priority `999` (tested setup)
2. Upload the Orbit Store release asset `orbit-store.elf` as
   `orbit-store.elf`.
   - Enable **Autostart**
   - Set **delay** `0`, priority `989` (tested setup)
3. If `mount-retro.elf` is present from an older setup, turn its **Autostart
   off** — ShadowMountPlus mounts RetroArch and the other folder/image apps on
   demand. `mount-retro.elf` remains only as a manual fallback.

HEN stores payloads under
`/user/data/AniketosHEN_2.0/payloads` with `.auto_start` files; they persist
across reboots. On the next **Load HEN**, HEN starts them in priority order.

#### B. Copy the app files

Copy these to internal storage using **Files** (upload or USB):

| Destination | Source | Notes |
|---|---|---|
| `/data/homebrew/PPSA99177.ffpkg` | Orbit Store release asset `PPSA99177.ffpkg` (checksum in `artifacts/orbit-store/PPSA99177.ffpkg.sha256`) | Orbit Store native TV app image; `0644`/`0777` |
| `/data/homebrew/PPSA99169/` | optional RetroArch release ZIP | Optional; extract/deploy the `PPSA99169` folder here |
| `/data/homebrew/dev.conf` | RetroArch release ZIP root | 35 bytes: `DEV_SERVER=127.0.0.1` / `DEV_PORT=8080` (Lapy) |
| `/data/shadowmount/fakelib/` | `artifacts/orbit-store/global-fakelib/*.sprx` | ampr_emu + pgo_stub + dlc_emu; `0777` |
| `/data/shadowmount/emus/` | `artifacts/orbit-store/global-fakelib/emus/*.sprx` | latest ampr + PlayGo overrides; `0777` |
| `/data/shadowmount/config.ini` | create/copy minimal config below | `app_install_all=1` |

Minimal `/data/shadowmount/config.ini` for a fresh setup (SMP migrates to v2
and backs up the old file):

```ini
debug=1
quiet_mode=1
app_install_all=1
scan_interval_seconds=5
stability_wait_seconds=2
```

**RetroArch permissions matter:** extracted files must be readable/executable
by the launch process. With the patched Orbit Store service, Orbit's **Files →
Unpack** action creates every extracted file/directory `0777`. If you copy the
ZIP/contents with another tool, ensure `PPSA99169` is `0777` recursively
(`chmod -R 777 /data/homebrew/PPSA99169`). Orbit Store's `ffpkg` is an image
mounted by ShadowMountPlus and only needs normal read access.

For Orbit Store downloads, recommended settings are
`downloadConnections=1`, `concurrentDownloads=1`, `downloadRetries=10` to avoid
Vikingfile S3 `SlowDown` 503 bursts.

#### C. Launch after installation

- **First time:** in Payloads, start `orbit-store.elf` and
  `shadowmountplus.elf` (or reload HEN) so their services start now.
- **Later reboots:** **Jailbreak → Load HEN** is enough — ShadowMountPlus and
  Orbit autostart; Orbit Store and RetroArch are registered/available on Home
  and mount on demand when you launch them.
- The Orbit **service** must stay running while using Orbit; the native TV app
  and RetroArch do not open automatically in the foreground.

> **AIO note:** a one-time first-run package installer in `host.py` (with
> RetroArch optional) is planned but not yet enabled; for now the one-time
> manual upload above is the supported installation path.

---

## PACKAGES in this Kraken build

Each package below lists what we changed to make it work on this stack, what
was verified, and where to find full fingerprints/notes. All validation is on
retail **PS5 14.00** unless stated otherwise.

### Inkjet / Kraken launcher

- **What it is:** the Web Launcher served by `host.py`/`Tester/server.py`; runs
  `probe757` on 14.00 or `probe1410` on 14.10, then hands off HEN over TCP 9021.
- **What we did to make it work:**
  - reworked `probe757` for 14.00 with donor coverage up to 576 × 16 KiB pages,
    cross-donor active cap16k target selection, smart appcache fd detection and
    fast cleanup/early exit on tail misses;
  - added multi-target fd-table injection/restore and clearer failure reasons;
  - detects an existing jailbreak (`9021`) and HEN health (`5055`, `/health`,
    `9048`), so Load HEN / Reload HEN works without rerunning the exploit;
  - waits for User’s Guide to close/hide before injecting HEN to avoid the
    ShellUI-restart path;
  - `host.py` automatically sends the P3 kstuff ELF before the bootstrapper.
- **Verified:** retail 14.00 tail hits completed the full chain (`CODEEXEC=1`,
  `VERDICT 82`/`84`, `POC_DONE`), fresh boot → Jailbreak → Load HEN reached
  healthy HEN; 14.10 uses the existing `probe1410` path and is not covered by
  the 14.00 package validation.
- **Details:** [Why retries happen](#retries-are-normal-known-tail-miss-limitation),
  [How it works](#how-it-works-short-version), and `document/en/ps5/src/**`.

### AniketosHEN 2.1 (PS5 14.00 port)

- **What it is:** source-rebuilt **AniketosHEN 2.1** `util`, `daemon`, ShellUI
  Toolbox and Home overlay from upstream commit
  `e33328e7b67ea15b481fcc26673cc724ef4a7c54` (`Andrew-dll/AniketosHEN_2.0`).
- **What we did to make it work on 14.00:**
  - accept a live external kstuff process when the no-TF mprotect probe is
    false, and honour a user `kstuff.elf` override on firmware newer than 13.60;
  - bounded no-TF wait;
  - sync writes, detach `/update` gracefully, restore `/system` and
    `/system_ex` read-only after writing HEN assets, and fsync parent folders;
  - move HEN scratch files (`fps_sample`, `sandbox_mounts.txt`,
    `shellui_gchandles.txt`) from the tiny 16-block `/system_tmp` tmpfs to
    persistent `/user/data/AniketosHEN_2.0`, leaving blocks for
    `/system_tmp/shadowmount.sock`;
  - add a daemon **ShellUI watchdog** that re-injects the Toolbox if ShellUI
    restarts;
  - Payload Manager counts a running no-TF kstuff process as kstuff running.
- **Verified:** cold boot → Jailbreak → Load HEN reached ports 5055/9048 and
  `/api/v1/health` `shellui:true`; x5guard diagnostics reported 45/45
  components healthy; forced ShellUI restart recovered via the watchdog (~15 s);
  payload autostart, RetroArch launch/close/relaunch and ShadowMountPlus
  cold-boot autostart worked. 14.10 remains untested for this 2.1 port.
- **Hashes/files:** `bootstrapper.elf` 43,385,608 B SHA-256
  `9649e776996b52f683e9529be6c2aadd2813a4659d31de5ad98b6b33867604ea`;
  `bootstrapper.elf.lzma` 7,706,731 B SHA-256
  `8ab044db0a5e0070859c6f6ffeac5622d914f8d57ecff4a283a0d0718f6535a9`.
  Full patch and notes: [`artifacts/aniketoshen-1400/README.md`](artifacts/aniketoshen-1400/README.md).

### kstuff-ng no-TF P3 (14.x)

- **What it is:** experimental no-TF **kstuff-ng P3** payload
  `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf` (`2,073,600` B,
  SHA-256 `86ef057dfb1bbd787b0c8e8e9d388bb48a9a5ed6f142172c64031a5ba8cdd0d5`).
  Built from `mja00/kstuff-ng` `feat/14.00-no-tf` commit `8823d230` with P2
  FPKG + P3 FSELF/P3-noXO hooks, `secflags_compat.c` shim,
  `-fuse-ld=lld --image-base=0`, and our local no-TF `SYS_mprotect`
  `vm_map` `max_protection` widening hook.
- **What we did to make it work:**
  - preserved the P3 fake-SELF/FSELF hooks from the earlier P3 build;
  - added the no-TF `SYS_mprotect` hook so RetroArch can map libretro core
    segments RW→RX (`EACCES` errno 13 fixed);
  - `host.py` sends the P3 ELF raw to TCP `9021` before the HEN bootstrapper on
    Load HEN (`--no-kstuff` disables; Tester/manual flows can still send it
    after Jailbreak).
- **Verified:** retail 14.00 prints `Welcome To Kstuff NG 1.05` / firmware
  14.00, patches `SceShellUI`, reports FPKG patch installed and keeps P3 hooks;
  NES `fceumm`, SNES `snes9x`, GB/GBA `mgba`, Genesis `genesis_plus_gx`, NDS
  `melondsds` + `desmume` and N64 `mupen64plus_next` loaded and rendered frames.
  Earlier P3 fake-SELF evidence launched `HomebrewTest2vo3.pkg` to a running app.
- **Caveats:** still no-TF (no full hardware-DR/crypto hook parity; crypt hooks
  off; HEN ShellUI/Toolbox can be offline on some boots — reload HEN/use Tester
  if needed); **14.10 package launch/fake-SELF is still untested**.
- **Full details/licence/patch:** [`artifacts/kstuff/README.md`](artifacts/kstuff/README.md)
  and [`VERIFICATION.md`](artifacts/kstuff/VERIFICATION.md). Historical P2
  (`kstuff-ng-14.10-notf-fpkgp2.elf`, SHA-256
  `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`) is kept
  for reference.

### ShadowMountPlus 1.7beta13 (PS5 14.00 retail fallback)

- **What it is:** `artifacts/shadowmountplus/shadowmountplus.elf`
  (`3,610,368` B, SHA-256
  `c86272e42c3a8f1e4f2017bd17fea3b6dc7c446e856afb3a4e4a76d31924f9cd`), locally
  built from upstream 1.7beta13 (`drakmor/ShadowMountPlus`, commit `0de93f6`,
  including 14.00–14.42 ShellCore offsets commit `575794f`).
- **What we did to make it work:**
  - upstream 1.7beta13 reports `no offsets for kit=TestKit firmware=0x14000039`
    on our retail 14.00 (legacy kit queries report TestKit with no TestKit
    profile); our patch
    [`shadowmountplus-14.00-retail-fallback.patch`](artifacts/shadowmountplus/shadowmountplus-14.00-retail-fallback.patch)
    falls back to the matching **retail** profile (verified matching live
    SceShellCore offsets);
  - paired with the AniketosHEN 2.1 `/system_tmp` fix so
    `/system_tmp/shadowmount.sock` can bind; both are required together;
  - keeps `app_install_all=1` for folder registrations, global fakelib and
    emulator overrides enabled by default.
- **Verified:** cold boot Jailbreak → Load HEN → SMP autostart logs
  `resolved kit=Retail fw=14.00`, `hooks installed ... launch=1 sandbox=1
  install=1`; RetroArch (`PPSA99169`) launch/close/relaunch succeeded without
  `mount-retro.elf`; Orbit Store image `PPSA99177.ffpkg` mounted via LVD/UFS,
  rendered UI, and unmounted cleanly; folder downloads Alisa/Ascendshaft/
  Everlune registered and launched. 14.10 untested.
- **Notes:** keep `mount-retro.elf` autostart **off** (it remains a manual
  fallback). Full install/hashes:
  [`artifacts/shadowmountplus/README.md`](artifacts/shadowmountplus/README.md).

### Orbit Store 1.9.7 (PS5 14.00 service patch + app image)

- **What it is:** Orbit Store 1.9.7 service (`orbit-store.elf`) and native TV
  app image `PPSA99177.ffpkg` (218,824,704 B, SHA-256
  `71424fb71b112912292aad7b5d230d9197258e421fa1bb2aa17b1051a020b4c1`,
  upstream native app 1.13.7). Patched service ELF SHA-256
  `37fd4bb57816d7e92665aa9bf0c67a6639012332be44b05c4810e4ae4b54ee07`.
- **What we did to make it work:**
  - added a **PS5 14.00 branch** to the embedded Payload SDK runtime
    `__kernel_init` (previously accepted firmware only up to `0x13600000` and
    died with `SIGILL` before `main()`); the 13.60 error branch is redirected
    to a stub at VA `0x6f2a00` that installs the published 14.00 kernel offsets;
  - patched Orbit's extractor/copy creation modes from `0755`/`0644` to
    **`0777`** so downloaded folder games launch instead of failing with
    `CE-107750-0` (10 sites in `extract.c`/`files.c`); HEN payloads already run
    with umask `0000`, so no early `umask(0)` is added — the early-umask variant
    hung Orbit before `main()`;
  - supplied shared global fakelib dependencies (below) so Orbit-extracted
    games don't crash on the system AMPR stub;
  - deployed `orbit-store.elf` as HEN autostart payload and
    `PPSA99177.ffpkg` under `/data/homebrew`.
- **Verified:** service reaches TCP `34177` (`/api/v1/system` 200, version
  1.9.7, firmware 14.00); `PPSA99177` image mounted via SMP and rendered Orbit
  UI; extraction test produced `0777` for all files/dirs; Alisa (`PPSA14735`),
  Ascendshaft (`PPSA12408`) and Everlune (`PPSA20274`) downloaded, extracted,
  registered and launched. Download settings `downloadConnections=1`,
  `concurrentDownloads=1`, `downloadRetries=10` avoid Vikingfile S3 `SlowDown`
  503 bursts.
- **Known PS5 browser quirk:** when the native TV app opens the Vikingfile
  download page in the PS5 system browser dialog, the PS5 may automatically
  show its own **“Can’t use this feature”** toast even without input. It is a
  PS5 WebBrowserDialog toast, not an Orbit failure — leave the page open and
  wait; Orbit still captures the link and adds the download. AkiraBox queued
  without the toast; a Vikingfile sign-in/pass can also let Orbit resolve
  direct links and skip the page.
- **Full patch/hashes/install/evidence:**
  [`artifacts/orbit-store/README.md`](artifacts/orbit-store/README.md).

### Global fakelib (ampr_emu / pgo_stub / dlc_emu)

- **What it is:** shared ShadowMountPlus fakelib mounted for games that lack
  their own, plus latest emulator overrides for games carrying older copies:
  - `/data/shadowmount/fakelib/`: `libSceAmpr.sprx` (ampr_emu 0.4.2.1,
    423,350 B SHA-256 `69e6c4d5…`), `libScePlayGo.sprx` (pgo_stub 0.6,
    18,150 B SHA-256 `f5fdb0ed…`), `libSceAppContent.sprx` (dlc_emu 0.3 nolog,
    32,982 B SHA-256 `53e485e2…`), `libSceGameUpdate.sprx` (9,126 B SHA-256
    `1e31ddbe…`) and `libSceNpEntitlementAccess.sprx` (43,286 B SHA-256
    `3f1826f2…`);
  - `/data/shadowmount/emus/`: latest `libSceAmpr.sprx` and
    `libScePlayGo.sprx` so SMP (`update_emulators=1`) overrides older bundled
    emulator copies.
- **What we did to make it work:** installed all files `0777`; enabled SMP's
  `global_fakelib=1` / `/data/shadowmount/fakelib` and
  `update_emulators=1` / `/data/shadowmount/emus` defaults; copied exact
  release builds into [`artifacts/orbit-store/global-fakelib/`](artifacts/orbit-store/global-fakelib/README.md).
- **Verified:** Ascendshaft (`PPSA12408`, Unity) previously died with
  `CE-108264-1` / `0xa0020318`; after global fakelib logs
  `[FAKELIB] global mounted for PPSA12408`, it launched and closed cleanly.
  Everlune (`PPSA20274`) launched (`pid=148`), ran ~39 s and closed cleanly;
  Alisa (`PPSA14735`) used its own bundled fakelib successfully.
- **Limitations:** game-specific backport libs (`libSceAgc`, `AgcDriver`,
  `Psml`, `Acm`, etc.) still come from the title's release/backport fakelib;
  `fakelib2` is exclusive and ignores global fakelib. Full notes:
  [`global-fakelib/README.md`](artifacts/orbit-store/global-fakelib/README.md).

### RetroArch PS5 v4.7.0-beta-4 (optional)

- **What it is:** **optional** folder build; release asset
  [`PS5_RetroArch-v4.7.0-beta-4-14.00-libcfix.zip`](https://github.com/MotoSquid/PS5-Kraken-Jailbreak/releases/download/v1.1.0/PS5_RetroArch-v4.7.0-beta-4-14.00-libcfix.zip)
  (`1,549,823,020` B, SHA-256
  `224559828611288fdbadd677cf0a751e753aceebe72dc18436a3c993f3c96359`).
- **What we did to make it work:**
  - `libc.prx` canonical-NID SysV hash repair (`e6ff45d1…` → `f8ef6543…`),
    all 2,566 exports/102 imports resolved; `eboot.bin` and all other files are
    upstream unchanged;
  - added `config/frontend.cfg` (`frontend_start = "retroarch"`) and
    `/data/homebrew/dev.conf` for Lapy;
  - paired with the P3 `SYS_mprotect` widening hook so libretro cores load;
    ShadowMountPlus mounts `/data/homebrew/PPSA99169` on demand — no manual
    `mount-retro.elf` needed (`mount-retro.elf` remains a fallback);
  - deploy `PPSA99169/` + `dev.conf` under `/data/homebrew` with `0777` access.
- **Verified:** Vulkan/RADV XMB at 3840x2160, ~119–125 fps, WebUI on `:6769`,
  Lapy elevation complete; NES/SNES/GB/GBA/Genesis/NDS/N64 cores loaded and
  rendered frames (game-mode `--max-frames` tests, not manual pad play).
- **Caveats:** no games/BIOS/keys bundled; **14.10 untested**; fPKG repacks are
  not the working path yet (use the folder build). Full install/provenance/
  licences: [`artifacts/retroarch/README.md`](artifacts/retroarch/README.md).

---

## Retries are normal (known tail-miss limitation)

The exploit has a probabilistic first stage — the **fd-table tail reclaim**.
It does **not** succeed every time, and a first-try hit is not guaranteed.
When the first candidate tail page misses, `probe757` tries other candidate
tail pages found in the same run (currently up to 3) before giving up. The
older **table-B second-retirement** retry is currently disabled because
`RLIMIT_NOFILE` prevents the next table from retiring on 14.00. Retries can
still be needed.

If Jailbreak fails (Inkjet says `Jailbreak failed (...)`, or the host log shows
`leak=none` / `ready=0` / a tail miss):

1. Close User's Guide (`Circle`).
2. Open User's Guide again.
3. Press **Jailbreak** again.

Each fresh User's Guide process gets a clean attempt. It may take **2, 3, or
more tries**; if it misses many times in a row, reboot the PS5 and try again.
This is unrelated to **Load HEN** — once Jailbreak succeeds, Load HEN is
separate and does not need the exploit rerun while TCP 9021 is alive.

---

## What you need

| Requirement | Notes |
|---|---|
| PS5 on **14.00 or 14.10** | 14.10 is auto-detected and uses `probe1410` |
| Computer on same LAN | Python 3 installed; standard library only |
| Ability to change PS5 DNS | Settings → Network → Advanced Settings |
| User's Guide access | The exploit entry point |

No YouTube, no jailbreak USB, no developer kit.

---

## F.A.Q.

### Why does Jailbreak fail immediately after I have tried a few times? (`submitR2=-1` / `errno 35`)

After several `Jailbreak` attempts on the **same PS5 boot**, repeatedly closing
and reopening User’s Guide can leave the GPU/GC submission path in an
`EAGAIN` state. In the host log this shows up as the R1 GPU submit failing
(`submitR2=-1`, `errno=35`, `pat=0` / no GPU readback), even though the page and
exploit still launch.

This is **not the same as a normal tail miss**:

- **Normal tail miss** (`Jailbreak failed`, `leak=none`, `ready=0`): closing and
  reopening User’s Guide gives a fresh attempt and often succeeds.
- **Repeated-reload GC `EAGAIN`**: reopening User’s Guide and restarting
  `host.py` do **not** clear it, because the console has not rebooted. Do a
  normal **PS menu power-off → power-on**, then open User’s Guide and press
  **Jailbreak** again.

If you have already tried several times on one boot, or the host log shows
`submitR2=-1` / `errno=35`, power-cycle the PS5 instead of retrying further on
that boot. Remember HEN is per-boot, so after rebooting repeat from step 4.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| User's Guide page does not load | Check the PS5 DNS is exactly your PC IP; check PC firewall allows UDP 53 + TCP 443; confirm `host.py` is still running |
| Certificate warning | Accept/continue the self-signed certificate. It is bundled in `certs/localhost.pem` |
| `Jailbreak failed` / tail miss | **Normal known limitation.** Close and reopen User's Guide, then press **Jailbreak** again. It may take several attempts. If the host log shows `submitR2=-1` / `errno=35`, or you have retried several times on one boot, do a normal PS power-cycle — see [F.A.Q.](#faq) |
| `Load HEN` does not work | Press **Load HEN**; Inkjet asks User’s Guide to close itself and the host waits for it to close/hide before sending the bootstrapper. If the Guide stays open, back out to Home (the host’s fallback waits 20 s). Check the host terminal for `AUTO-HEN` lines and make sure `artifacts/aniketoshen-1400/bootstrapper.elf` exists. If ShellUI restarted, wait ~15 s for the watchdog to re-inject HEN, or reload HEN while TCP 9021 is alive |
| HEN overlay/Toolbox missing | Back out of User’s Guide to Home and wait ~10–15 s — the daemon injects Toolbox when no app is running, and the 2.1 watchdog re-injects after a ShellUI restart. Check ports 9021/5055/9048 and `/api/v1/health` (`shellui:true`); HEN can be reloaded while 9021 is alive |
| Orbit Store says “Orbit didn’t start” / no service | Ensure the patched Orbit Store release asset `orbit-store.elf` is the installed HEN payload and running; test `http://<PS5-IP>:34177/api/v1/system`. The image `PPSA99177.ffpkg` must be in `/data/homebrew` or a scanned storage |
| Orbit browser page shows “Can’t use this feature” | Automatic PS5 system browser toast on the Vikingfile provider page; not an Orbit failure. Leave the page open and wait — Orbit still captures the download link. AkiraBox did not show it |
| Orbit download fails with “provider temporarily unavailable” | Vikingfile S3 rate limit (`SlowDown` HTTP 503). Use `downloadConnections=1`, `concurrentDownloads=1`, `downloadRetries=10` and resume/retry; check host network too |
| RetroArch core loading fails with `EACCES`/errno 13 | Make sure the **P3 kstuff** artifact is the current one (`86ef057d…`) with the no-TF `SYS_mprotect` hook and is actually loaded on this boot; reload HEN |
| Extracted game fails `CE-107750-0` | Extraction modes were not `0777`. Use patched Orbit service `37fd4bb5…` or `chmod -R 777` the game folder; check under `/data/homebrew` |
| Unity game crashes with `CE-108264-1` / `0xa0020318` | Check `/data/shadowmount/fakelib` and `/data/shadowmount/emus` contain the global fakelib files (`0777`) and SMP is the patched 14.00 build; retry launch |
| Safe Mode after power-cycle / only Reset available | **Known alpha risk — reset/reinstall deletes all user content.** The current bootstrapper flushes writes, restores `/system`/`/system_ex` read-only and skips built-in kstuff on 14.x. Capture the error code/photo and report in an issue. Try Sony’s non-destructive recovery first if options are available (power off 20 min, Clear Cache, Rebuild Database, Repair Console Storage). If only **Reset PS5 (Reinstall System Software)** is selectable, all user data will be erased |
| Another app cannot reach the internet | Restore PS5 DNS to **Automatic** after HEN is loaded |
| Unsupported firmware | Only **14.00** and **14.10** are supported; the tested package stack is **14.00** |

---

## Tester server (remote / public use)

For remote testers where the PS5 cannot reach your PC directly, use
[`Tester/server.py`](Tester/server.py). It serves DNS, HTTPS page and HTTP
bootstrapper pull from one public server; see
[`Tester/README.md`](Tester/README.md).

---

## How it works (short version)

```text
User's Guide WebView
  └─ Inkjet page
       ├─ Jailbreak → probe757 (14.00) / probe1410 (14.10)
       │                → kernel R/W, Debug Settings, elfldr TCP :9021
       └─ Load HEN → kstuff-ng P3 ELF → TCP 9021
                       → AniketosHEN 2.1 bootstrapper
                           → HEN util + daemon + Toolbox + Home overlay
                           → autostart ShadowMountPlus + Orbit Store service
```

<details>
<summary>More technical details</summary>

- The WebKit `CSSFontFace` use-after-free gives arbitrary userland read and a
  native ROP chain.
- The stale-GPU-PTE path gives kernel read/write, patches Debug Settings, unlocks
  `jitshm`, and executes a real ELF64 loader.
- `probe757`/`probe1410` leave stock `elfldr-v0.28` listening on TCP 9021.
- `Load HEN` sends P3 kstuff over TCP 9021 (HEN payload umask is `0000`, which
  Orbit extraction relies on) then sends/boots the source-rebuilt
  **AniketosHEN 2.1** bootstrapper.
- `probe757` scans all matching fd-table pages and injects/restores every target
  (multi-target), removing the old single-table-page miss.
- `ShadowMountPlus 1.7beta13` mounts folder/image titles on demand via its
  14.00 SceShellCore hooks; `orbit-store.elf` serves Orbit's web/TV API on
  `34177`; app files live under `/data/homebrew`.
- The Kraken banner is inserted after a successful **Jailbreak**, keeping the
  pre-exploit DOM/heap layout identical to the calibrated one.

Deep research, exploit history and evidence live in the engine repo:
[**MotoSquid/PS5-14.00-Debug-Menu**](https://github.com/MotoSquid/PS5-14.00-Debug-Menu).

</details>

---

## Known limitations & alpha warning

> ### ⚠️ EARLY ALPHA / BETA — BACK UP YOUR USER DATA FIRST
>
> There are community reports on **PS5 14.00 and 14.10** where, after a
> power-cycle, the console boots into **Safe Mode** with most options greyed
> out and only **Reset PS5 (Reinstall System Software)** selectable. A reset or
> reinstall **deletes all user content** (saves, screenshots, installed games,
> accounts).
>
> This is experimental software. Upstream **AniketosHEN 2.1** lists PS5
> 13.60 as preferred and 14.00–14.23 with its embedded kstuff disabled; our
> source-rebuilt 2.1 bootstrapper is verified on 14.00 (14.10 remains
> untested). The port adds a ShellUI watchdog that re-injects HEN if ShellUI
> restarts, and it reduces the system-partition risk: it flushes writes,
> restores `/system` and `/system_ex` read-only after writing its assets,
> unmounts `/update` gracefully, skips embedded kstuff on 14.x, and detects an
> already-running external no-TF kstuff process. The optional experimental
> `kstuff-ng` no-TF P3 payload documented above is auto-sent by `host.py` on
> Load HEN. The exact cause of the reported Safe Mode loops is still under
> investigation, so a crash or hard power-cut may still leave the system unable
> to boot normally.
>
> **Before you start:** back up your saves/user data (USB drive) and keep the
> official **PS5UPDATE.PUP** for your current firmware handy in case Safe Mode
> needs a reinstall. Prefer a normal **PS menu power-off** over unplugging the
> console or hard power-cycling while HEN is running, and avoid Rest Mode until
> resume is verified.

- **14.00-only validation:** the package stack (HEN 2.1 port, P3 kstuff, SMP
  retail fallback, Orbit service patch, global fakelib, RetroArch libc fix) was
  validated on retail PS5 **14.00**. 14.10 uses the existing probe and has not
  been tested with these package builds.
- **No-TF kstuff trade-offs:** no full hardware-DR/crypto hook parity; crypt
  hooks are off in the clean P3 build; HEN's ShellUI/Toolbox bridge can be
  offline on some boots (`shellui:false`) — reload HEN or use the host/Tester
  flow.
- **Orbit/Vikingfile:** PS5 system browser toast on the Vikingfile page is
  harmless; 14.00 Orbit service patch is not tested on 14.10. Extracted games
  depend on the global fakelib and release/backport libs as described above.
- **RetroArch:** optional folder build only; fPKG repacks are not the working
  path; no games/BIOS/keys bundled; tests were game-mode `--max-frames`, not
  manual pad play.

---

## Credits & research

Inkjet/Kraken packaging and launcher: **MotoSquid**.

Built on the work of the PS5 homebrew community:

- **Andrew-dll** (`@Andriushkajs`) — original `galberik-userland` exploit
- **mja00** — stale-GPU-PTE / PF_ROUTE KASLR writeup, stability ideas, and the
  `kstuff-ng` `feat/14.00-no-tf` branch / P2 FPKG + P3 FSELF hooks
- **xS3Cx / AniketosHEN** — **AlexZero**, **Andriushka.exe (`negus_fire`)** and contributors
- **EchoStretch, Drakmor, Pharaoh2k, ArkSama and Fuuko** — kstuff-ng (built on
  sleirsgoevy's original kstuff)
- **thelogicalgate / PS5-TLG-Jailbreak** — bundling/distributing the prebuilt
  kstuff-ng no-TF artifact
- **ps5-payload-dev / elfldr** — John Törnblom and contributors
- **drakmor** — `ShadowMountPlus`; **ampr_emu**, `pgo_stub`, `dlc_emu`
- **saawant12 / Orbit Store** — Orbit Store 1.9.7 service + native TV app image
- **Mihawk / PS5_RetroArch** — RetroArch PS5 v4.7.0-beta-4 port, clean-room
  `libc.prx` shim and Lapy (GPL-3.0-or-later); RetroArch/libretro and core
  authors; full notices in the archive's `licenses/` folder
- **EchoStretch / sleirsgoevy** (kstuff-lite), **astrelsky** (libhijacker),
  **buzzer-re** (NineS), **timytookatimber**, **5a796d**, and all upstream
  contributors

See [`CREDITS.md`](CREDITS.md) for full links and attribution.

## License

MIT — see [`LICENSE`](LICENSE).

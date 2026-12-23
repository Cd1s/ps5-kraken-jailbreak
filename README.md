<div align="center">

<img src="assets/kraken-banner.jpg" alt="KRAKEN" width="100%">

# 🦑 INKJET

### PS5 14.00–14.10 Jailbreak

**Kraken Jailbreak Chain · Web Launcher · AniketosHEN**

<img src="assets/inkjet-1-start.jpg" alt="Inkjet launcher ready screen" width="820">

</div>

> [!WARNING]
> ### ⚠️ EARLY ALPHA / BETA — BACK UP YOUR USER DATA FIRST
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
> `kstuff-ng` no-TF P3 payload documented below is auto-sent by `host.py` on
> Load HEN. The exact cause of
> the reported Safe Mode loops is still under investigation, so a crash or
> hard power-cut may still leave the system unable to boot normally.
>
> **Before you start:** back up your saves/user data (USB drive) and keep the
> official **PS5UPDATE.PUP** for your current firmware handy in case Safe Mode
> needs a reinstall. Prefer a normal **PS menu power-off** over unplugging the
> console or hard power-cycling while HEN is running, and avoid Rest Mode until
> resume is verified.

---

## What is this?

**Inkjet** is the friendly web launcher for the **Kraken** PS5 jailbreak chain.

Open **User's Guide** on a PS5 on firmware **14.00 or 14.10**, press **Jailbreak**,
then press **Load HEN**. That's it:

1. **Jailbreak** runs the exploit (`probe757` on 14.00, `probe1410` on 14.10).
2. **Load HEN** starts **AniketosHEN 2.1** (`util`, `daemon`, ShellUI Toolbox
   and the Home-screen overlay).

No terminal commands on the PS5, no Android app, and no YouTube video needed.

> [!IMPORTANT]
> **Retries are normal and expected.** The first exploit stage has a known
> probabilistic limitation called the **fd-table tail reclaim**. A first-try
> success is **not guaranteed**: if Inkjet reports **Jailbreak failed** (a
> tail miss, often visible in the host log as `leak=none` / `ready=0`), close
> and reopen **User's Guide** and press **Jailbreak** again. Some PS5 boots need
> a reboot before they hit, and it can take **several attempts**. This is a
> known limitation of the current exploit, not a broken install or a mistake
> you made.

> **Use only on hardware you own and are authorised to test.**

---

## ✨ New features

- **Reworked 14.00 probe (`probe757`):**
  - Donor coverage increased to **576 × 16 KiB pages per donor** (18 MiB total).
  - Each donor is filled with one `writev` syscall; both P and P2 are freed in R9 (`trunc0` + `trunc2`) before the cap4096→8192 growth, maximizing the chance the retired fd-table tail lands in a donor page.
  - **Smart appcache fd detection:** one `fstat` pre-round before R0 verifies the Guide’s inherited SQLite `ApplicationCache.db` handles (32 KiB `-shm` among ≥2 regular files) and closes only those fds before our own opens, normalizing a transient `firstDup=17` state back to 14 while native-14/fat consoles stay untouched (`CONSOLE_PRE` / `CONSOLE_DETECT` logs).
  - **Fast cleanup/early exit:** tail misses finish around **round 31** instead of idling to round 192; a successful hit runs the full exploit, JIT/ELF and restore path and stops immediately after FD cleanup.
  - Cross-donor active cap16k target selection and clearer failure reasons (`tail page missed`, `tail hit but fd-table target missed`, setup/GPU failure, etc.).
  - Verified on retail PS5 14.00: a hit completed with `hit=14`, `rootFinal=1`, `jxOk=1`, `CODEEXEC=1`, `POC_DONE round=127|rounds=128`; with both donors freed in R9 a later hit completed with `hit=342`, `rootFinal=1`, `verifyOk=1`, `jxOk=1`, `CODEEXEC=1`, `POC_DONE round=131|rounds=132`, `VERDICT 82`; and after the smart-close update a run completed with `hit=3414`, `rootFinal=1`, `verifyOk=1`, `jxOk=1`, `CODEEXEC=1`, `POC_DONE round=127|rounds=128`, `VERDICT 84` (native-14 `CONSOLE_PRE smartClose=0`, `CONSOLE_DETECT verdict=slim|firstDup=14|closed=0`). The tail reclaim remains probabilistic — this improves the odds and retry speed, not a guarantee.
- **Inkjet detects an existing jailbreak and HEN health:** reopening User’s Guide now checks TCP `9021` (jailbreak), `5055` + the public AniketosHEN health endpoint, and `9048` (HEN control). If already jailbroken, `Jailbreak` shows as active and the page offers **Load HEN** / **Reload HEN**, distinguishing healthy HEN from a daemon up but ShellUI/Toolbox not yet connected.
- **AniketosHEN 2.1 port (PS5 14.00):** source-rebuilt from upstream 2.1 with a ShellUI watchdog (re-injects HEN if ShellUI restarts), no-TF kstuff process fallback, read-only system restore, and parent-directory fsync hardening. Verified on retail 14.00: fresh boot -> Jailbreak -> Load HEN, payload autostart (`mount-retro.elf`), RetroArch launch/close/relaunch, and automatic recovery after a forced ShellUI restart. Details/checksums/patch: [`artifacts/aniketoshen-1400/README.md`](artifacts/aniketoshen-1400/README.md).
- **Clearer failure diagnostics:** Inkjet now reports specific failure reasons instead of just a PID/verdict.
- **GC `EAGAIN` F.A.Q.:** documents the repeated-Guide-reload GC submission wedge and when a normal PS5 power-cycle is required.
- **14.10** continues to use `probe1410`; the reworked probe is the 14.00 `probe757` path.

---

## Proof on a retail PS5 14.00

Real screenshots after pressing **Jailbreak → Load HEN** in Inkjet:

<p align="center">
  <img src="assets/proof-hen-home-14.00.jpg" alt="AniketosHEN live overlay on the PS5 14.00 Home screen" width="760">
  <br>
  <em>AniketosHEN overlay live on the PS5 Home screen — Shell FPS, CPU/SoC temps, fan, RAM/disk, <code>PS5 firmware: 14.00</code></em>
</p>

<p align="center">
  <img src="assets/proof-aniketoshen-toolbox.jpg" alt="AniketosHEN Toolbox menu on PS5 14.00" width="760">
  <br>
  <em>★AniketosHEN Toolbox running live: HEN Update Manager &amp; Launcher, Payload Manager, Connect from PC &amp; Phone, Content Install &amp; Management, Game Tools, Account &amp; Remote Play, x5Guard™</em>
</p>

---

## Step by step

### 1. Download

On a computer on the **same Wi-Fi/LAN as the PS5**:

- Click **Code → Download ZIP**, unzip it, and open the folder, **or**
  `git clone https://github.com/MotoSquid/PS5-Kraken-Jailbreak.git`
- Stay in the folder that contains `host.py`.

### 2. Start the host on your computer

Find your computer's LAN IP (for example `192.168.1.50`), then run:

```sh
# macOS / Linux
sudo python3 host.py --ip <YOUR-PC-IP>
```

```powershell
# Windows (open PowerShell as Administrator if port 443 needs elevation)
py host.py --ip <YOUR-PC-IP>
```

Keep this terminal open. It serves the exploit page and fake DNS to your PS5.
On the first **Load HEN**, it automatically unpacks the bundled 7.7 MB
`bootstrapper.elf.lzma` into the 43 MB AniketosHEN 2.1 bootstrapper (if
`bootstrapper.elf` is not already present).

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

---

## Experimental kstuff-ng no-TF payload — P3 (14.x)

Kraken ships a locally built **kstuff-ng no-TF P3** payload at:

`artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf`  
SHA-256: `86ef057dfb1bbd787b0c8e8e9d388bb48a9a5ed6f142172c64031a5ba8cdd0d5`  
Size: `2,073,600` bytes

The previous P2 build (`kstuff-ng-14.10-notf-fpkgp2.elf`, SHA-256
`08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`) remains
in `artifacts/kstuff/` for reference.

**Current status — be fully aware:**

- **RetroArch core loading fixed and verified on retail PS5 14.00
  (2026-12-22):** this P3 build adds a no-TF `SYS_mprotect` hook that widens the
  current process `vm_map` `max_protection` before the syscall runs. Previously
  the kernel rejected RetroArch's RW→RX `sceKernelMprotect` for core segments
  with `EACCES` (errno 13), so no libretro core could load. The same build
  prints `Welcome To Kstuff NG 1.05` / `PlayStation 5 FW: 14.00 (Retail)`,
  patches `SceShellUI`, reports `FPKG patch installed successfully (1/0)`, and
  keeps the P3 FSELF hooks resident. Six consoles/cores tested so far rendered
  actual game frames and exited cleanly: NES `fceumm`, SNES `snes9x`, GB and GBA
  `mgba`, Genesis `genesis_plus_gx`, **Nintendo DS** `melondsds` and `desmume`,
  and N64 `mupen64plus_next`. Details and limits are in
  [`artifacts/kstuff/VERIFICATION.md`](artifacts/kstuff/VERIFICATION.md).
- **P3 fake-SELF evidence retained:** the earlier P3 build (`705e6cfe…`, same
  P3 hook set without the mprotect change) launched the custom
  `HomebrewTest2vo3.pkg` fake-SELF test package through P2 mount/verify and P3
  eboot/libc emulation to `Big App started pid=151 appid=57368 tid=PPSA99098`.
  The current artifact keeps those hooks and adds the mprotect/core fix.
  Itemzflow / legacy PS4 fPKG uses a separate experimental build, not this
  clean artifact.
- **14.10 status:** the P3 binary is built for 14.x but has only been tested on
  retail **14.00** so far. Independent tester **LNKtwo** confirmed an earlier
  `a63e702` build installs the FPKG patch on retail 14.10 (EchoStretch/kstuff-ng
  issue #89); 14.10 launch/fake-SELF is still untested. Separate 14.10 Payload
  Manager/folder-homebrew/stability gaps were reported.
- **Automatic loading on Load HEN:** the current `host.py` sends this P3 ELF
  raw to TCP `9021` before starting the AniketosHEN bootstrapper when **Load
  HEN** is pressed (`--no-kstuff` disables this). The bundled bootstrapper still
  skips its embedded kstuff-lite on 14.x. Tester/server.py and manual flows can
  still send the ELF to TCP `9021` after **Jailbreak**, then press **Load HEN**;
  see [`artifacts/kstuff/README.md`](artifacts/kstuff/README.md) for the manual
  command, build provenance and credits.
- **No-TF trade-off:** this is still the no-TF build (no full hardware-DR/crypto
  hook parity); the P3 hooks use the `auth sm sx` lock-poison/emulation path
  instead of kernel-text int3 patches, the clean P3 build leaves crypt hooks
  off (upstream `8823d230` behavior), and adds `SYS_mprotect` widening for
  libretro cores. HEN's ShellUI/Toolbox bridge can be offline on some boots
  (`shellui:false`); reloading HEN or using the Host/Tester flow can restore it.
- **Alpha risk unchanged:** the Safe Mode/user-data-loss warning above still
  applies.

Credit: **EchoStretch, Drakmor, Pharaoh2k, ArkSama and Fuuko** for kstuff-ng
(built on sleirsgoevy's kstuff); **mja00** for the `feat/14.00-no-tf` branch,
P2 FPKG hook and P3 FSELF hooks (`8823d230`, including `bcf43ccd` and
`1b4e0d927f`); **thelogicalgate / PS5-TLG-Jailbreak** for the earlier P2
prebuilt artifact; **LNKtwo** for independent 14.10 FPKG patch-install
verification; **drakmor / LibProsperoPKG** for the `HomebrewTest` source
package. GPL-3.0 — see [`artifacts/kstuff/LICENSE`](artifacts/kstuff/LICENSE),
[`VERIFICATION.md`](artifacts/kstuff/VERIFICATION.md) and
[`kstuff-ng-p3-local-changes-8823-mprotect.patch`](artifacts/kstuff/kstuff-ng-p3-local-changes-8823-mprotect.patch).

---

## RetroArch PS5 v4.7.0-beta-4 — 14.00 folder build

Kraken also publishes a 14.00-tested **RetroArch PS5 v4.7.0-beta-4** folder
build as a release asset:

[`PS5_RetroArch-v4.7.0-beta-4-14.00-libcfix.zip`](https://github.com/MotoSquid/PS5-Kraken-Jailbreak/releases/download/v1.1.0/PS5_RetroArch-v4.7.0-beta-4-14.00-libcfix.zip)
(`1,549,823,020` bytes, SHA-256
`224559828611288fdbadd677cf0a751e753aceebe72dc18436a3c993f3c96359`)

- **Not a source rebuild:** upstream `mihawk-99/PS5_RetroArch`
  `v4.7.0-beta-4` folder release with our canonical-NID **libc hash repair**
  (`sce_module/libc.prx` `e6ff45d1…` → `f8ef6543…`), `config/frontend.cfg`
  and `/data/homebrew/dev.conf`. `eboot.bin` is unchanged.
- **Verified on retail PS5 14.00** with P3 kstuff + AniketosHEN (originally
  0.04w, later launch/close/relaunch re-verified with the AniketosHEN 2.1
  port): Vulkan/RADV XMB at 3840x2160, ~119–125 fps; WebUI:6769 and Lapy
  elevation worked.
- **Core loading works with the updated P3 artifact:** no-TF kstuff now widens
  `max_protection` for `SYS_mprotect`, fixing RetroArch's RW→RX core segment
  protection (`errno=13` → success). Tested on retail 14.00: NES `fceumm`,
  SNES `snes9x`, GB/GBA `mgba`, Genesis `genesis_plus_gx`, NDS `melondsds` and
  `desmume` (place NDS `bios7.bin`, `bios9.bin`, `firmware.bin` in
  `/app0/system/melonDS DS/` for melonDS DS), and N64 `mupen64plus_next` all
  loaded and rendered frames. Tests used game-mode launch with `--max-frames`
  and screenshot capture, not manual controller play.
- No games/BIOS/keys are bundled; 14.10 untested; fPKG repacks are not yet the
  working path.
- Installation, `mount-retro.elf` helper, checksums, licences and caveats:
  [`artifacts/retroarch/README.md`](artifacts/retroarch/README.md).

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

HEN is **per-boot**: after rebooting the PS5, repeat from step 4.

> **Why this happens:** the WebKit/GPU exploit reclaims a freed kernel fd-table
> page. The page placement is not deterministic on every boot, so the judge
> can miss even when nothing is wrong. It is a known limitation of the tail
> stage; work to reduce it is ongoing.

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
| Safe Mode after power-cycle / only Reset available | **Known alpha risk — reset/reinstall deletes all user content.** The current bootstrapper flushes writes, restores `/system`/`/system_ex` read-only and skips built-in kstuff on 14.x. Capture the error code/photo and report in an issue. Try Sony’s non-destructive recovery first if options are available (power off 20 min, Clear Cache, Rebuild Database, Repair Console Storage). If only **Reset PS5 (Reinstall System Software)** is selectable, all user data will be erased |
| Another app cannot reach the internet | Restore PS5 DNS to **Automatic** after HEN is loaded |
| Unsupported firmware | Only **14.00** and **14.10** are supported |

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
       └─ Load HEN → bootstrapper.elf
                       → AniketosHEN util + daemon + Toolbox + Home overlay
```

<details>
<summary>More technical details</summary>

- The WebKit `CSSFontFace` use-after-free gives arbitrary userland read and a
  native ROP chain.
- The stale-GPU-PTE path gives kernel read/write, patches Debug Settings, unlocks
  `jitshm`, and executes a real ELF64 loader.
- `probe757`/`probe1410` leave stock `elfldr-v0.28` listening on TCP 9021.
- `Load HEN` sends/boots the source-rebuilt **AniketosHEN 2.1** bootstrapper
  (with ShellUI watchdog and 14.00 kstuff compatibility fixes; see
  `artifacts/aniketoshen-1400/README.md`).
- `probe757` scans all matching fd-table pages and injects/restores every target
  (multi-target), which removes the old single-table-page miss.
- `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf` is the experimental
  no-TF kstuff-ng P3 payload (source-level fake-SELF hooks retained; RetroArch
  core loading verified on 14.00 including NDS; `host.py` sends it automatically
  on Load HEN or it can be sent manually over TCP 9021; 14.10 untested). See
  `artifacts/kstuff/README.md`.
- The Kraken banner is inserted after a successful **Jailbreak**, keeping the
  pre-exploit DOM/heap layout identical to the calibrated one.

Deep research, exploit history and evidence live in the engine repo:
[**MotoSquid/PS5-14.00-Debug-Menu**](https://github.com/MotoSquid/PS5-14.00-Debug-Menu).

</details>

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
- **Mihawk / PS5_RetroArch** — RetroArch PS5 v4.7.0-beta-4 port, clean-room
  `libc.prx` shim and Lapy (GPL-3.0-or-later); RetroArch/libretro and core
  authors; full notices in the archive's `licenses/` folder
- **EchoStretch / sleirsgoevy** (kstuff-lite), **drakmor** (ShadowMountPlus),
  **astrelsky** (libhijacker), **buzzer-re** (NineS), **timytookatimber**,
  **5a796d**, and all upstream contributors

See [`CREDITS.md`](CREDITS.md) for full links and attribution.

## License

MIT — see [`LICENSE`](LICENSE).

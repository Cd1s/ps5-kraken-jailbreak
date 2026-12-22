# Upstream

This repository is the community distribution of the **Kraken** jailbreak chain
and **Inkjet** launcher.

Runtime exploit files were originally synced from:

- **Repository:** [MotoSquid/PS5-14.00-Debug-Menu](https://github.com/MotoSquid/PS5-14.00-Debug-Menu)
- **Synced from commit:** `bbe9fed39767f9c7b23accb4efcf1414f7c91dbc`

Kraken `main` also includes merged PR #9 (`b197fa925a15c8496c3ae4bb681a887efff6342a`,
fd17 probe realignment) directly on the probes. Debug-Menu was later trimmed to
standard Debug Settings only; Kraken is maintained independently as the
community jailbreak/HEN distribution. The engine repo contains the probe
history, calibration notes, evidence logs and kernel research; this repo
vendors only the runtime files needed by Inkjet + AniketosHEN so end users get
a small, clear folder to run.

## Vendored runtime files

- `document/en/ps5/index.html`
- `document/en/ps5/src/**` (runtime engine + `payload.probe757.js` / `payload.probe1410.js` + `probe757_payload.elf`)
- `host.py`, `scripts/fakedns.py`, `scripts/probe_retry.py` (`host.py` now auto-sends the P3 kstuff ELF to TCP 9021 before the bootstrapper on Load HEN; `--no-kstuff` disables)
- `Tester/server.py`, `Tester/README.md`
- `artifacts/aniketoshen-1400/bootstrapper.elf.lzma` (auto-unpacked to `.elf` on first use)
- `artifacts/kstuff/**` (optional experimental kstuff-ng no-TF payload, license and verification notes)
- `artifacts/retroarch/**` (RetroArch v4.7.0-beta-4 14.00 folder build notes, libc hash fix, `mount-retro.elf` and checksums; full ZIP is a v1.1.0 release asset)

## Bundled bootstrapper

- Source: **AniketosHEN 2.1** upstream commit `e33328e7b67ea15b481fcc26673cc724ef4a7c54`
  (`Andrew-dll/AniketosHEN_2.0`), source-rebuilt with local 14.00/Kraken fixes.
- `bootstrapper.elf.lzma` — 7,706,001 bytes, SHA-256
  `1f244154e3109d9a507900ed8862de0227a8ed1a2da60f8aa5149d0d13ac0b3c`
- Unpacked `bootstrapper.elf` — 43,385,608 bytes, SHA-1
  `172ffc0272450022ec6c2cd4ae9f55c40a2b26bb` (also in
  `artifacts/aniketoshen-1400/bootstrapper.elf.sha1`), SHA-256
  `d0f2edaafb35b43273259eb36dd49843b6ca93af2562bd259f66414744516f57`
- Source-built wrapper `AniketosHEN.elf` — 8,232,176 bytes, SHA-256
  `e81cfee08bae1e774b688915aaa8da0ddbca26fa6412ae0439909ad5b11e0c6a`
  (Kraken `host.py` sends `bootstrapper.elf` directly to TCP 9021)
- Port patch: `artifacts/aniketoshen-1400/aniketoshen-2.1-1400-port.patch`
  (kstuff process fallback/honor user override, no-TF wait, graceful `/update`
  unmount + read-only `/system`/`/system_ex` restore, parent-dir fsync, payload
  mprotect fallback, daemon ShellUI watchdog re-injection).
- Unpacked automatically by `host.py` / `Tester/server.py` to `artifacts/aniketoshen-1400/bootstrapper.elf`
  when only the `.lzma` is present.
- Tested on retail 14.00 with the P3 kstuff payload: fresh boot -> Jailbreak ->
  Load HEN reached TCP 5055/9048, `.boot_state phase=running`, health
  `shellui:true`, x5guard diagnostics 45/45 components with 0 misses, payload
  autostart (`mount-retro.elf`) ran, RetroArch launch/close/relaunch succeeded,
  and forced ShellUI restart recovered via the watchdog (~15 s). 14.10 remains
  untested. Details: `artifacts/aniketoshen-1400/README.md`.

## Experimental kstuff-ng payload — P3

- `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf` — 2,073,600 bytes
- SHA-256: `86ef057dfb1bbd787b0c8e8e9d388bb48a9a5ed6f142172c64031a5ba8cdd0d5` (also in `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf.sha256`)
- Built from [`mja00/kstuff-ng`](https://github.com/mja00/kstuff-ng) branch
  `feat/14.00-no-tf` at commit `8823d2308273b7bfbac85cbf9fc6e7c2935ded5a`
  (includes `bcf43ccd1191b6a1841dfafe354d769df3363785` and `1b4e0d927f`) with
  `KSTUFF_KELF_NO_TF=1 FPKG_FW_14_PLUS=1 KSTUFF_FPKG_P2=1 KSTUFF_FSELF_P3=1
  KSTUFF_FSELF_P3_NOXO=1 KSTUFF_KLOGK=1`, plus local changes in
  `artifacts/kstuff/kstuff-ng-p3-local-changes-8823-mprotect.patch`
  (`-fuse-ld=lld --image-base=0`, `secflags_compat.c` shim, and the no-TF
  `SYS_mprotect` `vm_map` `max_protection` widening hook).
- GPL-3.0; see `artifacts/kstuff/LICENSE`, `README.md` and `VERIFICATION.md`.
- `host.py` auto-sends this P3 ELF raw over TCP `9021` before the AniketosHEN
  bootstrapper on Load HEN (`--no-kstuff` disables); Tester/server.py and manual
  flows can still send it after Jailbreak, then load HEN.
- Verified on retail 14.00 (2026-12-22): RetroArch core loading fixed and
  verified (NES, SNES, GB/GBA, Genesis, Nintendo DS via melonDS DS + DeSmuME,
  N64 all loaded and rendered frames); P3 fake-SELF hooks retained from the
  previous P3 build (`HomebrewTest2vo3.pkg` reached a running app). **14.10
  testing is still pending.**
- Historical P2 artifact retained at `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf`
  (2,013,656 bytes, SHA-256 `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`,
  unmodified TLG `ceb9959` copy; FPKG install worked but fake-SELF launch did not).

## RetroArch PS5 v4.7.0-beta-4 folder build

- Release asset: `PS5_RetroArch-v4.7.0-beta-4-14.00-libcfix.zip` —
  `1,549,823,020` bytes, SHA-256
  `224559828611288fdbadd677cf0a751e753aceebe72dc18436a3c993f3c96359`.
- **Not source-rebuilt:** upstream `mihawk-99/PS5_RetroArch` v4.7.0-beta-4
  folder release (`PS5_RetroArch-v4.7.0-beta-4.zip`, SHA-256
  `31510fb32b1e0b2b3c41d1232f5730ec9d8e4c248c7d6b5a63adddd5f880a455`), with
  `sce_module/libc.prx` replaced by our canonical-NID-hash repair
  (`e6ff45d1…` → `f8ef6543…`), plus `config/frontend.cfg` and root `dev.conf`.
  `eboot.bin` is unchanged (`22e1814e…`).
- Verified on retail 14.00 with P3 kstuff + AniketosHEN 0.04w: Vulkan/RADV XMB
  at 3840x2160, ~119–125 fps, WebUI port 6769 and Lapy elevation; no bundled
  games/BIOS/keys. With the updated P3 mprotect artifact, libretro core loading
  works and NES/SNES/GB/GBA/Genesis/NDS/N64 cores rendered game frames
  (game-mode `--max-frames` tests, not manual play); 14.10 untested.
- fPKG repacks (`RetroArch-alembic.pkg`, `RetroArch-v4.7.0-beta-4-fix.pkg`)
  are not the working path yet: Alembic exits on read-only `/app0`, pkgkit
  fails NAPS layout.
- `artifacts/retroarch/mount-retro.elf` (SHA-256 `b0b923e3…`) mounts
  `/data/homebrew/PPSA99169` to `/system_ex/app/PPSA99169` for this stack.
- See `artifacts/retroarch/README.md` for installation, provenance, licences
  and credits (Mihawk / PS5_RetroArch, RetroArch/libretro and core authors).

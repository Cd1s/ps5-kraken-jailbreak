# AniketosHEN 2.1 port for PS5 14.00

Source-rebuilt from **AniketosHEN 2.1** commit
`e33328e7b67ea15b481fcc26673cc724ef4a7c54`
([`Andrew-dll/AniketosHEN_2.0`](https://github.com/Andrew-dll/AniketosHEN_2.0)).
The HEN name, UI and upstream credits are unchanged.

## Files

| File | Bytes | Hash |
|---|---:|---|
| `bootstrapper.elf` | 43,385,608 | SHA-1 `172ffc0272450022ec6c2cd4ae9f55c40a2b26bb` / SHA-256 `d0f2edaafb35b43273259eb36dd49843b6ca93af2562bd259f66414744516f57` |
| `bootstrapper.elf.lzma` | 7,706,001 | SHA-256 `1f244154e3109d9a507900ed8862de0227a8ed1a2da60f8aa5149d0d13ac0b3c` |
| `AniketosHEN.elf` (source-built wrapper) | 8,232,176 | SHA-256 `e81cfee08bae1e774b688915aaa8da0ddbca26fa6412ae0439909ad5b11e0c6a` |

`bootstrapper.elf.sha1` contains the unpacked bootstrapper SHA-1. Historical
backups: `bootstrapper-0.04w-8c9efcc.elf` (previous Kraken bootstrapper) and
`bootstrapper.elf.pre-watchdog-74aed24b.elf` (first 2.1 port build).

## Local port changes

Full diff against upstream 2.1:
[`aniketoshen-2.1-1400-port.patch`](aniketoshen-2.1-1400-port.patch).

- **Kraken/14.00 kstuff compatibility (bootstrapper):** accept a live external
  kstuff process when the no-TF `mprotect` probe is false; honour a user
  `kstuff.elf` override on firmware newer than 13.60; bounded no-TF wait.
- **Filesystem safety (bootstrapper/platform):** sync before detaching
  `/update`, restore `/system` and `/system_ex` read-only after writing HEN
  assets, and fsync the parent directory after atomic writes.
- **ShellUI recovery (daemon):** add a watchdog thread that re-injects the
  Toolbox into a restarted `SceShellUI` after a ShellUI crash/UI restart.
- **Payload Manager status (util):** treat a running kstuff process as kstuff
  running when the legacy mprotect probe fails on 14.xx no-TF.

## Verified on retail PS5 14.00 (2026-12-22)

- Fresh cold boot -> User's Guide -> **Jailbreak** -> **Load HEN** in Inkjet:
  P3 kstuff patched `SceShellUI`, the bootstrapper loaded, and the console
  reached `5055` + `9048` with `/api/v1/health` returning `shellui:true`.
- `.boot_state` reached `level=0 phase=running`; `x5guard_diag.json` reported
  all 45 components healthy with **0 misses**.
- Migrated payloads (`mount-retro.elf` + `.json` + `.auto_start`,
  `shadowmountplus.elf`) and enabled payload autostart; `mount-retro.elf` ran
  automatically on boot (`nmount=0 errno=0 eboot=1`).
- RetroArch (`PPSA99169`) launch via HEN returned `202`; WebUI answered on
  `:6769`; close/relaunch/close succeeded with console alive and HEN services
  healthy.
- **Watchdog test:** killing `SceShellUI` caused it to restart automatically;
  the HEN daemon re-injected the Toolbox and `/api/v1/health` returned
  `shellui:true` again ~15 s later. Killing `onion_util.elf` caused the daemon
  supervisor to restart it in ~6 s with the same HEN state intact.
- `host.py` still sends this `bootstrapper.elf` directly to TCP `9021` after
  the P3 kstuff ELF.

## Usage note

After tapping **Load HEN** in Inkjet, the page asks User's Guide to close itself
and `host.py` waits for the Guide to close/hide before sending the bootstrapper.
If the Guide stays open, back out to Home (Circle/PS -> Home); the host has a
20 s fallback before sending anyway. If ShellUI is restarted while User's Guide
is still active, the watchdog re-injects HEN after ShellUI restarts; the system
may briefly show the system-software error dialog. (The public Tester server's
`HEN_AUTOLOAD_URL` flow keeps User's Guide open while socksrv pulls the
bootstrapper.)

## Limitations

- Validated on retail **14.00 only**; 14.10 remains untested for this 2.1 port.
- The upstream release `AniketosHEN-2.1.elf` wrapper crashed with a `SIGILL`
  in its CRT startup under Kraken's `socksrv` in a direct test; the
  source-built `AniketosHEN.elf` wrapper works, and `host.py` sends the
  unpacked `bootstrapper.elf` directly so the wrapper is not required.
- RetroArch launch/relaunch and mount autostart were verified with this port;
  the earlier per-core rendering matrix was run with the same P3 kstuff
  artifact and AniketosHEN 0.04w.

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
- `host.py`, `scripts/fakedns.py`, `scripts/probe_retry.py`
- `Tester/server.py`, `Tester/README.md`
- `artifacts/aniketoshen-1400/bootstrapper.elf.lzma` (auto-unpacked to `.elf` on first use)
- `artifacts/kstuff/**` (optional experimental kstuff-ng no-TF payload, license and verification notes)

## Bundled bootstrapper

- `bootstrapper.elf.lzma` — 8,265,350 bytes, LZMA-compressed source-rebuilt AniketosHEN bootstrapper
- Unpacked `bootstrapper.elf` SHA-1: `cebaa622c6e36789159c384cb668dc8681f64fb0` (also recorded in `artifacts/aniketoshen-1400/bootstrapper.elf.sha1`)
- Unpacked automatically by `host.py` / `Tester/server.py` to `artifacts/aniketoshen-1400/bootstrapper.elf`

## Experimental kstuff-ng payload

- `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf` — 2,013,656 bytes
- SHA-256: `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04` (also in `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf.sha256`)
- Unmodified copy of the prebuilt artifact from
  [`thelogicalgate/PS5-TLG-Jailbreak`](https://github.com/thelogicalgate/PS5-TLG-Jailbreak),
  built from [`mja00/kstuff-ng`](https://github.com/mja00/kstuff-ng) branch
  `feat/14.00-no-tf` at commit `ceb9959204fd7364ec820df49e1b475b8725e842`
  with `KSTUFF_KELF_NO_TF=1 FPKG_FW_14_PLUS=1 KSTUFF_FPKG_P2=1`.
- GPL-3.0; see `artifacts/kstuff/LICENSE`, `README.md` and `VERIFICATION.md`.
- **Not auto-loaded by Inkjet `Load HEN` / `Tester/server.py` yet**: it was
  manually sent raw over TCP `9021` before loading the HEN bootstrapper.
- The shipped `ceb9959` copy was verified on retail 14.00: core startup,
  35/35 ShellCore patches, and FPKG upload/install (two packages) work, but
  fake-SELF fPKG launch is not working yet (`CE-100096-6` EICV /
  `CE-100008-9` ENOEXEC). Newer branch HEAD `a63e702` was also built/tested:
  stable alone on 14.00, but with HEN ShellUI crashed ~6 s after Toolbox
  injection; it is not the default artifact.
- Independent third-party 14.10 verification: `LNKtwo` built `a63e702` and
  confirmed the FPKG patch installs on retail 14.10 with console healthy
  (EchoStretch/kstuff-ng issue #89); 14.10 launch/mount remains untested.

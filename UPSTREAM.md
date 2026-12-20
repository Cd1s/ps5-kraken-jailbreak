# Upstream

This repository is the community distribution of the **Kraken** jailbreak chain
and **Inkjet** launcher.

Runtime exploit files are synced from:

- **Repository:** [MotoSquid/PS5-14.00-Debug-Menu](https://github.com/MotoSquid/PS5-14.00-Debug-Menu)
- **Synced from commit:** `92550cfe620f624d68f7432a84df776cb098282b`

The engine repo contains the full probe history, calibration notes, evidence
logs and kernel research. This repo vendors only the runtime files needed by
Inkjet + AniketosHEN so end users get a small, clear folder to run.

## Vendored runtime files

- `document/en/ps5/index.html`
- `document/en/ps5/src/**` (runtime engine + `payload.probe757.js` / `payload.probe1410.js` + `probe757_payload.elf`)
- `host.py`, `scripts/fakedns.py`, `scripts/probe_retry.py`
- `Tester/server.py`, `Tester/README.md`
- `artifacts/aniketoshen-1400/bootstrapper.elf.lzma` (auto-unpacked to `.elf` on first use)

## Bundled bootstrapper

- `bootstrapper.elf.lzma` — 8,261,133 bytes, LZMA-compressed source-rebuilt AniketosHEN bootstrapper
- SHA-1 recorded in `artifacts/aniketoshen-1400/bootstrapper.elf.sha1`
- Unpacked automatically by `host.py` / `Tester/server.py` to `artifacts/aniketoshen-1400/bootstrapper.elf`

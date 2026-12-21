# Upstream

This repository is the community distribution of the **Kraken** jailbreak chain
and **Inkjet** launcher.

Runtime exploit files are synced from:

- **Repository:** [MotoSquid/PS5-14.00-Debug-Menu](https://github.com/MotoSquid/PS5-14.00-Debug-Menu)
- **Synced from commit:** `bbe9fed39767f9c7b23accb4efcf1414f7c91dbc`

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

- `bootstrapper.elf.lzma` — 8,265,350 bytes, LZMA-compressed source-rebuilt AniketosHEN bootstrapper
- Unpacked `bootstrapper.elf` SHA-1: `cebaa622c6e36789159c384cb668dc8681f64fb0` (also recorded in `artifacts/aniketoshen-1400/bootstrapper.elf.sha1`)
- Unpacked automatically by `host.py` / `Tester/server.py` to `artifacts/aniketoshen-1400/bootstrapper.elf`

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

- `bootstrapper.elf.lzma` — 8,260,598 bytes, LZMA-compressed source-rebuilt AniketosHEN bootstrapper (adds no-TF kstuff process detection)
- Unpacked `bootstrapper.elf` SHA-1: `8c9efcc4341ddda0cbd9c26cfbef48c92cde47e4` (also recorded in `artifacts/aniketoshen-1400/bootstrapper.elf.sha1`)
- Unpacked automatically by `host.py` / `Tester/server.py` to `artifacts/aniketoshen-1400/bootstrapper.elf`
- Tested on retail 14.00 with the P3 kstuff payload: boot reached TCP 9021/5055/9048 and logged `kstuff already running (mprotect or process) -- skip launch`; 14.10 remains untested.

## Experimental kstuff-ng payload — P3

- `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf` — 2,073,664 bytes
- SHA-256: `705e6cfeb056b6a3e0a5f50256fbca003c6516a6c9dafe425caba5ce9f6fe189` (also in `artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf.sha256`)
- Built from [`mja00/kstuff-ng`](https://github.com/mja00/kstuff-ng) branch
  `feat/14.00-no-tf` at commit `bcf43ccd1191b6a1841dfafe354d769df3363785`
  (includes `1b4e0d927f`) with `KSTUFF_KELF_NO_TF=1 FPKG_FW_14_PLUS=1
  KSTUFF_FPKG_P2=1 KSTUFF_FSELF_P3=1 KSTUFF_FSELF_P3_NOXO=1 KSTUFF_KLOGK=1`,
  plus local build changes in `artifacts/kstuff/kstuff-ng-p3-local-changes.patch`
  (`-fuse-ld=lld --image-base=0` and a `secflags_compat.c` shim).
- GPL-3.0; see `artifacts/kstuff/LICENSE`, `README.md` and `VERIFICATION.md`.
- **Not auto-loaded by Inkjet `Load HEN` / `Tester/server.py` yet**: send it
  raw over TCP `9021` after Jailbreak, then load HEN.
- Verified on retail 14.00 (2026-12-22): P3 fake-SELF hooks resident and custom
  test package `HomebrewTest2vo3.pkg` reached a running app (P2 mount/verify +
  P3 fake-SELF eboot/libc emulation). **14.10 testing is still pending.**
- Historical P2 artifact retained at `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf`
  (2,013,656 bytes, SHA-256 `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`,
  unmodified TLG `ceb9959` copy; FPKG install worked but fake-SELF launch did not).

# Experimental kstuff-ng no-TF payload (14.00 / 14.10)

`kstuff-ng-14.10-notf-fpkgp2.elf` is a prebuilt experimental **kstuff-ng**
payload for PS5 14.x.

- **SHA-256:** `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`
- **Size:** 2,013,656 bytes
- **License:** GPL-3.0 (see [`LICENSE`](LICENSE) in this directory)

## Provenance and credits

This repository ships an **unmodified copy** of the artifact bundled by
[`thelogicalgate/PS5-TLG-Jailbreak`](https://github.com/thelogicalgate/PS5-TLG-Jailbreak)
under `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf`.

It was built from the [`mja00/kstuff-ng`](https://github.com/mja00/kstuff-ng)
branch `feat/14.00-no-tf` at commit
`ceb9959204fd7364ec820df49e1b475b8725e842` with:

```sh
make -j"$(nproc)" \
  KSTUFF_KELF_NO_TF=1 \
  FPKG_FW_14_PLUS=1 \
  KSTUFF_FPKG_P2=1
```

Credit belongs to:

- **EchoStretch, Drakmor, Pharaoh2k, ArkSama and Fuuko** — kstuff-ng
  (next-generation kstuff, built on sleirsgoevy's original kstuff); upstream:
  <https://github.com/EchoStretch/kstuff-ng>
- **mja00** — the `feat/14.00-no-tf` branch (no-TF startup path and
  experimental P2 FPKG hook); branch:
  <https://github.com/mja00/kstuff-ng/tree/feat/14.00-no-tf>
- **thelogicalgate / PS5-TLG-Jailbreak** — bundling and distributing the
  prebuilt no-TF artifact and documenting the build flags.

The corresponding source is available from the upstream branch above. See
[`VERIFICATION.md`](VERIFICATION.md) for the live retail 14.00 evidence and
caveats.

## What is verified (2026-12-21, retail PS5 14.00)

On a retail PS5 `CFI-7119 B01X` on firmware `14.00`, this payload was sent raw
over TCP `9021` on a probe-only boot (after **Jailbreak**, before loading HEN):

- It printed `Welcome To Kstuff NG 1.05`,
  `PlayStation 5 FW: 14.00 (Retail)`, patched `SceShellUI`, and printed
  `FPKG patch installed successfully (1/0).`
- The console stayed alive and the current safe-mode AniketosHEN bootstrapper
  (`cebaa622...`) booted on top of it in ~8.7 s.
- A diagnostic payload read **35/35 live SceShellCore patch entries** and all
  matched the expected 14.00 retail `shellcore_patches/14_00.h` bytes. That
  live byte check is the proof — `services.kstuff=true` from AniketosHEN is
  only a HEN ready marker and can be set even when kstuff autoload is skipped.

## Current Inkjet/Kraken loading status — be aware

**Inkjet's `Load HEN` button does not auto-load this separate payload in this
release.** The AniketosHEN bootstrapper in `artifacts/aniketoshen-1400/` still
deliberately skips its embedded kstuff-lite on 14.x. To reproduce the verified
setup manually:

1. Press **Jailbreak** and wait for success (TCP `9021` open).
2. Send `kstuff-ng-14.10-notf-fpkgp2.elf` raw to TCP `9021`, for example:

   ```sh
   python3 - <<'PY'
   import pathlib, socket
   s = socket.create_connection(("<PS5-IP>", 9021))
   s.sendall(pathlib.Path("artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf").read_bytes())
   s.close()
   PY
   ```

3. Then press **Load HEN** (or send the AniketosHEN bootstrapper over TCP
   `9021`) and back out to Home promptly so Toolbox can inject.

## Important caveats

- **Older branch build:** this artifact is from commit `ceb9959`, not the
  current `mja00/kstuff-ng` branch HEAD `a63e702`, which has eight later fixes
  (kmalloc pool refill/grow, P2 lock verification/arming, `SblPfs:sx`
  byte-order fix, clearkey/key-index hooks) that are **not yet tested here**.
- **No-TF trade-off:** no-TF mode intentionally omits the normal
  debug-register/crypto hooks, so full upstream kstuff feature parity is not
  claimed.
- **fPKG not yet proven end-to-end:** the payload reports the FPKG patch
  installed and the live ShellCore patch bytes were verified, but an actual
  fPKG install/mount had not yet been confirmed on this console when this
  artifact was published.
- **14.00 tested only:** despite the `14.10` filename from the TLG bundle,
  this copy was verified on retail **14.00** only; 14.10 is not yet confirmed.
- **Alpha risk unchanged:** back up user data first and prefer normal PS-menu
  power-off; this does not remove the known Safe Mode/user-data-loss risk.

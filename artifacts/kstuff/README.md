# Experimental kstuff-ng no-TF payload (14.00 / 14.10)

The primary 14.x payload is the **kstuff-ng no-TF P3** build:

- **File:** `kstuff-ng-14.00-notf-fpkgp2-p3.elf`
- **SHA-256:** `705e6cfeb056b6a3e0a5f50256fbca003c6516a6c9dafe425caba5ce9f6fe189`
- **Size:** 2,073,664 bytes
- **License:** GPL-3.0 (see [`LICENSE`](LICENSE) in this directory)

The previous P2 build is still present as
`kstuff-ng-14.10-notf-fpkgp2.elf` (SHA-256
`08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`)
for reference; it can install and mount FPKGs but could not launch fake-SELF
eboots without the P3 hooks.

## Provenance and credits

The P3 artifact was built locally from the
[`mja00/kstuff-ng`](https://github.com/mja00/kstuff-ng) branch
`feat/14.00-no-tf` at commit
`bcf43ccd1191b6a1841dfafe354d769df3363785` (which includes the earlier
`1b4e0d927f` FSELF P3 lock-poison commit), with these build flags:

```sh
KSTUFF_KELF_NO_TF=1 \
FPKG_FW_14_PLUS=1 \
KSTUFF_FPKG_P2=1 \
KSTUFF_FSELF_P3=1 \
KSTUFF_FSELF_P3_NOXO=1 \
KSTUFF_KLOGK=1
```

Three small local build changes are included in
[`kstuff-ng-p3-local-changes.patch`](kstuff-ng-p3-local-changes.patch):
the AArch64 helper link uses `-fuse-ld=lld --image-base=0`, and a
`secflags_compat.c` shim plus prototypes supply `kernel_get_secflags` /
`kernel_set_secflags` for this SDK build. The source is otherwise from the
upstream branch above (GPL-3.0).

Credit belongs to:

- **EchoStretch, Drakmor, Pharaoh2k, ArkSama and Fuuko** — kstuff-ng
  (next-generation kstuff, built on sleirsgoevy's original kstuff); upstream:
  <https://github.com/EchoStretch/kstuff-ng>
- **mja00** — the `feat/14.00-no-tf` branch, no-TF startup path, P2 FPKG
  `verifyImage` hook and P3 FSELF hooks:
  <https://github.com/mja00/kstuff-ng/tree/feat/14.00-no-tf>
- **thelogicalgate / PS5-TLG-Jailbreak** — bundling and distributing the
  earlier prebuilt P2 artifact.
- **drakmor / LibProsperoPKG** — `HomebrewTest` test package source.
- **LNKtwo** — independent `a63e702` build and retail 14.10 FPKG patch-install
  report in [EchoStretch/kstuff-ng issue #89](https://github.com/EchoStretch/kstuff-ng/issues/89).

## What is verified (2026-12-22, retail PS5 14.00)

On a retail PS5 `CFI-7119 B01X` on firmware `14.00`, the P3 payload was sent
raw over TCP `9021` on a probe-only boot (after **Jailbreak**, before loading
HEN):

- It printed `Welcome To Kstuff NG 1.05`,
  `PlayStation 5 FW: 14.00 (Retail)`, patched `SceShellUI`, and printed
  `FPKG patch installed successfully (1/0).`
- P3 FSELF hooks went resident: the kernel log shows `P3 segment emulated` /
  `P3 block emulated` / `P3 finalize return` during fake-SELF loading.
- The console stayed alive. The updated AniketosHEN bootstrapper booted on top
  (ports `9021`/`5055`/`9048`, HTTP API up in ~6.7 s) and skipped its built-in
  kstuff via the live-process check:
  `kstuff already running (mprotect or process) -- skip launch`.
  HEN was in `shellui:false, toolbox:false` state during this test, so the app
  launch below used the Home UI and raw TCP `9021` payloads.
- **Fake-SELF fPKG launch works on 14.00 with the test package**
  `HomebrewTest2vo3.pkg` (603,811 bytes, SHA-256
  `46342e3d2977c713c30e11bf1900515c485bdf70bc59aa0901b586b7d2b70d1b`):
  PlayGo request/CRC, `mountppfs`, P2 verify/index/clear/cleanup and P3
  fake-SELF eboot/libc loading all completed; the app reached
  `Big App started pid=151 appid=57368 tid=PPSA99098` and remained running
  and displaying its framebuffer.
- The test app's rendering is not a clean tiled demo (its text/offsets use a
  linear layout), and real apps such as Itemzflow/RetroArch have not yet been
  tested. Earlier P2 `ceb9959` evidence also includes live verification of
  **35/35 SceShellCore patch entries**; see
  [`VERIFICATION.md`](VERIFICATION.md).

## Current Inkjet/Kraken loading status — be aware

**Inkjet's `Load HEN` button does not auto-load this payload in this release.**
The AniketosHEN bootstrapper still skips its embedded kstuff-lite on 14.x.
To reproduce the verified setup manually:

1. Press **Jailbreak** and wait for success (TCP `9021` open).
2. Send `kstuff-ng-14.00-notf-fpkgp2-p3.elf` raw to TCP `9021`, for example:

   ```sh
   python3 - <<'PY'
   import pathlib, socket
   s = socket.create_connection(("<PS5-IP>", 9021))
   s.sendall(pathlib.Path("artifacts/kstuff/kstuff-ng-14.00-notf-fpkgp2-p3.elf").read_bytes())
   s.close()
   PY
   ```

3. Then press **Load HEN** (or send the AniketosHEN bootstrapper over TCP
   `9021`) and back out to Home promptly so Toolbox can inject.

## Important caveats

- **14.00 only so far:** the P3 binary is built for 14.x, but launch/fake-SELF
  validation above was done on retail **14.00 only**. 14.10 testing is still
  pending; LNKtwo's issue #89 report only confirmed FPKG patch installation
  with an earlier `a63e702` build on 14.10.
- **No-TF trade-off:** this is still the no-TF build (no hardware-DR/crypto
  hooks of full upstream kstuff-ng), so full upstream parity is not claimed.
  `KSTUFF_FSELF_P3_NOXO=1` is enabled in the build, although the observed
  FSELF `v=0x101` path did not need the XO condition.
- **Test-package limits:** fake-SELF launch is proven with the custom
  `HomebrewTest2vo3.pkg` (clean-room libc with canonical `DT_HASH` names and
  corrected VideoOut parameters). Itemzflow/RetroArch and real signed-title
  packages remain to be tested.
- **HEN bridge state:** the P3 validation boot had HEN HTTP/daemon up but
  `shellui:false, toolbox:false`; this is a separate HEN-state limitation, not
  a kstuff patch failure.
- **Alpha risk unchanged:** back up user data first and prefer normal PS-menu
  power-off; this does not remove the known Safe Mode/user-data-loss risk.

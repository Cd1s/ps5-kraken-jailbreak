# PS5 14.00 kstuff-ng no-TF verification evidence — 2026-12-21

Console: retail PS5 `CFI-7119 B01X`, firmware `14.00`, kernel build
`r229834/releases/14.00 Sep  9 2026 02:16:38`.

## Tested payload

- File: `artifacts/kstuff/kstuff-ng-14.10-notf-fpkgp2.elf`, an unmodified copy
  of the artifact from `thelogicalgate/PS5-TLG-Jailbreak`, built from
  `mja00/kstuff-ng` branch `feat/14.00-no-tf` commit `ceb9959` with
  `KSTUFF_KELF_NO_TF=1 FPKG_FW_14_PLUS=1 KSTUFF_FPKG_P2=1`.
- SHA-256: `08a2591cfd2608186508646c9c4d0b3a38d36d8554cb71a3e0887d2cced42e04`.

## Evidence 1 — kstuff deployment stdout (2026-12-21)

Deployed raw over TCP `9021` to a clean probe-only boot (HEN not running yet):

```
Welcome To Kstuff NG 1.05
PlayStation 5 FW: 14.00 (Retail)
By EchoStretch, Drakmor, Pharaoh2k, ArkSama and Fuuko
Patching shellui instance (pid 60)...
Successfully patched SceShellUI (pid 60)
Installing FPKG patch. Please wait...
FPKG patch installed successfully (1/0).
```

The payload stayed resident (TCP 9021 remained open); console stayed alive
(ping OK). `(1/0)` is kstuff-ng's bootstrap cycle/lane `(cycle=1, lane=0)`,
not a P2 counter.

## Evidence 2 — HEN loaded on top and stable

The current safe-mode AniketosHEN bootstrapper (`cebaa622...`, 46,504,920
bytes) was sent over TCP 9021 immediately after kstuff-ng; boot completed in
~8.7 s:

- TCP `9021`, `5055`, `9048` all open.
- `/api/v1/health`: `AniketosHEN 0.04w`, `shellui: true`.
- `/api/v1/console`: `firmware 14.00`, `services: {daemon:true, kstuff:true,
  toolbox:true}`, uptime 781 s, CPU 37 C / SoC 35 C, shell FPS 59.88.

HEN boot log note (expected with our safe-mode bootstrapper):
`kstuff not loaded: firmware 14.00 is newer than the built-in kstuff supports
(up to 13.60)` — the bootstrapper deliberately skips its embedded kstuff;
kstuff-ng no-TF was loaded separately as above.

## Evidence 3 — live ShellCore patch bytes verified (35/35)

A small diagnostic payload resolved SceShellCore with `find_proc` +
`kernel_dynlib_mapbase_addr(pid, 0)` and read every patch entry from the
14.00 retail table via `kernel_proc_copyout()`:

```
ShellCore pid=59 base=0x4d890000
OK +0xd54053 len=3 rc=0 got=52ebdc want=52ebdc
OK +0xd54032 len=7 rc=0 got=e819f8ffff58c3 want=e819f8ffff58c3
OK +0xd53836 len=5 rc=0 got=e906000000 want=e906000000
OK +0xd53841 len=10 rc=0 got=31c050e80700000058c3 want=31c050e80700000058c3
OK +0x7d502a len=2 rc=0 got=eb04 want=eb04
OK +0x36eca1 len=2 rc=0 got=eb04 want=eb04
OK +0x36f071 len=2 rc=0 got=eb04 want=eb04
OK +0x7f9063 len=1 rc=0 got=eb want=eb
OK +0x7de895 len=2 rc=0 got=90e9 want=90e9
OK +0x7f980f len=1 rc=0 got=eb want=eb
OK +0x7fbab2 len=4 rc=0 got=9e010000 want=9e010000
OK +0x251f31 len=14 rc=0 got=e87aeb680031c9ffc1e9c4feffff want=e87aeb680031c9ffc1e9c4feffff
OK +0x251e03 len=11 rc=0 got=83f8020f43c1e90f090000 want=83f8020f43c1e90f090000
OK +0x252300 len=5 rc=0 got=e92cfcffff want=e92cfcffff
OK +0x81f660 len=1 rc=0 got=c3 want=c3
OK +0x18403b0 len=3 rc=0 got=31c0c3 want=31c0c3
OK +0x18448e0 len=3 rc=0 got=31c0c3 want=31c0c3
OK +0x6995ba len=2 rc=0 got=6690 want=6690
OK +0x820abd len=2 rc=0 got=eb42 want=eb42
OK +0xbf26ba len=1 rc=0 got=eb want=eb
OK +0xbcede3 len=2 rc=0 got=eb03 want=eb03
OK +0x6cb7dd len=1 rc=0 got=eb want=eb
OK +0x6cba72 len=1 rc=0 got=eb want=eb
OK +0x6cbd39 len=1 rc=0 got=eb want=eb
OK +0x366e60 len=2 rc=0 got=90e9 want=90e9
OK +0x366eda len=2 rc=0 got=90e9 want=90e9
OK +0x366fdc len=1 rc=0 got=eb want=eb
OK +0x3670b0 len=1 rc=0 got=eb want=eb
OK +0x3672d1 len=2 rc=0 got=90e9 want=90e9
OK +0x3673e2 len=2 rc=0 got=90e9 want=90e9
OK +0x36789a len=2 rc=0 got=90e9 want=90e9
OK +0x36792d len=2 rc=0 got=90e9 want=90e9
OK +0x7d3388 len=1 rc=0 got=eb want=eb
OK +0x7d70f2 len=1 rc=0 got=eb want=eb
OK +0x7db700 len=4 rc=0 got=4831c0c3 want=4831c0c3
RESULT 35/35 live ShellCore patch entries match (pid=59 base=0x4d890000)
```

The matching offsets include the PS4/PS5 PKG installer patches
(`+0x366fdc`, `+0x3670b0`, `+0x3672d1`, `+0x3673e2`, `+0x36789a`,
`+0x36792d`, `+0x7d3388`, `+0x7d70f2`, `+0x7db700`) and launch/debug patches;
all 35 entries from `shellcore_patches/14_00.h` are live.

## Caveats / what is not yet proven

- This is the older TLG-bundled commit `ceb9959`; mja00's branch HEAD
  `a63e702` has 8 later fixes (kmalloc pool refill/grow, P2 lock verification
  and `SblPfs:sx` byte-order fix, clearkey/key-index hooks). The latest build
  is not yet tested.
- kstuff-ng reported `FPKG patch installed successfully (1/0)` and the live
  ShellCore patches above are verified, but no actual fPKG installation/mount
  had been confirmed on this console when this artifact was published.
  `services.kstuff=true` alone is a HEN marker, not proof; the evidence above
  is the proof.
- Verified on retail 14.00 only; 14.10 is not yet confirmed for this copy.

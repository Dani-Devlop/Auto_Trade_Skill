# SA1 — COMPILE + DEPLOY (device) — 2026-12-23 00:03–00:25Z

## Verdict

**SA1 COMPLETE — ATS_Bridge.ex5 COMPILED CLEAN and DEPLOYED to the MT5 data dir.**

`Result: 0 errors, 0 warnings, 2135 ms elapsed, cpu='X64 Regular'`
`/root/Metatrader/MQL5/Experts/ATS_Bridge.ex5` — 51,338 bytes,
sha256 `ef04b17ffba130b9367dcb6fd0d8baf477eb37bb55af8dc62291a2188ac728df`

## Compile attempt history (verbatim, bounded playbook)

| # | Mode | Outcome |
| --- | --- | --- |
| 1 | detached, NO DISPLAY | silent exit, no log, no .ex5 — root cause: wine GUI app needs X (`DISPLAY=:0`, terminal64 supervisord env precedent) |
| 2 | detached, DISPLAY=:0 | log produced — **26 errors + 2 warnings, ALL inside image-native `Include/Zmq/*.mqh`** (May-2025 headers vs newer MetaEditor `char[]`/`uchar[]` strictness); ZERO errors in ATS_Bridge.mq5 itself |
| 3 | foreground `timeout 100s`, DISPLAY=:0 | vendor-patch ladder: 26 → **8** (Z85.mqh same class) → **1** (Zmq.mqh UTF-8 BOM rejected: `error 110 unknown symbol 0xFEFF`) → **0 errors, 0 warnings** after restoring the ORIGINAL UTF-16LE encoding (single BOM) |

Disclosed deviations: detached background launch flaked twice (instant exit, no
log) — final compile ran FOREGROUND under `timeout 100s` (equally bounded);
R105 pid hygiene preserved (post-run `/proc` scan kills metaeditor by exact
pid; final scan = zero editor processes; the two PRE-EXISTING metaeditor
orphans pids 882/2939 found at probe were TERM'd cleanly BEFORE compiling).

## R104 provenance chain

- EA source `mt5/ATS_Bridge.mq5` committed at `c3bb9bc` BEFORE any device
  action; device copy sha256 `0dee83a1...` == sandbox copy == origin blob
  (verified both sides before compile).
- Vendor headers `mt5/vendor/Zmq_patched_v45/` committed (`1e2d30b`, `823e51b`,
  `39e3109`) BEFORE deployment; device deployed shas match repo exactly:
  Socket `5991bac4...`, ZmqMsg `f4ab7849...`, SocketOptions `6057baef...`,
  Zmq `37d6e4e2...`, Z85 `ec733e3d...`.
- Patch scope: **char→uchar type-level only, 9 import decls + 9 buffer decls,
  nothing else** — proven by the byte-erase equality test in
  `tests/test_v45_ats_bridge.py`; ABI-identical (array params pass pointers;
  `StringToUtf8` wire bytes unchanged).
- Originals backed up device-side to
  `/root/Metatrader/MQL5/Include/Zmq_orig_backup_v45/` (8 files, sha-pinned in
  tests) — reversible. Image-native `ejtraderMT.ex5` untouched, never attached.
- DLLs: image-native `Libraries/libzmq.dll` (449,536 B,
  `1ddbb1c390db...`) + `libsodium.dll` (401,408 B, `648c35aba0...`), present
  since image build (May 20 2025 mtimes), never downloaded at runtime.

## R98 memory ledger (compile window)

- `memory.current`: 782,610,432 before first compile → 673,079,296 after
  success (LiveUpdate settled mid-window: metatrader pid churn 2965→3237→3374
  during 00:02–00:06Z, stable pid 3374 through SA1).
- `oom_kill`: **7 → 7** (constant across the whole SA1 window — no OOM induced
  by compiles).
- Deploy manifest (paths + shas + ledger): committed by device pusher to
  `data/forward/reports/v45_sa1_deploy_manifest.json`.

## Port / Navigator state (honest)

- `15557` NOT listening — expected: no EA is attached yet; attaching is the
  OWNER's SA2 step (raw VNC `ballast.proxy.rlwy.net:25873`).
- `ATS_Bridge.ex5` present in `MQL5/Experts/`; Navigator will list `ATS_Bridge`
  after the owner refreshes Navigator (terminal has been running since before
  the .ex5 existed — refresh/restart of Navigator view is part of SA2).
- Suite: `tests/test_v45_ats_bridge.py` 12/12 (10 SA0 pins + 2 vendor pins).
- Invariants: honest zero 8,125,655 untouched; fwd_demo=0; pass-set=0; rc=7
  LOCKED; no orders; no scheduled tasks (R97).

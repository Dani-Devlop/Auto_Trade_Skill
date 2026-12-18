# v43 EA0 — VERIFY APPLY (checkpoint)

- Owner words effective: KEEP BAR; AUTHORIZE COLLECTOR EXTENSION; CONTINUE ACCRUAL; FIRST-CONFIRM SPRINT; DEMO-ACTIVATION READINESS; MONITOR SEQUENTIAL/AUTO-FIRE.
- Device: owner reports RESTORED (boot_restore 2026-12-18T15:44:56Z; sshd pid92598; pipeline relaunched). Enqueues "(46+T) should be live".

## Live verification: SKIPPED-WITH-REASON (honest)

- Bounded probe (R19): direct SSH `tramway.proxy.rlwy.net:53142` banner reset (Errno 104) x3 attempts at cycle start (~16:05-16:10Z, 5s backoff) — the Railway tunnel resets before the SSH banner. ONE persistent channel never established; mux daemon not started. NO state was changed by the agent; NO device command was run.
- Therefore the following on-device checks are **UNVERIFIED this cycle** and QUEUED (with the v41.1 queued tasks: T bind-ts commit, broker-vs-yahoo reconcile, monitor reconcile):
  1. 46 scenarios verbatim in device executor.log (A3/B0/E5/F5/G2/K2/H34 1/L2 1/M1/N1/P1/R1/T5/C18) post-restore;
  2. T binds: first post-patch cycle observed verbatim → t_bound commit (lesson-26 two-deploy bind);
  3. counters monotonic on device; 15557 LISTEN; pipeline rc0.
- GitHub-observable state (verified): origin/main = `ad7c665` (v41.1 CA8; matches the instruction's stated HEAD; no post-v42 commits exist). The 46-scenario executor, the T enqueue, the dossiers (T-001/H34-001 PROPOSED), the demo rehearsal (5/5 PASS), and the auto-fire wiring are all committed artifacts at this HEAD. Owner restore + boot_restore refresh → device runs this code (owner-attested; agent-unverified — disclosed).
- No mismatch was observable from the sandbox → nothing to bounded-fix on the live side this cycle. R38 sandbox-first applied to the whole cycle.

## DATA-INTEGRITY PROBES (NEW, empirical, sandbox, disclosed)

**Finding F-1 (frozen-partial closes + non-aligned tail rows in yahoo stores).** Empirical probe `scripts/v43_ea0_frozen_probe.py` vs FRESH yahoo re-fetch of a fully closed day (XAUUSD=GC=F h1 2026-12-15): 22 common bars — o/h/l EXACT on all 22; **1 bar (23:00) close frozen diff 2.5** (captured forming by the first poll after the hour opens, then permanently skipped by `lo = last_ts + TF_SEC` on every later poll); **1 non-hour-aligned row (ts 23:53:54)** — feed tail row stamped with wall-clock time. binance m1 store: clean in the same test window (120/120 exact; forming-bar exclusion holds at m1 granularity by sub-second endTime luck). Bounded fix shipped THIS cycle (R48, disclosed in the prereg BEFORE eval): collector `closed_aligned_rows` guard (pre-append; no fabrication; d1 passthrough unchanged; existing rows NOT rewritten — repair = owner fork, R2/R36).

**Finding F-2 / K-2 (loader first-row drop).** The forward stores written by `append_rows` carry **NO header**, but `load_forward_series` historically skipped line 1 (`next(fh)`) — i.e. the FIRST DATA BAR of every store file (each day file's 00:00 bar) was dropped at load for every track since 2I. Empirically confirmed: `yah_XAUUSD_h1_20261215.csv.gz` line 1 = `1797292800` (data). Bound-track behavior is PRESERVED VERBATIM (skip_header=True default — no counted retroactive change, R10/R16/R36); the Track T/T2 FEATURE path reads complete series (skip_header=False; T UNBOUND count 0 + T2 new ⇒ ZERO counted impact, disclosed pre-result). Repair for bound tracks' engine/feature paths = owner fork (would change replay inputs ⇒ needs owner word). Context files (v26 writer) DO carry a header — the feature path parses per-line (headers skipped individually, verbatim log).

## Honesty

No orders (rc=7 path intact); no bar lowering; no fabrication; every number above traces to a probe artifact (`scripts/v43_ea0_frozen_probe.py`, `scripts/v43_ea1_verify_report.json`); SKIPPED-with-reason recorded verbatim, not silently dropped.

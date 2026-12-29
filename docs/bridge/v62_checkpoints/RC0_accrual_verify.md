# v62 RC0 — ACCRUAL RESUME VERIFY (FX OPEN 2026-12-29) — verbatim, NO accrual claim (R228)

## RC0.1 Verbatim measurements (origin artifacts, window-bounded)

| metric | value | evidence |
|---|---|---|
| forward_paper_trades (A+B pooled, active namespace) | **9, FROZEN** | counters.json unchanged across ALL 208 commits of 2026-12-29; last increase visible at 2026-12-28T18:05:59Z namespace switch (23->9) |
| last closed forward trade | **2026-12-28T20:15:00Z XAUUSD** | postmortems_v14.jsonl max ts_out |
| 2026-12-29 (FX open Monday) forward trades | **0** (as of 14:30Z) | counters + cells walk |
| Track A cell V10-017853 (XAUUSD m15) | n=12 (unchanged today) | cells latest snapshot + counters track_a_cells_forward |
| research namespace (Track C sim) | **27 -> 49** over 12-28T18:05:59Z -> 12-29T14:10:25Z = **+22 / 20.08h ~= 26.3/day** (window-bounded; FB3 baseline was +14.1/day; acceleration consistent with FX re-open; NO extrapolation) | counters walk |
| demo trades | **0 (LOCKED — order EA V9 rc=7, no owner word)** | counters forward_demo_trades=0 across all 378 historical snapshots |
| crypto 24/7 bars | FRESH (bnc_BTCUSDT_m1 last file 20261229 updated 14:28:29Z; staleness 0.05h) | manifest + fetch_coverage (0 gaps, 0 alerts) |
| FX bars | FRESH (yah_XAUUSD_m15 file 20261229 updated 14:23:41Z staleness 0.5h; yah_CHFJPY_h1 14:08:41Z) | same |

## RC0.2 EXECUTOR OUTPUT STALE — defect OPEN (device-gated diagnosis)

The service loop is healthy (heartbeat 14:25:28Z, executor_rc=0, cycles=182) and the collector is healthy (fresh bars, 0 gaps), BUT the executor's OUTPUT is stale:

1. **cells_v14.jsonl silent since 11:22:27Z** (commit b0fc687) — zero cell-snapshot writes in the current service instance's 182 cycles (instance started ~11:27Z). By contract the executor recomputes the whole forward window each run; fresh bars (XAUUSD m15 14:23Z) MUST move per-cell forward_bars. They are FROZEN (V10-017853: 323 at 11:20Z AND 14:29Z).
2. **postmortems duplicate-append defect**: every push re-appends the SAME 4 XAUUSD postmortem rows (ts_in 1797250500/1797251400/1797252300/1798467300 = windows 2026-12-14 and 2026-12-28); +20 lines per 5-min push ~= +240/h; file at 17,229 rows (dedup broken; GH-100MB exposure currently mitigated by the ZA1 90MB tail-rotation guard).
3. counters.json generated_utc IS fresh each push (14:29:36Z) with track_c_metrics recomputed (n 39->49, wr/pf moving) — so SOME recompute runs; the A+B pooled accepted set stays 4 unique trades.

Candidate causes (NOT adjudicated — PENDING_DEVICE, SSH dark): executor exception swallowed per-cycle; stale series view vs repo-tree bars; postmortem dedup regression. NOT a strategy change; composition 398 untouched; no counters edited.

**R228 ruling: accrual resume is NOT CONFIRMED for 2026-12-29. signals/day measured = 0 forward trades (verbatim). Disclosed: WAITING_FOR_EA (bridge) + EXECUTOR_REFRESH_UNVERIFIED (defect open). No accrual claim, no ETA advancement based on today.**

## RC0.3 What accrual WOULD need to resume honestly

(a) SSH recovery -> device probe of executor stdout/stderr for the silent-cycle cause; (b) EA->15557 LISTEN + Experts "initialized" + M1 age <120 s (R228 gate); (c) one observed executor cycle writing fresh cells_v14 snapshots with forward_bars growth; (d) postmortem dedup fix (additive, prereg-irrelevant — logging only). Then RC0 re-runs and THIS doc's verdict is superseded by a dated addendum.

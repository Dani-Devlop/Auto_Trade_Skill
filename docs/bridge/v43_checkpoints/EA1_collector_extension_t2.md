# v43 EA1 — COLLECTOR EXTENSION → TRACK T2 (checkpoint)

- Owner word: **AUTHORIZE COLLECTOR EXTENSION**. Pre-registration FIRST (R13/R10): `data/preregistration/v43_track_t2_prereg.json` **sha16 7d31c8d9144bb1ea committed BEFORE any eval** (git 20d9381 precedes all verification runs and the executor patch commit).

## Delivered: +7 enqueued (46 → 53 scenarios) — N=7 disclosed

The 7 R45-BLOCKED-FEATURE v40 BA1 queue survivors, cells copied **verbatim** from the committed `v40_track_st_queue.json` (NOT edited, NOT re-mined):

| cell | lead | base | k | hist_oos_filt (committed) | forward feature source (amendment, declared pre-eval) |
|---|---|---|---|---|---|
| TRACKT-002-LLSPX-V10-017850-k4 | SPXUSD | V10-017850 | 4 | n=73 pf=7.4958 exp_R=3.9431 dd=3.59 | yahoo **ES=F h1** (CME E-mini proxy; GC=F/SI=F precedent 2B; SIGN-filter semantics, level differences immaterial; ~23h/5d sessions disclosed) |
| TRACKT-003-LLBTC-V10-017850-k12 | BTCUSDT | V10-017850 | 12 | n=76 pf=6.4081 exp_R=3.6606 dd=3.77 | EXISTING binance m1 store + executor **m1→h1 derivation** (left-closed 3600s bucket; engine-standard h4-from-h1/m30-from-m15 rule; h1-files precedence) |
| TRACKT-006-LLEUR-V10-017853-k12 | EURUSD | V10-017853 | 12 | n=99 pf=2.4844 exp_R=1.1558 dd=2.71 | yahoo **EURUSD=X h1** (~24/5 spot FX, matches histdata sessions) |
| TRACKT-007-LLEUR-V10-017853-k24 | EURUSD | V10-017853 | 24 | n=114 pf=2.8646 exp_R=1.2891 dd=2.75 | yahoo **EURUSD=X h1** |
| TRACKT-008-LLEUR-V10-005713-k4 | EURUSD | V10-005713 | 4 | n=51 pf=10.7397 exp_R=2.1255 dd=0.71 | yahoo **EURUSD=X h1** |
| TRACKT-009-LLJPY-V10-024378-k4 | USDJPY | V10-024378 | 4 | n=126 pf=5.5326 exp_R=1.3753 dd=0.93 | yahoo **USDJPY=X 1h** (5m mapping/cadence UNCHANGED) |
| TRACKT-010-LLSPX-V10-005713-k4 | SPXUSD | V10-005713 | 4 | n=55 pf=9.538 exp_R=2.0428 dd=0.51 | yahoo **ES=F h1** |

Rule: `side*ret(lead h1, k) > 0` at entry (bisect_right-1, prereg-exact, v41.1 correction-#5 semantics); missing feature → structural drop; no learned weights (R15); own forward_start **UNBOUND (count 0)** until the first post-patch cycle is observed verbatim in device executor.log, then committed in the follow-up deploy (lesson-26 TWO-DEPLOY bind); n>=30/cell verdict gate + FULL B6 bar + C3 PBO-aware gate + R14 rider UNCHANGED; never summed with the historical 8,125,655.

## Implementation (sandbox-first, R38; device apply = owner one-liner `sh /root/boot_restore.sh` or agent SSH window)

1. **Collector** (`v14_collector.py`): `closed_aligned_rows` guard (R48) — drops forming (`ts+TF_SEC > now`) and non-aligned (`ts % TF_SEC != 0`) intraday rows pre-append; d1 passthrough unchanged; no fabrication (drops only; the next poll re-fetches the bar once closed — the F-1 freeze mode is structurally removed going forward).
2. **Universe** (`v14_universe.json`): +ES=F→SPXUSD [1h], +EURUSD=X→EURUSD [1h], USDJPY=X 5m→[5m,1h] — each with an inline disclosure. Poll-load delta: 3 pairs × 1h cadence (negligible).
3. **Executor** (`v14_executor.py`): `TRACK_T2_*` constants (cells verbatim; `TRACK_T2_PREREG_SHA16 = 7d31c8d9144bb1ea`); `_track_t2_scenarios()` (registry base verbatim, only id changed — R15); `_load_h1_feature_series()` = closed/aligned trim + **skip_header=False** (K-2 feature-path fix) + warmup gate 2000→100 (pre-result correction: with fwd_start=0 the split is inert and the 2000 gate falsely rejected derived h1 ~150 buckets at deploy); h1-from-m1 derivation fallback in `load_forward_series` (bucket 3600; h1 precedence; `derived_from='m1'` marker); own counter namespace `track_t2_*`; log line extended: `/ T2 7 ... t2_bound=UNBOUND`; pools/metadata/counters plumbing mirrors Track T exactly.

## Verification (real data, real code path; artifacts committed)

- `scripts/v43_ea1_verify.py` + `scripts/v43_ea1_verify_report.json` (fixture `/tmp/v43_verify` — repo untouched):
  - **BTC m1→h1 derivation: PASS — o/h/l/c max abs diff 0.0 vs NATIVE binance 1h klines** on 35 common closed buckets (derived_from marker = "m1").
  - **T2 feature computability: 7/7 True** at a probe entry ts 2h ago (k=4/12/24 across all four leads).
  - **T feature sanctity: 5/5 True** (the enqueued T cells' features unchanged computable under the new loader).
  - New stores clean: yah_SPXUSD_h1 110 fwd rows, yah_EURUSD_h1 112, yah_USDJPY_h1 112, bnc_BTCUSDT_m1 8608 — **0 non-aligned, 0 forming rows** (guard effective).
- **Executor rehearsal verbatim log line** (fixture run 2026-12-18T16:22:45Z): `v14 executor: 53 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / T 5 / T2 7 / C 18), forward_start=2026-12-12T16:53:54Z, ... t_bound=UNBOUND, t2_bound=UNBOUND` — **46 → 53 verbatim**; counters `track_t2_cells_forward` all 7 cells = 0; `forward_demo_trades = 0`; `historical_replays_total_all_phases = 8,125,655` unchanged.
- **Regression tests (R35/R48): `tests/test_v43_t2.py` 10/10 PASS** (guard forming/non-aligned/d1-passthrough; derivation exact + h1 precedence; trim + bisect prereg semantics; cells-verbatim vs committed queue; prereg-sha↔executor binding; 53-scenario selection order; UNBOUND namespace; universe mappings; K-2 engine-path byte-identity vs feature-path completeness). Full suite **323 passed / 0 failed** (313 pre-existing + 10 new; two v14 collector tests updated to minute-ALIGNED synthetic bases — the guard requires aligned ts by design, real feeds emit aligned ts; comment in-test).
- Harness note (honest): two earlier "FAIL" verification outputs were HARNESS bugs (module-globals redirect before exec_module; header-skipping readers), disclosed here verbatim — the code under test was correct; corrected harness results are the committed ones above.

## Disclosure

UNTESTED device-side (SSH down — EA0); deploy = owner one-liner; the T2 bind ts commit is queued for the first agent window with device reach. Honest-negative per cell allowed and expected possibility (prereg).

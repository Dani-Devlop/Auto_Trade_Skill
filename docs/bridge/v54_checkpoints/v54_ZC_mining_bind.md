# v54.1 ZC0..ZC3 — MASSIVE MINING N=5000+ RUN + BIND ALL SURVIVORS + ACCRUAL ACCEL

**Generated**: 2026-12-24T17:50Z | **Verdict: RUN COMPLETE + 20 SURVIVORS BOUND (accrual-only)**

## ZC0 — PREREG-FIRST (R13/R167) ✓

- Prereg `docs/preregistration/v54_zc1_mining_prereg.json` **sha16 c8a0dd78d4b602b2
  committed 5abf5bc BEFORE the run completed** (audit seq 117; push 491ff80).
- N declared = **5120** = 80 NEW zero-overlap bases × 16 NEW E-series tags (EA..EP) × 4 ks.
- Mechanical guarantees: base exclusion scan (77 prior sids), tag-collision assert
  (E-series FREE vs 227 used tags), data-test at selection (oos≥50), gates VERBATIM
  frozen tuple (50/1.5/1.2/15/1.5/0.05/0.05/1234) + BH-FDR α=0.05 across ALL variants.
- Module `scripts/v54_families_e.py` sha16 3b4d889ea0322884 (device==sandbox parity).

## ZC1 — MINING RUN (sandbox R101/R143) ✓

- **N=5120 → 69 gate-passers → 17 BH-FDR survivors** (42s compute; deterministic).
- **R167 target ≥50 new survivors NOT MET: 17** (honest, verbatim; no inflation,
  no bar lowering; near-misses disclosed in the battery artifact).
- Survivor families: EC×5, EF×3, EN×2, EJ×2, EB/EI/EE/EK/EO ×1 — 9 distinct classes,
  12 bases, 7 symbols (AUDJPY 5, EURAUD 4, USDCHF 2, JPXJPY 2, NSXUSD 2, CHFJPY 1,
  CADJPY 1). Best: EEJprs_up-000203 (pf 4.14, n=50, dd 0.64, p_t 1e-6).
- Artifact: `data/battery/v54_zc1_mining_runs.json` (all 5120 rows + legs verbatim).
- Caveats carried: walk-forward OOS of historical store ≠ fresh OOS; entry-side only.

## ZC2 — BIND ALL SURVIVORS (owner word ZC2 verbatim) ✓

- **Track BE1** (3 cells, spec `trackbe1_cells_v53_2.json` sha16 a29a8c8393da89fa,
  Q-series BL keeps via v51_families_q) + **Track DA** (17 cells, spec
  `trackda_cells_v54.json` sha16 916126ff5dba4900, E-series keeps via
  v54_families_e) activated as FORWARD-ACCRUAL-ONLY.
- Executor patch `v54_zc2_bind_be1_da.py` (AA0 pattern exact; 12 fail-closed anchors;
  backup `pre_v54zc2_20261224T175004Z`; py_compile OK; atomic swap).
- **Composition 338 → 358** verbatim: observed 17:50:21Z `358 scenarios (...) BE1 3 /
  DA 17 ... be1_bound=UNBOUND, da_bound=UNBOUND` (lesson-26), then pinned by second
  deploy → verified 17:56:58Z `be1_bound=2026-12-24T17:50:21Z, da_bound=2026-12-24T17:50:21Z`.
- Counters monotonic: `track_be1_trades_forward=0`, `track_da_trades_forward=0`
  (from bind instant; per-cell dicts present); fwd=23/res=117/demo=0/hist 8,125,655
  **untouched**; never_summed=true intact.
- Kill-switch/halt-guard armed (BE1/DA in pools dict → halt covers all bound cells);
  attribution chain + m-fields + composition log + counters namespaces wired.
- Test pins: 11 files `338→358` with owner-word provenance (R163 adjudication;
  targeted tests green; FULL suite re-run sandbox-side — result in ZJ1).
- SPA: registered **SERIES-PENDING** at bind per R158; promotion still forward-gated
  (R142/R145); no backtest promotion (R25).

## ZC3 — ACCRUAL ACCEL (R146/R147/R166) — measurement started

- Signals/day uplift measurement **starts at bind 17:50:21Z**; first windows: BE1/DA
  counters = 0 (no signals yet — honest). Baseline rates carried (A 1.84/d, K-002
  2.35/d, H34 1.32/d). 20 new cells allocated; symbols with live stores accrue
  first (JPXJPY/CHFJPY/AUDJPY confirmed via F/E-track accrual); fail-closed
  zero-accrual otherwise (disclosed per cell in the DA spec).
- Daily distances report (ZB2) logs the measured uplift verbatim from now on.
- Crypto 24/7 lever: T3 liquidity gate unchanged ($5M); no gate re-shop (R10).

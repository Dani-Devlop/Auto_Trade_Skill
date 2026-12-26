# PHASE 5A (v52) OD0 — HELD-OUT WALK-FORWARD: ALL BOUND TRACKS (R199, sandbox R101/R143)

## Method (frozen in scripts/v52_od_heldout.py BEFORE launch; committed this cycle)
- universe: DISTINCT base sids of every bound track spec (mechanical): **57 sids**
- engine EXACT v35-AB1 path: registry_v10 + v10_battery.load_series_cached +
  indicators + v32 run_rows + CostEngine (engine-exact rows, cost-incl)
- R199 split: T = entry-ts at ceil(0.70*N); train ts<T, eval ts>=T;
  purge=embargo=0 trade-level (sparse-trade cells, declared, disclosed);
  evaluable = N>=30 AND n_eval>=10
- metrics: g1.pool_metrics conventions (wr/pf/exp_R/dd_pct_at_rung)

## Results (verbatim, data/battery/v52_od_heldout.json)
- 57 sids → 49 evaluable, 0 insufficient(<30), **8 ERRORS: local series
  MISSING for crypto bases (LINKUSDT/BNBUSDT/DOTUSDT/BTCUSDT m15+h1, DOGEUSDT,
  ADAUSDT m15)** — honest UNREPLAYED-LOCAL disclosure (device stores exist;
  local histdata is FX/metals only; NO fabricated substitution)
- special coverage (verbatim reuse, no re-replay): GC book survivor via SG1
  OOS rows; G/K meta folds via v35 artifact (2026-12-17)

## Held-out PASS (9) — RECONCILIATION WITH pass-set=0 (no contradiction)
The 9 held-out passes are ALL bases ALREADY STAGED in forward tracks
(AA/AB/AC/AD/AG/AJ/AK/AO/AQ/AT/V/W/Y/ZD1/DB lineage) — they passed their
historical mining bars WITH OOS legs at staging time (that is why they were
enqueued). Carried **pass-set=0 is the FORWARD promotion set** (n>=30 forward
gates + confluence for crypto + first-confirm) — UNCHANGED by this diagnostic.
NO new enqueue, NO promotion, NO gate change (R10/R24/R25).

| sid | symbol | n_eval | pf | exp_R | dd | staged-tracks |
|---|---|---|---|---|---|---|
| 1 | V10-017850 | None | 163 | 4.42 | +2.893 | 7.99% |  |
| 2 | V10-024378 | None | 235 | 5.58 | +1.483 | 2.81% |  |
| 3 | V10-005713 | None | 143 | 3.75 | +1.226 | 2.99% |  |
| 4 | V10-022785 | None | 232 | 2.03 | +1.058 | 5.26% |  |
| 5 | V10-001192 | None | 311 | 2.21 | +0.705 | 2.91% |  |
| 6 | V10-002209 | None | 76 | 1.59 | +0.556 | 2.86% |  |
| 7 | V10-019311 | None | 578 | 1.68 | +0.487 | 8.98% |  |
| 8 | V10-017853 | None | 213 | 1.44 | +0.459 | 6.75% |  |
| 9 | V10-001200 | None | 148 | 1.69 | +0.447 | 1.95% |  |
| 10 | V10-019305 | None | 206 | 1.54 | +0.427 | 5.57% |  |
| 11 | V10-000004 | None | 209 | 1.47 | +0.332 | 2.68% |  |
| 12 | V10-001215 | None | 281 | 1.47 | +0.311 | 4.14% |  |
| 13 | V10-000603 | None | 178 | 1.44 | +0.310 | 2.68% |  |
| 14 | V10-000434 | None | 712 | 1.42 | +0.300 | 6.94% |  |
| 15 | V10-000203 | None | 413 | 1.37 | +0.263 | 9.93% |  |

## Sandbox runtime: 21s total (57 replays; numpy path, npy_cache warm)

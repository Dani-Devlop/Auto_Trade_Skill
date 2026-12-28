# WA0-WA7 MASSIVE WALK-FORWARD (R224) — cycle-1 results (v57.3)

Generated: 2026-12-28/29 cycle-1. Prereg `docs/preregistration/v573_wa_walkforward_prereg.json`
sha16 `b7f1691b70023fe0` committed BEFORE run (R13; `afc5f39`).

## WA0 LOAD HISTORICAL DATA — DONE (manifest committed before evaluation)

- Crypto 50-coin list (WA0 verbatim): **48/50 fetched OK** — Binance klines
  d1_full + h1_full, span 2024-01-01 → 2026-12-28 (96 series, sha256 each).
  **EGLTHUSDT + IMRUSDT: HTTP 400 invalid-ticker FAILURES DISCLOSED verbatim;
  NO substitution** (expected-invalid per prereg).
- FX 15 pairs: 13/15 local committed histdata stores m1/m5/m15/m30/h1/h4/d1
  2024+2025 (2y); **NZDJPY/AUDCAD d1-only** (Yahoo re-fetch OK, 775 rows) —
  m15/m30/h1/h4-tf combos on these pairs = computability FAIL disclosed (38/pair).
- Metals XAUUSD/XAGUSD local full-granularity 2y; indices: VA-era files lost
  with sandbox recycle; Yahoo rate-limited this cycle → 0 index symbols, disclosed.
- Integrity: monotone-ts + OHLC sanity per bar; sha256 per file; manifest
  `data/universe/manifest_v573_wa.json` (AMEND-1: wa_ namespace rename disclosed).
- v58 VA-era store loss disclosed: manifest_va_v58 referenced files absent —
  re-fetched fresh (WA0 honesty).

## WA1 WALK-FORWARD ENGINE — DONE + NO-LOOKAHEAD REGRESSION ALL PASS

- `scripts/v573_wa1_engine.py`: anchored roll train40%/test20%/step20%/max8
  folds, **embargo 24 base-tf bars**, purge = only trades with ENTRY ts inside
  the test window count; frozen cells (NO refit, NO selection, train-side
  metrics diagnostic-only); engine-exact rows via `vg.run_rows` (registry
  retarget: symbol swap ONLY); entry-side filters = sha-pinned shared modules
  (AJ v471_families / AK v48_families_k / AO v49_families_m / AS+BE1
  v51_families_q / AQ ts-derived / AD rnc state / AT rvol state / AU pinned
  meta-label sigmoid) — parity by construction.
- Regression `data/battery/v573_wa1_regression.json` (TRACKAJ-001 x EURUSD):
  **R1 fold-monotone+embargo PASS / R2 purge entry-in-window PASS (145 trades) /
  R3 truncation-parity PASS (42 resolved fold-0 trades identical under price
  truncation)** — no lookahead proven on the price path.

## WA2/WA3 RUN — FULL GRID COMPLETED (no budget-cap hit)

- `data/battery/v573_wa_run.json`: **5460/5460 combos = 84 cells x 65 symbols**
  (15 FX + 2 metals + 48 crypto; 0 indices), 298s wall clock (cap 60 min NOT
  hit; 0 combos skipped).
- fold_tests = 2630 (cell,symbol,fold evaluations, disclosed separately).

## WA4 AGGREGATE — per-strategy per-symbol metrics in artifact

- Every combo carries n_test / wr / PF / exp_R / dd_pct_at_rung / sharpe_pt /
  folds / bar_tests / p_t + fail buckets. Top failure buckets (verbatim):
  exp<=0 695, pf<=1.5 325, sharpe<=1.0 179, wr<=0.5 91, filter KeyError('_ind') 60
  (computability), series_missing (NZDJPY/AUDCAD m30 38 each; crypto m30/h4
  38/basis) — gate failures are NOT computability failures; disclosed.

## WA5 BIND PASSERS — 4 BH-FDR survivors bound (Track VWA)

- Gate-passers (R224 5 gates verbatim) = 6; **BH-FDR alpha 0.05 across the FULL
  5460-combo grid = 4 survivors**:
  1. TRACKAS-013 (base V10-000582) x **USDJPY** n=58 wr 0.7241 PF 7.5405
     exp_R 1.8622 dd 0.62% sharpe 1.0334 p_t 0.0
  2. TRACKAK-015 (base V10-024378) x **XAUUSD** n=56 wr 0.8393 PF 15.4025
     exp_R 1.4870 dd 0.27% sharpe 1.0543 p_t 0.0
  3. TRACKAS-007 (base V10-000507) x **XAGUSD** n=59 wr 0.8814 PF 16.3515
     exp_R 2.2841 dd 0.50% sharpe 1.7432 p_t 0.0
  4. TRACKAK-005 (base V10-017850) x **XAUUSD** n=15 **THIN** wr 0.9333
     PF 367.5751 exp_R 3.8443 dd 0.02% sharpe 1.0133 p_t 2.4e-05 (thin_n flagged;
     forward n>=30 verdict gate R142/R145 UNCHANGED — no bar change)
- Binding: Track VWA spec `data/preregistration/trackvwa_cells_v573.json` sha16
  `adbae4e31d7deff7`; executor registration (ZB0/ZC2 pattern): composition
  **394 → 398**; retarget = registry base VERBATIM symbol-swap ONLY; filters
  SHARED v51_families_q / v48_families_k (parity by construction);
  `TRACK_VWA_FORWARD_START_UTC = None` (lesson-26 UNBOUND until first post-patch
  device cycle observed verbatim, then pinned); R158 accrual-ONLY; kill armed;
  rc=7 LOCKED; never summed with historical 8,125,655.
- Pins: production check 394→398 (R159 evidence chain); 12 test composition
  pins MOVED 394→398 verbatim; NEW `tests/test_v573_vwa_bind.py` 11 pins
  (19/19 with tracky suite); production check v2 31/31 PASS; v313l 21/21 PASS.
- **Device deploy: executed this cycle** (owner words BIND PASSERS / WA5) —
  see WA5_bind_deploy.md for the observed first post-patch cycle + pin.
- Non-BH gate-passers (disclosed, NOT bound): TRACKAK-028 x EURUSD n=5,
  TRACKAS-007 x USDJPY n=12 (thin, sub-BH) — no cherry-picking.

## WA6 COMPUTE-BUDGET HONESTY (R224) — ACHIEVED vs TARGET verbatim

| Unit | Achieved | Target (R224) | Ratio |
|---|---|---|---|
| FX bar_tests | **11,474,434** | 15,000,000 (1M/pair x15) | **76.5%** |
| Crypto bar_tests | **1,227,564** | 250,000,000 (5M/coin x50) | **0.49%** |
| Metals bar_tests | 1,678,662 | (bonus coverage, not targeted) | — |
| TOTAL | **14,380,660** | 265,000,000 | **5.4%** |

- Per-pair FX: ~765k/pair vs 1M/pair (anchored max-8-fold spec on 2y m30 spans).
- Crypto shortfall is STRUCTURAL (disclosed, never faked): (a) crypto m30/h4
  series absent → computability FAIL 38/basis (FX-tf bases retargeted to crypto);
  (b) crypto h1 26k bars/coin with pinned fold spec → ~12k test bars/cell-coin;
  (c) d1-only for the 2 FX gaps. Reaching 5M/coin needs lower-tf crypto history
  (m15 bulk only 10 coins, short window) — logged as hypothesis backlog, NOT run
  this cycle (budget cap honored).
- fold_tests 2630 vs implied fold-level scale disclosed for transparency.
- Sharpe unit = per-trade mean(net_r)/std(net_r) (prereg-pinned BEFORE run).

## WA7 FIRST-CONFIRM + A REJECT (carry R124/R50)

- 0 active cells at live n>=30 → **first-confirm ABSENT → NO PROPOSE** (dossier
  machinery armed). Track A n=12 dist=18 (last-coherent 2026-12-24 device
  snapshot; broker-leg dark since MT5 EXIT 2026-12-28 18:28 — ETAs frozen,
  day-for-day slip disclosed); **A prestaged-REJECT armed** (fires at live n>=30
  checkpoint only; never pre-applied R50).

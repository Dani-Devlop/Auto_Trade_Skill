# PHASE 3K (v36) MASSIVE — IB4 ADVANCED RISK MODELING (cycle-1)

generated_utc: 2026-12-19T11:52:00Z
prereg: docs/preregistration/v36m_risk_prereg_ib4.json — **committed BEFORE the run**
(d0e17b7). Results: data/battery/v36m_ib4_risk.json.
Script: scripts/v36m_risk_ib4.py (v36k HB3 base metrics VERBATIM via import; rc=7 guard).

## Universe (extended)

- **140 series total**: 69 IB1 config per-trade pools (committed row store, timestamps
  included) + 71 v36k-HB3 series carried verbatim (32 historical-OOS npz ledgers, shadow
  MOCK R52, 38 HB1 recompute) + HB3's 3 pools carried.
- Base metrics per series (HB3 verbatim): VaR95/99 hist+param, CVaR95/99, Sharpe/Sortino
  per-trade, max DD, worst/best trade, S1-S4 stresses. NEW per prereg: annualized Sharpe,
  Calmar (where timestamps exist), S5, S6.

## NEW stress scenarios

- **S5 black-swan injection** (pre-declared -10R at equity peak, gap-through-stop):
  median max-DD 77.14% across 66 IB1 series; worst 100%. One rogue fill is ruinous at
  1% risk/trade for pools of this correlation/expectancy profile — quantified, not
  hand-waved.
- **S6 regime-shift (worst-state persistence, "market stays in the bad regime")**: 51/69
  configs computable (>=10 trades in some state). Worst-case examples (verbatim):
  CB-h1-short z2.0 DD 100% term 0.000 expR -0.381; CM-h1-short thu_fri DD 100% term
  0.000 expR -0.815; CD-h1-short squeeze_gate=false DD 97.5% term 0.026 expR -0.270.
- Combined worst-case gauges (140 series): S1 100% / S5 100% / S6 100% /
  S4 bootstrap P(DD>=15%) = 1.0. **These pools would be ruins under stress — which is
  exactly why the pre-registered ruin gates (and honest zero) protect capital.**

## Ratios (all counted tracks)

- Sharpe per-trade + annualized, Sortino, Calmar computed for every timestamped series.
- Top Calmar (disclosed verbatim WITH the small-sample caveat): CM-h1-long mon_wed
  2473.68 (Sharpe ann 4.26), CJ-XAUUSD<-k2 1811.38 (ann 7.57), CB-h1-long z2.0 723.11.
  These are **arithmetic artifacts of small samples and favorable orderings, NOT
  forecasts** (same caveat discipline as v36k HB3's tracke_b2 note). None of these
  passed G1-G5; none is a candidate; none is forward-eligible.

## Honesty block

- All figures HISTORICAL-DEMONSTRATION on committed data; labels carried (MOCK,
  HISTORICAL_OOS_NPZ, provenance paths); forward counters NEVER summed; rc=7 guard kept;
  no orders (R1); no promotion (R25); no bar movement (R10); counters untouched
  (EXACT 8,125,655 / fwd_demo=0).

# HB3 — ADVANCED RISK MODELING (PHASE 3K v36k) — CYCLE-1 RESULTS

- Status: RUN COMPLETE — methodology pre-declared in `scripts/v36k_risk_metrics.py` header (committed before its own output); results `data/battery/v36k_risk_results.json`; dashboard-v2 hook: top-level `risk_gauges` block (consumed by HB6).
- Runtime: 168 s sandbox sequential; 71 series + 3 pools; every block provenance-labeled.

## Universe (committed artifacts only; forward counters NOT included — never summed R10/R16)

| provenance | series | source |
|---|---|---|
| HISTORICAL_OOS_NPZ | 32 (TD-01..20, tracke_v27 ×4, tracke_b2 ×8) | data/battery/*_oos_pnl.npz |
| MOCK_SANDBOX_VALIDATION_R52 | 1 (31 fills) | data/forward/shadow/validation/shadow_pnl_curve.csv |
| HISTORICAL_HB1_RECOMPUTE | 38 config pools | prereg v36k_mining_prereg_hb1.json @ da87cbc |

Convention: per-trade net R; equity compounds 1% risk/trade (v10 `RISK=0.01`); VaR/CVaR in R-units (positive = loss); Sharpe per-trade + annualized estimate ONLY where timestamps exist; Calmar = annualized compounded return / maxDD.

## Track pools (verbatim)

| pool | n | WR | PF | maxDD% | VaR95 | CVaR95 | VaR99 | CVaR99 | S1 DD% | S2 DD% | P(ruin15) | term-p05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| trackd_v25 (20 members) | 222,041 | 36.64% | 0.614 | 100.0 | 7.61R | 12.14R | 14.59R | 20.31R | 100.0 | 100.0 | 1.000 | 0.00 |
| tracke_v27 (4) | 739 | 57.65% | 1.803 | 42.47 | 3.32R | 5.22R | 5.68R | 9.80R | 57.82 | 99.32 | 0.989 | 11.76x |
| tracke_b2 (8) | 1,002 | 64.17% | 4.681 | 26.28 | 1.03R | 1.48R | 1.47R | 3.00R | 27.11 | 97.75 | 0.002 | 281,498x |

Reading (honest): trackd is a FAILED historical exploration track (PF 0.61 — ruin under any sizing; never counted forward). tracke_b2's huge terminal multiple is the 1%-risk compounding arithmetic over a PF 4.68 OOS series — an arithmetic property, NOT a forecast. S2 (drop best 5% of trades) destroys nearly everything: edge is concentrated in a small trade tail — disclosed as the primary fragility finding of this cycle.

## Mock shadow record (R52, verbatim)

n=31 fills, WR 35.48%, PF 0.862, expectancy −0.0899 R (negative BY DESIGN — validates ENGINE not edge). Under the uniform HB3 1%-risk convention maxDD 9.81% vs the engine's own 0.25%-sizing book DD 0.71% — CONVENTION DIFFERENCE DISCLOSED (same committed fills, two sizing conventions).

## HB1 config pools (38)

- VaR95 median 5.28R, VaR99 median 8.63R (R-units as stored; uniform convention).
- Bootstrap (1000 resamples, seed 20261219) P(maxDD≥15%) range 0.26–1.00 across configs.
- S3 cost-stress ×3 recomputed per config (scope: HB1 only — the only series with per-trade cost recomputability); numbers per-config in the JSON.

## Top-level gauges (risk_gauges for dashboard v2)

- worst VaR99 (hist) across series: 1.0091R (stop-bounded single-trade worst case ≈ 1R + costs)
- worst CVaR99: 1.0092R
- worst S1 tail-shock DD: 100.0% (failed historical pools; stop-bounded configs far lower)
- worst bootstrap P(ruin 15%): 1.00 (failed pools; tracke_b2 0.002)

## Honesty

- No forward counters touched; nothing summed with 8,125,655; pass-set=0; no orders (R1/R52); demo LOCKED.
- Ledger unit semantics follow the generating phase's committed conventions (v25/v27 `oos_pnl` arrays); uniform 1%-risk convention applied for comparability and disclosed.
- Stress rules are mechanical and pre-declared; no cherry-picking; all 71 series carry full blocks in the artifact.

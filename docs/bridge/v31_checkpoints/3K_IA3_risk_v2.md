# PHASE 3K (v31) — 3K_IA3 ADVANCED RISK MODELING v2 (prereg 6240e6d BEFORE run, R13)

Owner word: SANDBOX-FIRST DEEP RESEARCH (IA3). DESCRIPTIVE-ONLY: no gates, no BH-FDR, no candidates,
no enqueue — uncertainty quantification on committed research pools, not selection.

## CARRIED VERBATIM (not re-run)
- Counted-track metrics: 3J IC4 (8ce30e9) — device frozen (zero pusher commits since 36fc278);
  U2 STAGED UNBOUND: no fabricated metrics.
- Stress scenarios S1-S5 + S6 (ADX-class delta disclosed): v36m IB4 + 3J IC4 stand UNCHANGED.
- VaR/CVaR/Sharpe/Sortino conventions: v36k HB3 / v36m IB4 lineage.

## NEW v2 — BLOCK-BOOTSTRAP CIs ON RISK POINT ESTIMATES
- Universe FROZEN at prereg: 530 per-VARIANT pools (n>=30) from the committed rows stores,
  590,267/591,793 rows (mechanical enumeration, zero degrees of freedom).
- Method: moving-block bootstrap (block b = max(10, n//20) ts-ordered trades, 2000 reps,
  seed 20261219, per-pool stable RNG seed = 20261219 + crc32(id) — no salted hash), 95% percentile
  CIs for VaR95/VaR99/CVaR95/CVaR99 + per-trade Sharpe/Sortino point estimates.
- Results (data/battery/v313k_ia3_risk_cis.json): median VaR99 CI width 0.0177R, p90 4.8935R,
  max 14.2560R. Examples (verbatim): n=30 pools show the fragility — CE-h4-EURJPY-long VaR99
  point -4.5146R, CI [-4.9085, -2.2482] (width 2.6602R); n=12,876 pool CO-m30-XAGUSD VaR99
  point -1.2577R, CI width 0.1051R.
- INTERPRETATION LABEL: sampling uncertainty of the risk ESTIMATE, NOT a forecast; the wide-CI
  small-n tail is precisely why the counted tracks require n>=30 per-cell verdict gates + forward
  SPRT before any promotion (R50/R25) — the CI analysis makes that protection quantitative.

## HONESTY
prereg-before-run held (R13); descriptive-only disclosed up front; deterministic (stable seeds,
declared reps/blocks); execution via 3K IA5 parallel engine (workers=2, deterministic, disclosed);
counters EXACT 8,125,655 fwd_demo=0 never_summed untouched; no orders.

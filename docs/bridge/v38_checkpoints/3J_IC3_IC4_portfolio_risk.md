# 3J IC3 — PORTFOLIO UNLOCK CHECK + IC4 — ADVANCED RISK REFRESH

generated_utc: 2026-12-19T16:45:00Z.

## IC3 — PORTFOLIO UNLOCK: HONEST REFUSE STANDS

- Instruction: "PORTFOLIO UNLOCK: on FULL ledgers (not thin), compute real correlation+weights+
  ruin bootstrap; if passes ruin gate => pre-reg portfolio; else honest refuse."
- Device FULL per-trade ledgers: STILL PENDING — zero device pusher commits since 36fc278
  (2026-12-18T10:37:23Z; verified twice this cycle 14:05Z and at IC3 check). fwd_demo=0 EXACT.
  No new ledger source exists on GitHub (R51 — nothing faked).
- The v36m IB3 portfolio-deep artifacts stand UNCHANGED (commit c257884: prereg ed52583,
  123 daily series, 4,576 rho pairs, rolling-90d, ruin 10k MC demo accepts 11/65, CVaR95-optimal
  weights, BUILD-ONLY LOCKED R53/R58, investable=0, honest refuse). Portfolio UNLOCK is NOT
  triggered this cycle: the unlock condition (FULL device ledgers) is not met. Nothing recomputed,
  nothing inflated (R54). Re-unlock requires device ledgers (owner deploy pending).

## IC4 — ADVANCED RISK REFRESH (prereg v383j_risk_prereg_ic4.json BEFORE run, R13)

- Counted tracks (A/E/F/H34/K/L2/M/N/P/R/T/T2): metrics carried VERBATIM from v36m IB4 — device
  frozen (zero new forward trades; counters EXACT verified), so counted-track risk numbers are
  UNCHANGED by construction. Track U2: STAGED UNBOUND (bound_utc null, 0 counted trades) — listed,
  no metrics fabricated.
- Research extension: 294-variant rows (260 pools with >=1 trade; 258 with >=5 trades) computed
  from the committed v383j_ib1_rows.npz. DELTA DISCLOSED: pools are per-VARIANT (the npz keys),
  not per-config (86) as the prereg universe line said — the finer per-variant decomposition is
  MORE granular/conservative and reporting-only; no gate impact (disclosed, not silent).
- Methodology verbatim (v36k HB3/v36m IB4): VaR95/99 hist+param, CVaR95/99, Sharpe/Sortino
  per-trade, S1 max-run, S2 cost-x2 haircut (pre-declared 0.05R proxy — mining rows carry net_r
  with costs already included; flat-haircut proxy disclosed), S3 cold-start-20, S4 IID shuffle
  (1000 draws seed 20261219), S5 black-swan (-10R at equity peak), S6-ADX worst-class DD (delta
  from v36m GMM-state version disclosed in prereg), annualized Sharpe + Calmar estimates.
- Combined gauges (260 pools): worst max DD 100.0% (catastrophic single-symbol short cells —
  exactly why pre-registered DD gates + SPRT protect capital), median DD 41.33%, S5 black-swan
  worst DD 100.0% (terminal equity 0.000x at 1% risk), worst VaR99_hist 1.5961R.
- Calmar outliers (small-sample arithmetic artifacts) labeled NOT forecasts (v36m precedent).
- Artifact: data/battery/v383j_ic4_risk.json (committed). Reporting-only; no enqueue; never summed.

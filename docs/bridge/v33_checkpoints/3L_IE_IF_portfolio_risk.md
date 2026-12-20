# PHASE 3L (v33) — 3L_IE1..IE6 + 3L_IF1..IF5 — PORTFOLIO (REFUSE CARRIED) + DEEP RISK

Generated: 2026-12-20T09:42:00Z. Owner words: `DEEP PORTFOLIO RESEARCH` ;
`DEEP RISK RESEARCH`.

## 3L_IE — PORTFOLIO (re-verification; NO gate re-shop, R10)

Canonical script `scripts/v321_lc_portfolio.py` re-run (deterministic, seed
20261220) → `data/forward/reports/v321_lc_portfolio.json` refreshed:

- IE1 ledger inventory: 15 device-published npz ledgers (data/forward/trades),
  152 trades, n=1..51 — FULL device ledgers UNAVAILABLE (device dark, R71
  disclosed verbatim; frozen 530-pool historical NOT a valid universe).
- IE2 correlation: re-run deterministic — zero 20-overlap-day coverage across
  all pairs (rho 0.0) — unchanged.
- IE3 clusters: 5x singleton — no correlation structure estimable — unchanged.
- IE4 weights: DESCRIPTIVE-ONLY (R53 build-only) — unchanged semantics.
- IE5 ruin bootstrap 10k MC (seed 20261220): **p_ruin 0.9096** at heat cap 0.03;
  halving ladder all above 0.01 — precision upgrade NOT a gate re-shop (2W LC5).
- IE6 verdict: **HONEST REFUSE STANDS** (frozen rule p_ruin < 0.01 NOT met;
  unlock conditions verbatim: FULL device ledgers + 20-overlap-day accrual +
  pass-set>0 universe). A pass here WOULD be fabrication — the ruin gate
  correctly rejects sizing on insufficient evidence.

## 3L_IF — DEEP RISK MODELING (descriptive-only, no gates)

- IF1-IF4: canonical `scripts/v33_risk_ib2.py` re-run (prereg bb51581e94ba4cc8
  frozen; 3M IB2) → `data/battery/v33_ib2_risk.json` refreshed (530-pool frozen
  universe EXACT assert + 15 forward ledgers): VaR95/99 + CVaR95/99 +
  S_regime_shift + S_corr_break (worst 31-day block DD bound 818.61%,
  single-pos 695.00%) + S_black_swan (pooled -863.79 → -1727.58; single-pos
  -1.6298 → -3.2596) + Sharpe/Sortino/Calmar recomputed IE4-formula-verbatim +
  S_tail_k / S_drop_best carried from IE4. Universe aggregate exp_R stays
  NET-NEGATIVE (-0.0334; no robust positive core — interpretation guard
  disclosed; VaR/CVaR descriptive, NOT promotional evidence).
- IF5 risk-budget allocation (NEW): `scripts/v46_if5_allocation.py` →
  `data/forward/reports/v46_if5_risk_budget.json`: 15 device ledgers →
  **7 usable** (>=5 obs, vol>0; 8 thin ledgers <=4 trades honestly excluded) →
  equal-risk / inverse-vol / risk-parity-approx descriptive weights under heat
  cap 0.03. **Live allocation REFUSED** (ruin gate carried verbatim above);
  weights are research artifacts (R53 build-only), never sized.

No orders; counters EXACT 8,125,655 / fwd_demo=0 untouched; pass-set=0.

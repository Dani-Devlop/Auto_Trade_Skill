# v47.1 UE/UF — PORTFOLIO + RISK SCIENCE (UE1..UE8, UF1..UF7)

Artifact: `data/battery/v471_ue_uf_science.json` (+ unlock pre-reg
`docs/preregistration/v471_portfolio_unlock_prereg.json`). Ledger columns are the v10_battery
canonical (ts_in, side, entry, exit, gross, cost, net, net_r, hold, risk_ret, ts_out, hour_in,
regime, is_oos).

## UE1 FULL LEDGERS — 23 device per-trade npz pulled fresh (2026-12-23T12:5xZ); 11 counted-track
ledgers used (A 3 cells, E 1, F 4, G 2, H34 1, K 1); EXCLUDED verbatim per R99: TRACKK-001-ML-
SHORT-XAUUSD, V10-019296, V10-022762 (frozen). Window span 9.01 days (12-14..12-23 UTC).

## UE2 CORRELATION — daily-R pairwise Pearson on aligned union-of-days: 15 pairs computed.
rolling-90d intent: NOT yet spannable (window 9.01d < 90d) — computed over the full available
forward window instead; 90d rolling becomes computable when window_days >= 90. Disclosed per R54.
max |rho| = 0.5938 (G|K); mean |rho| = 0.1857.

## UE3 CLUSTERS — union-find at |rho| >= 0.5: 5 clusters (a=A; e; f; g+k; h34) => 5 independent
alpha-source candidates (pre-register counts, not proof of alpha).

## UE4 WEIGHTS (subject to ruin budget):
- quarter-Kelly: no positive edge in ANY counted track => equal-weights fallback (honest note);
- risk-parity inverse-vol weights computed (per-track, sum 1);
- mean-variance proxy: no positive risk-adjusted edge => equal-weights fallback (honest).
Portfolio mean final return NEGATIVE across all weight sets (-3.7%..-4.3% on the iid bootstrap)
— diversification does not repair negative expectancy (verbatim, R54).

## UE5 RUIN BOOTSTRAP 10k MC (iid per-track resample; ruin = equity<=50% base; breach = DD>=15%):
equal 0.0 / 0.0; risk-parity 0.0 / 0.0; quarter-Kelly 0.0 / 0.0; mean-variance 0.0 / 0.0.
MODEL-DIFFERENCE DISCLOSURE (verbatim): this i.i.d. bootstrap p_ruin=0 contrasts with the prior
correlated-ruin MC p_ruin 0.80-0.90 (v39/v45): the prior model draws SIMULTANEOUS correlated
losses; this model resamples each track independently and sequentially. The lower value does NOT
override the prior REFUSE nor the pre-registered multi-leg rule (R112 no post-hoc edits).
CVaR-optimal candidate = equal-weight set (min CVaR5 among candidates, tie-broken by order).

## UE6 REBALANCE RULES (pre-registered, LOCKED until unlock):
monthly calendar review + threshold band ±0.05 absolute weight drift + DD-triggered de-risk via
UF7; no intra-week discretionary rebalance; all rebalance changes require the R112 unlock AND
the ladder rung for their environment (shadow/demo/live).

## UE7 REGIME-CONDITIONAL (per-regime expectancy from ledger regime tags mid/trend/range):
full table in the JSON (ue7_regime); worst observed regime expectancy drives UF3 stress.

## UE8 UNLOCK PRE-REG (R112) — declared BEFORE the new-evidence evaluation; legs now:
- leg1 p_ruin < 0.01 at heat cap: TRUE in the iid model (model-difference disclosed above);
- leg2 >= 3 clusters each n>=30 forward trades: FALSE (cluster sizes: track_e cluster n=1);
- leg3 max pairwise |rho| < 0.60 over >=90d window: UNTESTABLE (9.01d window).
DECISION: **REFUSE (R112)** — legs 2+3 fail/untestable; prior REFUSE carried; no post-hoc edits.

# RISK SCIENCE (UF1..UF7)
## UF1 per counted track (R units; per-trade conventions disclosed):
VaR95/CVaR95 + VaR99/CVaR99 on trade-R distribution; Sharpe/Sortino per-trade; Calmar on the
R-units run (10k convention). Full numbers in the JSON (uf1_risk). NOTE: n per track is small
(E n=1, G n=9, H34 n=8) — treat as descriptive, not decision-grade; disclosed verbatim.

## UF2 BLACK-SWAN stress (2008/2020-style, 2000 reps): loss tails amplified (80% adverse months,
gamma fat left tail): median max-DD 20-25% band, p95 > 30% — kill-switch would fire inside the
p95 path; disclosed (exact numbers in JSON uf_stress).

## UF3 REGIME-SHIFT stress: all tracks set to the WORST observed regime expectancy for 60 trades
=> portfolio return deeply negative in R units (number in JSON); conclusion: regime shift is the
dominant risk to the current counted set (honest).

## UF4 CORR-BREAK stress (all pairwise -> 1.0): portfolio sigma ratio = sum(vols)/sqrt(sum(vol^2))
= 2.2x => diversification benefit at corr=+1 is LOST 2.2x (number in JSON).

## UF5 RISK BUDGET: n-share and VaR95-share per track (JSON uf5_risk_budget); K carries the
largest VaR share despite retirement of K-001 (K-002 alive n=8).

## UF6 TAIL-HEDGE: options unavailable on MT5 demo symbol set => vol-targeting is the implementable
proxy (clamped 0.5x-1.5x; UC3 module); disclosed honestly.

## UF7 DD-CONTROL (LOCKED + tests): de-risk 50% at DD>=10%; pause entries at DD>=12.5%; resume
only below 8% (full hysteresis from PAUSED — no partial resume); constants pinned by test.

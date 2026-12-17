# Pre-registration — Z3 (v34): OPERATIONAL PORTFOLIO RULE over gated candidates

Status: PRE-REGISTERED BEFORE EVALUATION (R10/R13). Candidates = ONLY gate-passed tracks
with pinned params as of 2026-12-18: G-pooled (XAU+XAG meta-label, v32 gate), K1 (short
XAUUSD), K3 (long XAUUSD), H34 (divergence XAGUSD regime rule). N=4 candidates disclosed.

## Aggregate gate (ALL required; NO bar relaxation)

1. agg PF (pooled chronological OOS filtered trades, rung 0.10% sizing) >= 1.5
2. agg max DD <= 15%
3. corr-adj DSR >= 0.95 (Bailey/López de Prado deflated Sharpe; N=4 trials, daily
   aggregated returns, skew/kurtosis-adjusted; approximation disclosed in artifact)
4. pairwise daily-return correlation matrix reported; no candidate pair rho > 0.9
   (if any, one of the pair is dropped by lower OOS PF before aggregation — disclosed)
5. ruin check at rung ladder (0.10/0.16/0.25%): joint day-block bootstrap (20000 paths,
   whole-UTC-day blocks to preserve cross-candidate correlation, REAL per-candidate R
   distributions incl. tails) — P(max DD >= 15%) < 1% AND P(equity <= 90% start) < 1%
   at the CHOSEN rung; ruin budget allocation = equal-risk w_i = 1/4 baseline, and
   inverse-DD alternative reported; NO exit change (R15).

## Interpretation discipline

- PASS => portfolio rule pre-registered as the OPERATIONAL allocation rule for any future
  DEMO/LIVE sizing — it does NOT unlock demo/live (R25/R26: CONNECT MT5/owner words only)
  and does NOT relax per-candidate promotion gates (FULL B6 + C3 PBO + R14 unchanged).
- FAIL => recorded verbatim; per-candidate accrual continues; no portfolio pre-reg.

## Artifact

data/battery/v34_z3_portfolio.json (+ checkpoint docs/bridge/v34_checkpoints/02_Z3_portfolio.md).

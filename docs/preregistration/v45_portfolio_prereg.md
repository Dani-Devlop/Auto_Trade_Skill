# v45.1 GB4 — PORTFOLIO PRE-REGISTRATION (correlation-aware allocation + ruin budget)

Owner word (verbatim, message 2026-12-19): "AUTHORIZE PORTFOLIO".
Status: PRE-REGISTERED BUILD-ONLY (R53). Weights are NOT applied anywhere:
pass-set=0; no demo/live execution is authorized; the sizing namespace of the
forward evidence pipeline is untouched (R10/R16).

## Universe (what may ever enter a portfolio)

1. CONFIRMED cells — passed the pre-registered n>=30 verdict gate + FULL B6 bar
   + C3 PBO-aware gate (promotion, R25, owner word required).
2. Owner-authorized demo cells — only after CONNECT MT5 with pass-set>0.
3. Shadow tracks (GB1 engine) — shadow-namespace sizing only.

Nothing else (research Track C, mining variants, retired/frozen tracks) is
portfolio-eligible. The historical 8,125,655 replays are never an input
(never_summed).

## Allocation rule (fixed now, computed at activation)

- Per-trade risk: demo/shadow 0.25% equity (GB2 plan); live 0.10% rung
  (pre-registered ladder). The portfolio layer never raises per-trade risk.
- Heat cap (sum of concurrent per-trade risks): demo/shadow 3.0% of equity;
  live 1.0%.
- Equal-risk base: each included track gets heat_i = HEAT_CAP / N_clusters
  (below), split equally across tracks inside a cluster.
- Correlation clusters: pairwise Pearson rho of DAILY-aggregated net-R between
  tracks (per-trade series from data/forward/trades/*.npz aggregated by entry
  UTC day; requires >= 20 overlapping days, else rho := 0 with disclosure).
  Tracks with |rho| >= 0.50 share a cluster. This prevents correlated
  instruments/edges stacking to the full heat.
- Concentration caps (unchanged): max 3 concurrent symbols, max 7 entries per
  UTC day, loss-pause 3, kill DD 15% (executor LIMITS; GB2 limits doc).

## Ruin budget (pre-declared)

- Portfolio kill: 15.0% drawdown from peak equity — wired via the GB2
  kill-switch (SHADOW_DD trigger for the shadow namespace; FWD_DD for counted
  cells at n>=30; MANUAL KILL file always available).
- Pre-declared acceptance test at activation: bootstrap the pooled DAILY
  portfolio R series (1000 resamples, seed = activation UTC date YYYYMMDD),
  compute P(portfolio DD >= 15%) at the chosen heat; require < 1%. If violated,
  halve the heat (3.0% -> 1.5% -> 0.75%) until satisfied or the 0.5% floor; if
  the floor still violates, the portfolio DOES NOT GO LIVE (escalate to owner).

## Computation artifact

`scripts/v45_portfolio_correlation.py` (committed, deterministic):
reads data/forward/trades/*.npz + shadow journal, builds daily R per track,
computes the rho matrix + clusters + weights + ruin bootstrap, writes
data/forward/portfolio_v45.json. Runs at activation; re-runs are idempotent
and recomputed (never mutated). Sandbox tests use synthetic series.

## Honest limitation (disclosed)

The committed repo currently holds only 15 per-trade npz ledgers (n = 1-11
trades each; full ledgers are device-side per v39.1 AF4). Therefore NO
correlation table or weights are claimed in this prereg — the matrix is
computed at activation from the full ledgers. Nothing here can be inflated
(R54).

## Constants

| Constant | Value |
| --- | --- |
| HEAT_CAP_DEMO | 0.03 |
| HEAT_CAP_LIVE | 0.01 |
| CLUSTER_RHO | 0.50 |
| MIN_OVERLAP_DAYS | 20 |
| RUIN_DD | 0.15 |
| RUIN_P_MAX | 0.01 |
| HEAT_FLOOR | 0.005 |
| BOOTSTRAP_N | 1000 |

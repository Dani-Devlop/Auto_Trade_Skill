# PHASE 3K (v36) MASSIVE — IB3 PORTFOLIO DEEP (cycle-1)

generated_utc: 2026-12-19T11:38:00Z
prereg: docs/preregistration/v36m_portfolio_prereg_ib3.json — **committed BEFORE the run**
(ed52583). Results: data/battery/v36m_ib3_portfolio.json.
Script: scripts/v36m_portfolio_ib3.py (imports the v36k HB4 machinery verbatim; rc=7
guard kept). **Status: BUILD-ONLY / LOCKED (R53/R58).**

## Honest refuse (stands)

- Device FULL per-trade ledgers remain **PENDING_DEVICE** (device down 24h30m+, zero
  pusher commits since 36fc278; IA1-IA5 a681fdb). Investable universe = EMPTY
  (pass-set=0). Zero investable clusters. The portfolio rule applies only after owner
  word CONNECT MT5 AND pass-set>0. Everything below is DEMONSTRATION-ONLY; accepting a
  cluster does NOT promote its members (R25/R45).

## Universe (pre-declared)

- 123 daily series: 54 v36k-HB4 pools rebuilt deterministically (38 HB1 configs + 15
  forward ledgers + shadow MOCK R52) + **69 IB1 config pools** from the committed
  v36m_ib1_rows.npz row store (86 committed configs; 17 had zero trades -> no daily
  series; CJ keys keep target+k and drop the lead segment — each CJ target is unique
  in the grid so no key collision; derivation disclosed).
- All pools DEMONSTRATION-ONLY. No REAL-DEMO record exists (rc=7 LOCKED).

## Correlation (deep)

- Full-window rho: **4,576 pairs** (2,927 excluded <20-day overlap, verbatim); union-find
  |rho|>=0.50 -> **37 clusters, 13 multi-member** (largest 60 members — the HB1 pullback
  family pools).
- **Rolling 90d (window 90, step 30, nan-aware, <20-obs exclusion): 4,002 pairs with
  >=3 windows; 88 pairs persistent |rho|>=0.5 in >=half their windows.** Top persistent
  pairs are same-family k-variant twins (W2 k12 vs k24: AUDJPY<-AUDUSD 19/19 windows,
  rho 0.91 latest; CADJPY<-USDCAD 19/19; CHFJPY<-USDJPY 19/19) — an overlap artifact of
  sibling configs, honestly labeled as such (diversification across siblings is NOT real).

## Weights + ruin budget (10k MC, upgraded from 1000 — disclosed; chunked 10x1000, one rng)

- Scheme acceptances at heat cap 3% (DEMO, P(DD>=15%)<1% halving to 0.5% floor):
  **11 / 65** — equal_risk 3/13, quarter_Kelly 2/13, risk_parity 4/13, mean_variance
  1/13, cvar95_optimal 1/13.
- Mega cluster (60 members): only quarter_Kelly + risk_parity accept; equal_risk /
  mean_variance / cvar95_optimal hit the floor (spreading heat over 60 highly correlated
  members explodes DD) — a live demonstration of why the ruin gate, not intuition,
  decides.
- Example accepted (verbatim): V2CFG m15 pool, quarter_Kelly, heat 0.0075, p_ruin 0.0000,
  CVaR95 -4.613R/day, CVaR99 -7.023R/day, worst day -9.611R.

## CVaR-optimal (NEW)

- Empirical worst-5%-day subgradient, projected gradient, long-only cap 0.5, 2000 iters
  (deterministic). Accepts 1/13 — CVaR-minimizing concentration usually concentrates on
  the least-bad members and still fails the 15% DD budget on correlated pools. Method +
  weights committed per cluster.

## Honesty block

- rc=7 guard kept (script exits 7 if ATS_ALLOW_REAL_ORDERS set). No REAL-DEMO claims;
  labels carried; forward ledgers keep v45 not-liveable verdicts (never overridden);
  counters untouched (EXACT 8,125,655 / fwd_demo=0, never summed); no orders (R1);
  no promotion (R25); no bar movement (R10).

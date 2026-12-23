# WG ADVANCED PORTFOLIO + RISK — v49.1 cycle-1 (owner words: PORTFOLIO/RISK, CAPITAL SAFETY)
Sandbox-side (R101). AJ/AK EXCLUDED n=0 (R114 verbatim — join at next refresh).

## WG1 LEDGERS+CORR+CLUSTER
- 29 npz ledgers; 15 active n>=5; 13 UNIQUE series (twin signature dedup);
  max|rho| 1.0000 — PERFECT-RHO PAIRS DISCLOSED: (V10-019282, V10-019283) and
  (V10-019305, V10-019306) = registry twin copies (same family/symbol/params);
  5 clusters at 0.60 threshold (v48: 3) — fresh-trades measurement change,
  thresholds UNCHANGED (no post-hoc edits).

## WG2 METHODS (all MODEL constructions on tiny ledgers — machinery, NOT alpha, R52)
- equal / inv-vol / HRP (recursive bisection) / BL-heuristic-tilt (tau 0.25,
  no market equilibrium available — disclosed) / robust-MV shrunk (stable this
  cycle) / CVaR-greedy / regime-switching invvol (XAU d1 EMA20 slope states) /
  turnover-aware (lambda 0.1 penalty). port_mu_R: equal 0.0618, HRP 0.243.

## WG3 RUIN (fat-tail Student-t(3), 10k MC, common-factor 0.6, HEAT 25R, 200 slots)
- p_ruin(t3, corr) = 0.0000; iid 0.0000; VaR99 -3.63R; ES/CVaR99 -4.32R;
  time-under-water mean 0.90 (tiny-n ledgers: long flat/losing stretches
  expected); equity-path percentiles (500 paths) p10/p50/p90 committed.
- MODEL-BOUND disclosure: not numerically comparable to v48 parameterization.

## WG4 R112 UNLOCK LEGS — REFUSE stands (no post-hoc edits)
- leg1 p_ruin<0.01 PASS (0.0 measured); leg2 unique>=8 & clusters>=4 PASS
  (13/5); leg3 max|rho|<0.60 FAIL (1.0 — registry twins) => REFUSE.
- REFUSE is INSENSITIVE-honest: even with legs 1-2 passing, leg3 blocks until
  twin-class cells are retired or diversify.

## WG5 STRESS (path-aligned)
- black-swan (10 consecutive -1R slots at sum-of-weights): max DD 11.12R vs
  HEAT 25R (survives ONE event; TWO events = 22.24R; THREE = breach -> kill).
- regime-shift (wins x0.3 from midpoint): DD 1.36R. corr-break (factor 0.9):
  port vol 0.953R.

## WG6 DD-CONTROL + TAIL-HEDGE + VOL-TARGET
- vol-target scale 0.5 (fires only at rung2+); tail-hedge budget 5% RESERVED
  (no hedge instrument wired — disclosed); heat cap 25R; per-cell risk 1%.

## WG7 CAPITAL PLAN (R131, LOCKED)
- demo equity 3000 USD; risk/trade 1%; heat cap 25R = ruin boundary (breach =>
  kill-switch, R137); allocation equal-weight across ACTIVE bound cells only;
  USD sizing ONLY after TINY-SIZE-ACK + CONNECT LIVE (locked).

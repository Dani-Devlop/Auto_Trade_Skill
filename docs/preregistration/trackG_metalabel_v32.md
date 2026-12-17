# PRE-REGISTRATION — Track G: META-LABEL + TRIPLE-BARRIER (v32.1 H3, owner word REHYDRATE H3)

Registered 2026-12-17 BEFORE any n>=30 evaluation. R10: no retroactive edits.

- **Base entries**: family `pullback_ma__p1__be1r_t__long` (registry params, UNCHANGED) on
  XAUUSD m15 + XAGUSD m15 (histdata 2024-2025 stores). Base session=all (ungated research base;
  the registered A-cells keep their own session gates — Track G is a NEW filter layer, not an
  edit of A).
- **Labels (family-native triple-barrier)**: y=1 iff the base trade's net R > 0. The be1r_t
  exit family IS the triple-barrier (stop -1R nominal, target/time barriers engine-defined);
  labels are realized outcomes, no re-labeling.
- **Features (pre-registered, 5)**: (f1) m15 ADX14 regime bucket (1 trend>=25 / 2 range<20 / 0
  mixed, engine convention), (f2) session bucket (Asia/London/NY/late, engine convention),
  (f3) ATR14/ATR100 ratio at entry bar, (f4) h1 EMA50 slope sign at entry ts (HTF trend),
  (f5) RSI14 bucket floor((RSI-30)/20) clipped [0,3].
- **Model**: logistic regression (IRLS, L2 1e-3), purged 5-fold CV on contiguous time blocks
  (purge = 64 entries time-margin >= max hold), features z-scored on train folds only.
- **Filter threshold theta**: grid {0.45, 0.50, 0.55}, selected on TRAIN folds only by max
  filtered train expR (mechanical, no OOS peeking). OOS = last 25% (battery convention).
- **GATE (all required, then BH-FDR alpha=0.05 across the 2 symbol tests)**:
  filtered OOS PF >= 1.2x unfiltered OOS PF AND filtered OOS PF >= 1.5 AND filtered OOS
  n >= 100 (pooled) AND cost2x PF>=1.5 & expR>0 AND shift1 expR>0 AND shuffle-attribution
  (shuffle pf < base pf AND shuffle expR < 0.5x base expR, seed 1234) AND P(DD<=15%) rung 0.10.
- **Enqueue**: only on PASS -> Track G cells = filtered variants (same family, theta + model
  version pinned in executor spec), own forward_start = first executor cycle after the refresh
  carrying TRACK_G_IDS (lesson-26 mechanical bound). BH-FDR cap N=2 for this track's tests.
- **No exit change** (R15): filter acts on ENTRY only. PBO-aware C3 gate unchanged.
- Failure => track NOT enqueued; ledger records honest negative verbatim.

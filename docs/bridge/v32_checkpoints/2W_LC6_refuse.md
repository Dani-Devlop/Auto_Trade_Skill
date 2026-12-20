# 2W LC6 — PORTFOLIO PRE-REG DECISION: HONEST REFUSE (RE-AFFIRMED AT 10k MC)

Generated: 2026-12-20. Rule (frozen, R10): portfolio pre-registration requires
p_ruin < 0.01 at heat >= 0.005 (floor). Verdict: **REFUSE** — p_ruin = 0.9096 at
the demo heat cap 0.03 at 10,000-rep MC precision (seed 20261220); no heat on the
halving ladder reaches the rule. The v45 1000-rep ladder re-run agrees
(not_liveable=true).

## Evidence chain (all committed)

- LC1 ledgers: 15 device-published npz ledgers, 152 trades total (n=1..51).
  FULL device ledgers UNAVAILABLE (device dark since 2026-12-18T10:42Z; owner
  ROTATE/REBUILD pending — R71 never faked). The frozen 530-pool HISTORICAL
  ledger is NOT a valid universe input per the frozen prereg verbatim (3M IC1
  precedent); research-only.
- LC2 correlation (deterministic re-run, v45 rule verbatim): 5 tracks, ALL pair
  rho = 0.0 (zero 20-overlap-day coverage — MIN_OVERLAP_DAYS guard).
- LC3 clusters: 5 singleton clusters (no correlation structure estimable).
- LC4 weights (DESCRIPTIVE-ONLY, R53 build-only documents, NO sizing
  authorization): Kelly refuses all pools (no positive-mu daily-R pool with
  n>=10 block; per IE4 CI rule), inverse-vol and max-Sharpe fall back to equal
  weight on degenerate covariance (cond > 1e10) — disclosed verbatim in
  data/forward/reports/v321_lc_portfolio.json.
- LC5 ruin bootstrap 10k MC: p_ruin 0.9096 at heat 0.03; ladder 0.03 -> 0.00375
  all above the 0.01 rule (full ladder in the JSON artifact). SAME iid-daily-
  resample semantics as the frozen v45 rule, verbatim; the 10k upgrade is a
  precision refinement, NOT a gate re-shop — the verdict is refuse at any precision.

## Why this is the CORRECT answer, not a failure

The ruin gate exists to prevent sizing a portfolio on insufficient evidence.
5 singleton clusters with zero overlap days and 152 thin trades cannot support
p_ruin < 0.01 under ANY honest estimator. A pass here would BE the fabrication
the honesty contract forbids.

## Unlock conditions (mechanical, no owner decision needed)

1. FULL device per-trade ledgers (owner ROTATE/REBUILD + GitHub sync).
2. Sustained accrual through the 20-overlap-day rule.
3. pass-set > 0 universe (owner CONNECT MT5 word) — structurally empty today.

Until then: no portfolio sizing, no demo activation change, counters untouched.

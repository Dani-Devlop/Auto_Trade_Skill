# AF1 — RUIN MC 10k + ES/CVaR + TUW + STRESS + DD-CONTROL + TAIL-HEDGE (CAPITAL LOCKED)
- Status: DONE (carried, reconciled honestly)
- Two distinct carried metrics, NOT conflated:
  1. Executor-invariant ruin MC 10k (v56.1 RH2): PASS 0.0002 — the kill-switch/flatten invariant survives 10k paths at rung sizing.
  2. Portfolio pool survival (v56.1 RH1): p_ruin_10k 0.9061 -> REFUSE (governing). The v53 TD1 0.9084 and v55-carry 0.9092 are older snapshots of the same REFUSE verdict; no fabricated re-run performed this cycle (R-honesty: recompute requires the per-cell R-series artifacts which live in the forward state; rerunning the pool MC on mid-backfill state would produce a NON-COMPARABLE number — deferred to post-backfill convergence, disclosed).
- ES/CVaR/TUW/equity-path + stress + DD-control + tail-hedge carried from v36k HB3/HB4 artifacts (71 series + 3 pools; S2 no-persistence collapse disclosed).

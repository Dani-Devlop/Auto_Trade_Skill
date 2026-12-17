# v35.1 (2Z.1) — AB5 CAPITAL ALLOCATION OPTIMIZATION (results)

- generated_utc: 2026-12-17T21:13Z. Artifact: data/battery/v35_ab5_allocation.json.
- Candidates: Z3 kept-4 (G_pooled_XAU, G_pooled_XAG, K1_short_XAU, H34_regdiv_XAG; K3 dropped
  by the pre-registered rho rule). Streams: engine-exact pinned-model OOS daily R, 156 common
  UTC days. Default rung 0.10% unchanged.

## Frozen procedure (in-script, deterministic, seeded)

- Objective: daily Sharpe of weighted day-sum R. Constraints: w>=0, sum=1, w<=0.45 cap,
  chronological pooled DD@0.10% <= 15%, day-block bootstrap ruin (20k paths, seed 20261218):
  P(DD>=15%)<1% AND P(eq<=90%)<1%. Search: 633-combo grid (step 0.05) -> all 633 feasible on
  chronological DD; ruin MC on top-50 by Sharpe -> all 50 pass.

## Allocation table (Sharpe-max, PROPOSAL — unlocks nothing, R25)

| Candidate | Weight | Candidate DD@0.10% | Note |
| --- | --- | --- | --- |
| G_pooled_XAU | 0.25 | 5.73% | core long meta |
| G_pooled_XAG | 0.20 | 9.04% | core long meta |
| K1_short_XAU | 0.10 | 10.55% | bear-side diversifier, lowest weight |
| H34_regdiv_XAG | 0.45 | 1.02% | cap-bound (0.45); lowest DD |

- Portfolio: daily Sharpe 0.3915 ; chronological DD 1.63% ; ruin MC P(DD>=15)=0.0,
  P(eq<=90)=0.0, mdd_p50 1.49% ; day-level VaR95 -4.34R / CVaR95 -6.01R / CVaR99 -7.53R.

## Baseline comparison (honest)

| Allocation | Weights | Daily Sharpe | Chrono DD | Ruin |
| --- | --- | --- | --- | --- |
| equal-risk | 0.25 x4 | 0.3685 | 1.91% | 0.0 / 0.0 |
| inverse-DD (Z3) | 0.128/0.081/0.070/0.721 | 0.3914 | 0.83% | 0.0 / 0.0 |
| Sharpe-max (this) | 0.25/0.20/0.10/0.45 | 0.3915 | 1.63% | 0.0 / 0.0 |

- VERBATIM: the Sharpe-max optimum is statistically INDISTINGUISHABLE from the existing Z3
  inverse-DD baseline (+0.0001 daily Sharpe). No allocation change is recommended on this
  evidence alone; the allocation table is an input to the AB9 dossier pipeline, NOT a
  deployment instruction. Pairwise rho stays low (max kept rho 0.147) in all allocations.

## Caveats (disclosed)

- H34 historical n=75 (small); its 0.45 weight is cap-bound and rests on the smallest sample.
- G/K/A/B/E forward cells are n<30 — all streams are battery bar-OOS historical; forward
  accrual may diverge; forward NEVER summed with this evidence (standing rule).
- Single-sample optimization: no train/test split of the allocation weights themselves; the
  optimizer output is in-sample by construction — hence baselines reported side-by-side and
  no change proposed without forward confirmation.

## Scope

- Descriptive/proposal only. Default rung 0.10% unchanged; risk framework unchanged (R16);
  PASS SET=0; no orders; no promotion.

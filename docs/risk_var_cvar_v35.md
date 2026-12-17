# RISK FRAMEWORK EXTENSION — VaR / CVaR from REAL tails (v35.1, 2Z.1 AB3)

- generated_utc: 2026-12-17T21:16Z (CORRECTED E SET — see docs/bridge/v35_checkpoints/01_AB1_walkforward.md
  correction; v25-era forward Track E cells are authoritative). This file EXTENDS
  docs/risk_framework_v34.md (v34 doc UNTOUCHED, ops locked R16). Source artifact:
  data/battery/v35_ab3_var.json.
- Method: empirical per-trade R quantiles on battery bar-OOS distributions, engine-exact
  rebuilds of the SAME 24 counted cells as AB1/AB2 (rungs, costs = v10 CostEngine).
- Disclosure: forward n<30 on every counted cell => battery tails are the ONLY real tails
  today; forward tails accrue under AB6 and are NEVER summed with these.
- Reproduction: rebuilt 017853 tail p5 -4.89 / worst -10.238 matches D1 exit-engine artifact
  verbatim (variants/base); rebuilt 017850 p5 -6.843 / worst -16.6 matches variants/base too.

## Track-pool tails (R units; R = risk unit at chosen rung)

| Track pool | n | VaR95 | CVaR95 | VaR99 | CVaR99 | worst | ex-kurt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A (3 cells) | 334 | -5.91 | -9.53 | -11.57 | -14.03 | -16.60 | 3.84 |
| B (10 cells) | 505 | -1.18 | -1.32 | -1.45 | -1.52 | -1.62 | -1.75 |
| E (5 cells) | 632 | -1.05 | -1.73 | -2.23 | -3.71 | -6.08 | -0.10 |
| G (2 cells) | 976 | -4.47 | -7.74 | -9.50 | -13.17 | -17.85 | 2.95 |
| K (2 cells) | 1615 | -4.73 | -7.32 | -9.00 | -11.95 | -20.38 | 3.79 |
| H34 (1 cell) | 75 | -1.41 | -3.49 | -4.32 | -5.00 | -5.00 | 8.55 |
| kept-4 portfolio (concat) | 1595 | -4.62 | -7.66 | -9.72 | -12.76 | -17.85 | — |

Cell highlights (worst R): A-017850 -16.6 ; A-017853 -10.24 ; E-002209 -6.08 ;
G-002 -17.85 ; K-001 -20.38 ; H34 -5.00. Corrected-E tails are ~1R-ish (R3/mm hard exits on
4/5 cells; only the be1r_t cell 002209 shows the multi-R tail, worst -6.08). be1r_t "1R-stop"
intuition does NOT hold in the tail for be1r_t cells: hold-time drift and gap bars produce
multi-R losers (D1 root-cause resolution, verbatim).

## Sizing-ladder stress shorthand (DESCRIPTIVE, not the ruin gate)

Per-trade tail loss in % equity = rung x |CVaR|. 5-loss cluster = 5 x rung x |CVaR95|:

| Track | CVaR95 (R) | 0.10% rung: per-trade / 5-cluster | 0.16% | 0.25% |
| --- | --- | --- | --- | --- |
| A | -9.53 | 0.95% / 4.77% | 1.53% / 7.63% | 2.38% / 11.92% |
| B | -1.32 | 0.13% / 0.66% | 0.21% / 1.06% | 0.33% / 1.66% |
| E | -1.73 | 0.09% / 0.87% | 0.14% / 1.39% | 0.22% / 2.17% |
| G | -7.74 | 0.77% / 3.87% | 1.24% / 6.19% | 1.94% / 9.68% |
| K | -7.32 | 0.73% / 3.66% | 1.17% / 5.86% | 1.83% / 9.15% |
| H34 | -3.49 | 0.35% / 1.75% | 0.56% / 2.79% | 0.87% / 4.36% |
| kept-4 | -7.66 | 0.77% / 3.83% | 1.23% / 6.13% | 1.92% / 9.57% |

Pre-declared shorthand rule output ("5-loss cluster <= 1% equity"): B and E pass at 0.10%
rung. This is a STRESS SHORTHAND, not the ruin gate — it assumes five consecutive
CVaR95-level losses and no recovery drift, which is far more pessimistic than the
probability-based gate below. Recorded verbatim; NOT a new bar, NOT a gate change (R10/R24).

## AUTHORITATIVE ruin gate (UNCHANGED from v34.1 Z3/Z7)

- Day-block bootstrap on REAL per-cell tails, 20k paths: ruin<1% = P(DD>=15%)<1% AND
  P(eq<=90%)<1% at the chosen rung. Z3 artifact (v34_z3_portfolio.json, gate PASS): equal-risk
  and inverse-DD at 0.10%/0.16% all P(DD>=15%)=0.0, P(eq<=90%)=0.0; at 0.25% equal-risk
  P(DD>=15%)=0.01 (borderline), inverse-DD 0.0.
- Sizing decision procedure stays: rung ladder from risk_framework_v34 (0.10 default, 0.16/0.25
  only with Z7 pack pass + owner words); VaR/CVaR table above is INPUT to that procedure,
  not a replacement.
- Daily 1% halt, weekly 3%, campaign DD 15%, kill-switch: UNCHANGED (v34 doc).

## D1 real-tail anchors (verbatim from v28_d1_exit_engine.json)

- V10-017853 variants/base: p5 -4.89, worst -10.238 (n=187) — be_sl variant p5 -1.064.
- V10-017850 variants/base: p5 -6.843, worst -16.6 (n=121).
- Implication: tail sizing must use the BASE exit tails (live tracks use base exits);
  be/cap variants are exit-ENGINE research only (R15: no exit change; tail handled via
  SIZING/ruin).

## Integration summary

1. VaR/CVaR tables above -> per-track input column of the Z7 readiness pack (AB8/AB9).
2. kept-4 portfolio tail (CVaR95 -7.66R) -> AB5 allocation constraint set.
3. Forward tails: when any cell crosses n>=30, its forward npz tail REPLACES the battery
   tail in the Z7 pack evaluation (AB8 auto-fire; battery tail retained as prior).

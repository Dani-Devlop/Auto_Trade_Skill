# v40 BA7 — COST FRONTIER (checkpoint)

- Artifact `data/battery/v40_ba7_cost_frontier.json`; script `scripts/v40_ba7_cost.py`. Method: engine-exact rerow_cost at multipliers {1,1.5,2,3,5,8} on R36 per-trade ledgers; break-even multiplier m* = max m with expR>0.

## Slippage sensitivity (expR in R at 1x / 2x / 8x engine costs; break-even multiplier)
| candidate | track | n | exp@1x | exp@2x | exp@8x | m* |
|---|---|---|---|---|---|---|
| V10-017853 | A | 11 | -1.960 | -2.002 | -2.083 | 0.0 |
| V10-024378 | E | 5 | -0.708 | -0.736 | -0.794 | 0.0 |
| TRACKF-003 | F | 2 | -1.457 | -1.527 | -1.664 | 0.0 |
| TRACKF-005 | F | 2 | -0.277 | -0.315 | -0.389 | 0.0 |
| TRACKK-001 | K | 1 | +4.880 | +4.822 | +4.610 | >8 |
| TRACKH34-001 | H34 | 2 | -2.533 | -2.663 | -2.917 | 0.0 |
| C-research cells (9) | C | 1..51 | mixed | | | 3 cells >8, 6 cells 0.0 |

## Headline (honest)
**Costs are NOT the binding constraint for any counted track today.** Every negative forward cell stays negative even at 1x engine costs, and 8x costs move expR by only ~0.02-0.4R. The cost frontier is non-binding; **the frontier is expectancy itself** (consistent with BA5: negative observed effects never confirm regardless of cost). The only positive cells are K-001 (n=1) and three C-research cells (n<=9) — all far below any verdict gate.

## Cost-robustness rank
1. TRACKK-001 (m*>8, n=1 — not evidence)
2. V10-022775, V10-022785 (C-research, n=2-9, m*>8)
3. everything else: m*=0 (already negative at engine costs)

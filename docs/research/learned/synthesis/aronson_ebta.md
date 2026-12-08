# Synthesis: Evidence-Based Technical Analysis (Aronson)

Source: committed distillation (chunks 1-3, PDF p.1-528 = 100% accounting, 465 actionable). Native frame: scientific method applied to TA signal validation.

## Book thesis (own words)
Subjective TA is untestable (worse than wrong); objective TA dies from bad inference. A rule maps series -> binary positions; raw returns conflate skill with position bias and market trend, so detrend, fill at next open, and benchmark against a zero-skill rule's expected return. Falsification only: a profitable backtest is affirming-the-consequent; test H0 (no edge) with permutation/bootstrap at p<=0.05. Data-mining bias inflates best-of-N; the S&P 500 case (6,402 rules) shows the "best" rule is luck once mining-aware statistics (WRC/MCP) are applied. Behavioral finance gives real nonrandomness candidates; profits decompose into risk-transfer/liquidity/complexity premiums.

## Doctrine mapping (S5)
### Validation
- [10-176] Objectivity gate: programmability -> detrended log returns -> next-open fills -> bias-matched zero-skill benchmark (checklist)
- [177-352] H0 test: zero-center + resample/permute 5,000x -> p = tail fraction (process)
- [177-352] Mining bias magnitude: +8.5% best-of-2 -> +48% best-of-400 at 24mo; ~600+ observations collapses it (parameter)
- [353-528] WRC + Monte Carlo permutation + joint CIs; three-segment walk-forward (process)
- [353-528] Type-I error (trading a worthless rule) is the graver mistake (principle)
### Psychology
- [10-176] Knowledge = falsified-and-surviving claims; experts specify targets, machines synthesize (principle)
### Entry
- [353-528] Complexity search: inner-loop params on training, outer-loop complexity on testing, untouched validation set (process)

## Playbook candidates
- AE-PERM-TEST [177-352]: Monte Carlo permutation test as promotion gate (p<=0.05)
- AE-MINING-NULL [177-352]: best-of-N sampling distribution as the null for grid searches
- AE-WALKFORWARD-3 [353-528]: three-segment walk-forward validation standard
- AE-DETREND-BENCH [10-176]: detrended next-open returns vs zero-skill benchmark for every card

## Open questions
- Wire permutation p-value + mining-aware null into promotion gate ordering with DSR/PBO.
# Synthesis: New Trading Systems and Methods (Kaufman)

Source: committed distillation (chunks 1-8, PDF p.1-1208 = 100% accounting, 1117 actionable). Native frame: encyclopedia of classical + adaptive system design with testing/risk doctrine.

## Book thesis (own words)
Robustness beats tuning: a system must survive across bull/bear/sideways spans and multiple markets; testing validates, it does not discover. Trend systems profit together iff a trend exists (breakouts carry entry-to-reversal risk, MAs conserve capital); oscillators fade extremes; volatility, noise (efficiency ratio >0.15 = trend regime) and market character decide which method fits. Risk control is layered (per-trade <=5%, shock audits, 3x maxDD capital, risk-of-ruin math); allocation uses GASP (genetic AROR/semi-variance of drawdowns) because mean-variance fails on intermittent trading returns.

## Doctrine mapping (S5)
### Entry
- [ch5-7] Thrust (2-of-4 + next-day thrust), Nofri congestion fade (~75%), DeMark Sequential 9/13, Donchian N-day breakouts (adaptive N by vol ratio), regression slope + R^2 > 0.13 (setup)
- [ch11] CCI +/-100 with N < 1/4 cycle; Hurst phased-MA cycle timing (setup)
- [ch16] COT: commercials > 80 + 4wk-low buy, exit ~40 (setup)
- [ch15-16] Gap fade 1-1.25% opens to close, never > 2%; ORB/NR4 + inside-day filters; Momentum Pinball RSI(3) (setup)
### Exit
- [ch9] Divergence exit: cover when momentum exceeds prior peak or hits neutral (rule)
- [ch19] Elder Triple Screen: weekly tide -> daily dip -> hourly stop, 50%-profit trail (process)
### Sizing
- [ch22-23] Per-trade risk <= 5% with MAE stops; run-based sizing with/against trend; optimal f/Kelly with never-average-down (checklist)
### Risk
- [ch21] Shock audits: price shocks inflate tested profits 50%+; remove shock runs and re-check (rule)
- [ch23] Risk-of-ruin R = ((1-P)/P)^(MaxRisk/A); 3x maxDD capital; 60% reserves (parameter)
### Validation
- [ch21] Walk-forward + GA shortlist; pick from broad stable zones; average - 1 sigma > 0 (checklist)
- [ch21] Fewest params, most data, spike smoothing, step-forward OOS (checklist)
- [ch20] KAMA/ER adaptation: ER-scaled EMA 2-30, band + exit at ER peaks (process)
### Psychology
- [ch1] Trading validates character; systems exist to override instinct (principle)

## Playbook candidates
- KS-DONCHIAN-ADAPT [ch5]: N-day breakout with vol-adaptive N
- KS-OSC-FADE [ch8-9]: RSI/stoch extreme fade with vol-scaled stops, exit at zero
- KS-DIVERGENCE [ch9]: momentum-divergence reversal with peak-failure exits
- KS-KAMA-ER [ch17-18]: efficiency-ratio adaptive EMA regime switch
- KS-TRIPLE-SCREEN [ch19]: multi-timeframe tide/setup/trigger filter
- KS-KURTOSIS-SKEW [ch18]: trend when kurtosis<0, fade when kurtosis>0
- KS-SHOCK-AUDIT [ch21]: shock-run removal revalidation gate
- KS-GASP-ALLOC [ch24]: genetic AROR/semi-DD allocation for strategy book

## Open questions
- Map Kaufman's 2-D parameter maps onto our grid-search trial logging (DSR N estimation).
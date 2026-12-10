# Synthesis: Time Series Momentum (Moskowitz, Ooi & Pedersen)

Source: committed distillation (chunk 1, p.1-23 = 100% accounting, 23 actionable). Native frame: diversified futures/forwards portfolio, monthly rebalance.

## Book thesis (own words)
Each asset's own past 12-month excess return predicts its next-month return across 58 liquid futures/forwards (1965-2009): time-series momentum is universal, distinct from (and explains) cross-sectional momentum, and behaves like a straddle - long vol of trends, bleeding at inflections. Returns trace to under-reaction + delayed over-reaction; only information shocks reverse, roll-yield shocks do not; speculators profit as liquidity providers against hedgers.

## Doctrine mapping (S5)
### Entry
- [1-5] TSMOM signal: sign of past 12-month excess return; long if >0, short if <0 (setup)
- [5-9] Vol targeting 40% ex-ante per position (EWMA 60d of squared daily returns, lagged) (parameter)
### Exit
- [1-9] Monthly rebalance re-signs the position; edge dies beyond 12m lookback/hold (rule)
### Sizing
- [5-9] Equal-weight across instruments after vol scaling -> portfolio ~12% vol (process)
### Risk
- [9-14] Crash profile: profits in extreme up/down years (1932, 2008), loses at reversals (analysis)
- [13] Currencies reverse at 24-48m horizons - do not extend (exception)
### Validation
- [4-7] 58/58 contracts positive Sharpe, 52 significant; robust to TED/VIX/sentiment (checklist)
- [10-12] TSMOM alphas ~0 for XSMOM/UMD/managed futures -> it is the common factor (analysis)

## Playbook candidates
- MT-TSMOM-12-1 [1-9]: 12m-lookback/1m-hold, 40% vol target, equal-weight diversified, monthly
- MT-HORIZON-CAP [11-13]: hard 12m horizon cap; skip currencies past 12m (reversal zone)

## Open questions
- M1-H1 FX/crypto adaptation: TSMOM evidence is daily+; our matrix must test intraday scaling honestly.
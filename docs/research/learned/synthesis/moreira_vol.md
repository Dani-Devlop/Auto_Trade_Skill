# Synthesis: Volatility-Managed Portfolios (Moreira & Muir)

Source: committed distillation (chunk 1, p.1-55 = 100% accounting, 50 actionable). Native frame: monthly factor-portfolio scaling policy.

## Book thesis (own words)
Volatility is persistent and forecastable but high vol does NOT proportionally raise expected returns, so scaling exposure by c/sigma^2_t (inverse prior-month realized variance, normalized to buy-and-hold vol) raises alpha across market/momentum/value/profitability/BAB/carry: market alpha 4.86%/yr with beta 0.6. Mechanism: effective risk aversion falls when vol rises; de-risk on impact, re-risk gradually (vol shocks decay fast, expected-return shocks persist).

## Doctrine mapping (S5)
### Sizing
- [5-9] x_t = c / RV_t^2 from past 22 daily returns, monthly rebalance, normalized to buy-and-hold vol (setup)
- [online appx] cheaper variants 1/RV, AR(1) variance, or 1/1.5 leverage cap keep Sharpe ~0.52-0.53 (parameter)
### Risk
- [10-20] Cut ~50% exposure on impact after vol spikes, restore gradually (rule)
- [20-30] Survives 1-14bp costs; break-even 56-161bps (analysis)
### Validation
- [30-45] Alpha robust across factors + subsamples; market vol-timing alpha 4.86%/yr, +25% Sharpe, appraisal ratio 0.33 (analysis)
- [43-50] Common-vol (PC1) scaling works for equity factors, NOT carry (exception)

## Playbook candidates
- MV-VOLTGT-22 [5-9]: monthly 1/RV^2 scaling on any factor sleeve, normalized to target vol
- MV-CAP-1.5 [appx]: cap the scaler at 1/1.5 to bound leverage
- MV-ITM-CALLS [appx]: replace leverage with ITM S&P calls for low-gamma accounts

## Open questions
- Interaction with our DD de-risk ladder (both act on vol - deduplicate).
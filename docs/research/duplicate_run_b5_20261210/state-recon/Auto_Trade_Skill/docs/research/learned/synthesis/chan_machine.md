# Synthesis: Machine Trading (Chan)

Source: committed distillation (chunks 1-2, PDF p.1-267 = 100% accounting, 220 actionable). Native frame: ML/AI strategy research + execution microstructure, retail-quant scale.

## Book thesis (own words)
Same pipeline for backtest and live; data hygiene (survivorship-free, primary exchange, BBO closes) and honest costs before any ML. Prefer Calmar >= 1 over Sharpe; Kelly = tangency = max-Sharpe via F*=C^-1M but halve it for fat tails. Complexity doesn't pay: regularized simple models (bagging/RF) curb overfitting while boosting/deep nets underperform on SPY direction; intraday alpha lives in microstructure (queue priority, dark pools, adverse selection), and execution quality decides whether documented signals survive. Run >=10 live strategies; deleverage dead ones CPPI-style.

## Doctrine mapping (S5)
### Entry
- [92-96] Kalman pairs: hedge ratio as random-walk hidden state; enter when forecast error < -1 forecast std (EWC/EWA) (setup)
- [66-69] Statistical factors: rolling 252d PCA, 5 factors, long/short top/bottom 50 (setup)
- [58-61] Implied-moments multisort: skew->kurt->vol top-30% stacks, monthly, optionable only (setup)
- [76-79] AR(10) FX on 1-min midprices with BIC lag selection (setup)
- [135-173, 175-215] GARCH(1,2) RV sign -> short VXX; VX roll + Kalman hedge XIV/SPY (setup)
- [217-228] Bitcoin MR: Bollinger 60-bar z2; cross-exchange arb net of fees/credit risk (setup)
### Exit
- [76-96] Forecast-std bands symmetric exit; midprice-fill requirement (rule)
### Sizing
- [28-29] Kelly mean/variance, halved for fat tails; backtest at leverage 1 (checklist)
- [30] Prefer Calmar >= 1 over Sharpe (parameter)
### Risk
- [175-215] Options strategies are net short IV/corr; 1.2%-wide spreads make midprice backtests tenuous (analysis)
- [217-228] Exchange credit risk = real P&L term in crypto (exception)
### Validation
- [17] One program for backtest + live to kill implementation mismatch (rule)
- [19] Survivorship-bias-free data + primary-exchange closes mandatory (rule)
- [99-133] CV/bagging curb overfit; normalization mandatory for pooled cross-sections (checklist)
### Microstructure
- [175-241] Intraday edge = latency, queue priority (hide-and-light/ISO), dark pools, adverse-selection control (analysis)
### Operations
- [231-241] >=10 live strategies; CPPI-style deleveraging of dead strategies; own-shop antifragility (process)

## Playbook candidates
- CM-KALMAN-PAIRS [92-96]: Kalman-filter hedge-ratio pairs, 1-forecast-std bands
- CM-PCA-FACTORS [66-69]: rolling PCA statistical factors, daily re-rank
- CM-GARCH-SHORTVOL [175-215]: realized-vol sign filter on short-VXX (cost+regime gates)
- CM-BTC-MR [217-228]: bitcoin Bollinger z2 mean reversion with fee/credit gates
- CM-OFLOW-THRESH [175-241]: aggressor-tag order-flow threshold trades on ES

## Open questions
- Kalman bands adaptation to FX M15-H1 in our matrix; crypto venue credit-risk gate wiring (G-gate).
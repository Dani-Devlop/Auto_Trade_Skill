# Synthesis: The Deflated Sharpe Ratio (Bailey & Lopez de Prado)

Source: committed distillation (chunk 1, p.1-14 = 100% accounting, 13 actionable). Native frame: strategy-selection statistics, not trade signals.

## Book thesis (own words)
A backtest is one experiment in an unrecorded series; the observed Sharpe is the MAX of N correlated trials, inflated by selection bias and non-normality. DSR = PSR evaluated at the expected-max Sharpe SR* of N trials (Euler-Mascheroni + harmonic-variance correction), jointly deflating for multiplicity, skew, and kurtosis. Holdout data cannot fix trial inflation (~20 holdouts at 95% still yield expected false positives); only counting trials honestly does.

## Doctrine mapping (S5)
### Validation
- [1-6] DSR gate: fund only if DSR >= 0.95 with N, V[{SR_n}], T, skew, kurtosis disclosed (rule)
- [4-8] Expected max SR: SR* = sqrt(V)*((1-gamma)*Zinv(1-1/N) + gamma*Zinv(1-1/(N*e))), gamma=0.5772 (parameter)
- [4-10] Trial counting is permanent: budget trials via 1/e secretary rule; counter never rewinds (checklist)
- [6-9] Dependent trials: N_hat = rho_hat + (1-rho_hat)*M; if M>T, reduce dimension first (rule)
- [12-14] Worked rejection: SR 2.5, N=100, T=1250, g3=-3, g4=10 -> DSR 0.9004 < 0.95 (analysis)
### Risk
- [1-3] Overfit strategies maximize OUT-of-sample loss in memory-laden series (principle)

## Playbook candidates
- BD-DSR-GATE [all]: promote a candidate only with DSR>=0.95 at recorded N, V[{SR_n}], T, g3, g4
- BD-TRIAL-LOG [4-10]: permanent trial counter + 1/e secretary stopping rule in our research pipeline
- BD-N-EST [6-9]: correlation-adjusted effective N for clustered trial families

## Open questions
- Mapping N to our own grid searches (what counts as one trial: parameter set? full config?).
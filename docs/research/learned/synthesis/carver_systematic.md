# Synthesis: Systematic Trading (Carver)

Source: committed distillation (chunks 1-2, PDF p.1-326 = 100% accounting, 270 actionable). Native frame: fully systematic multi-asset portfolio, daily data.

## Book thesis (own words)
Human bias (overconfidence, meddling, over-betting) is neutralized only by rules with positive expected value, standardized forecasts (|E|=10, cap +/-20), and behavior-first rule selection; backtest SRs must be shrunk 0.65-0.75 for selection effects. Position risk = vol target x forecast/10 with half-Kelly vol targets (SR 0.5 -> 25%, halved again for negative skew); diversification across instruments (not rules) is the only reliable Sharpe booster; costs impose a speed limit (standardized cost <= SR/3). Weights from handcrafting/bootstrap, never raw Markowitz; IDM <= 2.5 with 0.7-correlation haircut.

## Doctrine mapping (S5)
### Entry
- [chunk1] Rules generate standardized forecasts; buffer zones on position changes (setup)
### Sizing
- [chunk1] position risk = vol target x forecast/10; forecast weights sum 100%; FDM <= 2.5 (process)
- [chunk2] vol scalar = daily cash target / instrument value vol; 10% inertia band; round once (process)
- [chunk2] IDM/FDM = 1/sqrt(W H W'); corr x 0.7 dynamic (parameter)
### Risk
- [chunk1] Half-Kelly vol target from pessimistic SR; halve for negative skew (rule)
- [chunk2] Speed limit: standardized cost = 2C/(16 ICV) <= SR/3 (rule)
### Validation
- [chunk1] Select rules on behavior not performance; pool instruments (per-instrument SR needs 30-45y) (checklist)
- [chunk1] Shrink backtest SR by 0.65-0.75 (parameter)
- [chunk2] Bootstrap 10%-of-history blocks x~100 for weights (process)
### Psychology
- [chunk1] Systematize because humans take profits early / losses late; simple loss-taker rules beat instinct in 27/31 futures (principle)

## Playbook candidates
- CS-FCAP-BUFFER [chunk1]: standardized +/-20 capped forecasts with 10% position buffers
- CS-HALFKELLY-VOLTGT [chunk1]: vol target = half-Kelly of shrunk SR, skew-adjusted
- CS-EWMAC-SET [chunk2]: EWMAC 16/32/64 + carry, weights 21/8/21/50%, FDM 1.31
- CS-IDM-CORR [chunk2]: IDM via correlation-matrix sqrt formula, capped 2.5
- CS-COST-SPEEDLIMIT [chunk2]: standardized-cost speed limit gate on every rule/instrument
- CS-BOOTSTRAP-WEIGHTS [chunk2]: block bootstrap for instrument weights

## Open questions
- Adapt hourly/M15 vol scalars for our intraday matrix; instrument pool for FX/crypto subsets.
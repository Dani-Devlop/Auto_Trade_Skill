---
name: backtest-engine
description: event-driven backtests with full cost model, walk-forward, Monte Carlo, anti-overfit battery, per-rule report cards
---

# backtest-engine

Doctrine §1.2: never trust external performance claims — every rule, setup and
signal source passes its OWN backtest here before use.

```python
import bootstrap
from backtest_engine import BacktestEngine, BandReversionRule, TrendPullbackRule

eng = BacktestEngine(risk_frac=0.01, initial_balance=10000)
res = eng.run(BandReversionRule({"lookback": 20, "band": 0.98}), candles, cost_frac=0.0004)
card = eng.report_card(rule, candles)               # passes_own_backtest verdict
wf = eng.walk_forward(BandReversionRule, grid, candles, folds=3)
mc = eng.monte_carlo(res["trades"])                  # equity path percentiles
bat = eng.anti_overfit_battery(BandReversionRule, {"EURUSD": c1, "GBPUSD": c2}, {"lookback": 20, "band": 0.98})
```

- Fills at next bar open; SL wins intrabar ties (conservative); costs on every
  round trip; MFE/MAE per trade.
- Anti-overfit battery: parameter perturbation ±20%, multi-symbol, sub-period
  stability, min 200 occurrences per rule.
- A rule is trusted only when `passes_own_backtest` is true AND the battery is
  stable — otherwise it stays in "keep_testing" (see learning module).

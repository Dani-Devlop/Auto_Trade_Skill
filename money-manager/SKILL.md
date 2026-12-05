---
name: money-manager
description: priority ranking by cost-adjusted EV, layered bracket plans (best symbol 2-3 layers), fixed-fractional x half-Kelly sizing
---

# money-manager

Runs after the gate engine, before execution.

```python
import bootstrap
from money_manager import MoneyManager

mm = MoneyManager(config)
allocation = mm.allocate(passed_candidates, account, risk_manager=rm, cost_fn=cost_fn)
# allocation["plans"][0]["layers"] -> [{share_pct, prob, entry, sl, tp, risk_amount,
#   notional, margin, ev_after_costs}] — each layer is an independent bracket order.
```

- Ranking metric: EV after costs per $ risked (descending).
- Layer shares policy v1: 3 zones -> 40/35/25, 2 -> 55/45, 1 -> 100; largest at
  the highest-probability zone; minimum 2 layers for the best symbol when
  capital allows.
- Sizing: fixed-fractional base (user %) x half-Kelly scaler clamped [0.5, 2.0],
  never exceeding the user risk lock.
- Tiny accounts: fewer feasible orders beat many infeasible ones; below-min
  notional layers are dropped, not forced.
- Full spec + Example A table: docs/money.md.

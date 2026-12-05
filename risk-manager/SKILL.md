---
name: risk-manager
description: circuit breakers enforced before execution — limits 3/7, consecutive-loss pause, cooldowns, DD de-risk ladder, kill-switch
---

# risk-manager

All checks run BEFORE execution; the gate engine calls `hard_block_reasons()`.

```python
import bootstrap
from risk_manager import RiskManager

rm = RiskManager(config, state_path=Path("trader/risk_state.json"))
rm.hard_block_reasons("EURUSD", risk_amount=30.0, account=account, now=now)
rm.register_close("EURUSD", pnl=-30.0, equity=2970.0, now=now)  # counters+cooldown+DD
rm.engage_kill_switch("manual stop")
```

Defaults: 3 losing trades/day, 7/week, pause after 3 consecutive losses,
cooldown rest-of-day after daily limit and 24h after consecutive losses,
drawdown cap 15% with ladder (halve new size at 9% DD, pause at 15%, resume at
50% until equity > 90% of pre-drawdown peak). AI may tune PF/DD targets within
these guardrails but NEVER cross user locks (risk %, limits, min R:R, leverage
cap, approval requirement).

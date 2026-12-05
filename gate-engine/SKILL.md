---
name: gate-engine
description: 11 gates + G12 source validation + non-overridable hard blocks producing PASS/WAIT/BLOCK with per-gate reasons
---

# gate-engine

Evaluate every candidate (self-built or external) through G1-G11 (+G12 for
external signals) plus the hard-block list before any risk or sizing work.

```python
import bootstrap
from gate_engine import GateEngine, explain
from models import Account

engine = GateEngine(config, risk=risk_manager)      # config from onboarding
decision = engine.evaluate(candidate, account, extra={
    "session_quality": 0.9, "sentiment_score": None,
    "news_blocked": False, "open_symbols": [], "open_risk_amount": 0.0,
    "correlated_symbols": [], "costs": costs.breakdown(),
})
print(explain(decision))
```

- Pass rules: self >= 8/11 (standard), external >= 9/11 AND G12; strictness
  configurable via `gate_strictness` (relaxed 7/8, strict 10/11).
- Hard blocks are NEVER overridden by the AI: daily/weekly limits, cooldown,
  news windows, R:R below user min, cost-infeasibility, risk-cap breach,
  balance below broker minimums, kill-switch, drawdown pause, max concurrent
  trades, turbo gate.
- Ambiguity resolves conservative: missing data fails the gate (recorded).
- Full spec: docs/gates.md.

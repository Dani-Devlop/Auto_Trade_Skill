---
name: execution
description: paper broker (default, hedging+netting, per-layer brackets), MT5 bridge (env credentials, mocked-capable), crypto stub with funding gate
---

# execution

Order tickets are plain-language. Live orders require TYPED user approval
(per-order). Credentials come from local `.env` only (MT5_LOGIN, MT5_PASSWORD,
MT5_SERVER, optional read-only MT5_INVESTOR) — never hardcoded, never logged.

```python
import bootstrap
from models import Account
from paper_broker import PaperBroker
from mt5_bridge import MT5Bridge
from exchange_adapter import ExchangeAdapterStub

acct = Account(balance=5.0, broker_min_notional=1.40, margin_mode="hedging")
broker = PaperBroker(acct)
trades = broker.place_bracket("EURUSD", "long", layers=[
    {"entry": 100.0, "sl": 99.5, "tp": 102.5, "notional": 4.0},
    {"entry": 100.2, "sl": 99.6, "tp": 103.2, "notional": 2.92},
], meta="gates 9/11 PASS")
closed = broker.on_price("EURUSD", price=99.4)   # SL priority, MFE/MAE tracked

bridge = MT5Bridge()            # available() False on Linux -> paper broker
stub = ExchangeAdapterStub("BTCUSDT")   # crypto phase-2 stub, funding gate ready
```

- Hedging mode: independent positions per bracket; Netting: symbol-level net.
- Partial fills: pass `fill_fracs`; `retry_unfilled()` retries explicitly.
- Rejections: below broker min notional or insufficient margin — logged,
  never silently retried.

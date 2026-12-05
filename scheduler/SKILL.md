---
name: scheduler
description: 24/7 unattended operation, AUTO session selection, calendar awareness, graceful error pause
---

# Scheduler

Keeps the skill running unattended, around the clock.

## Sessions (UTC hours, end exclusive, wrap-aware)

| session | hours  | quality |
|---------|--------|---------|
| sydney  | 21-06  | 0.5     |
| tokyo   | 00-09  | 0.7     |
| london  | 07-16  | 0.9     |
| newyork | 12-21  | 1.0     |

Overlapping sessions collapse to the MAX quality (the London/New York
overlap 12-16 stays 1.0). Crypto symbols (BTCUSD/ETHUSD/BTCUSDT/ETHUSDT)
trade 24/7 at a flat 0.8 quality; everything else drops to 0.3 when no
session is active.

```python
import scheduler

scheduler.active_sessions(now_utc)           # e.g. ["london", "newyork"]
scheduler.session_quality("EURUSD", now)     # 0.3 .. 1.0
scheduler.best_session("EURUSD", now)        # AUTO pick; "crypto-247" for crypto
scheduler.symbol_currencies("EURUSD")        # {"EUR", "USD"}
```

## Economic calendar

```python
cal = scheduler.EconomicCalendar(events)
# events: {"start": iso-or-epoch, "end": ..., "impact": "high|medium|low",
#          "currency": "USD"|"EUR"|...|"global"}

cal.is_blocked("EURUSD", now)   # True inside a high-impact window whose
                                # currency maps to the symbol
```

## Main loop

```python
res = scheduler.run_once(now, zones_by_symbol=..., prices=...,
                         calendar=cal, state=state)
# {"alerts": [zone_approach / news_block], "sessions": [...],
#  "news_blocked_symbols": [...], "pause": False, "block_new_orders": False}

safe = scheduler.guard(fn, *args, **kwargs)   # any exception -> pause + block
scheduler.run_forever(interval_seconds=60, max_cycles=None, now=..., ...)
```

`run_once` emits a `zone_approach` alert when a price sits inside a zone's
0.3% approach band, and `news_block` alerts plus `news_blocked_symbols`
entries for symbols inside high-impact calendar windows.

## Error policy

Errors are never retried silently: `guard` returns a pause/block dict on any
exception, and `run_forever` appends failures to `scheduler_errors.log` (next
to the module), pauses new orders and keeps the loop alive (doctrine
section 14).

#!/usr/bin/env python3
"""v76 SD0 — trade log builder. Runs ON DEVICE.
Reads v70_dispatch/decisions.jsonl ORDER_PLACED + PAPER_EXIT events and emits
/root/forward_state/v76_trade_log.jsonl with per-trade:
  ts_open/ts_close/symbol/side/lots/entry(fill price from EA reply)/exit(equity-delta
  approx, disclosed)/pnl(slippage/latency/reason/src/eq_score/klass).
Idempotent: rewrites the derived file from decisions.jsonl each run (source of truth).
"""
import json
import os

DISP = "/root/forward_state/v70_dispatch"
DEC = os.path.join(DISP, "decisions.jsonl")
OUT = "/root/forward_state/v76_trade_log.jsonl"

opens = {}
trades = []
with open(DEC) as f:
    for ln in f:
        ln = ln.strip()
        if not ln:
            continue
        try:
            o = json.loads(ln)
        except Exception:
            continue
        ev = o.get("event")
        key = o.get("key", "")
        if ev == "ORDER_PLACED":
            rep = o.get("reply") or {}
            opens[key] = {
                "key": key, "ts_open": o.get("utc"),
                "symbol": o.get("symbol"), "side": "BUY" if int(o.get("side", 0)) >= 0 else "SELL",
                "lots": o.get("lots"), "entry": rep.get("price"),
                "ticket": rep.get("ticket"), "latency_ms": o.get("latency_ms"),
                "slippage_src": None, "reason": o.get("src", "engine"),
                "eq_score": o.get("score"), "klass": (o.get("scenario") or "").split("|")[0],
                "sl_pips": o.get("sl_pips"), "tp_pips": o.get("tp_pips"),
                "eq_relaxed": o.get("eq_relaxed", False),
            }
        elif ev == "PAPER_EXIT" and key in opens:
            t = opens.pop(key)
            t["ts_close"] = o.get("utc")
            t["equity_after"] = o.get("equity_after")
            t["exit_note"] = o.get("note")
            trades.append(t)
# still-open positions recorded as open (no fabricated exits)
for key, t in opens.items():
    t["open"] = True
    trades.append(t)

with open(OUT, "w") as f:
    for t in trades:
        f.write(json.dumps(t, sort_keys=True) + "\n")
print("trades_total=%d open=%d closed=%d" % (
    len(trades), sum(1 for t in trades if t.get("open")),
    sum(1 for t in trades if not t.get("open"))))

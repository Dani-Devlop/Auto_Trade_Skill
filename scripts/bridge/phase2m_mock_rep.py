#!/usr/bin/env python3
"""Local mock of the ejtraderMT EA ZMQ REP protocol (transport validation only).
Implements the v20-extracted action set on a REAL libzmq REP socket so the pure-stdlib
client can be validated end-to-end BEFORE the live public test. NOT a claim about the live EA.
Payload shapes follow BRIDGE_NOTES.md section 3 (ACCOUNT archived verbatim; others defensive)."""
import json
import socket
import sys
import threading

import zmq

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 25557

ctx = zmq.Context()
sock = ctx.socket(zmq.REP)
sock.setsockopt(zmq.LINGER, 1000)
sock.bind("tcp://127.0.0.1:%d" % PORT)

ACCOUNT = {
    "error": False, "broker": "MetaQuotes Ltd.", "currency": "USD",
    "server": "MetaQuotes-Demo", "trading_allowed": 1, "bot_trading": 1,
    "balance": 3000.0, "equity": 3000.0, "margin": 0.0, "margin_free": 3000.0,
    "margin_level": 0.0, "time": "MOCK",
}
LISTSYMBOLS = {"status": "CONNECTED", "data": ["EURUSD", "GBPUSD", "USDJPY"]}
SYMBOLINFO = {"error": False, "symbol": "EURUSD", "bid": 1.05001, "ask": 1.05012,
              "spread": 11, "digits": 5, "point": 0.00001, "trade_tick_value": 1.0}
BALANCE = {"error": False, "balance": 3000.0, "equity": 3000.0, "margin": 0.0, "margin_free": 3000.0}

print("mock REP listening on 127.0.0.1:%d" % PORT, flush=True)
served = []
deadline = threading.Event()

try:
    while True:
        msg = sock.recv_string()
        try:
            req = json.loads(msg)
        except Exception:
            sock.send_string(json.dumps({"error": "BAD_JSON"}))
            continue
        action = req.get("action", "")
        served.append(action)
        print("REQ:", action, flush=True)
        reply = {
            "ACCOUNT": ACCOUNT, "LISTSYMBOLS": LISTSYMBOLS, "SYMBOLINFO": SYMBOLINFO,
            "BALANCE": BALANCE,
        }.get(action)
        if reply is None:
            # unknown action -> EA prints error; no reply path in v20 source for unknown
            # (mControl error branch does NOT call InformClientSocket) -> emulate by no reply
            print("UNKNOWN action -> no reply (EA-faithful)", flush=True)
            continue
        sock.send_string(json.dumps(reply))
except KeyboardInterrupt:
    pass
finally:
    sock.close(0)
    ctx.term()
    print("SERVED:", served, flush=True)

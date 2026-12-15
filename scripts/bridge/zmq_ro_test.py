#!/usr/bin/env python3
"""READ-ONLY ZMQ calibration test per MASTER v20 M5.
R1 HARD RULE: never sends TRADE/order actions. Only ACCOUNT, BALANCE, LISTSYMBOLS, SYMBOLINFO.
Run AFTER ejtraderMT EA is attached (port 15557 listening).
"""
import json
import zmq

URI = "tcp://127.0.0.1:15557"
ctx = zmq.Context.instance()
sock = ctx.socket(zmq.REQ)
sock.setsockopt(zmq.RCVTIMEO, 15000)
sock.setsockopt(zmq.SNDTIMEO, 15000)
sock.setsockopt(zmq.LINGER, 0)
sock.connect(URI)

out = {}


def ask(name, msg):
    sock.send_string(json.dumps(msg))
    try:
        raw = sock.recv_string()
        entry = {"raw": raw}
        try:
            entry["parsed"] = json.loads(raw)
        except Exception as e:
            entry["parse_error"] = str(e)
    except zmq.error.Again as e:
        entry = {"error": "TIMEOUT_15s", "exception": str(e)}
    out[name] = entry
    print("==", name, "==")
    print(json.dumps(entry, indent=2)[:2000])


ask("ACCOUNT", {"action": "ACCOUNT"})
ask("BALANCE", {"action": "BALANCE"})
ask("LISTSYMBOLS", {"action": "LISTSYMBOLS"})
ask("SYMBOLINFO", {"action": "SYMBOLINFO", "symbol": "EURUSD"})

with open("/root/src/zmq_test_result.json", "w") as f:
    json.dump(out, f, indent=2)
print("saved /root/src/zmq_test_result.json")

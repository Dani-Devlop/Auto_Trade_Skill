#!/usr/bin/env python3
"""PHASE_7 TD5 — TINY demo order CLIENT (GUARDED; build-only this cycle).

Structural guards (rc7-spirit, R59/R52):
  A1 refuses if env ATS_ALLOW_REAL_ORDERS set (rc=7 path)
  A2 requires device state file /root/forward_state/pass_set.json
     (P7 TD1 artifact, pass_set>0) AND /root/forward_state/phase7_owner_words.json
  A3 lots hard cap 0.01 (TINY_SIZE_ACK); refuses anything larger
  A4 single-trade state cap: /root/forward_state/phase7_demo_trades.json
     count < 1 unless --force-limit-overridden (NOT implemented on purpose)
  A5 demo-account verification via bridge ACCOUNT reply (trade_mode==2 DEMO)
  A6 requires a REAL signal spec: --key must match a P7 pass-set cell id and
     --signal-file must contain the engine-produced signal (symbol/side/sl/tp);
     the client NEVER invents signals (no fabricated signals/orders — hard rule)

Transport: ZMQ REQ to the DATA bridge (15557, read-only) for ACCOUNT/M1 and to
the V9 ORDER bridge (15558) for ORDER/POSITIONS (EA authored mt5/ATS_BridgeV9Order.mq5,
BUILD-ONLY: attach = owner VNC step; until then every call fails with
NO_BRIDGE — honest, nothing faked).

Usage (device):
  python3 scripts/phase7_tiny_order.py --ping          # 15557 + 15558 health
  python3 scripts/phase7_tiny_order.py --account       # demo account echo
  python3 scripts/phase7_tiny_order.py --positions     # open magic positions
  python3 scripts/phase7_tiny_order.py --order --key TRACKAS-013 \
      --symbol USDJPY --side BUY --lots 0.01 --sl-pips 30 --tp-pips 90 \
      --signal-file /root/forward_state/phase7_signal.json
"""
from __future__ import annotations
import argparse, json, os, pathlib, sys, time

MAX_LOTS = 0.01
ALLOWED_KEYS = {"TRACKAS-013", "TRACKAK-015", "TRACKAS-007", "TRACKAK-005"}
FWD = pathlib.Path("/root/forward_state")

def rc7(msg: str) -> int:
    sys.stderr.write("FATAL rc=7: %s\n" % msg)
    return 7

def fail(msg: str) -> int:
    print("REFUSED: %s" % msg)
    return 1

def load_json(p: pathlib.Path):
    try:
        return json.loads(p.read_text())
    except Exception:
        return None

def zreq(port: int, obj: dict, timeout_ms: int = 8000):
    try:
        import zmq
    except ImportError:
        return {"error": True, "error_code": "NO_PYZMQ"}
    ctx = zmq.Context()
    try:
        s = ctx.socket(zmq.REQ)
        s.setsockopt(zmq.LINGER, 0)
        s.setsockopt(zmq.RCVTIMEO, timeout_ms)
        s.connect("tcp://127.0.0.1:%d" % port)
        # v64 RC1 FIX: compact JSON. zmq send_json default separators emit
        # '"action": "PING"' (space after colon); the V9Order EA ExtractField
        # pattern is '"action":' followed by the value quote with NO space
        # tolerance => action extracted empty => unknown_or_forbidden_action.
        # The DATA bridge (15557) parser is whitespace-tolerant (PONG worked);
        # the ORDER bridge is not. Compact separators satisfy both.
        s.send_json(obj, separators=(",", ":"))
        return s.recv_json()
    except Exception as e:
        return {"error": True, "error_code": "NO_BRIDGE", "detail": "%s: %s" % (type(e).__name__, e)}
    finally:
        s.close(0)
        ctx.term()

def main() -> int:
    if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
        return rc7("ATS_ALLOW_REAL_ORDERS set; tiny-order client refuses (A1)")
    ap = argparse.ArgumentParser()
    ap.add_argument("--ping", action="store_true")
    ap.add_argument("--account", action="store_true")
    ap.add_argument("--positions", action="store_true")
    ap.add_argument("--order", action="store_true")
    ap.add_argument("--key", default="")
    ap.add_argument("--symbol", default="")
    ap.add_argument("--side", default="")
    ap.add_argument("--lots", type=float, default=0.0)
    ap.add_argument("--sl-pips", type=float, default=0.0)
    ap.add_argument("--tp-pips", type=float, default=0.0)
    ap.add_argument("--signal-file", default="")
    a = ap.parse_args()

    if a.ping or a.account or a.positions:
        print("DATA15557:", json.dumps(zreq(15557, {"action": "PING"})))
        print("ORDER15558:", json.dumps(zreq(15558, {"action": "PING"})))
        if a.account:
            print("ACCOUNT:", json.dumps(zreq(15558, {"action": "ACCOUNT"})))
        if a.positions:
            print("POSITIONS:", json.dumps(zreq(15558, {"action": "POSITIONS"})))
        return 0

    if a.order:
        # A2 state gates
        ps = load_json(FWD / "pass_set.json")
        if not ps or int(ps.get("pass_set", 0)) <= 0:
            return fail("A2 pass_set.json missing or pass_set<=0 (run P7 TD1 first)")
        ow = load_json(FWD / "phase7_owner_words.json")
        if not ow or not ow.get("ACCEPT_WALK_FORWARD") or not ow.get("TINY_SIZE_ACK"):
            return fail("A2 owner-words file missing/incomplete")
        # A3 tiny cap
        if a.lots <= 0 or a.lots > MAX_LOTS + 1e-9:
            return fail("A3 lots must be 0 < lots <= %s (TINY_SIZE_ACK)" % MAX_LOTS)
        # A6 real-signal requirement
        if a.key not in ALLOWED_KEYS:
            return fail("A6 --key must be a P7 pass-set cell id %s" % sorted(ALLOWED_KEYS))
        sig = load_json(pathlib.Path(a.signal_file)) if a.signal_file else None
        if not sig or sig.get("engine") != "v14_retarget" or not sig.get("entry_ts"):
            return fail("A6 --signal-file must contain an engine-produced signal "
                        "(engine=v14_retarget, entry_ts set); the client never invents signals")
        if a.symbol != sig.get("symbol") or a.side.upper() != str(sig.get("side", "")).upper():
            return fail("A6 order symbol/side must match the engine signal")
        # A5 demo verification via V9 bridge
        acct = zreq(15558, {"action": "ACCOUNT"})
        if acct.get("error"):
            return fail("A5 ORDER bridge unreachable (%s) — WAITING_FOR_EA "
                        "(attach = owner VNC step)" % acct.get("error_code"))
        data = acct.get("data", {})
        # v64 RC1 FIX (guard-correctness): MQL5 ACCOUNT_TRADE_MODE_DEMO == 0
        # (CONTEST=1, REAL=2). The original A5 compared against "2" — inverted:
        # it REFUSED the demo account and would have ACCEPTED a REAL account.
        # Fail-closed: require exactly "0" (demo), refuse anything else.
        if str(data.get("trade_mode")) != "0":
            return fail("A5 account trade_mode != DEMO(0): %s (REAL=2 — refuse "
                        "anything that is not exactly demo)" % data.get("trade_mode"))
        # A4 single-trade cap
        tf = FWD / "phase7_demo_trades.json"
        st = load_json(tf) or {"count": 0, "trades": []}
        if int(st.get("count", 0)) >= 1:
            return fail("A4 single-trade cap reached for cycle (count=%s); "
                        "next trade needs owner word" % st.get("count"))
        # dispatch
        t0 = time.time()
        rep = zreq(15558, {"action": "ORDER", "side": a.side.upper(),
                           "symbol": a.symbol, "lots": a.lots,
                           "sl_pips": a.sl_pips, "tp_pips": a.tp_pips,
                           "key": a.key}, timeout_ms=20000)
        latency_ms = round((time.time() - t0) * 1000, 1)
        st["count"] = int(st.get("count", 0)) + 1
        st["trades"].append({"utc": time.strftime("%FT%TZ", time.gmtime()),
                             "key": a.key, "symbol": a.symbol, "side": a.side.upper(),
                             "lots": a.lots, "sl_pips": a.sl_pips, "tp_pips": a.tp_pips,
                             "reply": rep, "latency_ms": latency_ms})
        tf.write_text(json.dumps(st, indent=1))
        print("ORDER reply:", json.dumps(rep))
        print("latency_ms:", latency_ms)
        return 0 if rep.get("status") == "ORDER_OK" else 1

    ap.print_help()
    return 2

if __name__ == "__main__":
    sys.exit(main())

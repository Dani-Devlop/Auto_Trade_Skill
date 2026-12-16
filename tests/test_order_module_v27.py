#!/usr/bin/env python3
"""v27.1 B5 unit tests — MOCK ONLY (no sockets, no real orders). R14.

Run: python3 tests/test_order_module_v27.py  (exit 0 = all pass)
"""
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "execution"))

from order_module_v27 import (OrderGate, OrderExecutor, OrderJournal, RiskConfig,
                              RiskManager, MockTransport, ZmqRealTransport,
                              encode_trade_frame, RC_LOCKED, LockError)

PASS = []


def check(name, cond):
    PASS.append((name, bool(cond)))
    assert cond, "FAILED: %s" % name


def fresh(tmp, name):
    return OrderJournal(pathlib.Path(tmp) / name)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        # 1) gate LOCKED: rc=7 with defaults (R1/R14)
        gate = OrderGate()
        allowed, rc, why = gate.evaluate()
        check("gate default locked rc=7", (not allowed) and rc == RC_LOCKED)

        # 2) executor with locked gate submits NOTHING even on valid signal
        risk = RiskManager(RiskConfig())
        j = fresh(tmp, "j1.jsonl")
        ex = OrderExecutor(gate, risk, MockTransport(), j)
        r = ex.submit("XAUUSD", "buy", 0.001, 3000.0, 3648.0, 3611.0, dedupe_key="k1")
        check("locked submit rc=7", r["submitted"] is False and r["rc"] == RC_LOCKED)
        mock_empty = MockTransport()
        check("no frame sent while locked", len(mock_empty.sent) == 0)
        # (the executor above used its own mock; verify via a fresh executor below)
        ex2 = OrderExecutor(OrderGate(), risk, mock_empty, j)
        ex2.submit("XAUUSD", "buy", 0.001, 3000.0, 3648.0, 3611.0, dedupe_key="k1")
        check("locked executor sends zero frames", len(mock_empty.sent) == 0)

        # 3) gate opens ONLY with pass_set>0 AND owner_connect_mt5 AND stage>=1
        g3 = OrderGate(pass_set=1, owner_connect_mt5=True, demo_stage=1)
        allowed, rc, _ = g3.evaluate()
        check("gate open with all three conditions", allowed and rc == 0)
        g4 = OrderGate(pass_set=1, owner_connect_mt5=False, demo_stage=1)
        check("gate closed without owner word", g4.evaluate()[0] is False)
        g5 = OrderGate(pass_set=0, owner_connect_mt5=True, demo_stage=1)
        check("gate closed with pass_set=0", g5.evaluate()[0] is False)
        g6 = OrderGate(pass_set=1, owner_connect_mt5=True, demo_stage=3, live_mode=True)
        check("live allowed only at stage 3", g6.evaluate()[0] is True)
        g7 = OrderGate(pass_set=1, owner_connect_mt5=True, demo_stage=2, live_mode=True)
        check("live blocked below stage 3", g7.evaluate()[0] is False)

        # 4) risk ladder bounds
        risk4 = RiskManager(RiskConfig())
        ok, why, _ = risk4.can_open("XAUUSD", 0.005, "d1")
        check("risk_frac > 0.25% rejected", not ok)
        ok, why, _ = risk4.can_open("XAUUSD", 0.0005, "d2")
        check("risk_frac < 0.10% rejected", not ok)
        ok, why, _ = risk4.can_open("XAUUSD", 0.0025, "d3")
        check("risk_frac 0.25% accepted", ok)
        risk4.register_open("XAUUSD", "d3")
        ok, why, _ = risk4.can_open("XAUUSD", 0.0025, "d4")
        check("duplicate symbol rejected", not ok)
        risk4.register_open("XAUUSD", "d3")
        for s in ("XAGUSD", "EURUSD"):
            risk4.register_open(s, s.lower() + "1")
        ok, why, _ = risk4.can_open("CHFJPY", 0.001, "d5")
        check("max open 3 enforced", not ok)

        # 5) daily loss halt at -1% + auto kill-switch
        risk5 = RiskManager(RiskConfig())
        ev = risk5.register_close("XAUUSD", -0.006)
        check("day pnl accumulates", abs(risk5.state.day_pnl_frac + 0.006) < 1e-12)
        ev = risk5.register_close("XAGUSD", -0.005)
        check("day halted at -1.1%", ev["halted"] is True)
        ok, why, _ = risk5.can_open("EURUSD", 0.001, "d9")
        check("day-halted blocks new orders", not ok)
        check("kill-switch auto-armed on day halt", risk5.state.kill_switch is True)
        try:
            risk5.disarm_kill_switch("x", owner_word=False)
            check("disarm without owner word raises", False)
        except LockError:
            check("disarm without owner word raises", True)

        # 6) mock round-trip + dedupe idempotency
        mt = MockTransport(replies=[{"status": "MOCK_OK"}])
        g8 = OrderGate(pass_set=1, owner_connect_mt5=True, demo_stage=1)
        risk8 = RiskManager(RiskConfig())
        j8 = fresh(tmp, "j8.jsonl")
        ex8 = OrderExecutor(g8, risk8, mt, j8)
        r1 = ex8.submit("XAUUSD", "buy", 0.001, 3000.0, 3648.0, 3611.0, dedupe_key="sig-1")
        r2 = ex8.submit("XAUUSD", "buy", 0.001, 3000.0, 3648.0, 3611.0, dedupe_key="sig-1")
        check("first submit ok", r1["submitted"] is True and r1["rc"] == 0)
        check("dedupe blocks second", r2["submitted"] is False and r2["rc"] == 6)
        check("exactly one frame sent", len(mt.sent) == 1)
        frame = mt.sent[0]
        check("frame schema: action TRADE", frame["action"] == "TRADE")
        check("frame schema: actionType BUY", frame["actionType"] == "ORDER_TYPE_BUY")
        check("frame schema: symbol/volume/sl/tp", frame["symbol"] == "XAUUSD"
              and abs(frame["volume"] - 0.01) < 1e-12 and abs(frame["stoploss"] - 3611.0) < 1e-12)
        check("open registered after mock fill", "XAUUSD" in risk8.state.open_positions)

        # 7) journal chain: seq monotonic, hash chain verifies, tamper detectable
        recs = [json.loads(l) for l in j8.path.read_text().splitlines()]
        check("journal seq monotonic", [r["seq"] for r in recs] == sorted(r["seq"] for r in recs)
              and recs[0]["seq"] == 1)
        prev = "0" * 64
        chain_ok = True
        for r in recs:
            body = json.dumps({"seq": r["seq"], "kind": r["kind"], "payload": r["payload"]}, sort_keys=True)
            import hashlib
            if hashlib.sha256((prev + body).encode()).hexdigest() != r["hash"]:
                chain_ok = False
            prev = r["hash"]
        check("journal hash chain verifies", chain_ok)
        # tamper: flip a payload byte -> chain breaks
        tam = json.loads(json.dumps(recs))
        tam[0]["payload"]["gate"] = {"tampered": True}
        import hashlib
        body = json.dumps({"seq": tam[0]["seq"], "kind": tam[0]["kind"], "payload": tam[0]["payload"]}, sort_keys=True)
        check("tampering breaks chain",
              hashlib.sha256(("0" * 64 + body).encode()).hexdigest() != tam[0]["hash"])

        # 8) real transport refuses to construct while locked (R14)
        try:
            ZmqRealTransport(gate_open=False, allow_real=True)
            check("real transport locked", False)
        except LockError:
            check("real transport locked", True)
        try:
            ZmqRealTransport(gate_open=True, allow_real=False)
            check("real transport requires allow_real", False)
        except LockError:
            check("real transport requires allow_real", True)

        # 9) pending-order encoding (limit/stop)
        fr = encode_trade_frame("XAGUSD", "buy_limit", 0.01, 41.0, 43.0, price=42.0)
        check("limit frame actionType", fr["actionType"] == "ORDER_TYPE_BUY_LIMIT"
              and abs(fr["price"] - 42.0) < 1e-12)

        n_pass = sum(1 for _, ok in PASS if ok)
        print("PASSED %d/%d checks" % (n_pass, len(PASS)))
        return 0 if n_pass == len(PASS) else 1


if __name__ == "__main__":
    raise SystemExit(main())

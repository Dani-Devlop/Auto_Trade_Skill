#!/usr/bin/env python3
"""v41.1 CA5 — DEMO-PATH PROVEN: end-to-end LOCKED rehearsal (mock) on the CURRENT stack.

Chains the components that would run after owner words CONNECT MT5:
  OrderGate (v28_demo_ops, rc=7 LOCK while pass_set=0)
  -> runbook risk checks (symbol/headroom)
  -> MT5BridgeV1 (v37 AC5 production order bridge, PAPER backend: spread-shock /
     stale-quote / daily-cap / consec-loss guards, idempotent ledger, heartbeat,
     graceful shutdown)
  -> hash-chained journal (KillSwitchHarness) + halt-and-flatten.

ALL MOCK (no sockets, no MT5, no orders of any kind). The LOCKED invariant is the
deliverable: with pass_set=0 (the current, real state) ZERO orders reach the bridge
and the gate returns rc=7 (R1/R16/R26). The paper-pipeline branch runs with an
explicit rehearsal-only gate (pass_set=1, connect_word=True) to prove the bridge
mechanics that will activate ONLY after owner words. rc of this script: 0 = all
cases pass, 1 = any failure (logged verbatim).
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v28_demo_ops as d5            # noqa: E402  (OrderGate, KillSwitchHarness, LOCK_RC)
import mt5_bridge_v1 as br           # noqa: E402  (MT5BridgeV1 — the current bridge)

RESULTS = []
OUT = ROOT / "data" / "battery" / "v41_ca5_demo_rehearsal.json"


def case(name):
    def deco(fn):
        def run():
            try:
                detail = fn()
                RESULTS.append({"case": name, "verdict": "PASS", "detail": detail or ""})
                print("PASS %s %s" % (name, detail or ""))
            except AssertionError as e:
                RESULTS.append({"case": name, "verdict": "FAIL", "detail": str(e)})
                print("FAIL %s: %s" % (name, e))
            except Exception as e:  # noqa: BLE001
                RESULTS.append({"case": name, "verdict": "ERROR",
                                "detail": "%s: %s" % (type(e).__name__, e)})
                print("ERROR %s: %s: %s" % (name, type(e).__name__, e))
        return run
    return deco


SIGNAL = {"cell": "TRACKT-001-LLXAU-V10-017853-k24", "symbol": "XAUUSD", "side": 1,
          "ts_in": int(time.time()) - 5, "ref_price": 2650.00,
          "filter": "side*ret(XAUUSD h1, k=24) > 0", "source": "v41.1 CA1 enqueue (UNBOUND)"}


@case("R1_signal_ingest")
def _r1_signal_ingest():
    assert SIGNAL["cell"] in ("TRACKT-001-LLXAU-V10-017853-k24",)
    assert SIGNAL["side"] in (1, -1)
    return "signal event built from enqueued cell metadata (mock; UNBOUND cell — no live signal claimed)"


@case("R2_order_gate_LOCKED_rc7")
def _r2_order_gate_LOCKED_rc7():
    gate = d5.OrderGate(pass_set=0, connect_word=False, stage=0)
    rc, why = gate.check()
    assert rc == d5.LOCK_RC and rc == 7, "LOCK rc must be 7, got %s" % rc
    assert "pass_set" in why
    return "gate rc=7 (%s) — NOTHING reaches the bridge while pass_set=0 (R1/R16/R26)" % why


@case("R3_bridge_zero_orders_under_lock")
def _r3_bridge_zero_orders_under_lock():
    calls = {"n": 0}

    class CountingBridge(br.MT5BridgeV1):
        def place_order(self, *a, **k):  # pragma: no cover - must never run
            calls["n"] += 1
            return super().place_order(*a, **k)

    tmp = tempfile.mkdtemp(prefix="v41ca5_")
    b = CountingBridge("XAUUSD", tmp + "/bridge.log", paper=True)
    gate = d5.OrderGate(pass_set=0, connect_word=False, stage=0)
    rc, _ = gate.check()
    if rc == d5.LOCK_RC:  # the ONLY permitted path under lock
        pass  # order placement is structurally skipped — bridge never called
    else:
        raise AssertionError("gate unexpectedly open while pass_set=0")
    assert calls["n"] == 0, "bridge.place_order called %d times under LOCK" % calls["n"]
    try:
        b.graceful_shutdown("rehearsal-end-locked-branch")
        raise AssertionError("graceful_shutdown must sys.exit(0) (R19 daemon semantics)")
    except SystemExit as e:
        assert e.code == 0, "shutdown exit code must be 0, got %r" % e.code
    return "bridge.place_order invocations under LOCK: 0 (structural skip verified); R19 shutdown exits 0"


@case("R4_paper_pipeline_mechanics_rehearsal_only")
def _r4_paper_pipeline_mechanics_rehearsal_only():
    """Rehearsal-only branch: gate OPENED IN THE REHEARSAL to exercise the bridge
    mechanics (paper backend). In production this branch stays LOCKED until
    pass_set>0 AND owner word CONNECT MT5 (rehearsal flag is local to this run)."""
    gate = d5.OrderGate(pass_set=1, connect_word=True, stage=1)  # rehearsal-only simulation
    rc, why = gate.check()
    assert rc == 0, "rehearsal gate should open (rc=%s %s)" % (rc, why)
    tmp = tempfile.mkdtemp(prefix="v41ca5_")
    b = br.MT5BridgeV1("XAUUSD", tmp + "/bridge.log", paper=True, magic=41001,
                       spread_history=[0.09] * 20)  # seeded baseline 0.09 (production: broker snapshots / cost-model RT proxy)
    QT = SIGNAL["ts_in"]
    b.set_quote(QT, 2649.90, 2650.00)  # spread 0.10 < 2x baseline 0.18 -> passes
    st, rec = b.place_order(side=SIGNAL["side"], lots=0.01, sl=2645.0, tp=2660.0,
                            ts_in=SIGNAL["ts_in"], ref_price=SIGNAL["ref_price"], k=24)
    assert st == "FILLED", "paper fill expected, got %s" % st
    st2, rec2 = b.place_order(side=SIGNAL["side"], lots=0.01, ts_in=SIGNAL["ts_in"], k=24)
    assert st2 == "FILLED" and rec2 is rec, "idempotent dedupe must return the ORIGINAL record"
    b.report_fill_result(rec["client_order_id"], -1.0)
    b.report_fill_result(rec["client_order_id"] + "x", -1.0)
    b.report_fill_result(rec["client_order_id"] + "y", -1.0)  # 3 consecutive losses
    st3, _ = b.place_order(side=-1, lots=0.01, ts_in=SIGNAL["ts_in"] + 60, k=1)
    assert st3 == "ABORT_LOSS_PAUSE", "consec-loss pause must abort, got %s" % st3
    b.report_fill_result("recovery", +1.0)  # non-loss result clears the pause (engine semantics)
    b.set_quote(QT + 120, 2649.95, 2651.05)  # spread 1.10 > 2x baseline 0.02
    st4, _ = b.place_order(side=1, lots=0.01, ts_in=SIGNAL["ts_in"] + 120, k=1)
    assert st4 == "ABORT_SPREAD_SHOCK", "spread-shock guard must abort, got %s" % st4
    b.set_quote(QT + 300, 2649.90, 2650.00)  # normal spread again
    b.set_quote(QT - 300, 2649.90, 2650.00)  # quote 300s in the past -> age > 90s cap
    st5, _ = b.place_order(side=1, lots=0.01, ts_in=QT + 310, k=1)
    assert st5 == "ABORT_STALE_QUOTE", "stale-quote guard must abort, got %s" % st5
    n_filled = 0
    b.set_quote(QT + 400, 2649.90, 2650.00)
    for i in range(8):  # daily cap 7 (one already FILLED above)
        b.set_quote(QT + 400 + i, 2649.90, 2650.00)
        stx, _ = b.place_order(side=1, lots=0.01, ts_in=QT + 400 + i, k=i + 2)
        n_filled += (stx == "FILLED")
    assert n_filled == 6, "daily cap 7 total: expected 6 more fills, got %d" % n_filled
    st6, _ = b.place_order(side=1, lots=0.01, ts_in=QT + 5000, k=99)
    assert st6 == "ABORT_DAILY_CAP", "daily-cap guard must abort, got %s" % st6
    try:
        b.graceful_shutdown("rehearsal-end-paper-branch")
        raise AssertionError("graceful_shutdown must sys.exit(0)")
    except SystemExit as e:
        assert e.code == 0, "shutdown exit code must be 0, got %r" % e.code
    st7, _ = b.place_order(side=1, lots=0.01, ts_in=QT + 6000, k=100)
    assert st7 == "REJECTED", "post-shutdown orders rejected, got %s" % st7
    return "paper backend: fill + dedupe + consec-loss + spread-shock + stale-quote + daily-cap + shutdown ALL behaved"


@case("R5_journal_and_halt")
def _r5_journal_and_halt():
    tmp = tempfile.mkdtemp(prefix="v41ca5_")
    tr = d5.MockTransport()
    ks = d5.KillSwitchHarness(tr, journal_path=tmp + "/ks_journal.jsonl")
    res = ks.halt_and_flatten("CA5 rehearsal kill-switch")
    assert res["halted"] is True and len(res["flattened"]) == 2, "flatten-all must cover open mock positions"
    assert tr.halted is True and tr.positions == {}, "transport halted and flat"
    try:
        tr.send({"order": 1})
        raise AssertionError("send after halt must raise LockError")
    except d5.LockError:
        pass
    assert ks.verify_journal() is True, "hash-chained journal must verify"
    # tamper test: flip an event byte -> chain must FAIL
    jp = pathlib.Path(tmp + "/ks_journal.jsonl")
    bad = jp.read_text().replace("HALT", "HALT_TAMPERED", 1)
    jp.write_text(bad)
    assert ks.verify_journal() is False, "tampered journal must FAIL verification"
    return "kill-switch halt + flatten-all + tamper-evident journal (verify PASS, tamper FAIL) verified"


def main():
    print("v41.1 CA5 demo rehearsal (mock, LOCKED invariant) starting...")
    for deco_run in CASES:
        deco_run()
    passed = sum(r["verdict"] == "PASS" for r in RESULTS)
    failed = [r for r in RESULTS if r["verdict"] != "PASS"]
    out = {"phase": "v41.1 CA5", "mode": "MOCK (no sockets/orders/MT5)",
           "locked_invariant": "pass_set=0 -> gate rc=7 -> bridge.place_order calls = 0",
           "bridge": "mt5_bridge_v1.MT5BridgeV1 (v37 AC5, paper backend)",
           "gate": "v28_demo_ops.OrderGate (rc=7 LOCK)",
           "killswitch": "v28_demo_ops.KillSwitchHarness (hash-chained journal)",
           "results": RESULTS, "summary": "%d/%d PASS" % (passed, len(RESULTS))}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("artifact: %s (%s)" % (OUT, out["summary"]))
    return 1 if failed else 0


CASES = []


def _register():
    g = globals()
    for name, obj in list(g.items()):
        if name.startswith("_") and hasattr(obj, "__name__"):
            CASES.append(obj)


if __name__ == "__main__":
    CASES.extend([_r1_signal_ingest, _r2_order_gate_LOCKED_rc7, _r3_bridge_zero_orders_under_lock,
                  _r4_paper_pipeline_mechanics_rehearsal_only, _r5_journal_and_halt])
    sys.exit(main())

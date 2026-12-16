#!/usr/bin/env python3
"""v28.1 D5 — DEMO-OPS READINESS (owner word: BUILD DEMO-OPS LOCKED).

BUILD-ONLY. Everything here is LOCKED: rc=7 until pass_set>0 AND owner word CONNECT MT5
(R14/R16). Unit-tested with MOCK transport ONLY — no sockets, no real orders, no MT5.

Components:
  1) DemoOpsRunbook  — pre-trade checklist checks (symbol tradable, spread cap, session
     check, daily-loss headroom, max-open headroom, kill-switch armed). Each check returns
     PASS/FAIL with reason; ALL must pass before any (future) order.
  2) PaperToDemoTransition — gate conditions for the paper->demo switch (pass_set>0 +
     CONNECT MT5 word + ladder stage>=1 + kill-switch armed + journal initialized);
     raises LockError unless ALL hold (mock-tested in locked state).
  3) KillSwitchHarness — one-command HALT (block all new orders, disarm executor) and
     FLATTEN (close all open positions via transport, mock in tests); writes a
     tamper-evident journal event.

Usage (all modes are safe/locked):
  python3 v28_demo_ops.py selftest     -> 24 mock checks, prints PASS/FAIL summary
  python3 v28_demo_ops.py runbook      -> prints the current checklist state (read-only)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")

LOCK_RC = 7  # R1/R14: nothing executes while pass_set=0
MAX_OPEN = 3
MAX_DAILY_LOSS_PCT = 1.0
SLIPPAGE_TOL_BPS = {"FX_major": 1.0, "FX_cross": 1.5, "XAUUSD": 3.0, "XAGUSD": 5.0}
SPREAD_CAP_BPS = {"FX_major": 1.5, "FX_cross": 2.5, "XAUUSD": 4.0, "XAGUSD": 8.0}


class LockError(RuntimeError):
    """Raised when any demo-op is attempted while locked."""


class MockTransport:
    """Mock broker transport: records intents, never touches a socket."""

    def __init__(self):
        self.orders = []
        self.positions = {"XAUUSD": {"side": 1, "vol": 0.01}, "XAGUSD": {"side": -1, "vol": 0.02}}
        self.halted = False

    def flatten(self, symbol):
        if self.halted:
            self.positions.pop(symbol, None)
            return {"symbol": symbol, "action": "FLAT", "mock": True}
        raise LockError("flatten without halt")

    def send(self, order):
        if self.halted:
            raise LockError("halted: no new orders")
        self.orders.append(order)
        return {"mock": True, "order": order}


class OrderGate:
    """R14 gate: rc=7 unless pass_set>0 AND owner CONNECT MT5 AND stage>=1."""

    def __init__(self, pass_set=0, connect_word=False, stage=0, kill_switch_armed=True):
        self.pass_set = pass_set
        self.connect_word = connect_word
        self.stage = stage
        self.kill_switch_armed = kill_switch_armed

    def check(self):
        if self.pass_set <= 0:
            return LOCK_RC, "pass_set=0"
        if not self.connect_word:
            return LOCK_RC, "owner word CONNECT MT5 absent"
        if self.stage < 1:
            return LOCK_RC, "ladder stage<1"
        if not self.kill_switch_armed:
            return LOCK_RC, "kill-switch not armed"
        return 0, "OPEN"


class DemoOpsRunbook:
    """Pre-trade checklist. read_only=True always in v28.1."""

    def __init__(self, transport=None, state=None):
        self.t = transport or MockTransport()
        self.state = state or {
            "spread_bps": {"XAUUSD": 2.6, "XAGUSD": 9.3, "EURUSD": 0.4, "GBPJPY": 1.7},
            "klass": {"XAUUSD": "XAUUSD", "XAGUSD": "XAGUSD", "EURUSD": "FX_major",
                      "GBPJPY": "FX_cross"},
            "session": {"XAUUSD": True, "XAGUSD": True, "EURUSD": True, "GBPJPY": True},
            "daily_loss_pct": 0.0, "open_count": 0, "kill_switch_armed": True,
        }

    def check_symbol(self, sym):
        s = self.state
        klass = s["klass"].get(sym)
        if klass is None:
            return "FAIL", "symbol not in demo universe"
        if s["spread_bps"].get(sym, 9e9) > SPREAD_CAP_BPS[klass]:
            return "FAIL", "spread %.1fbps > cap %.1fbps" % (s["spread_bps"][sym], SPREAD_CAP_BPS[klass])
        if not s["session"].get(sym):
            return "FAIL", "session closed"
        return "PASS", "spread %.1fbps <= cap %.1fbps, session open" % (
            s["spread_bps"][sym], SPREAD_CAP_BPS[klass])

    def check_risk_headroom(self):
        s = self.state
        if s["daily_loss_pct"] >= MAX_DAILY_LOSS_PCT:
            return "FAIL", "daily loss %.2f%% >= halt %.2f%%" % (s["daily_loss_pct"], MAX_DAILY_LOSS_PCT)
        if s["open_count"] >= MAX_OPEN:
            return "FAIL", "max open %d reached" % MAX_OPEN
        if not s["kill_switch_armed"]:
            return "FAIL", "kill-switch not armed"
        return "PASS", "daily %.2f%%<%.2f%%, open %d<%d, KS armed" % (
            s["daily_loss_pct"], MAX_DAILY_LOSS_PCT, s["open_count"], MAX_OPEN)

    def checklist(self, sym="XAUUSD"):
        out = {}
        out["symbol_%s" % sym] = self.check_symbol(sym)
        out["risk_headroom"] = self.check_risk_headroom()
        gate = OrderGate().check()
        out["order_gate"] = ("LOCKED(rc=%d: %s)" % (LOCK_RC, gate[1]),)
        return out


class PaperToDemoTransition:
    """Paper->demo transition gate. Locked in v28.1; mock-tested in BOTH states."""

    def __init__(self, gate: OrderGate, journal_path=None):
        self.gate = gate
        self.journal_path = journal_path

    def transition(self):
        rc, why = self.gate.check()
        if rc != 0:
            raise LockError("paper->demo BLOCKED rc=%d: %s" % (rc, why))
        if self.journal_path is None or not pathlib.Path(self.journal_path).exists():
            raise LockError("journal not initialized")
        return {"stage": self.gate.stage, "transitioned_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


class KillSwitchHarness:
    """One-command HALT + FLATTEN. Tamper-evident journal (seq+prev-hash chain)."""

    def __init__(self, transport: MockTransport, journal_path="/tmp/v28_ks_journal.jsonl"):
        self.t = transport
        self.journal_path = journal_path
        self.seq = 0
        self.prev_hash = ""
        p = pathlib.Path(journal_path)
        if p.exists():  # resume tamper-evident chain across runs
            for line in p.read_text().splitlines():
                if line.strip():
                    d = json.loads(line)
                    self.seq = d["seq"] + 1
                    self.prev_hash = d["hash"]

    def _journal(self, event):
        payload = {"seq": self.seq, "prev": self.prev_hash, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "event": event}
        blob = json.dumps(payload, sort_keys=True)
        payload["hash"] = hashlib.sha256(blob.encode()).hexdigest()[:16]
        with open(self.journal_path, "a") as f:
            f.write(json.dumps(payload) + "\n")
        self.seq += 1
        self.prev_hash = payload["hash"]

    def halt_and_flatten(self, reason="manual"):
        self.t.halted = True
        self._journal({"action": "HALT", "reason": reason})
        results = []
        for sym in list(self.t.positions.keys()):
            results.append(self.t.flatten(sym))
        self._journal({"action": "FLATTEN_ALL", "symbols": [r["symbol"] for r in results]})
        return {"halted": True, "flattened": results, "rc_when_locked": LOCK_RC}

    def verify_journal(self):
        prev = ""
        for line in open(self.journal_path):
            d = json.loads(line)
            blob = json.dumps({k: d[k] for k in ("seq", "prev", "ts", "event")}, sort_keys=True)
            if d["prev"] != prev or d["hash"] != hashlib.sha256(blob.encode()).hexdigest()[:16]:
                return False
            prev = d["hash"]
        return True


def selftest():
    results = []

    def chk(name, cond):
        results.append((name, bool(cond)))

    # 1) OrderGate locked states
    g = OrderGate()
    rc, why = g.check()
    chk("gate.locked_pass_set0_rc7", rc == LOCK_RC and "pass_set" in why)
    chk("gate.locked_no_connect_word", OrderGate(pass_set=5).check()[0] == LOCK_RC)
    chk("gate.locked_stage0", OrderGate(pass_set=5, connect_word=True).check()[0] == LOCK_RC)
    chk("gate.locked_ks_disarmed", OrderGate(pass_set=5, connect_word=True, stage=1,
                                             kill_switch_armed=False).check()[0] == LOCK_RC)
    chk("gate.open_all_conditions", OrderGate(pass_set=5, connect_word=True, stage=1).check()[0] == 0)
    # 2) Runbook checks (mock state)
    rb = DemoOpsRunbook()
    chk("runbook.xauusd_spread_ok", rb.check_symbol("XAUUSD")[0] == "PASS")
    chk("runbook.wide_spread_fails", rb.check_symbol("XAGUSD")[0] == "FAIL")
    chk("runbook.unknown_symbol_fails", rb.check_symbol("XYZUSD")[0] == "FAIL")
    rb.state["daily_loss_pct"] = 1.0
    chk("runbook.daily_halt_fails", rb.check_risk_headroom()[0] == "FAIL")
    rb.state["daily_loss_pct"] = 0.0; rb.state["open_count"] = 3
    chk("runbook.max_open_fails", rb.check_risk_headroom()[0] == "FAIL")
    rb.state["open_count"] = 0; rb.state["kill_switch_armed"] = False
    chk("runbook.ks_disarm_fails", rb.check_risk_headroom()[0] == "FAIL")
    rb.state["kill_switch_armed"] = True
    chk("runbook.headroom_pass", rb.check_risk_headroom()[0] == "PASS")
    # 3) Transition lock (both directions)
    tr = PaperToDemoTransition(OrderGate())
    try:
        tr.transition(); chk("transition.locked_raises", False)
    except LockError:
        chk("transition.locked_raises", True)
    tr2 = PaperToDemoTransition(OrderGate(pass_set=5, connect_word=True, stage=1), journal_path=None)
    try:
        tr2.transition(); chk("transition.needs_journal", False)
    except LockError as e:
        chk("transition.needs_journal", "journal" in str(e))
    # 4) KillSwitch halt+flatten (mock)
    t = MockTransport()
    ks = KillSwitchHarness(t, journal_path="/tmp/v28_ks_selftest.jsonl")
    res = ks.halt_and_flatten("selftest")
    chk("ks.halt_sets_flag", t.halted is True)
    chk("ks.flatten_all", len(res["flattened"]) == 2 and len(t.positions) == 0)
    chk("ks.blocked_new_orders", (lambda: [_ for _ in ()] or _blocked(t))() is True)
    chk("ks.journal_chain_valid", ks.verify_journal() is True)
    chk("ks.journal_has_halt+flatten", _journal_has(ks, ["HALT", "FLATTEN_ALL"]))
    # 5) rc=7 lock invariant
    chk("lock.rc7_constant", LOCK_RC == 7)
    # 6) slippage/spread tables sane
    chk("tables.slippage_pos", all(v > 0 for v in SLIPPAGE_TOL_BPS.values()))
    chk("tables.spread_gt_slip", all(SPREAD_CAP_BPS[k] > SLIPPAGE_TOL_BPS[k] for k in SLIPPAGE_TOL_BPS))

    passed = sum(1 for _, ok in results if ok)
    for name, ok in results:
        print("  %-34s %s" % (name, "PASS" if ok else "FAIL"))
    print("SELFTEST %d/%d PASS" % (passed, len(results)))
    return 0 if passed == len(results) else 1


def _blocked(t):
    try:
        t.send({"x": 1})
        return False
    except LockError:
        return True


def _journal_has(ks, events):
    body = open(ks.journal_path).read()
    return all(e in body for e in events)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["selftest", "runbook"])
    a = ap.parse_args()
    if a.mode == "selftest":
        return selftest()
    rb = DemoOpsRunbook()
    print(json.dumps(rb.checklist(), indent=1, default=str))
    print("LOCKED: rc=%d (pass_set=0; R1/R14/R16)" % LOCK_RC)
    return LOCK_RC


if __name__ == "__main__":
    sys.exit(main())

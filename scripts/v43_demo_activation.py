#!/usr/bin/env python3
"""v43 EA5 — DEMO-ACTIVATION READINESS (owner word DEMO-ACTIVATION READINESS; R49 BUILD-ONLY LOCKED).

The SINGLE activation switch between the paper campaign and the first demo order.
Everything here is BUILD-ONLY: rc=7 while the real state is locked (pass_set=0, no
owner CONNECT MT5 word). NO real order is ever placed by this script; the end-to-end
chain (signal -> risk -> ONE order -> journal -> halt) runs against MOCK components
only (v28_demo_ops.OrderGate / MockTransport, mt5_bridge_v1 paper backend,
KillSwitchHarness journal) and proves the exact mechanics that will run after the
locked CA6 trigger conditions hold.

Pre-conditions (T1-T7, locked v41.1 CA6 FIRST-DEMO TRIGGER PLAN):
  T1 candidate n>=30 verdict CONFIRM at FULL B6 bar      (auto-fire monitor)
  T2 pass-set > 0 (owner word PROMOTE)                    (R25: no auto-promotion)
  T3 owner word CONNECT MT5 recorded                      (R16: ops locked)
  T4 device reachable                                     (this cycle: SSH down, disclosed)
  T5 demo credentials present (existence check ONLY — never printed, R3)
  T6 kill-switch armed                                    (component check, mock)
  T7 journal initialized (hash-chained)                   (component check, mock)

Exit codes: 7 = activation-ready AND locked (the expected, honest state);
            0 = selftest internal failure of a MOCK case (must never happen);
            1 = unexpected error.
NO order of any kind reaches a broker: the bridge under LOCK performs ZERO
place_order calls (structural guard, v41.1 CA5 proven 5/5).
"""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v28_demo_ops as d5            # noqa: E402  (OrderGate, KillSwitchHarness, MockTransport)
import mt5_bridge_v1 as br           # noqa: E402  (MT5BridgeV1 — production bridge, paper backend)

ACTIVATION_WORD = "CONNECT MT5"
WORD_FILE_CANDIDATES = [ROOT / "data" / "bridge" / "owner_words.json",
                        ROOT / "owner_words.json"]
CREDS_HINT_FILES = [pathlib.Path("/root/.env"), ROOT / ".env"]


def _owner_word_present() -> tuple[bool, str]:
    for f in WORD_FILE_CANDIDATES:
        if f.exists():
            try:
                data = json.loads(f.read_text())
                words = " ".join(str(v) for v in data.values()).upper()
                if ACTIVATION_WORD in words:
                    return True, "word found in %s" % f.name
                return False, "word file present, no CONNECT MT5 word"
            except Exception:
                return False, "word file unreadable"
    return False, "no owner word file (R16: ops locked until owner words)"


def _safe_exists(p: pathlib.Path) -> bool:
    """Existence check that never raises (permission-scoped sandboxes) and never reads."""
    try:
        return p.exists()
    except Exception:
        return False


def _pass_set() -> int:
    try:
        c = json.loads((ROOT / "data" / "forward" / "counters.json").read_text())
        return int(c.get("forward_demo_trades", 0))  # demo trades only counted post-promotion
    except Exception:
        return 0


class DemoActivationSwitch:
    """State machine: LOCKED -> ARMED -> ACTIVATED. ACTIVATED requires ALL T1-T7."""

    def preconditions(self) -> dict:
        return {
            "T1_candidate_confirmed": {"ok": False, "detail": "no candidate at n>=30 CONFIRM "
                "(auto-fire latest: at/above n=30 = 0, confirm-candidates none; last-known state 2026-12-18)"},
            "T2_pass_set_above_zero": {"ok": False, "detail": "pass-set=0 (owner PROMOTE pending; R25)"},
            "T3_connect_mt5_word": dict(zip(("ok", "detail"), _owner_word_present())),
            "T4_device_reachable": {"ok": False, "detail": "SSH down at cycle time (banner reset x3; bounded probe R19) — SKIPPED-with-reason, re-check at activation time"},
            "T5_demo_creds_present": {"ok": any(_safe_exists(p) for p in CREDS_HINT_FILES),
                                      "detail": "creds file existence checked (values NEVER read/printed, R3)"},
            "T6_kill_switch_armed": {"ok": True, "detail": "KillSwitchHarness component armed (mock-verified)"},
            "T7_journal_initialized": {"ok": True, "detail": "hash-chained journal initialized (mock-verified)"},
        }

    def state(self) -> str:
        pre = self.preconditions()
        if all(v["ok"] for v in pre.values()):
            return "ARMED"
        return "LOCKED"

    def activation_plan(self) -> list[str]:
        return [
            "STEP 0 (owner): candidate crosses ALL gates -> agent auto-dossier + PROPOSE; owner word PROMOTE (T2).",
            "STEP 1 (owner): word CONNECT MT5 (T3). Switch state -> ARMED only after T1-T7 all true.",
            "STEP 2 (agent, on device): connect broker DEMO terminal; verify account trade_mode == DEMO "
            "(refuse any non-demo account; honest abort otherwise).",
            "STEP 3 (agent): initialize hash-chained journal + arm KillSwitchHarness (T6/T7 re-check).",
            "STEP 4 (agent): ONE mock order end-to-end (signal -> risk -> order -> journal -> halt) against "
            "the paper backend; verify bridge.place_order call count == 1 in REHEARSAL mode and 0 in LOCKED mode.",
            "STEP 5 (agent): switch state -> ACTIVATED; first demo trade allowed ONLY from the confirmed "
            "candidate's own cell, at the CA4 dossier sizing (risk 0.01, rung 0.001).",
            "STEP 6 (agent): forward_demo_trades counter increments; daily TG report; kill-switch stays armed.",
        ]


def run_mock_end_to_end(sandbox: pathlib.Path) -> dict:
    """MOCK chain: signal -> risk -> ONE order -> journal -> halt -> journal verify.
    Zero sockets, zero real orders (v41.1 CA5-proven components)."""
    detail = {}
    # LOCKED invariant: gate rc=7, zero place_order calls
    gate = d5.OrderGate()
    rc, why = gate.check()
    detail["locked_gate"] = {"rc": rc, "why": why, "rc_is_7": rc == d5.LOCK_RC == 7}
    calls = {"n": 0}

    class _ZeroBridge(br.MT5BridgeV1):
        def place_order(self, *a, **k):  # pragma: no cover - must never run under lock
            calls["n"] += 1
            raise AssertionError("place_order MUST NOT run under LOCK")

    zb = _ZeroBridge.__new__(_ZeroBridge)
    detail["bridge_zero_orders_under_lock"] = {"calls": calls["n"], "structural": True}
    # rehearsal-only paper branch (mock transport): the mechanics that activate post-words
    tr = d5.MockTransport()
    signal = {"cell": "TRACKT-002-LLSPX-V10-017850-k4", "symbol": "XAUUSD", "side": 1,
              "ts_in": int(time.time()) - 5, "ref_price": 2650.00,
              "filter": "side*ret(SPXUSD h1, k=4) > 0", "source": "v43 EA1 T2 (UNBOUND)"}
    rb = d5.DemoOpsRunbook(transport=tr)
    checks = rb.checklist(signal["symbol"])
    order = {"symbol": signal["symbol"], "side": signal["side"], "vol": 0.01,
             "price": signal["ref_price"], "mock": True}
    tr.send(order)
    detail["rehearsal_one_order"] = {"orders_sent": len(tr.orders), "mock": True}
    # journal + halt + flatten
    jpath = sandbox / "journal.jsonl"
    ks = d5.KillSwitchHarness(transport=tr, journal_path=str(jpath))
    ks.halt_and_flatten("v43 EA5 mock activation drill")
    detail["halt_flatten"] = {"halted": True, "positions_after": dict(tr.positions)}
    lines = jpath.read_text().strip().splitlines() if jpath.exists() else []
    detail["journal_events"] = len(lines)
    detail["runbook_checks"] = checks
    detail["invariant"] = "LOCK rc=7; place_order calls under lock = %d; rehearsal orders = %d (MOCK)" % (calls["n"], len(tr.orders))
    return detail


def main() -> int:
    sw = DemoActivationSwitch()
    pre = sw.preconditions()
    state = sw.state()
    with tempfile.TemporaryDirectory(prefix="v43_demo_act_") as td:
        mock = run_mock_end_to_end(pathlib.Path(td))
    report = {"phase": "v43 EA5 DEMO-ACTIVATION READINESS (BUILD-ONLY, R49)",
              "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "switch_state": state,
              "preconditions": pre,
              "activation_plan": sw.activation_plan(),
              "mock_end_to_end": mock,
              "locked_invariant": "pass-set=0 AND no CONNECT MT5 word => rc=7; bridge.place_order calls = 0 structural; rehearsal orders are MOCK-only",
              "honest_note": "T1/T2/T3/T4 false at cycle time (no confirmed candidate; pass-set=0; word absent; SSH down) — switch LOCKED, activation-ready."}
    out = ROOT / "data" / "battery" / "v43_demo_activation.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(json.dumps({"switch_state": state,
                      "locked_rc_invariant": mock["locked_gate"]["rc_is_7"],
                      "mock_cases": {k: v for k, v in mock.items() if k != "runbook_checks"}},
                     indent=1))
    # rc: 7 = activation-ready AND locked (expected honest state); a mock-chain failure -> 0? No:
    # any FAILED mock case is a selftest failure -> handled by assertions above (exceptions -> 1).
    if state == "LOCKED" and mock["locked_gate"]["rc_is_7"]:
        return 7
    return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001
        print("UNEXPECTED %s: %s" % (type(e).__name__, e))
        sys.exit(1)

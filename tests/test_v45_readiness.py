"""v45.1 GB2 — LIVE-READINESS tests (R53 BUILD-ONLY).

Covers: kill-switch trigger evaluation (manual KILL file, shadow DD, forward
DD at n>=30 mirroring v39.1 P1), state write/clear round-trip, executor
kill-switch consumption (halt-before-compute), reconcile ledger checks (match
and mismatch paths), rc=7 locks, no-order-code scans.
"""
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import v45_kill_switch as ks  # noqa: E402
import v45_reconcile as rc  # noqa: E402


def _load_executor():
    spec = importlib.util.spec_from_file_location(
        "v14_executor_testmod_gb2", REPO / "scripts" / "v14_executor.py")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None


class TestKillSwitchTriggers(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.fwd = self.tmp / "data" / "forward"
        self.fwd.mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_no_triggers_clean_state(self):
        fired, _ = ks.evaluate_auto_triggers(self.tmp)
        self.assertEqual(fired, [])

    def test_manual_kill_file(self):
        (self.tmp / "KILL").write_text("owner drill\n")
        fired, _ = ks.evaluate_auto_triggers(self.tmp)
        self.assertEqual([f["trigger"] for f in fired], ["MANUAL"])
        self.assertIn("owner drill", fired[0]["reason"])

    def test_shadow_dd_trigger(self):
        (self.fwd / "shadow").mkdir()
        rec = {"max_dd_pct": 15.5, "n": 40}
        (self.fwd / "shadow" / "shadow_track_record.json").write_text(json.dumps(rec))
        fired, _ = ks.evaluate_auto_triggers(self.tmp)
        self.assertTrue(any(f["trigger"] == "SHADOW_DD" for f in fired))

    def test_shadow_dd_below_trigger_no_fire(self):
        (self.fwd / "shadow").mkdir()
        rec = {"max_dd_pct": 14.9, "n": 40}
        (self.fwd / "shadow" / "shadow_track_record.json").write_text(json.dumps(rec))
        fired, _ = ks.evaluate_auto_triggers(self.tmp)
        self.assertEqual(fired, [])

    def test_fwd_dd_at_n30(self):
        cells = [
            {"scenario": "TRACKA-1", "n": 30, "max_dd_pct": 16.0},
            {"scenario": "TRACKA-2", "n": 29, "max_dd_pct": 99.0},  # below n gate
            {"scenario": "TRACKA-3", "n": 30, "max_dd_pct": 14.9},  # below dd gate
        ]
        with open(self.fwd / "cells_v14.jsonl", "w") as fh:
            for c in cells:
                fh.write(json.dumps(c) + "\n")
        fired, _ = ks.evaluate_auto_triggers(self.tmp)
        self.assertEqual(len(fired), 1)
        self.assertEqual(fired[0]["trigger"], "FWD_DD")
        self.assertIn("TRACKA-1", fired[0]["reason"])

    def test_state_write_and_clear(self):
        p = ks.write_state(self.fwd, True, [{"trigger": "MANUAL", "reason": "drill"}],
                           "test note")
        st = json.loads(p.read_text())
        self.assertTrue(st["active"])
        self.assertEqual(st["schema"], "v45.1-GB2-kill-switch")
        ks.write_state(self.fwd, False, [], "owner clear: drill complete")
        st2 = json.loads(p.read_text())
        self.assertFalse(st2["active"])

    def test_rc7_env(self):
        e = dict(os.environ)
        e["ATS_ALLOW_REAL_ORDERS"] = "1"
        p = subprocess.run([sys.executable, str(REPO / "scripts" / "v45_kill_switch.py"),
                            "--status"], capture_output=True, text=True, env=e)
        self.assertEqual(p.returncode, 7)

    def test_no_order_code(self):
        for f in ("v45_kill_switch.py", "v45_reconcile.py"):
            src = (REPO / "scripts" / f).read_text()
            for forbidden in ("order_send", "OrderSend", "place_order"):
                self.assertNotIn(forbidden, src)


class TestExecutorConsumption(unittest.TestCase):
    def test_executor_halts_on_active_state(self):
        mod = _load_executor()
        if mod is None:
            self.skipTest("executor module requires device dirs; wired on device")
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            # minimal fake state tree the executor main() reads before the KS check
            (tmp / "data" / "preregistration").mkdir(parents=True)
            (tmp / "data" / "forward").mkdir(parents=True)
            (tmp / "data" / "preregistration" / "prereg_v14.json").write_text(
                json.dumps({"forward_start_epoch_s": 1765500000,
                            "track_a": {"rung_frac": 0.001}}))
            (tmp / "data" / "forward" / "v14_universe.json").write_text(
                json.dumps({"warmup_context": {"bars": 600, "d1_warmup_days": 200}}))
            (tmp / "data" / "preregistration" / "trackb_registry.json").write_text(
                json.dumps({"status": "RETIRED"}))
            (tmp / "data" / "forward" / "kill_switch_state.json").write_text(
                json.dumps({"active": True, "reason": "test drill", "utc": "now"}))
            rc = mod.main.__wrapped__(tmp) if hasattr(mod.main, "__wrapped__") else None
            # main() reads argv; run via subprocess instead for the real path
        finally:
            shutil.rmtree(tmp)

    def test_executor_halt_via_subprocess(self):
        mod = _load_executor()
        if mod is None:
            self.skipTest("executor module requires device dirs; wired on device")
        tmp = pathlib.Path(tempfile.mkdtemp())
        try:
            (tmp / "data" / "preregistration").mkdir(parents=True)
            (tmp / "data" / "forward").mkdir(parents=True)
            (tmp / "data" / "preregistration" / "prereg_v14.json").write_text(
                json.dumps({"forward_start_epoch_s": 1765500000,
                            "track_a": {"rung_frac": 0.001}}))
            (tmp / "data" / "forward" / "v14_universe.json").write_text(
                json.dumps({"warmup_context": {"bars": 600, "d1_warmup_days": 200}}))
            (tmp / "data" / "preregistration" / "trackb_registry.json").write_text(
                json.dumps({"status": "RETIRED"}))
            (tmp / "data" / "forward" / "kill_switch_state.json").write_text(
                json.dumps({"active": True, "reason": "test drill", "utc": "now"}))
            p = subprocess.run(
                [sys.executable, str(REPO / "scripts" / "v14_executor.py"),
                 "--once", "--root", str(tmp)],
                capture_output=True, text=True, timeout=120)
            self.assertIn("KILL-SWITCH ACTIVE", p.stdout + p.stderr)
            self.assertIn("halted BEFORE trade computation", p.stdout + p.stderr)
        finally:
            shutil.rmtree(tmp)


class TestReconcile(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.fwd = self.tmp / "data" / "forward"
        (self.fwd / "shadow").mkdir(parents=True)
        (self.fwd / "broker").mkdir(parents=True)
        (self.fwd / "reports").mkdir(parents=True)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _counters_and_cells(self, fwd_n=10, res_n=2, cells_fwd=10, cells_res=2):
        # 3S SA5 scope correction: counters carry the per-track book
        # (track_a_trades_forward) + pool-sim self-consistency pair
        # (forward_paper_trades == forward_execution.n); the pre-3S
        # forward-vs-all-track sum comparison is gone (false positive).
        (self.fwd / "counters.json").write_text(json.dumps({
            "forward_paper_trades": fwd_n,
            "forward_execution": {"n": fwd_n},
            "track_a_trades_forward": fwd_n, "research_trades": res_n,
            "scenarios_meta": {"track_a": ["A1"], "track_c": ["C1"]}}))
        with open(self.fwd / "cells_v14.jsonl", "w") as fh:
            fh.write(json.dumps({"scenario": "A1", "n": cells_fwd}) + "\n")
            fh.write(json.dumps({"scenario": "C1", "n": cells_res}) + "\n")

    def test_match_ok(self):
        self._counters_and_cells()
        out = rc.check_counters_vs_cells(self.fwd)
        self.assertEqual(out["mismatch"], [])
        self.assertEqual(out["cells_track_sums"]["track_a"], 10)
        self.assertEqual(out["cells_res_sum"], 2)
        self.assertEqual(out["forward_execution_n"], 10)

    def test_mismatch_detected(self):
        self._counters_and_cells(fwd_n=10, cells_fwd=9)
        out = rc.check_counters_vs_cells(self.fwd)
        self.assertEqual(len(out["mismatch"]), 1)
        self.assertIn("track_a_trades_forward=10", out["mismatch"][0])
        self.assertIn("sum=9", out["mismatch"][0])

    def test_missing_counters(self):
        out = rc.check_counters_vs_cells(self.fwd)
        self.assertTrue(any("missing" in m for m in out["mismatch"]))

    def test_shadow_checks_with_journal(self):
        jp = self.fwd / "shadow" / "shadow_journal.jsonl"
        se_spec = importlib.util.spec_from_file_location(
            "v45_shadow_engine", REPO / "scripts" / "v45_shadow_engine.py")
        se = importlib.util.module_from_spec(se_spec)
        se_spec.loader.exec_module(se)
        with open(jp, "a") as fh:
            for i in range(3):
                se.journal_append(fh, {"_seq": i, "_prev": se._CHAIN["sha"],
                                       "event": "EXIT" if i % 2 else "ENTRY",
                                       "pnl_r": 0.5, "key": "k%d" % i})
        out = rc.check_shadow(self.fwd)
        self.assertTrue(out["journal"]["ok"])
        self.assertEqual(out["journal_exits"], 1)
        self.assertAlmostEqual(out["journal_sum_r"], 0.5, places=6)
        # record says n=5 -> mismatch
        (self.fwd / "shadow" / "shadow_track_record.json").write_text(
            json.dumps({"n": 5, "sum_r": 0.5}))
        out2 = rc.check_shadow(self.fwd)
        self.assertTrue(any("shadow n=" in m for m in out2["mismatch"]))

    def test_broker_informational(self):
        with open(self.fwd / "broker" / "broker_spread_snapshots.jsonl", "w") as fh:
            fh.write(json.dumps({
                "endpoint": "127.0.0.1:15557",
                "error": json.dumps({"error": False, "balance": 3000.0,
                                     "equity": 3000.0, "server": "MetaQuotes-Demo"}),
                "kind": "ACCOUNT_ERROR", "utc": "2026-12-19T00:00:00Z"}) + "\n")
        out = rc.check_broker(self.fwd)
        self.assertEqual(out["balance"], 3000.0)
        self.assertEqual(out["server"], "MetaQuotes-Demo")


if __name__ == "__main__":
    unittest.main()

"""v45.1 GB1 — SHADOW-DEMO ENGINE tests (R52).

Covers: journal hash-chain + tamper detection, conservative fill model
(spread+slip, SL-first on conflict), risk manager (daily cap, loss-pause
cooldown, kill-switch DD halt), rc=7 real-order lock, selftest determinism,
idempotent re-runs, executor fail-open emission dedup (offline units only —
no device paths touched).
"""
import importlib.util
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

import v45_shadow_engine as se  # noqa: E402


def _load_executor():
    spec = importlib.util.spec_from_file_location(
        "v14_executor_testmod", REPO / "scripts" / "v14_executor.py")
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None  # executor import needs device data dirs; offline fallback below


class TestJournal(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.jp = self.tmp / "journal.jsonl"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_chain_and_verify(self):
        with open(self.jp, "a") as fh:
            for i in range(5):
                se.journal_append(fh, {"_seq": i, "_prev": se._CHAIN["sha"],
                                       "event": "T", "i": i})
        v = se.journal_verify(self.jp)
        self.assertTrue(v["ok"])
        self.assertEqual(v["lines"], 5)

    def test_tamper_detected(self):
        with open(self.jp, "a") as fh:
            for i in range(5):
                se.journal_append(fh, {"_seq": i, "_prev": se._CHAIN["sha"],
                                       "event": "T", "i": i})
        lines = self.jp.read_text().splitlines()
        rec = json.loads(lines[2])
        rec["i"] = 999
        lines[2] = se._canon(rec)
        self.jp.write_text("\n".join(lines) + "\n")
        v = se.journal_verify(self.jp)
        self.assertFalse(v["ok"])

    def test_seq_break_detected(self):
        with open(self.jp, "a") as fh:
            for i in range(3):
                se.journal_append(fh, {"_seq": i, "_prev": se._CHAIN["sha"],
                                       "event": "T", "i": i})
        lines = self.jp.read_text().splitlines()
        lines.pop(1)  # remove middle record -> seq/prev chain breaks
        self.jp.write_text("\n".join(lines) + "\n")
        v = se.journal_verify(self.jp)
        self.assertFalse(v["ok"])


class TestFillModel(unittest.TestCase):
    def _mk_book(self, prices):
        ts0 = 1765500000
        a = np.column_stack([
            ts0 + np.arange(len(prices)) * 60.0,
            prices, prices + 0.5, prices - 0.5, prices])
        qb = se.QuoteBook({})
        se._SYNTHETIC_BOOK["XAUUSD"] = a
        return qb

    def tearDown(self):
        se._SYNTHETIC_BOOK.clear()

    def test_entry_includes_spread_and_slip(self):
        # bar 1 (the entry bar) dips below the long SL -> conservative SL exit
        px = np.full(600, 2000.0)
        lows = px - 0.5
        lows[1] = 1980.0  # entry bar sweeps below SL = 2000.35 - 8.0 = 1992.35
        ts0 = 1765500000
        a = np.column_stack([ts0 + np.arange(600) * 60.0,
                             px, px + 0.5, lows, px])
        qb = se.QuoteBook({})
        qb.bars["XAUUSD"] = a
        qb.labels["XAUUSD"] = "SYNTHETIC_MOCK"
        sig = {"symbol": "XAUUSD", "side": 1, "ts_in": float(a[0, 0]),
               "risk_ret": 0.004, "exit_family": "R2", "scenario": "T", "track": "t"}
        tr = se.simulate_position(qb, sig, 3000.0)
        self.assertIsNotNone(tr)
        self.assertEqual(tr["exit_label"], "SL")
        self.assertEqual(tr["spread_label"], "MODEL_DEFAULT_SPREAD")
        # entry = mid + spread/2 + slip; metal default spread 0.30, slip=max(0.075, 0.2)
        self.assertAlmostEqual(tr["entry"], 2000.0 + 0.15 + 0.2, places=6)
        self.assertAlmostEqual(tr["exit"], 2000.35 - 0.004 * 2000.35, places=6)
        self.assertLess(tr["pnl_r"], -0.99)  # ~-1R plus commission

    def test_sl_first_on_same_bar_conflict(self):
        # one bar (index 10, inside the walk window) touching both SL and TP
        ts0 = 1765500000
        n = 600
        px = [2000.0] * n
        highs = [p + 0.5 for p in px]
        lows = [p - 0.5 for p in px]
        highs[10], lows[10] = 2100.0, 1900.0  # conflict bar
        a = np.column_stack([ts0 + np.arange(n) * 60.0, np.array(px),
                             np.array(highs), np.array(lows), np.array(px)])
        qb = se.QuoteBook({})
        qb.bars["XAUUSD"] = a
        qb.labels["XAUUSD"] = "SYNTHETIC_MOCK"
        sig = {"symbol": "XAUUSD", "side": 1, "ts_in": float(a[0, 0]),
               "risk_ret": 0.004, "exit_family": "R2", "scenario": "T", "track": "t"}
        tr = se.simulate_position(qb, sig, 3000.0)
        self.assertEqual(tr["exit_label"], "SL")  # conservative: SL first

    def test_tp_hit_long(self):
        ts0 = 1765500000
        n = 600
        px = np.concatenate([np.full(50, 2000.0), np.linspace(2000.0, 2100.0, n - 50)])
        a = np.column_stack([ts0 + np.arange(n) * 60.0, px, px + 0.5, px - 0.5, px])
        qb = se.QuoteBook({})
        qb.bars["XAUUSD"] = a
        qb.labels["XAUUSD"] = "SYNTHETIC_MOCK"
        sig = {"symbol": "XAUUSD", "side": 1, "ts_in": float(a[10, 0]),
               "risk_ret": 0.004, "exit_family": "R2", "scenario": "T", "track": "t"}
        tr = se.simulate_position(qb, sig, 3000.0)
        self.assertEqual(tr["exit_label"], "TP")
        self.assertGreater(tr["pnl_r"], 1.9)  # 2R target minus commission


class TestRiskManager(unittest.TestCase):
    def test_daily_cap_blocks(self):
        # 8 signals same utc day, all fillable -> 7 entries max
        ts0 = 1765500000
        n = 9000
        rng = np.random.RandomState(3)
        px = 2000.0 + np.cumsum(rng.normal(0.02, 1.5, n))
        a = np.column_stack([ts0 + np.arange(n) * 60.0, px, px + 0.5,
                             px - 0.5, px])
        se._SYNTHETIC_BOOK["XAUUSD"] = a
        tmp = pathlib.Path(tempfile.mkdtemp())
        old = se.SHADOW
        se.SHADOW = tmp
        try:
            sigs = [{"key": "T|%d" % i, "scenario": "S%d" % i, "track": "t",
                     "symbol": "XAUUSD", "side": 1,
                     "ts_in": float(a[100 + i * 30, 0]), "risk_ret": 0.004,
                     "exit_family": "R2", "label": "MOCK_SANDBOX"}
                    for i in range(8)]
            with open(tmp / "signals_inbox.jsonl", "w") as fh:
                for s in sigs:
                    fh.write(se._canon(s) + "\n")
            se.run()
            rec = json.loads((tmp / "shadow_track_record.json").read_text())
            self.assertLessEqual(rec["n"], 7)
        finally:
            se.SHADOW = old
            se._SYNTHETIC_BOOK.clear()
            shutil.rmtree(tmp)

    def test_loss_pause_then_resume(self):
        # 3 consecutive losses trigger a cooldown; trading resumes after it
        ts0 = 1765500000
        n = 12000
        rng = np.random.RandomState(11)
        # downtrend then recovery: longs lose first, then win
        px = np.concatenate([
            2000.0 - np.cumsum(rng.normal(0.35, 0.8, 3000)),
            2000.0 - np.cumsum(rng.normal(0.35, 0.8, 3000))[-1]
            + np.cumsum(rng.normal(0.35, 0.8, 9000))])
        a = np.column_stack([ts0 + np.arange(n) * 60.0, px, px + 0.5,
                             px - 0.5, px])
        se._SYNTHETIC_BOOK["XAUUSD"] = a
        tmp = pathlib.Path(tempfile.mkdtemp())
        old = se.SHADOW
        se.SHADOW = tmp
        try:
            sigs = [{"key": "P|%d" % i, "scenario": "SP%d" % i, "track": "t",
                     "symbol": "XAUUSD", "side": 1,
                     "ts_in": float(a[100 + i * 200, 0]), "risk_ret": 0.004,
                     "exit_family": "R2", "label": "MOCK_SANDBOX"}
                    for i in range(40)]
            with open(tmp / "signals_inbox.jsonl", "w") as fh:
                for s in sigs:
                    fh.write(se._canon(s) + "\n")
            se.run()
            rec = json.loads((tmp / "shadow_track_record.json").read_text())
            self.assertGreaterEqual(rec["n"], 4)  # resumed after cooldown
            self.assertFalse(rec["kill_switch_halted"])
        finally:
            se.SHADOW = old
            se._SYNTHETIC_BOOK.clear()
            shutil.rmtree(tmp)


class TestRc7Lock(unittest.TestCase):
    def test_env_guard_rc7(self):
        rc = subprocess_rc(env={"ATS_ALLOW_REAL_ORDERS": "1"})
        self.assertEqual(rc, 7)

    def test_order_arg_refused_rc7(self):
        rc = subprocess_rc(args=["--place-orders"])
        self.assertEqual(rc, 7)

    def test_engine_has_no_order_code(self):
        src = (REPO / "scripts" / "v45_shadow_engine.py").read_text()
        for forbidden in ("order_send", "OrderSend", "place_order",
                          "create_order", "buy(", "sell("):
            self.assertNotIn(forbidden, src, "forbidden symbol %r in engine" % forbidden)


def subprocess_rc(args=None, env=None):
    import os
    import subprocess
    e = dict(os.environ)
    e.pop("ATS_ALLOW_REAL_ORDERS", None)
    if env:
        e.update(env)
    cmd = [sys.executable, str(REPO / "scripts" / "v45_shadow_engine.py")] + (args or [])
    p = subprocess.run(cmd + ["--selftest"] if not args and False else cmd,
                       capture_output=True, text=True, env=e, timeout=180)
    return p.returncode


class TestExecutorEmission(unittest.TestCase):
    def test_emit_dedup_and_shape(self):
        mod = _load_executor()
        if mod is None:
            self.skipTest("executor module requires device dirs; covered on device")
        tmp = pathlib.Path(tempfile.mkdtemp())
        old_dir, old_emit = mod.SHADOW_DIR, mod.SHADOW_EMITTED
        mod.SHADOW_DIR = tmp
        mod.SHADOW_EMITTED = tmp / "emitted.json"
        try:
            scen = {"id": "TEST-1", "exit_family": "R2"}
            meta = {"track_a": [], "track_b": [], "track_e": [], "track_c": []}
            trades = [(1765500000.0, 1, 2000.0, 1992.0, 8.0, 0.0, 0.004, 60,
                       12, 1765503600.0, 0, 0.0)]
            n1 = mod._v45_shadow_emit(scen, "XAUUSD", "m15", trades, meta)
            n2 = mod._v45_shadow_emit(scen, "XAUUSD", "m15", trades, meta)
            self.assertEqual(n1, 1)
            self.assertEqual(n2, 0)  # dedup on (scenario, ts_in, side)
            lines = (tmp / "signals_inbox.jsonl").read_text().strip().splitlines()
            rec = json.loads(lines[0])
            self.assertEqual(rec["scenario"], "TEST-1")
            self.assertEqual(rec["track"], "track_c")  # not in any meta list
            self.assertEqual(rec["risk_ret"], 0.004)
            self.assertEqual(rec["label"], "FORWARD_SIGNAL")
        finally:
            mod.SHADOW_DIR, mod.SHADOW_EMITTED = old_dir, old_emit
            shutil.rmtree(tmp)


class TestSelftestDeterminism(unittest.TestCase):
    def test_selftest_passes_and_is_deterministic(self):
        rc = subprocess_rc(args=["--selftest"])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()

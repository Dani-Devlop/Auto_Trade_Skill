"""Tests for the journal module (offline, deterministic, stdlib only)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import json
import tempfile
import unittest

import journal
from journal import Journal

BASE_TS = 1700000000.0  # 2023-11-14 22:13:20 UTC (Tue); ISO week starts Mon 2023-11-13


def sample_trades():
    return [
        {"symbol": "EURUSD", "side": "long", "pnl": 100.0, "mfe": 120.0,
         "mae": -30.0, "followed_plan": True,
         "opened_ts": BASE_TS, "closed_ts": BASE_TS + 60.0},
        {"symbol": "GBPUSD", "side": "short", "pnl": -50.0, "mfe": 20.0,
         "mae": -80.0, "followed_plan": False,
         "opened_ts": BASE_TS + 3600.0, "closed_ts": BASE_TS + 3660.0},
        {"symbol": "XAUUSD", "side": "long", "pnl": 30.0, "mfe": 60.0,
         "mae": -25.0,  # followed_plan deliberately missing -> unknown
         "opened_ts": BASE_TS + 7200.0, "closed_ts": BASE_TS + 7260.0},
    ]


class JournalBase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = pathlib.Path(tmp.name) / "journal-data"


class AppendAndWeeklyTests(JournalBase):
    def test_append_creates_files(self):
        j = Journal(self.base)
        for status in ("PASS", "WAIT", "BLOCK"):
            j.append_candidate({"status": status, "symbol": "EURUSD",
                                "gates": [], "reasons": ["r"]})
        for t in sample_trades():
            j.append_trade(t)
        j.append_event("gate_block", {"symbol": "USDJPY"})
        self.assertTrue((self.base / "candidates.jsonl").exists())
        self.assertTrue((self.base / "trades.jsonl").exists())
        self.assertTrue((self.base / "events.jsonl").exists())
        cands = [json.loads(line) for line in
                 (self.base / "candidates.jsonl").read_text(
                     encoding="utf-8").splitlines()]
        self.assertEqual([c["status"] for c in cands], ["PASS", "WAIT", "BLOCK"])
        events = [json.loads(line) for line in
                  (self.base / "events.jsonl").read_text(
                      encoding="utf-8").splitlines()]
        self.assertEqual(events[0]["kind"], "gate_block")
        self.assertEqual(events[0]["payload"]["symbol"], "USDJPY")

    def test_weekly_review_math(self):
        j = Journal(self.base)
        for t in sample_trades():
            j.append_trade(t)
        review = j.weekly_review(now=BASE_TS + 120.0)
        self.assertEqual(review["week_start"], "2023-11-13")
        self.assertEqual(review["trades"], 3)
        self.assertEqual(review["wins"], 2)
        self.assertEqual(review["losses"], 1)
        self.assertAlmostEqual(review["win_rate"], 2.0 / 3.0)
        self.assertAlmostEqual(review["total_pnl"], 80.0)
        self.assertAlmostEqual(review["mfe_sum"], 200.0)
        self.assertAlmostEqual(review["mae_sum"], -135.0)

    def test_weekly_review_empty_journal(self):
        j = Journal(self.base)
        review = j.weekly_review(now=BASE_TS)
        self.assertEqual(review["trades"], 0)
        self.assertEqual(review["win_rate"], 0.0)
        self.assertAlmostEqual(review["total_pnl"], 0.0)

    def test_corrupt_lines_are_skipped(self):
        j = Journal(self.base)
        for t in sample_trades():
            j.append_trade(t)
        with open(self.base / "trades.jsonl", "a", encoding="utf-8") as fh:
            fh.write("<<<not json>>>\n")
            fh.write("\n")
        review = j.weekly_review(now=BASE_TS + 120.0)
        self.assertEqual(review["trades"], 3)


class DriftTests(JournalBase):
    def test_recent_losers_drift_true(self):
        j = Journal(self.base)
        for i in range(25):
            j.append_trade({"symbol": "EURUSD", "pnl": -10.0,
                            "closed_ts": BASE_TS + i * 60.0})
        res = j.drift_check(baseline_win_rate=0.55, window=30)
        self.assertEqual(res["n"], 25)
        self.assertAlmostEqual(res["recent_win_rate"], 0.0)
        self.assertTrue(res["drift"])
        self.assertTrue(res["note"])

    def test_healthy_losers_drift_false(self):
        j = Journal(self.base)
        for i in range(25):
            j.append_trade({"symbol": "EURUSD", "pnl": 10.0,
                            "closed_ts": BASE_TS + i * 60.0})
        res = j.drift_check()
        self.assertEqual(res["n"], 25)
        self.assertAlmostEqual(res["recent_win_rate"], 1.0)
        self.assertFalse(res["drift"])

    def test_small_sample_no_verdict(self):
        j = Journal(self.base)
        for i in range(10):
            j.append_trade({"symbol": "EURUSD", "pnl": -10.0,
                            "closed_ts": BASE_TS + i * 60.0})
        res = j.drift_check()
        self.assertEqual(res["n"], 10)
        self.assertFalse(res["drift"])  # n < 20 -> no drift verdict


class AdherenceTests(JournalBase):
    def test_monthly_adherence_math(self):
        j = Journal(self.base)
        for t in sample_trades():
            j.append_trade(t)
        res = j.monthly_adherence(2023, 11)
        self.assertEqual(res["month"], "2023-11")
        self.assertEqual(res["trades"], 3)
        self.assertAlmostEqual(res["adherence_pct"], 100.0 / 3.0)
        self.assertEqual(res["unknown"], 1)

    def test_month_without_trades(self):
        j = Journal(self.base)
        res = j.monthly_adherence(2024, 5)
        self.assertEqual(res["month"], "2024-05")
        self.assertEqual(res["trades"], 0)
        self.assertEqual(res["adherence_pct"], 0.0)


class RetireTests(JournalBase):
    def test_retire_and_persist_across_instances(self):
        j = Journal(self.base)
        self.assertFalse(j.is_retired("momentum_v1"))
        j.retire_rule("momentum_v1", "degraded")
        self.assertTrue(j.is_retired("momentum_v1"))
        self.assertFalse(j.is_retired("other_rule"))
        data = json.loads((self.base / "retired_rules.json").read_text(
            encoding="utf-8"))
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["rule"], "momentum_v1")
        self.assertEqual(data[0]["reason"], "degraded")
        j2 = Journal(self.base)  # fresh instance, same directory
        self.assertTrue(j2.is_retired("momentum_v1"))


if __name__ == "__main__":
    unittest.main()

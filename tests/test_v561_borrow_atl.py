"""PHASE 6C-FULL (v56.1) — RD borrow-ATL pins (decision-log, risk metrics,
risk policy drills, Alpaca fail-closed, LLM/sentiment secondary invariant).

Synthetic fixtures ONLY; deterministic; NO network; NO device-domain writes.
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v561_borrow_atl as ba          # noqa: E402
import v561_alpaca_paper as alp       # noqa: E402
import v541_news_veto as nv           # noqa: E402 (RD4 invariant source)


class TestRD0DecisionLog(unittest.TestCase):
    def test_chain_append_verify(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "dlog.jsonl"
            e1 = ba.dlog_append(p, {"ts": 1, "decision": "SKIP",
                                    "reason": "F4_regime veto", "cell": "TRACKDA-002"})
            e2 = ba.dlog_append(p, {"ts": 2, "decision": "ENTRY_SHADOW",
                                    "reason": "frozen filter pass", "cell": "TRACKDA-002"})
            self.assertEqual(e2["prev"], e1["sha"])
            v = ba.dlog_verify(p)
            self.assertTrue(v["chain_ok"])
            self.assertEqual(v["entries"], 2)

    def test_tamper_detected(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "dlog.jsonl"
            ba.dlog_append(p, {"ts": 1, "decision": "SKIP", "reason": "a"})
            ba.dlog_append(p, {"ts": 2, "decision": "SKIP", "reason": "b"})
            lines = p.read_text().splitlines()
            rec = json.loads(lines[1])
            rec["reason"] = "TAMPERED"
            lines[1] = json.dumps(rec, sort_keys=True)
            p.write_text("\n".join(lines) + "\n")
            v = ba.dlog_verify(p)
            self.assertFalse(v["chain_ok"])
            self.assertEqual(v["broken_at"], 1)


class TestRD2RiskMetrics(unittest.TestCase):
    def test_known_series(self):
        pnl = [1.0] * 90 + [-1.0] * 10
        m = ba.risk_metrics_R(pnl, rung_frac=0.001, equity=3000.0)
        self.assertEqual(m["n"], 100)
        self.assertAlmostEqual(m["exp_R"], 0.8, places=6)
        self.assertGreater(m["max_dd_pct"], 0.0)
        self.assertGreater(m["sharpe_ann"], 0.0)
        self.assertAlmostEqual(m["var99_R"], -1.0)  # 1st pct of this series

    def test_var_refused_small_n(self):
        m = ba.risk_metrics_R([1.0] * 90 + [-1.0] * 9)  # n=99
        self.assertIsNone(m["var99_R"])  # n < 100 => no VaR claim

    def test_var99_with_n100(self):
        rng = np.random.default_rng(11)
        pnl = list(rng.normal(0.1, 1.0, 200))
        m = ba.risk_metrics_R(pnl)
        self.assertIsNotNone(m["var99_R"])
        self.assertIsNotNone(m["cvar99_R"])
        self.assertLessEqual(m["cvar99_R"], m["var99_R"])

    def test_empty_safe(self):
        self.assertEqual(ba.risk_metrics_R([])["n"], 0)


class TestRD5RiskPolicy(unittest.TestCase):
    def test_defaults_fail_closed(self):
        pol = ba.load_policy(None)
        self.assertTrue(pol["require_owner_word_demo"])
        self.assertTrue(pol["require_owner_word_live"])
        self.assertEqual(pol["mode"], "paper")

    def test_tighten_allowed_relax_refused(self):
        pol = ba.load_policy(None)
        tighten = dict(pol); tighten["daily_loss_halt_pct"] = 3.0
        self.assertTrue(ba.validate_policy_change(pol, tighten, None)["allowed"])
        relax = dict(pol); relax["daily_loss_halt_pct"] = 9.0
        r = ba.validate_policy_change(pol, relax, None)
        self.assertFalse(r["allowed"])
        self.assertIn("REFUSED_RELAX_REQUIRES_OWNER_WORD", r["verdict"])
        r2 = ba.validate_policy_change(pol, relax, "OWNER_WORD_PLACEHOLDER")
        self.assertTrue(r2["allowed"])

    def test_word_removal_refused(self):
        pol = ba.load_policy(None)
        relax = dict(pol); relax["require_owner_word_live"] = False
        self.assertFalse(ba.validate_policy_change(pol, relax, None)["allowed"])

    def test_drill_fires(self):
        pol = ba.load_policy(None)
        d = ba.policy_drill(pol, {"dd_pct": 16.0}, day_loss_pct=6.0,
                            stale_cycles=9, duplicates=1)
        self.assertTrue(d["halt"])
        self.assertIn("daily_loss_halt", d["fires"])
        self.assertIn("max_dd_halt", d["fires"])
        self.assertIn("stale_kill", d["fires"])
        self.assertIn("duplicate_block", d["fires"])


class TestRD3AlpacaFailClosed(unittest.TestCase):
    def test_no_keys_raises(self):
        import os
        old = {k: os.environ.pop(k, None) for k in ("APCA_API_KEY_ID",
                                                    "APCA_API_SECRET_KEY")}
        try:
            with self.assertRaises(PermissionError):
                alp.connect()
        finally:
            for k, v in old.items():
                if v is not None:
                    os.environ[k] = v

    def test_order_stub_always_raises(self):
        with self.assertRaises(RuntimeError):
            alp.place_order(symbol="BTCUSDT", qty=0.001)

    def test_paper_only_and_no_live_string(self):
        src = (ROOT / "scripts/v561_alpaca_paper.py").read_text()
        self.assertIn("paper-api.alpaca.markets", src)
        self.assertNotIn("api.alpaca.markets/v2", src)  # live endpoint absent


class TestRD4SentimentSecondary(unittest.TestCase):
    def test_never_primary_invariant(self):
        inv = nv.layer_invariants()
        self.assertTrue(inv["sentiment_never_primary"])
        self.assertTrue(inv["social_never_signal_source"])

    def test_decision_log_records_defense_layer(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "d.jsonl"
            env = ba.dlog_append(p, {"ts": 1, "decision": "SKIP",
                                     "reason": "LLM validator SECONDARY downgrade",
                                     "defense_layer": "RD4_sentiment_secondary"})
            self.assertEqual(env["defense_layer"], "RD4_sentiment_secondary")


if __name__ == "__main__":
    unittest.main()

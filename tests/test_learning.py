"""Tests for the learning module (offline, deterministic, stdlib only)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import math
import unittest

from models import Candle
import learning
from learning import (
    extract_rule_candidates,
    evaluate_candidate,
    promote_or_retire,
    run_pipeline,
    load_seed_sources,
)

PARAGRAPH = (
    "Enter long when price rejects the demand zone with a bullish engulfing candle. "
    "Nice weather today, feels like summer. "
    "If price breaks above the prior high, target the next liquidity pool. "
    "Move stop to break even after 1R."
)


def trend_sine_candles(n=400):
    """Deterministic uptrend + sine oscillation series with fixed wicks."""
    out = []
    for i in range(n):
        p = 100.0 + 0.05 * i + 8.0 * math.sin(2.0 * math.pi * i / 40.0)
        out.append(Candle(ts=float(i), open=p - 0.05, high=p + 0.3,
                          low=p - 0.3, close=p + 0.05))
    return out


class ExtractRuleCandidatesTests(unittest.TestCase):
    def test_extracts_exactly_the_rule_sentences(self):
        cands = extract_rule_candidates(PARAGRAPH, source="book")
        self.assertEqual(len(cands), 3)  # 3 rule sentences, chit-chat dropped
        for c in cands:
            self.assertEqual(c["source"], "book")
            self.assertTrue(c["id"].startswith("rule-"))
            self.assertEqual(len(c["id"]), len("rule-") + 8)
            self.assertNotIn("Nice weather", c["text"])
            self.assertGreaterEqual(len(c["text"]), 15)
            self.assertLessEqual(len(c["text"]), 240)

    def test_ids_are_stable_across_calls(self):
        a = extract_rule_candidates(PARAGRAPH, source="book")
        b = extract_rule_candidates(PARAGRAPH, source="book")
        self.assertEqual([c["id"] for c in a], [c["id"] for c in b])

    def test_dedupe_by_normalized_text(self):
        text = PARAGRAPH + " " + "Move stop to break even after 1R."
        cands = extract_rule_candidates(text, source="book")
        self.assertEqual(len(cands), 3)

    def test_short_and_long_sentences_dropped(self):
        text = "Buy now. " + ("If " + "x " * 300) + "ok"
        self.assertEqual(extract_rule_candidates(text), [])

    def test_empty_text(self):
        self.assertEqual(extract_rule_candidates(""), [])


class EvaluateCandidateTests(unittest.TestCase):
    def test_default_evaluator_on_synthetic_series(self):
        candles = trend_sine_candles(400)
        metrics = evaluate_candidate({"id": "rule-x", "text": "t", "source": "s"},
                                     candles)
        for key in ("trades", "wins", "win_rate", "profit_factor",
                    "expectancy", "max_dd_pct"):
            self.assertIn(key, metrics)
        self.assertGreater(metrics["trades"], 0)
        self.assertGreaterEqual(metrics["win_rate"], 0.0)
        self.assertLessEqual(metrics["win_rate"], 1.0)
        self.assertGreaterEqual(metrics["profit_factor"], 0.0)
        self.assertGreaterEqual(metrics["expectancy"], metrics["expectancy"])
        self.assertGreaterEqual(metrics["max_dd_pct"], 0.0)

    def test_custom_backtest_fn_is_used(self):
        calls = []

        def stub(candidate, candles):
            calls.append(candidate["id"])
            return {"trades": 10, "wins": 6, "win_rate": 0.6,
                    "profit_factor": 1.5, "expectancy": 0.2, "max_dd_pct": 4.0}

        metrics = evaluate_candidate({"id": "rule-y", "text": "t", "source": "s"},
                                     [], backtest_fn=stub)
        self.assertEqual(calls, ["rule-y"])
        self.assertEqual(metrics["trades"], 10)
        self.assertAlmostEqual(metrics["win_rate"], 0.6)


class PromoteRetireTests(unittest.TestCase):
    def test_keep_testing_below_min_trades(self):
        self.assertEqual(
            promote_or_retire({"trades": 50, "profit_factor": 2.0,
                               "win_rate": 0.7}),
            "keep_testing")

    def test_promote(self):
        self.assertEqual(
            promote_or_retire({"trades": 300, "profit_factor": 1.6,
                               "win_rate": 0.58}),
            "promote")

    def test_retire(self):
        self.assertEqual(
            promote_or_retire({"trades": 300, "profit_factor": 0.8,
                               "win_rate": 0.4}),
            "retire")


class PipelineTests(unittest.TestCase):
    def test_run_pipeline_end_to_end(self):
        candles = trend_sine_candles(400)
        items = run_pipeline(PARAGRAPH, candles, source="book")
        self.assertEqual(len(items), 3)
        rank = {"promote": 0, "keep_testing": 1, "retire": 2}
        ranks = []
        for item in items:
            self.assertIn(item["decision"], rank)
            self.assertTrue(item["decision_reason"])
            self.assertIn("metrics", item)
            self.assertTrue(item["id"].startswith("rule-"))
            ranks.append(rank[item["decision"]])
        self.assertEqual(ranks, sorted(ranks))  # promote items first


class SeedSourcesTests(unittest.TestCase):
    def test_seed_sources_structure(self):
        data = load_seed_sources()
        for key in ("books", "youtube", "sites", "free_data"):
            self.assertIn(key, data)
            self.assertTrue(isinstance(data[key], list))
            self.assertTrue(data[key])
        self.assertEqual(
            data["note"],
            "Learn RULES, never copy signals or claimed backtests (doctrine §1.2).")
        self.assertEqual(data["books"][0],
                         "Trading in the Zone — Mark Douglas")
        self.assertIn("BabyPips", data["sites"])
        self.assertIn("Stooq", data["free_data"])


if __name__ == "__main__":
    unittest.main()

"""R6.2: promoted-set wiring tests (offline, deterministic)."""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

import unittest
import validated


class TestValidated(unittest.TestCase):
    def test_promoted_set_loads_and_matches_registry(self):
        reg = json.loads((pathlib.Path(validated.ROOT) / "learning/rules_registry.json").read_text())
        promoted_ids = sorted(r["id"] for r in reg["rules"] if r["status"] == "promoted")
        got = sorted(s.rule_id for s in validated.default_validated_strategies())
        self.assertEqual(got, promoted_ids)

    def test_promoted_rules_have_run_ids_and_cards(self):
        for entry in validated.load_promoted():
            self.assertTrue(entry.get("run_ids"), "promoted rule %s must cite run ids" % entry["id"])
            card = pathlib.Path(validated.ROOT) / entry["card_path"]
            self.assertTrue(card.exists(), "card missing for %s" % entry["id"])
            card_json = card.with_suffix(".json")
            self.assertTrue(card_json.exists())
            data = json.loads(card_json.read_text())
            self.assertEqual(data["decision"], "PROMOTED")
            self.assertGreaterEqual(data["aggregate"]["n_trades"], 200)
            self.assertGreaterEqual(data["aggregate"]["profit_factor"], 1.3)
            self.assertGreaterEqual(data["aggregate"]["win_rate"], 0.50)

    def test_validated_strategy_votes_on_synthetic_uptrend(self):
        for strat in validated.default_validated_strategies():
            self.assertIn("validated:", strat.name)
            # minimal interface check: evaluate() returns a StrategyVote
            from models import StrategyVote
            vote = strat.evaluate({}, {}, {})
            self.assertIsInstance(vote, StrategyVote)


if __name__ == "__main__":
    unittest.main()


class TestPassRegistryConsistency(unittest.TestCase):
    """v9 F6: StrategyAfterPassedBackTest.md is the executable registry; the
    in-code promoted set must match its declared PASS SET exactly."""

    def test_declared_count_matches_loader(self):
        import re
        text = (pathlib.Path(validated.ROOT) / "StrategyAfterPassedBackTest.md").read_text()
        m = re.search(r"PASS SET:\s*\*\*(\d+) STRATEG", text)
        self.assertIsNotNone(m, "registry must declare its PASS SET banner")
        self.assertEqual(validated.load_passed_ids(), [])
        self.assertEqual(len(validated.load_promoted()), int(m.group(1)))

    def test_honest_zero_means_no_voters(self):
        self.assertEqual(validated.default_validated_strategies(), [])

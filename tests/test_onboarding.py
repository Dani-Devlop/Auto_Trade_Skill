"""Onboarding tests: defaults, validation, suggestion, file output."""
import json
import tempfile
import unittest
from pathlib import Path

from onboarding import (default_config, run_onboarding, load_config,
                        suggest_risk, QUESTIONS)


class TestDefaults(unittest.TestCase):
    def test_seventeen_questions_safe_defaults(self):
        cfg = default_config()
        self.assertEqual(cfg["style"], "hybrid")
        self.assertEqual(cfg["markets"], ["forex_majors", "XAUUSD"])
        self.assertEqual(cfg["tf_ladder"], "AUTO")
        self.assertEqual(cfg["session"], "AUTO")
        self.assertEqual(cfg["risk_per_trade_pct"], 1.0)
        self.assertEqual(cfg["daily_max_losing_trades"], 3)
        self.assertEqual(cfg["weekly_max_losing_trades"], 7)
        self.assertEqual(cfg["daily_drawdown_cap_pct"], 15.0)
        self.assertEqual(cfg["consecutive_loss_pause"], 3)
        self.assertEqual(cfg["max_concurrent_trades"], 4)
        self.assertEqual(cfg["personality"], "balanced")
        self.assertEqual(cfg["goals"], ["growth", "learning", "validation"])
        self.assertEqual(cfg["gate_strictness"], "standard")
        self.assertEqual(cfg["max_effective_leverage"], 10.0)
        self.assertEqual(cfg["min_strategy_consensus"], 2)
        self.assertFalse(cfg["turbo_mode"])
        self.assertFalse(cfg["live_mode"])
        self.assertEqual(cfg["min_rr"], 3.0)

    def test_no_secrets_in_config(self):
        blob = json.dumps(default_config()).lower()
        for needle in ["ghp_", "password", "token", "bot_token", "mt5_login"]:
            self.assertNotIn(needle, blob)


class TestRunOnboarding(unittest.TestCase):
    def test_answers_override_defaults_and_save(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "config.json"
            cfg = run_onboarding(answers={"style": "swing",
                                          "risk_per_trade_pct": 0.5,
                                          "gate_strictness": "strict"},
                                 echo=lambda s: None, save_path=path)
            self.assertEqual(cfg["style"], "swing")
            self.assertEqual(cfg["risk_per_trade_pct"], 0.5)
            self.assertEqual(cfg["gate_strictness"], "strict")
            saved = json.loads(path.read_text())
            self.assertEqual(saved["style"], "swing")
            # untouched defaults remain
            self.assertEqual(saved["daily_max_losing_trades"], 3)

    def test_unknown_answer_id_raises(self):
        with self.assertRaises(ValueError):
            run_onboarding(answers={"not_a_question": 1}, echo=lambda s: None,
                           save_path=Path(tempfile.mkdtemp()) / "c.json")

    def test_invalid_risk_rejected(self):
        with self.assertRaises(ValueError):
            run_onboarding(answers={"risk_per_trade_pct": 99.0},
                           echo=lambda s: None,
                           save_path=Path(tempfile.mkdtemp()) / "c.json")

    def test_turbo_enables_crypto(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = run_onboarding(answers={"turbo_mode": True}, echo=lambda s: None,
                                 save_path=Path(td) / "c.json")
            self.assertTrue(cfg["turbo_mode"])
            self.assertTrue(cfg["crypto_enabled"])

    def test_interactive_enter_accepts_default(self):
        with tempfile.TemporaryDirectory() as td:
            inputs = iter([""] * len(QUESTIONS))
            cfg = run_onboarding(answers=None, input_fn=lambda prompt: next(inputs),
                                 echo=lambda s: None, save_path=Path(td) / "c.json")
            self.assertEqual(cfg["style"], "hybrid")

    def test_suggest_risk_small_balances(self):
        self.assertEqual(suggest_risk(50), 0.5)
        self.assertEqual(suggest_risk(500), 0.75)
        self.assertEqual(suggest_risk(5000), 1.0)

    def test_load_config_falls_back_to_defaults(self):
        cfg = load_config(Path(tempfile.mkdtemp()) / "missing.json")
        self.assertEqual(cfg["risk_per_trade_pct"], 1.0)


if __name__ == "__main__":
    unittest.main()

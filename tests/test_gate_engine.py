"""Gate engine unit tests: PASS/WAIT/BLOCK, G12, hard blocks non-overridable."""
import unittest

from tests.helpers import make_candidate, example_a_account, fixture_costs
from models import Account
from gate_engine import GateEngine

CONFIG = {
    "risk_per_trade_pct": 1.0, "daily_max_losing_trades": 3,
    "weekly_max_losing_trades": 7, "daily_drawdown_cap_pct": 15.0,
    "consecutive_loss_pause": 3, "max_concurrent_trades": 4,
    "gate_strictness": "standard", "min_rr": 3.0,
    "max_effective_leverage": 10.0, "min_strategy_consensus": 2,
    "turbo_mode": False, "news_mode": False, "session_min_quality": 0.5,
    "total_open_risk_cap_pct": 6.0,
}


class TestPassWaitBlock(unittest.TestCase):
    def setUp(self):
        self.acct = example_a_account()
        self.eng = GateEngine(CONFIG)

    def test_clean_candidate_passes_8_plus(self):
        cand, extra = make_candidate("S", hit_prob=0.7, entry=100.0, stop=99.5,
                                     target=102.5, session_quality=0.9,
                                     sentiment_score=None)
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "PASS")
        self.assertGreaterEqual(d.passed_count(), 8)
        self.assertIn("passed", d.reasons[0])

    def test_wait_when_below_threshold(self):
        cand, extra = make_candidate("W", hit_prob=0.6, entry=100.0, stop=99.0,
                                     target=103.0, zone_kind="SR", evidence=(),
                                     session_quality=0.3, sentiment_score=0.2,
                                     open_symbols=("corr",), correlated_symbols=("corr",))
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "WAIT")
        self.assertLess(d.passed_count(), 8)
        self.assertIn("patience is a feature", d.reasons[0])
        self.assertEqual(d.hard_blocks, [])

    def test_block_rr_below_min(self):
        cand, extra = make_candidate("R", hit_prob=0.7, entry=100.0, stop=99.0,
                                     target=101.5, session_quality=0.9)
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(any("R:R" in hb for hb in d.hard_blocks))

    def test_block_news_window(self):
        cand, extra = make_candidate("N", hit_prob=0.7, entry=100.0, stop=99.5,
                                     target=102.5, session_quality=0.9, news_blocked=True)
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(any("news window" in hb for hb in d.hard_blocks))
        g6 = next(g for g in d.gates if g.gate_id == "G6")
        self.assertFalse(g6.passed)

    def test_block_effective_leverage_cap(self):
        cand, extra = make_candidate("L", hit_prob=0.7, entry=100.0, stop=99.905,
                                     target=102.5, risk_amount=0.05,
                                     session_quality=0.9)
        # stop_frac 0.00095 -> notional ~52.6 -> eff leverage ~10.5x > 10x cap
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(any("leverage" in hb for hb in d.hard_blocks))

    def test_block_margin_breach(self):
        cand, extra = make_candidate("M", hit_prob=0.7, entry=100.0, stop=99.5,
                                     target=102.5, risk_amount=0.05,
                                     session_quality=0.9)
        extra["free_margin"] = 0.5  # margin needed 1.0 > 0.5
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(any("margin" in hb for hb in d.hard_blocks))

    def test_block_turbo_disabled_high_leverage_crypto(self):
        cand, extra = make_candidate("BTCUSD", hit_prob=0.7, entry=60000.0,
                                     stop=59520.0, target=61800.0,
                                     risk_amount=12.0, session_quality=0.8,
                                     margin_leverage=50)
        d = self.eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "BLOCK")
        self.assertTrue(any("turbo" in hb for hb in d.hard_blocks))


class TestExternalG12(unittest.TestCase):
    def setUp(self):
        self.acct = Account(balance=1000.0, equity=1000.0)

    def _external(self, g12_score, session_quality=0.9, sentiment=None):
        cand, extra = make_candidate("X", hit_prob=0.75, entry=100.0, stop=99.5,
                                     target=102.5, session_quality=session_quality,
                                     sentiment_score=sentiment)
        cand["external"] = True
        cand["source"] = {"id": "tg-1", "g12_score": g12_score, "history_n": 40}
        cand["costs"] = fixture_costs(10.0, 0.004)  # matches engine-derived notional
        return cand, extra

    def test_external_requires_9_gates_and_g12(self):
        eng = GateEngine(CONFIG)
        cand, extra = self._external(g12_score=0.8)
        d = eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "PASS")
        self.assertGreaterEqual(d.passed_count(), 9)
        g12 = next(g for g in d.gates if g.gate_id == "G12")
        self.assertTrue(g12.passed)

    def test_external_g12_fail_blocks_pass_even_with_gates(self):
        eng = GateEngine(CONFIG)
        cand, extra = self._external(g12_score=0.3)
        d = eng.evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d.status, "WAIT")
        g12 = next(g for g in d.gates if g.gate_id == "G12")
        self.assertFalse(g12.passed)

    def test_external_needs_nine_gates_not_eight(self):
        eng = GateEngine(CONFIG)
        cand, extra = self._external(g12_score=0.8, session_quality=0.4,
                                     sentiment=0.3)  # G7+G11 fail -> 9 of G1-G11
        d = eng.evaluate(cand, self.acct, extra=extra)
        core = sum(1 for g in d.gates if g.passed and g.gate_id != "G12")
        self.assertEqual(core, 9)  # exactly 9 of G1-G11 -> external PASS
        self.assertEqual(d.status, "PASS")
        cand2, extra2 = self._external(g12_score=0.8, session_quality=0.4,
                                       sentiment=0.2)
        cand2["confluence_evidence"] = []
        cand2["zones"] = [{"kind": "SR", "tf": "H1", "top": 100.2,
                           "bottom": 99.8, "prob": 0.5}]  # G2 also fails -> 8
        d2 = eng.evaluate(cand2, self.acct, extra=extra2)
        core2 = sum(1 for g in d2.gates if g.passed and g.gate_id != "G12")
        self.assertEqual(core2, 8)
        self.assertEqual(d2.status, "WAIT")

    def test_relaxed_and_strict_thresholds(self):
        relaxed = dict(CONFIG, gate_strictness="relaxed")
        strict = dict(CONFIG, gate_strictness="strict")
        cand, extra = make_candidate("T", hit_prob=0.7, entry=100.0, stop=99.0,
                                     target=103.0, zone_kind="SR", evidence=(),
                                     session_quality=0.3, sentiment_score=0.2,
                                     open_symbols=("corr",), correlated_symbols=("corr",))
        # 7 gates pass -> relaxed threshold 7 => PASS; standard 8 / strict 10 => WAIT
        d_relaxed = GateEngine(relaxed).evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d_relaxed.status, "PASS")
        self.assertEqual(d_relaxed.passed_count(), 7)
        d_std = GateEngine(CONFIG).evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d_std.status, "WAIT")
        d_strict = GateEngine(strict).evaluate(cand, self.acct, extra=extra)
        self.assertEqual(d_strict.status, "WAIT")
        self.assertLess(d_strict.passed_count(), 10)


if __name__ == "__main__":
    unittest.main()

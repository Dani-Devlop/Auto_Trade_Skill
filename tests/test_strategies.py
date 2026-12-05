"""Tests for strategy-library: independent strategy votes and consensus."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import unittest

from models import Candle, Costs, StrategyVote
import strategies


def bar_candles(closes, wick=0.3):
    """Build candles from explicit closes (open = previous close)."""
    out = []
    prev = closes[0]
    for i, c in enumerate(closes):
        open_ = prev
        out.append(Candle(float(i), open_, max(open_, c) + wick,
                          min(open_, c) - wick, c))
        prev = c
    return out


def rows_to_candles(rows):
    """Build candles from (open, high, low, close) tuples."""
    return [Candle(float(i), o, h, l, c) for i, (o, h, l, c) in enumerate(rows)]


def swept_equal_highs_fixture():
    """11 M5 candles: two equal highs at 105.0 then a sweep-and-reject bar."""
    rows = [
        (100.0, 100.6, 99.4, 100.2),
        (100.2, 101.8, 100.0, 101.5),
        (101.5, 105.0, 101.3, 104.6),   # fractal high #1
        (104.6, 104.4, 103.2, 103.5),
        (103.5, 104.0, 102.6, 103.8),
        (103.8, 103.6, 102.4, 102.6),
        (102.6, 104.2, 102.2, 104.0),
        (104.0, 105.0, 103.8, 104.5),   # fractal high #2 (equal high)
        (104.5, 104.3, 103.4, 103.7),
        (103.7, 104.0, 103.05, 103.3),
        (103.3, 105.4, 103.12, 103.2),  # sweep: high > 105.0, close rejected
    ]
    return rows_to_candles(rows)


def break_retest_fixture():
    """9 H1 candles: fractal high 105.0, break at bar 5, retest at bar 7."""
    rows = [
        (100.0, 100.5, 99.5, 100.2),
        (100.2, 101.5, 100.0, 101.3),
        (101.3, 105.0, 101.2, 104.8),   # fractal high 105.0
        (104.8, 104.9, 103.8, 104.2),
        (104.2, 104.6, 104.0, 104.5),
        (104.5, 106.4, 104.4, 106.2),   # break: close 106.2 > 105.0
        (106.2, 106.6, 105.8, 106.0),
        (106.0, 106.2, 104.9, 105.1),   # retest: |105.1 - 105.0| <= 0.2*ATR
        (105.1, 105.6, 104.8, 105.4),
    ]
    return rows_to_candles(rows)


class TestZoneRetestStrategy(unittest.TestCase):
    """zone-retest votes with the surgery direction_hint on zone retests."""

    def test_votes_long_on_demand_retest(self):
        """Price inside a demand zone + hint long -> long vote at zone prob."""
        surgery = {
            "symbol": "TEST",
            "bias": {"W1": "up", "D1": "up"},
            "direction_hint": "long",
            "zones": [{"kind": "demand", "tf": "M15", "top": 98.2, "bottom": 97.5,
                       "prob": 0.7, "note": "fractal low at index 4 precedes up-move"}],
            "displacement": {"ratio": 0.5, "present": False},
            "trigger": None,
            "invalidation": None,
            "notes": [],
        }
        candles_by_tf = {"M15": bar_candles([99.8 - 0.12 * i for i in range(16)])}
        vote = strategies.ZoneRetestStrategy().evaluate(surgery, candles_by_tf, {})
        self.assertEqual(vote.strategy, "zone-retest")
        self.assertEqual(vote.direction, "long")
        self.assertAlmostEqual(vote.confidence, 0.7, places=9)
        joined = " ".join(vote.reasons)
        self.assertIn("demand", joined)
        self.assertIn("M15", joined)

    def test_no_opinion_without_hint(self):
        """Without a direction_hint the strategy abstains."""
        surgery = {"zones": [{"kind": "demand", "tf": "M15", "top": 98.2,
                              "bottom": 97.5, "prob": 0.7, "note": ""}]}
        candles_by_tf = {"M15": bar_candles([99.8 - 0.12 * i for i in range(16)])}
        vote = strategies.ZoneRetestStrategy().evaluate(surgery, candles_by_tf, {})
        self.assertIsNone(vote.direction)
        self.assertEqual(vote.confidence, 0.0)


class TestBreakRetestStrategy(unittest.TestCase):
    """break-retest detects a structural break then retest."""

    def test_votes_long_after_break_and_retest(self):
        """Break above fractal high then retest -> long vote, confidence 0.6."""
        candles_by_tf = {"H1": break_retest_fixture()}
        vote = strategies.BreakRetestStrategy().evaluate({}, candles_by_tf, {})
        self.assertEqual(vote.strategy, "break-retest")
        self.assertEqual(vote.direction, "long")
        self.assertAlmostEqual(vote.confidence, 0.6, places=9)
        joined = " ".join(vote.reasons)
        self.assertIn("broke above fractal high", joined)
        self.assertIn("retest", joined)

    def test_no_opinion_on_calm_series(self):
        """A steadily rising series without break/retest abstains."""
        candles = bar_candles([100.0 + 0.05 * i for i in range(20)])
        vote = strategies.BreakRetestStrategy().evaluate({}, {"H1": candles}, {})
        self.assertIsNone(vote.direction)


class TestLiquiditySweepStrategy(unittest.TestCase):
    """liquidity-sweep reversal votes on swept pools."""

    def setUp(self):
        """Share the swept equal-highs fixture across the sweep tests."""
        self.candles_by_tf = {"M5": swept_equal_highs_fixture()}

    def test_votes_short_on_swept_equal_highs(self):
        """Buy-side pool swept and rejected -> short vote, confidence 0.55."""
        surgery = {"displacement": {"ratio": 0.3, "present": False}}
        vote = strategies.LiquiditySweepStrategy().evaluate(
            surgery, self.candles_by_tf, {})
        self.assertEqual(vote.strategy, "liquidity-sweep")
        self.assertEqual(vote.direction, "short")
        self.assertAlmostEqual(vote.confidence, 0.55, places=9)
        self.assertIn("buy-side", " ".join(vote.reasons))

    def test_displacement_boosts_confidence(self):
        """With displacement present the sweep confidence rises to 0.75."""
        surgery = {"displacement": {"ratio": 0.8, "present": True}}
        vote = strategies.LiquiditySweepStrategy().evaluate(
            surgery, self.candles_by_tf, {})
        self.assertEqual(vote.direction, "short")
        self.assertAlmostEqual(vote.confidence, 0.75, places=9)

    def test_no_opinion_without_pools(self):
        """No liquidity pools -> abstain."""
        candles = bar_candles([100.0 + 0.05 * i for i in range(20)])
        vote = strategies.LiquiditySweepStrategy().evaluate({}, {"M5": candles}, {})
        self.assertIsNone(vote.direction)


class TestTrendPullbackStrategy(unittest.TestCase):
    """trend-pullback votes with regime strength on ema20 pullbacks."""

    def test_votes_long_on_uptrend_pullback(self):
        """Regime up + close near ema20 -> long vote at regime strength."""
        regime = {"trend": "up", "strength": 0.8, "atr": 1.0, "ema20": 100.0,
                  "ema50": 99.0, "ema200": 97.0, "ema200_partial": False, "bars": 20}
        candles_by_tf = {"H1": bar_candles([99.5 + 0.04 * i for i in range(20)])}
        vote = strategies.TrendPullbackStrategy().evaluate({}, candles_by_tf, regime)
        self.assertEqual(vote.strategy, "trend-pullback")
        self.assertEqual(vote.direction, "long")
        self.assertAlmostEqual(vote.confidence, 0.8, places=9)

    def test_votes_short_on_downtrend_pullback(self):
        """Regime down + close near ema20 -> short vote at regime strength."""
        regime = {"trend": "down", "strength": 0.6, "atr": 1.0, "ema20": 100.0,
                  "ema50": 101.0, "ema200": 103.0, "ema200_partial": False, "bars": 20}
        candles_by_tf = {"H1": bar_candles([101.0 - 0.03 * i for i in range(20)])}
        vote = strategies.TrendPullbackStrategy().evaluate({}, candles_by_tf, regime)
        self.assertEqual(vote.direction, "short")
        self.assertAlmostEqual(vote.confidence, 0.6, places=9)

    def test_no_opinion_when_far_from_ema20(self):
        """Close far from ema20 -> abstain even in an uptrend."""
        regime = {"trend": "up", "strength": 0.8, "atr": 1.0, "ema20": 100.0,
                  "ema50": 99.0, "ema200": 97.0, "ema200_partial": False, "bars": 20}
        candles_by_tf = {"H1": bar_candles([99.5 + 0.13 * i for i in range(20)])}
        vote = strategies.TrendPullbackStrategy().evaluate({}, candles_by_tf, regime)
        self.assertIsNone(vote.direction)


class TestConsensus(unittest.TestCase):
    """consensus_count and agree_directions aggregation."""

    def test_consensus_count_and_agree_directions(self):
        """Two longs and one short count and map correctly."""
        votes = [
            StrategyVote("zone-retest", "long", 0.7, ["r"]),
            StrategyVote("trend-pullback", "long", 0.8, ["r"]),
            StrategyVote("liquidity-sweep", "short", 0.55, ["r"]),
        ]
        self.assertEqual(strategies.consensus_count(votes, "long"), 2)
        self.assertEqual(strategies.consensus_count(votes, "short"), 1)
        self.assertEqual(
            strategies.agree_directions(votes),
            {"long": ["zone-retest", "trend-pullback"],
             "short": ["liquidity-sweep"]})

    def test_consensus_counts_each_strategy_once(self):
        """Duplicate strategy names count once (independent strategies)."""
        votes = [
            StrategyVote("dup", "long", 0.5, []),
            StrategyVote("dup", "long", 0.5, []),
            StrategyVote("other", "long", 0.5, []),
        ]
        self.assertEqual(strategies.consensus_count(votes, "long"), 2)
        self.assertEqual(strategies.agree_directions(votes), {"long": ["dup", "other"]})

    def test_none_votes_ignored(self):
        """No-opinion votes never enter the consensus."""
        votes = [StrategyVote("a", None, 0.0, [])]
        self.assertEqual(strategies.consensus_count(votes, "long"), 0)
        self.assertEqual(strategies.agree_directions(votes), {})


class TestSynthesizeCandidate(unittest.TestCase):
    """synthesize_candidate assembly for the gate engine."""

    def _surgery_and_votes(self):
        """Shared surgery dict and 2-long/1-short vote set."""
        surgery = {
            "bias": {"W1": "up", "D1": "up"},
            "direction_hint": "long",
            "zones": [{"kind": "demand", "tf": "M15", "top": 98.2, "bottom": 97.5,
                       "prob": 0.7, "note": "demand zone retest"}],
            "trigger": {"type": "engulfing_bull", "tf": "M15", "price": 98.6,
                        "direction": "long", "confirmed": True,
                        "zone_kind": "demand"},
            "displacement": {"ratio": 0.7, "present": True},
        }
        votes = [
            StrategyVote("zone-retest", "long", 0.7, ["zone retest"]),
            StrategyVote("trend-pullback", "long", 0.8, ["ema20 pullback"]),
            StrategyVote("liquidity-sweep", "short", 0.55, ["sweep"]),
        ]
        return surgery, votes

    def test_rr_and_fields(self):
        """entry 100 / stop 98 / target 110 -> rr 5.0 and full field set."""
        surgery, votes = self._surgery_and_votes()
        cand = strategies.synthesize_candidate(
            "EURUSD", surgery, votes, 100.0, 98.0, 110.0, 0.6)
        self.assertAlmostEqual(cand["rr"], 5.0, places=9)
        self.assertEqual(cand["direction"], "long")
        self.assertEqual(cand["symbol"], "EURUSD")
        self.assertAlmostEqual(cand["entry"], 100.0, places=9)
        self.assertAlmostEqual(cand["stop"], 98.0, places=9)
        self.assertAlmostEqual(cand["target"], 110.0, places=9)
        self.assertAlmostEqual(cand["hit_prob"], 0.6, places=9)
        self.assertEqual(cand["zone_tf"], "M15")
        self.assertEqual(cand["trigger_tf"], "M15")
        self.assertFalse(cand["external"])
        self.assertIsNone(cand["source"])
        self.assertEqual(cand["bias_by_tf"], {"W1": "up", "D1": "up"})
        self.assertEqual(len(cand["strategy_votes"]), 3)
        self.assertTrue(any("demand zone retest" in e
                            for e in cand["confluence_evidence"]))

    def test_rr_zero_when_stop_equals_entry(self):
        """A degenerate stop == entry yields rr 0.0 instead of dividing by zero."""
        cand = strategies.synthesize_candidate("X", {}, [], 100.0, 100.0, 110.0, 0.5)
        self.assertEqual(cand["rr"], 0.0)

    def test_costs_breakdown_included(self):
        """A Costs dataclass is rendered as its breakdown dict."""
        cand = strategies.synthesize_candidate(
            "X", {}, [], 100.0, 98.0, 110.0, 0.5, costs=Costs(spread=0.1))
        self.assertAlmostEqual(cand["costs"]["total"], 0.1, places=9)


class TestEvaluateAll(unittest.TestCase):
    """The default independent strategy set."""

    def test_four_independent_votes(self):
        """Four strategies vote once each and abstain on a calm range input."""
        candles = bar_candles([100.0 + 0.05 * i for i in range(20)])
        regime = {"trend": "range", "strength": 0.0, "atr": 0.4,
                  "ema20": 100.0, "ema50": 100.0, "ema200": 100.0,
                  "ema200_partial": True, "bars": 20}
        votes = strategies.evaluate_all({}, {"H1": candles}, regime)
        self.assertEqual(len(votes), 4)
        self.assertEqual(len({v.strategy for v in votes}), 4)
        self.assertTrue(all(v.direction is None for v in votes))


if __name__ == "__main__":
    unittest.main()

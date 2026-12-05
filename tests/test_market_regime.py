"""Tests for market-regime: deterministic synthetic series, stdlib only."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import math
import unittest

from models import Candle
import market_regime


def synth_candles(n, base=100.0, drift=0.0, amp=1.0, period=9.0, wick=0.4):
    """Deterministic synthetic candles: close = base + drift*i + amp*sin(i/period)."""
    candles = []
    prev_close = base
    for i in range(n):
        close = base + drift * i + amp * math.sin(i / period)
        open_ = prev_close
        candles.append(Candle(ts=float(i), open=open_,
                              high=max(open_, close) + wick,
                              low=min(open_, close) - wick,
                              close=close))
        prev_close = close
    return candles


UP_KW = dict(base=100.0, drift=0.4, amp=1.2, period=9.0)
DOWN_KW = dict(base=250.0, drift=-0.4, amp=1.2, period=9.0)
FLAT_KW = dict(base=100.0, drift=0.0, amp=1.0, period=6.0)
BIAS_UP_KW = dict(base=80.0, drift=0.15, amp=1.5, period=7.0)


class TestEmaAtr(unittest.TestCase):
    """EMA and ATR primitives."""

    def test_ema_seed_and_length(self):
        """ema returns the same length, seeds with SMA(5), and tracks a ramp
        with the expected lag of (1-k)/k = 2 steps for period 5."""
        vals = [float(i) for i in range(1, 31)]
        out = market_regime.ema(vals, 5)
        self.assertEqual(len(out), len(vals))
        self.assertAlmostEqual(out[4], sum(vals[:5]) / 5.0, places=9)
        # EMA of a unit ramp lags the last value by (1-k)/k * step = 2.0.
        self.assertAlmostEqual(out[-1], 28.0, delta=0.5)
        self.assertEqual(market_regime.ema([], 5), [])

    def test_atr_positive_and_wilder_flat(self):
        """atr > 0 for moving candles; a constant 2.0-range series gives 2.0."""
        candles = synth_candles(60, drift=0.2, amp=0.8)
        self.assertGreater(market_regime.atr(candles, 14), 0.0)
        flat = [Candle(float(i), 10.0, 11.0, 9.0, 10.5) for i in range(30)]
        self.assertAlmostEqual(market_regime.atr(flat, 14), 2.0, places=9)
        self.assertEqual(market_regime.atr([], 14), 0.0)


class TestClassify(unittest.TestCase):
    """classify() trend states on synthetic series."""

    def test_uptrend_classifies_up(self):
        """Rising series -> 'up', ema20 > ema50, atr > 0, strength in 0..1."""
        candles = synth_candles(260, **UP_KW)
        r = market_regime.classify(candles)
        self.assertEqual(r["trend"], "up")
        self.assertGreater(r["ema20"], r["ema50"])
        self.assertGreater(r["ema50"], r["ema200"])
        self.assertGreater(r["atr"], 0.0)
        self.assertGreaterEqual(r["strength"], 0.0)
        self.assertLessEqual(r["strength"], 1.0)
        self.assertFalse(r["ema200_partial"])

    def test_downtrend_classifies_down(self):
        """Falling series -> 'down' with ema20 < ema50."""
        candles = synth_candles(260, **DOWN_KW)
        r = market_regime.classify(candles)
        self.assertEqual(r["trend"], "down")
        self.assertLess(r["ema20"], r["ema50"])
        self.assertLess(r["ema50"], r["ema200"])
        self.assertGreater(r["atr"], 0.0)

    def test_flat_noisy_series_classifies_range(self):
        """Flat sine-noise series -> 'range'."""
        candles = synth_candles(173, **FLAT_KW)
        r = market_regime.classify(candles)
        self.assertEqual(r["trend"], "range")

    def test_partial_ema200_flag(self):
        """Fewer than 200 candles marks ema200_partial True and still trends."""
        candles = synth_candles(150, **UP_KW)
        r = market_regime.classify(candles)
        self.assertTrue(r["ema200_partial"])
        self.assertEqual(r["trend"], "up")

    def test_empty_series_is_range(self):
        """Empty candle list degrades conservatively to 'range'."""
        r = market_regime.classify([])
        self.assertEqual(r["trend"], "range")
        self.assertEqual(r["atr"], 0.0)
        self.assertTrue(r["ema200_partial"])


class TestBiasMapAndAligns(unittest.TestCase):
    """bias_map and the gate-G1 aligns() contract."""

    def setUp(self):
        """Build one deterministic uptrend series reused by all bias tests."""
        self.up = synth_candles(220, **BIAS_UP_KW)
        self.assertIs(market_regime.classify(self.up)["trend"], "up")

    def test_bias_map_all_up(self):
        """Uptrend candles on W1/D1/H1 all map to 'up'."""
        bias = market_regime.bias_map({"W1": self.up, "D1": self.up, "H1": self.up})
        self.assertEqual(bias, {"W1": "up", "D1": "up", "H1": "up"})

    def test_aligns_long_true(self):
        """W1+D1 up with H4 up aligns long."""
        bias = {"W1": "up", "D1": "up", "H4": "up"}
        self.assertTrue(market_regime.aligns(bias, "long"))
        self.assertFalse(market_regime.aligns(bias, "short"))

    def test_aligns_h4_range_allowed(self):
        """H4 range does not block alignment."""
        bias = {"W1": "up", "D1": "up", "H4": "range"}
        self.assertTrue(market_regime.aligns(bias, "long"))

    def test_aligns_h4_opposite_false(self):
        """H4 opposite to W1/D1 blocks alignment."""
        bias = {"W1": "up", "D1": "up", "H4": "down"}
        self.assertFalse(market_regime.aligns(bias, "long"))

    def test_aligns_w1_range_false(self):
        """W1 range never matches a directional requirement."""
        bias = {"W1": "range", "D1": "up", "H4": "up"}
        self.assertFalse(market_regime.aligns(bias, "long"))

    def test_aligns_d1_down_false_for_long(self):
        """D1 down blocks long alignment even with W1 up."""
        bias = {"W1": "up", "D1": "down", "H4": "up"}
        self.assertFalse(market_regime.aligns(bias, "long"))

    def test_aligns_missing_w1_false(self):
        """Missing W1 fails conservatively."""
        bias = {"D1": "up", "H4": "up", "H1": "up"}
        self.assertFalse(market_regime.aligns(bias, "long"))

    def test_aligns_unknown_direction_false(self):
        """Unknown directions fail closed."""
        bias = {"W1": "up", "D1": "up", "H4": "up"}
        self.assertFalse(market_regime.aligns(bias, "sideways"))


if __name__ == "__main__":
    unittest.main()

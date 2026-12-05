"""Tests for chart-surgery: deterministic hand-built fixtures, stdlib only."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import math
import unittest

from models import Candle
import chart_surgery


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


def rows_to_candles(rows):
    """Build candles from (open, high, low, close) tuples."""
    return [Candle(float(i), o, h, l, c) for i, (o, h, l, c) in enumerate(rows)]


def m15_fixture():
    """13 M15 candles: pullback into a demand zone [97.5, 98.2] then a
    bullish engulfing (bar 11) whose low 98.0 touches the zone."""
    rows = [
        (100.0, 100.4, 99.6, 99.5),
        (99.5, 99.7, 98.9, 99.0),
        (99.0, 99.2, 98.4, 98.5),
        (98.5, 98.7, 97.9, 98.0),
        (98.0, 98.2, 97.5, 97.6),   # fractal low -> demand zone [97.5, 98.2]
        (97.6, 98.2, 97.55, 98.1),
        (98.1, 98.9, 98.0, 98.8),   # close above fractal high: demand evidence
        (98.8, 99.9, 98.7, 99.8),
        (99.8, 100.6, 99.7, 100.5),
        (100.5, 100.7, 99.4, 99.5),
        (99.5, 99.6, 98.3, 98.4),
        (98.3, 99.8, 98.0, 99.7),   # bullish engulfing touching the zone
        (99.7, 100.3, 99.6, 100.2),
    ]
    return rows_to_candles(rows)


def m5_fixture():
    """12 quiet rising M5 candles with no candlestick trigger patterns."""
    candles = []
    price = 100.0
    for i in range(12):
        open_ = price
        close = price + 0.05
        candles.append(Candle(float(i), open_, close + 0.02, open_ - 0.01, close))
        price = close
    return candles


def equal_highs_fixture():
    """9 candles with two separated equal highs at 105.0 (buy-side pool)."""
    rows = [
        (100.0, 100.5, 99.5, 100.0),
        (100.0, 103.0, 99.8, 102.5),
        (102.5, 105.0, 102.2, 104.5),   # fractal high #1
        (104.5, 104.0, 103.0, 103.5),
        (103.5, 104.2, 102.8, 104.0),
        (104.0, 103.5, 102.5, 103.0),
        (103.0, 105.0, 102.6, 104.5),   # fractal high #2 (equal high)
        (104.5, 104.0, 103.2, 103.6),
        (103.6, 103.8, 103.0, 103.4),
    ]
    return rows_to_candles(rows)


class TestStructures(unittest.TestCase):
    """Raw detectors: fractals, FVGs, order blocks."""

    def test_find_fractals_basic_pivot(self):
        """A clear pivot high is found at the centre of a 5-bar hump."""
        highs = [1.0, 2.0, 3.0, 2.0, 1.0]
        candles = [Candle(float(i), h - 0.2, h, h - 0.6, h - 0.1)
                   for i, h in enumerate(highs)]
        frs = chart_surgery.find_fractals(candles)
        self.assertIn((2, "high", 3.0), frs)

    def test_find_fvg_bull(self):
        """A 3-candle bullish FVG is detected with top > bottom."""
        rows = [
            (100.0, 101.0, 99.0, 100.5),
            (100.5, 102.0, 100.0, 101.5),
            (101.5, 106.0, 101.4, 105.5),   # low 101.4 > candle[0].high 101.0
        ]
        fvgs = chart_surgery.find_fvg(rows_to_candles(rows))
        bulls = [d for d in fvgs if d["kind"] == "FVG_bull"]
        self.assertGreaterEqual(len(bulls), 1)
        gap = bulls[0]
        self.assertGreater(gap["top"], gap["bottom"])
        self.assertAlmostEqual(gap["top"], 101.4, places=9)
        self.assertAlmostEqual(gap["bottom"], 101.0, places=9)

    def test_find_order_blocks_bull(self):
        """Displacement fixture yields an OB_bull spanning the bearish candle."""
        rows = [
            (100.0, 100.5, 99.0, 99.5),     # bearish candle (order block)
            (99.5, 105.0, 99.4, 104.8),     # bullish displacement, close > 100.5
        ]
        obs = chart_surgery.find_order_blocks(rows_to_candles(rows))
        bulls = [d for d in obs if d["kind"] == "OB_bull"]
        self.assertGreaterEqual(len(bulls), 1)
        self.assertAlmostEqual(bulls[0]["top"], 100.5, places=9)
        self.assertAlmostEqual(bulls[0]["bottom"], 99.0, places=9)
        self.assertEqual(bulls[0]["displacement_index"], 1)


class TestSrAndLiquidity(unittest.TestCase):
    """Clustered S/R levels and liquidity pools."""

    def test_sr_levels_cluster_three_touches(self):
        """Three near-equal fractal highs cluster into one SR zone, prob 0.6."""
        rows = [
            (100.0, 100.6, 99.4, 100.2),
            (100.2, 103.0, 99.9, 102.6),
            (102.6, 105.00, 102.2, 104.6),  # fractal high #1
            (104.6, 104.0, 102.8, 103.2),
            (103.2, 104.2, 102.9, 104.0),
            (104.0, 103.4, 102.5, 102.9),
            (102.9, 105.02, 102.6, 104.8),  # fractal high #2
            (104.8, 104.2, 103.0, 103.5),
            (103.5, 104.4, 103.1, 104.1),
            (104.1, 103.6, 102.7, 103.0),
            (103.0, 104.99, 102.8, 104.6),  # fractal high #3
            (104.6, 104.1, 103.0, 103.4),
            (103.4, 103.9, 102.9, 103.6),
        ]
        srs = chart_surgery.find_sr_levels(rows_to_candles(rows))
        self.assertTrue(all(d["kind"] == "SR" for d in srs))
        self.assertTrue(all(0.3 <= d["prob"] <= 0.9 for d in srs))
        big = [d for d in srs if d["touches"] == 3]
        self.assertEqual(len(big), 1)
        self.assertAlmostEqual(big[0]["top"], 105.02, places=9)
        self.assertAlmostEqual(big[0]["bottom"], 104.99, places=9)
        self.assertAlmostEqual(big[0]["prob"], 0.6, places=9)

    def test_liquidity_pool_buy_side(self):
        """Two separated equal highs form a buy-side liquidity pool."""
        pools = chart_surgery.find_liquidity_pools(equal_highs_fixture())
        buys = [p for p in pools if p["note"] == "buy-side"]
        self.assertEqual(len(buys), 1)
        pool = buys[0]
        self.assertEqual(pool["kind"], "liquidity")
        self.assertEqual(pool["touches"], 2)
        self.assertAlmostEqual(pool["top"], 105.0, places=9)
        self.assertAlmostEqual(pool["bottom"], 105.0, places=9)


class TestZonesAndTrigger(unittest.TestCase):
    """Zone assembly and the lowest-TF trigger detector."""

    def test_find_zones_demand(self):
        """find_zones marks the fractal-low demand zone with prob in band."""
        zones = chart_surgery.find_zones(m15_fixture(), "M15")
        demand = [z for z in zones if z.kind == "demand"]
        self.assertGreaterEqual(len(demand), 1)
        z = demand[0]
        self.assertEqual(z.tf, "M15")
        self.assertAlmostEqual(z.top, 98.2, places=9)
        self.assertAlmostEqual(z.bottom, 97.5, places=9)
        self.assertTrue(0.55 <= z.prob <= 0.75)
        self.assertTrue(z.note)

    def test_detect_trigger_engulfing_long(self):
        """M15 candles + their own zones produce a confirmed long engulfing."""
        candles = m15_fixture()
        zones = chart_surgery.find_zones(candles, "M15")
        t = chart_surgery.detect_trigger(candles, zones)
        self.assertIsNotNone(t)
        self.assertEqual(t["type"], "engulfing_bull")
        self.assertEqual(t["direction"], "long")
        self.assertTrue(t["confirmed"])
        self.assertEqual(t["zone_kind"], "demand")
        self.assertEqual(t["tf"], "M15")
        self.assertAlmostEqual(t["price"], 99.7, places=9)
        self.assertAlmostEqual(t["zone_bottom"], 97.5, places=9)

    def test_detect_trigger_none_without_zone_touch(self):
        """No zones means no trigger even when a pattern exists."""
        self.assertIsNone(chart_surgery.detect_trigger(m15_fixture(), []))


class TestRunSurgery(unittest.TestCase):
    """The full top-down pipeline on a multi-timeframe fixture."""

    def test_run_surgery_pipeline(self):
        """W1..M5 uptrend fixture: bias long, zones, trigger, invalidation."""
        candles_by_tf = {
            "W1": synth_candles(220, base=80.0, drift=0.15, amp=1.5, period=7.0),
            "D1": synth_candles(220, base=80.0, drift=0.15, amp=1.5, period=7.0),
            "H4": synth_candles(220, base=80.0, drift=0.15, amp=1.5, period=7.0),
            "H1": synth_candles(220, base=80.0, drift=0.15, amp=1.5, period=7.0),
            "M15": m15_fixture(),
            "M5": m5_fixture(),
        }
        result = chart_surgery.run_surgery(candles_by_tf, "EURUSD")
        self.assertEqual(result["symbol"], "EURUSD")
        self.assertEqual(result["bias"]["W1"], "up")
        self.assertEqual(result["direction_hint"], "long")
        self.assertTrue(result["zones"])
        self.assertTrue(any(z["kind"] == "demand" and z["tf"] == "M15"
                            for z in result["zones"]))
        trigger = result["trigger"]
        self.assertIsNotNone(trigger)
        self.assertEqual(trigger["direction"], "long")
        self.assertEqual(trigger["type"], "engulfing_bull")
        self.assertTrue(trigger["confirmed"])
        self.assertEqual(trigger["pattern_tf"], "M15")
        self.assertIsInstance(result["invalidation"], float)
        self.assertLess(result["invalidation"], trigger["zone_bottom"])
        self.assertIn("ratio", result["displacement"])
        self.assertIn("present", result["displacement"])
        self.assertTrue(any("supporting" in note.lower() for note in result["notes"]))

    def test_run_surgery_conservative_without_htf(self):
        """Without W1/D1 the pipeline gives no direction_hint."""
        candles_by_tf = {"H1": synth_candles(60, base=80.0, drift=0.15, amp=1.5, period=7.0)}
        result = chart_surgery.run_surgery(candles_by_tf, "X")
        self.assertIsNone(result["direction_hint"])


class TestLoadChartImage(unittest.TestCase):
    """Visual-review evidence contract."""

    def test_supporting_evidence_only(self):
        """load_chart_image echoes the path and the supporting-only status."""
        info = chart_surgery.load_chart_image("x.png")
        self.assertEqual(info["path"], "x.png")
        self.assertEqual(info["status"], "supporting-evidence-only")
        self.assertIn("never the sole reason", info["note"])


if __name__ == "__main__":
    unittest.main()

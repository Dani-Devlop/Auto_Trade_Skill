"""Tests for the signal-ingest module (offline, deterministic, stdlib only)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import math
import tempfile
import unittest

from models import Candle
import signal_ingest
from signal_ingest import (
    SOURCE_TYPES,
    SourceRegistry,
    backtest_source_score,
    extract_signal,
    ingest_message,
)

TYPES = ["telegram", "youtube", "instagram", "x", "web"]
DAY = 86400.0


def phase_price(i, amp=10.0, base=100.0, period=24.0):
    return base + amp * math.sin(2.0 * math.pi * i / period)


def sine_candles(n=300, period=24.0, amp=10.0, base=100.0, step_s=3600.0):
    """Deterministic sine 'range' series with small fixed wicks."""
    out = []
    for i in range(n):
        p = phase_price(i, amp=amp, base=base, period=period)
        o = p
        c = p + 0.1
        out.append(Candle(ts=i * step_s, open=o, high=max(o, c) + 0.1,
                          low=min(o, c) - 0.1, close=c))
    return out


# (bar offset within a 24-bar cycle, direction): bar 6-8 is just after the
# peak (falling phase -> shorts win), bar 18-20 is just after the trough
# (rising phase -> longs win). Both hit TP before SL in the sine series.
WIN_PAIRS = ((6, "short"), (7, "short"), (8, "short"),
             (18, "long"), (19, "long"), (20, "long"))
LOSE_PAIRS = ((18, "short"), (19, "short"), (20, "short"))


def make_signals(pairs, cycles=12, period=24, step_s=3600.0):
    sigs = []
    for k in range(cycles):
        for off, direction in pairs:
            i = off + period * k
            if i > 298:
                continue
            p = phase_price(i)
            sl = p - 1.0 if direction == "long" else p + 1.0
            sigs.append({"symbol": "EURUSD", "direction": direction,
                         "entry": p, "sl": sl, "ts": float(i) * step_s})
    return sigs


class ExtractSignalTests(unittest.TestCase):
    def test_full_message(self):
        sig = extract_signal("BUY EURUSD entry 1.0850 SL 1.0820 TP 1.0950")
        self.assertIsNotNone(sig)
        self.assertEqual(sig["symbol"], "EURUSD")
        self.assertEqual(sig["direction"], "long")
        self.assertAlmostEqual(sig["entry"], 1.0850)
        self.assertAlmostEqual(sig["sl"], 1.0820)
        self.assertAlmostEqual(sig["tp"], 1.0950)

    def test_xau_short_with_at_sign(self):
        sig = extract_signal("XAUUSD short @ 2650.5, stop 2655, target 2640")
        self.assertIsNotNone(sig)
        self.assertEqual(sig["symbol"], "XAUUSD")
        self.assertEqual(sig["direction"], "short")
        self.assertAlmostEqual(sig["entry"], 2650.5)
        self.assertAlmostEqual(sig["sl"], 2655.0)
        self.assertAlmostEqual(sig["tp"], 2640.0)

    def test_symbol_variants(self):
        self.assertEqual(extract_signal("buy eur/usd at 1.1")["symbol"], "EURUSD")
        self.assertEqual(extract_signal("BTCUSDT long entry 50000")["symbol"],
                         "BTCUSD")
        self.assertEqual(extract_signal("GOLD sell 2650")["symbol"], "XAUUSD")
        self.assertEqual(extract_signal("USD/JPY short entry 155.20")["symbol"],
                         "USDJPY")

    def test_no_signal_texts(self):
        self.assertIsNone(extract_signal("nice weather today"))
        self.assertIsNone(extract_signal("EURUSD looks interesting"))  # no direction
        self.assertIsNone(extract_signal("buy the dip maybe"))         # no symbol
        self.assertIsNone(extract_signal(""))


class RegistryTests(unittest.TestCase):
    def test_add_and_cap_100(self):
        reg = SourceRegistry()
        self.assertEqual(reg.max_sources, 100)
        for i in range(100):
            rec = reg.add_source("s%d" % i, TYPES[i % len(TYPES)], "name %d" % i)
            self.assertEqual(rec.id, "s%d" % i)
        self.assertEqual(len(reg.sources), 100)
        with self.assertRaises(ValueError):
            reg.add_source("s100", "telegram", "one too many")

    def test_unknown_type_raises(self):
        reg = SourceRegistry()
        with self.assertRaises(ValueError):
            reg.add_source("bad", "discord", "Not Allowed")

    def test_custom_cap(self):
        reg = SourceRegistry(max_sources=20)
        for i in range(20):
            reg.add_source("s%d" % i, "web", "w%d" % i)
        with self.assertRaises(ValueError):
            reg.add_source("s20", "web", "one too many")

    def test_mark_score(self):
        reg = SourceRegistry()
        reg.add_source("s0", "telegram", "t")
        reg.mark_score("s0", 0.72, 45)
        rec = reg.sources["s0"]
        self.assertAlmostEqual(rec.g12_score, 0.72)
        self.assertEqual(rec.history_n, 45)
        with self.assertRaises(KeyError):
            reg.mark_score("ghost", 0.5, 10)

    def test_save_and_reload(self):
        reg = SourceRegistry()
        for i in range(25):
            reg.add_source("s%d" % i, TYPES[i % len(TYPES)], "name %d" % i)
        reg.mark_score("s0", 0.9, 100)
        self.assertIn("sources", reg.to_dict())
        with tempfile.TemporaryDirectory() as td:
            path = pathlib.Path(td) / "sub" / "registry.json"
            reg.save(path)
            reg2 = SourceRegistry.from_file(path)
        self.assertEqual(reg2.max_sources, 100)
        self.assertEqual(len(reg2.sources), 25)
        self.assertAlmostEqual(reg2.sources["s0"].g12_score, 0.9)
        self.assertEqual(reg2.sources["s0"].history_n, 100)
        self.assertEqual(reg2.sources["s3"].type, TYPES[3])
        self.assertEqual(reg2.sources["s3"].name, "name 3")


class IngestMessageTests(unittest.TestCase):
    TEXT = "BUY EURUSD entry 1.0850 SL 1.0820 TP 1.0950"
    TS = 1700000000.0  # 2023-11-14 22:13:20 UTC

    def _registry(self):
        reg = SourceRegistry()
        reg.add_source("tg1", "telegram", "TG One")
        return reg

    def test_first_ingest_returns_candidate(self):
        reg = self._registry()
        seen = set()
        cand = ingest_message(reg, "tg1", self.TEXT, self.TS, seen)
        self.assertIsNotNone(cand)
        self.assertEqual(cand["source"], "tg1")
        self.assertEqual(cand["symbol"], "EURUSD")
        self.assertEqual(cand["direction"], "long")
        self.assertAlmostEqual(cand["entry"], 1.0850)
        self.assertAlmostEqual(cand["sl"], 1.0820)
        self.assertAlmostEqual(cand["tp"], 1.0950)
        self.assertEqual(cand["ts"], self.TS)
        self.assertTrue(cand["external"])
        self.assertTrue(cand["dedupe_key"])
        self.assertEqual(len(seen), 1)

    def test_duplicate_same_day_returns_none(self):
        reg = self._registry()
        seen = set()
        first = ingest_message(reg, "tg1", self.TEXT, self.TS, seen)
        self.assertIsNotNone(first)
        second = ingest_message(reg, "tg1", self.TEXT, self.TS + 60.0, seen)
        self.assertIsNone(second)
        self.assertEqual(len(seen), 1)  # duplicate must not overwrite

    def test_next_day_is_not_duplicate(self):
        reg = self._registry()
        seen = set()
        first = ingest_message(reg, "tg1", self.TEXT, self.TS, seen)
        second = ingest_message(reg, "tg1", self.TEXT, self.TS + DAY, seen)
        self.assertIsNotNone(second)
        self.assertNotEqual(first["dedupe_key"], second["dedupe_key"])
        self.assertEqual(len(seen), 2)

    def test_seen_set_created_when_missing(self):
        reg = self._registry()
        cand = ingest_message(reg, "tg1", self.TEXT, self.TS)
        self.assertIsNotNone(cand)

    def test_unknown_source_raises_keyerror(self):
        reg = self._registry()
        with self.assertRaises(KeyError):
            ingest_message(reg, "ghost", self.TEXT, self.TS)

    def test_unparsable_text_returns_none(self):
        reg = self._registry()
        self.assertIsNone(ingest_message(reg, "tg1", "great vibes only", self.TS))


class BacktestScoreTests(unittest.TestCase):
    def test_alternating_winners_score_in_range(self):
        candles = sine_candles(300)
        sigs = make_signals(WIN_PAIRS)
        self.assertEqual(len(sigs), 72)
        score = backtest_source_score(sigs, candles)
        self.assertIsInstance(score, float)
        self.assertGreater(score, 0.5)
        self.assertLessEqual(score, 1.0)

    def test_always_losing_score_below_03(self):
        candles = sine_candles(300)
        sigs = make_signals(LOSE_PAIRS)
        score = backtest_source_score(sigs, candles)
        self.assertLess(score, 0.3)
        self.assertGreaterEqual(score, 0.0)

    def test_insufficient_history_halves_score(self):
        candles = sine_candles(300)
        sigs = make_signals(WIN_PAIRS)
        s10 = backtest_source_score(sigs[:10], candles)   # < 20 evaluated
        s24 = backtest_source_score(sigs[:24], candles)   # >= 20, unhalved
        self.assertGreater(s24, 0.9)          # unhalved score of same data
        self.assertGreater(s10, 0.0)
        self.assertLessEqual(s10, s24 + 1e-12)  # 10-trade score <= unhalved
        self.assertLess(s10, s24)
        self.assertLessEqual(s10, 0.5 + 1e-9)   # halving caps a perfect record

    def test_empty_signals_score_zero(self):
        self.assertEqual(backtest_source_score([], sine_candles(300)), 0.0)


if __name__ == "__main__":
    unittest.main()

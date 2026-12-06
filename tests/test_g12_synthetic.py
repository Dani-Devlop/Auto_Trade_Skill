"""R8: G12 source-scoring harness tests on synthetic source histories.

Builds known-answer synthetic candle series and two synthetic source
histories (oracle vs adverse), verifies backtest_source_score separates them,
verifies the insufficient-history penalty, and verifies gate-engine G12
blocks low-scoring external sources while admitting high-scoring ones.
Offline, deterministic, stdlib only.
"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

import unittest

from models import Candle, Account
from signal_ingest import backtest_source_score, SourceRegistry, ingest_message
from gate_engine import GateEngine


def trending_candles(n=400, drift=0.0015, seed=11, start=100.0):
    rng = random.Random(seed)
    out, px, ts = [], start, 1700000000
    for i in range(n):
        o = px
        px = max(1.0, px * (1 + drift + rng.gauss(0, 0.002)))
        c = px
        out.append(Candle(ts=float(ts + i * 86400), open=o, high=max(o, c) * 1.001,
                          low=min(o, c) * 0.999, close=c, volume=1000.0))
    return out


def oracle_signals(candles, n=40):
    """Signals that ride the trend: direction = the next bar's move."""
    sigs = []
    for c0, c1 in zip(candles[:n], candles[1:n + 1]):
        d = "long" if c1.close > c0.close else "short"
        entry = c0.close
        sl = entry * (0.99 if d == "long" else 1.01)
        sigs.append({"ts": c0.ts, "direction": d, "entry": entry, "sl": sl})
    return sigs


def adverse_signals(candles, n=40):
    """Signals that fight the trend (scam channel)."""
    sigs = []
    for c0, c1 in zip(candles[:n], candles[1:n + 1]):
        d = "short" if c1.close > c0.close else "long"
        entry = c0.close
        sl = entry * (0.99 if d == "long" else 1.01)
        sigs.append({"ts": c0.ts, "direction": d, "entry": entry, "sl": sl})
    return sigs


class TestG12Synthetic(unittest.TestCase):
    def setUp(self):
        self.candles = trending_candles()

    def test_oracle_beats_adverse(self):
        good = backtest_source_score(oracle_signals(self.candles), self.candles)
        bad = backtest_source_score(adverse_signals(self.candles), self.candles)
        self.assertGreater(good, 0.6, "oracle source must clear the G12 bar")
        self.assertLess(bad, 0.4, "adverse source must score low")
        self.assertGreater(good, bad)

    def test_insufficient_history_penalty(self):
        full = backtest_source_score(oracle_signals(self.candles, 40), self.candles)
        few = backtest_source_score(oracle_signals(self.candles, 10), self.candles)
        # 10 evaluated trades < 20 -> score halved
        self.assertLess(few, full)

    def test_empty_history_scores_zero(self):
        self.assertEqual(backtest_source_score([], self.candles), 0.0)

    def test_gate_blocks_low_score_and_admits_high(self):
        account = Account(balance=10000.0, equity=10000.0)
        ge = GateEngine({"min_rr": 2.0, "min_strategy_consensus": 0})
        base = {"symbol": "EURUSD", "direction": "long", "entry": 1.10,
                "stop": 1.09, "target": 1.12, "hit_prob": 0.6, "rr": 2.0,
                "external": True,
                "costs": {"spread": 0.0, "commission": 0.0, "swap": 0.0,
                          "slippage": 0.0, "funding": 0.0, "total": 0.0},
                "bias_by_tf": {"D1": "up"}, "zones": [{"kind": "demand", "tf": "D1"}],
                "zone_tf": "D1", "trigger_tf": "M5",
                "confluence_evidence": ["demand@D1"],
                "strategy_votes": [{"strategy": "a", "direction": "long"},
                                   {"strategy": "b", "direction": "long"}]}
        now = None
        low = dict(base, source={"g12_score": 0.2, "history_n": 10})
        high = dict(base, source={"g12_score": 0.85, "history_n": 45})
        d_low = ge.evaluate(low, account, extra={"session_quality": 1.0}, now=now)
        d_high = ge.evaluate(high, account, extra={"session_quality": 1.0}, now=now)
        g12_low = next(g for g in d_low.gates if g.gate_id == "G12")
        g12_high = next(g for g in d_high.gates if g.gate_id == "G12")
        self.assertFalse(g12_low.passed)
        self.assertTrue(g12_high.passed)
        self.assertIn("G12", d_low.reasons[-1] + " ".join(d_low.reasons) + str([g.reason for g in d_low.gates]))

    def test_registry_ingest_then_score(self):
        reg = SourceRegistry()
        reg.add_source("oracle", "youtube", "Oracle Channel")
        # 5 distinct signals (dedupe is per day) -> 5 stored candidates
        got = 0
        for day in range(5):
            sig = ingest_message(reg, "oracle", "EURUSD long entry 1.10 sl 1.09 tp 1.13",
                                 ts=1700000000.0 + day * 86400)
            if sig is not None:
                got += 1
        self.assertEqual(got, 5)
        # scoring is an explicit step (own-backtest validation), then marked
        score = backtest_source_score(
            [{"ts": 1700000000.0 + d * 86400, "direction": "long",
              "entry": 1.10, "sl": 1.09} for d in range(25)],
            trending_candles(120, start=1.09))
        reg.mark_score("oracle", score, 25)
        rec = reg.sources["oracle"]
        self.assertEqual(rec.history_n, 25)
        self.assertGreaterEqual(rec.g12_score, 0.0)


if __name__ == "__main__":
    unittest.main()

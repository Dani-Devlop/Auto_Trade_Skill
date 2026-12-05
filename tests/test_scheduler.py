"""Tests for the scheduler module (offline, deterministic, stdlib only)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # adds all module dirs to sys.path

import unittest
from datetime import datetime, timezone

import scheduler
from scheduler import (
    SESSIONS,
    EconomicCalendar,
    active_sessions,
    best_session,
    guard,
    run_once,
    session_quality,
    symbol_currencies,
)
from models import Zone

UTC = timezone.utc
T03 = datetime(2024, 1, 15, 3, 0, tzinfo=UTC)
T08 = datetime(2024, 1, 15, 8, 0, tzinfo=UTC)
T13 = datetime(2024, 1, 15, 13, 0, tzinfo=UTC)
T1330 = datetime(2024, 1, 15, 13, 30, tzinfo=UTC)
T15 = datetime(2024, 1, 15, 15, 0, tzinfo=UTC)

HIGH_USD = {"start": "2024-01-15T13:00:00+00:00",
            "end": "2024-01-15T14:00:00+00:00",
            "impact": "high", "currency": "USD"}

ZONES = {"EURUSD": [Zone(kind="demand", tf="H1", top=1.0800, bottom=1.0780,
                         prob=0.7)]}


class SessionTests(unittest.TestCase):
    def test_session_table(self):
        self.assertEqual(
            SESSIONS,
            [("sydney", 21, 6, 0.5), ("tokyo", 0, 9, 0.7),
             ("london", 7, 16, 0.9), ("newyork", 12, 21, 1.0)])

    def test_morning_contains_london(self):
        self.assertEqual(set(active_sessions(T08)), {"tokyo", "london"})

    def test_afternoon_overlap(self):
        self.assertEqual(set(active_sessions(T13)), {"london", "newyork"})

    def test_night_wrap(self):
        self.assertEqual(set(active_sessions(T03)), {"tokyo", "sydney"})

    def test_crypto_quality_constant(self):
        for sym in ("BTCUSD", "ETHUSD", "BTCUSDT", "ETHUSDT"):
            self.assertEqual(session_quality(sym, T03), 0.8)
            self.assertEqual(session_quality(sym, T13), 0.8)
            self.assertEqual(best_session(sym, T13), "crypto-247")

    def test_fx_quality(self):
        self.assertEqual(session_quality("EURUSD", T13), 1.0)  # overlap max
        self.assertEqual(best_session("EURUSD", T13), "newyork")
        self.assertEqual(session_quality("XAUUSD", T08), 0.9)
        self.assertEqual(session_quality("EURUSD", T03), 0.7)  # tokyo+sydney wrap


class CurrencyMappingTests(unittest.TestCase):
    def test_mappings(self):
        self.assertEqual(symbol_currencies("EURUSD"), {"EUR", "USD"})
        self.assertEqual(symbol_currencies("USDJPY"), {"USD", "JPY"})
        self.assertEqual(symbol_currencies("XAUUSD"), {"USD"})
        self.assertEqual(symbol_currencies("BTCUSD"), {"global", "USD"})


class CalendarTests(unittest.TestCase):
    def test_high_impact_blocks_symbol_currency(self):
        cal = EconomicCalendar([HIGH_USD])
        self.assertTrue(cal.is_blocked("EURUSD", T1330))
        self.assertFalse(cal.is_blocked("EURUSD", T15))
        self.assertTrue(cal.is_blocked("USDJPY", T1330))  # USD in mapping

    def test_low_impact_does_not_block(self):
        cal = EconomicCalendar([dict(HIGH_USD, impact="low")])
        self.assertFalse(cal.is_blocked("EURUSD", T1330))

    def test_epoch_events_parse(self):
        cal = EconomicCalendar([{"start": 1705323600.0,   # 2024-01-15 13:00 UTC
                                 "end": 1705327200.0,     # 2024-01-15 14:00 UTC
                                 "impact": "high", "currency": "USD"}])
        self.assertTrue(cal.is_blocked("XAUUSD", T1330))
        self.assertFalse(cal.is_blocked("XAUUSD", T15))

    def test_global_event_hits_crypto_only(self):
        cal = EconomicCalendar([{"start": "2024-01-15T13:00:00+00:00",
                                 "end": "2024-01-15T14:00:00+00:00",
                                 "impact": "high", "currency": "global"}])
        self.assertTrue(cal.is_blocked("BTCUSD", T1330))
        self.assertFalse(cal.is_blocked("EURUSD", T1330))

    def test_currency_override(self):
        cal = EconomicCalendar([HIGH_USD])
        self.assertFalse(cal.is_blocked("EURUSD", T1330,
                                        currencies={"EURUSD": {"JPY"}}))


class RunOnceTests(unittest.TestCase):
    def test_zone_approach_alert(self):
        res = run_once(T13, zones_by_symbol=ZONES, prices={"EURUSD": 1.0802})
        approach = [a for a in res["alerts"] if a["type"] == "zone_approach"]
        self.assertEqual(len(approach), 1)
        alert = approach[0]
        self.assertEqual(alert["symbol"], "EURUSD")
        self.assertAlmostEqual(alert["price"], 1.0802)
        self.assertAlmostEqual(alert["zone_top"], 1.0800)
        self.assertAlmostEqual(alert["zone_bottom"], 1.0780)
        self.assertEqual(set(res["sessions"]), {"london", "newyork"})
        self.assertFalse(res["pause"])
        self.assertFalse(res["block_new_orders"])
        self.assertEqual(res["news_blocked_symbols"], [])

    def test_far_price_no_alert(self):
        res = run_once(T13, zones_by_symbol=ZONES, prices={"EURUSD": 1.1500})
        self.assertEqual(
            [a for a in res["alerts"] if a["type"] == "zone_approach"], [])

    def test_news_block_with_calendar(self):
        prices = {"EURUSD": 1.0802, "USDJPY": 155.0}
        res = run_once(T1330, zones_by_symbol=ZONES, prices=prices,
                       calendar=EconomicCalendar([HIGH_USD]))
        self.assertIn("EURUSD", res["news_blocked_symbols"])
        self.assertIn("USDJPY", res["news_blocked_symbols"])
        self.assertIn("news_block",
                      {a["type"] for a in res["alerts"]})
        self.assertFalse(res["pause"])
        self.assertFalse(res["block_new_orders"])


class GuardTests(unittest.TestCase):
    def test_error_pauses_and_blocks(self):
        def boom():
            raise RuntimeError("boom")

        res = guard(boom)
        self.assertTrue(res["pause"])
        self.assertTrue(res["block_new_orders"])
        self.assertIn("boom", res["error"])
        self.assertLessEqual(len(res["error"]), 200)

    def test_success_dict_passthrough(self):
        res = guard(lambda: {"alerts": [1], "pause": False})
        self.assertEqual(res["alerts"], [1])
        self.assertFalse(res["pause"])

    def test_non_dict_result_wrapped(self):
        self.assertEqual(guard(lambda: 42), {"ok": True, "result": 42})


class RunForeverTests(unittest.TestCase):
    def test_limited_cycles_exit(self):
        state = {}
        res = scheduler.run_forever(interval_seconds=0.0, max_cycles=3,
                                    now=T13, state=state)
        self.assertEqual(res["cycles"], 3)
        self.assertFalse(res["paused"])
        self.assertIn("last_run", state)

    def test_error_pauses_but_keeps_loop_alive(self):
        log_path = scheduler.ERROR_LOG_PATH
        if log_path.exists():
            log_path.unlink()
        self.addCleanup(lambda: log_path.exists() and log_path.unlink())
        # missing required 'now' argument -> run_once raises every cycle
        res = scheduler.run_forever(interval_seconds=0.0, max_cycles=2)
        self.assertEqual(res["cycles"], 2)
        self.assertTrue(res["paused"])
        lines = log_path.read_text(encoding="utf-8").strip().splitlines()
        self.assertEqual(len(lines), 2)


if __name__ == "__main__":
    unittest.main()

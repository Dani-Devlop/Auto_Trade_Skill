"""Offline tests for intel/ (v9 F1). NO network: parsers run on fixtures under
intel/fixtures/, pagination/gating logic on injected fakes. Every fixture that
came from a live probe is structure-faithful; hand-built fixtures are labelled
in-file. Honesty contract: nothing here fabricates feed data.
"""
import datetime
import json
import pathlib
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

import httpc
import intelcore
import fx_calendar
import cot
import crypto_news
import prediction as pred
import evidence

FIX = intelcore.FIXTURES_DIR


def _fix(name):
    p = FIX / name
    return p.read_bytes() if p.exists() else None


class TestRegistry(unittest.TestCase):
    def test_feeds_json_valid(self):
        feeds = intelcore.load_feeds()
        self.assertIn("feeds", feeds)
        self.assertGreaterEqual(len(feeds["feeds"]), 30)
        for fid, spec in feeds["feeds"].items():
            self.assertIn(spec["tier"], ("live", "key_off", "blocked"), fid)
            self.assertGreater(float(spec["ttl_s"]), 0, fid)
            self.assertIn("note", spec, fid)
        # fallbacks reference existing feeds
        for fid, spec in feeds["feeds"].items():
            for fb in spec.get("fallbacks", []):
                self.assertIn(fb, feeds["feeds"], "%s -> %s" % (fid, fb))
        # evidence needs reference existing feeds
        for need, fids in feeds["evidence_needs"].items():
            for f in fids:
                self.assertIn(f, feeds["feeds"], "need %s: %s" % (need, f))

    def test_every_blocked_feed_has_verbatim_evidence_note(self):
        feeds = intelcore.load_feeds()
        for fid, spec in feeds["feeds"].items():
            if spec["tier"] == "blocked":
                note = spec["note"].lower()
                self.assertTrue(any(t in note for t in ("403", "401", "404", "418", "430", "dns",
                                                        "unreachable", "timeout", "banned", "unverified")),
                                "%s must cite verbatim probe evidence" % fid)


class TestForexCalendar(unittest.TestCase):
    def setUp(self):
        payload = _fix("ff_calendar_thisweek_live_sample.json")
        if payload:
            self.events = fx_calendar.parse_calendar(payload)
        else:  # hand-built minimal structure (labelled fixture fallback)
            self.events = fx_calendar.parse_calendar(json.dumps([
                {"title": "Non-Farm Employment Change", "country": "USD",
                 "date": "2026-12-11T08:30:00-05:00", "impact": "High",
                 "forecast": "180K", "previous": "150K"}]))

    def test_parse_structure(self):
        self.assertGreaterEqual(len(self.events), 1)
        ev = self.events[0]
        for k in ("title", "currency", "impact", "ts_utc"):
            self.assertIn(k, ev)

    def test_news_window_blocks_high_impact_inside_window(self):
        ev = self.events[0]
        ts = ev["ts_utc"]
        win = fx_calendar.news_window("EURUSD", now_ts=ts, before_min=30, after_min=30,
                                      min_impact=1, calendar={"events": self.events, "stale": False})
        if any(e["ts_utc"] == ts and e["currency"] in ("EUR", "USD", "ALL") for e in self.events):
            self.assertTrue(win["blocked"], "event within window must block")
            self.assertIn(ev["currency"], ("EUR", "USD", "ALL"))

    def test_news_window_not_blocked_outside_window(self):
        win = fx_calendar.news_window("EURUSD", now_ts=9999999999,
                                      calendar={"events": self.events, "stale": False})
        self.assertFalse(win["blocked"])

    def test_stale_calendar_never_claims_clean_window(self):
        win = fx_calendar.news_window("EURUSD", now_ts=0,
                                      calendar={"events": [], "stale": True})
        self.assertFalse(win["blocked"])
        self.assertIn("stale", win["detail"].lower())

    def test_crypto_symbols_map_to_usd_leg(self):
        self.assertEqual(fx_calendar.currencies_of("BTCUSDT"), ("USD",))


class TestCOT(unittest.TestCase):
    def setUp(self):
        fixture = _fix("cot_sample_from_real_header.csv")
        self.payload = fixture
        self.records = cot.parse_cot_zip(self._wrap_csv(fixture)) if fixture else []

    @staticmethod
    def _wrap_csv(csv_bytes):
        import io
        import zipfile
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("FinFutYY.txt", csv_bytes.decode("latin-1"))
        return buf.getvalue()

    def test_parse_real_header_fixture(self):
        self.assertGreaterEqual(len(self.records), 1)
        rec = self.records[0]
        self.assertIn("contract", rec)
        self.assertIn("date", rec)

    def test_series_and_zscore(self):
        ser = cot.series_for_contract(self.records, "EURO FX")
        if ser:
            zs = cot.zscore_series(ser)
            self.assertIn("z", zs[-1])
            self.assertGreaterEqual(len(zs), 1)

    def test_disagg_money_manager_series(self):
        recs = [{"contract": "GOLD - COMMODITY EXCHANGE INC.", "date": "2026-01-06",
                 "mm_long": 100, "mm_short": 40, "lev_long": None, "lev_short": None},
                {"contract": "GOLD - COMMODITY EXCHANGE INC.", "date": "2026-01-13",
                 "mm_long": 120, "mm_short": 30, "lev_long": None, "lev_short": None}]
        ser = cot.series_for_contract(recs, "GOLD")
        self.assertEqual(len(ser), 2)
        self.assertEqual(ser[-1]["class"], "disagg_money_manager")
        self.assertEqual(ser[-1]["net"], 90)

    def test_tff_leveraged_money_preferred(self):
        recs = [{"contract": "EURO FX - CME", "date": "2026-01-06",
                 "lev_long": 10, "lev_short": 2,
                 "noncomm_long": 99, "noncomm_short": 1}]
        ser = cot.series_for_contract(recs, "EURO FX")
        self.assertEqual(ser[0]["class"], "tff_leveraged_money")
        self.assertEqual(ser[0]["net"], 8)

    def test_fetch_symbol_unsupported(self):
        res = cot.fetch_symbol("NoSuchPair")
        self.assertEqual(res["status"], "unsupported")

    def test_fetch_symbol_metals_uses_disagg(self):
        with mock.patch.object(cot, "fetch_disagg_year") as fd, \
             mock.patch.object(cot, "fetch_cot_year") as ff:
            fd.return_value = {"status": "ok", "records": [
                {"contract": "GOLD - COMEX", "date": "2026-01-06",
                 "mm_long": 50, "mm_short": 10}], "stale": False}
            ff.return_value = {"status": "ok", "records": [], "stale": False}
            res = cot.fetch_symbol("XAUUSD")
            self.assertTrue(fd.called)
            self.assertFalse(ff.called)
            self.assertEqual(res["report"], "disagg")
            self.assertEqual(res["last"]["class"], "disagg_money_manager")


class TestCryptoNews(unittest.TestCase):
    def test_rss_parse(self):
        payload = _fix("cointelegraph_rss_sample.xml")
        if not payload:
            self.skipTest("no fixture")
        items = crypto_news.parse_rss(payload)
        self.assertGreaterEqual(len(items), 1)
        it = items[0]
        self.assertIn("title", it)

    def test_impact_score_rule(self):
        self.assertEqual(crypto_news.impact_score("Major exchange hack reported"), 3)
        self.assertEqual(crypto_news.impact_score("Fed signals rate cut debate"), 2)
        self.assertEqual(crypto_news.impact_score("Weekly market roundup"), 0)


class TestPredictionParsers(unittest.TestCase):
    def test_prob_from_price_conventions(self):
        self.assertAlmostEqual(pred._prob_from_price(0.65), 0.65)
        self.assertAlmostEqual(pred._prob_from_price(65), 0.65)
        self.assertIsNone(pred._prob_from_price("x"))

    def test_polymarket_fixture(self):
        payload = _fix("polymarket_gamma_sample.json")
        if not payload:
            self.skipTest("no fixture")
        markets = json.loads(payload)
        self.assertGreaterEqual(len(markets), 1)
        m = markets[0]
        self.assertIn("question", m)

    def test_kalshi_fixture(self):
        payload = _fix("kalshi_markets_sample.json")
        if not payload:
            self.skipTest("no fixture")
        d = json.loads(payload)
        for m in d.get("markets", []):
            if m.get("yes_bid") is not None and m.get("yes_ask") is not None:
                prob = pred._prob_from_price((m["yes_bid"] + m["yes_ask"]) / 2.0)
                self.assertTrue(prob is None or 0.0 <= prob <= 1.0)

    def test_fed_macro_detection(self):
        self.assertTrue(pred.FED_PATTERN.search("Fed rate cut in December?"))
        self.assertFalse(pred.FED_PATTERN.search("Local election runoff"))


class TestFundingPagination(unittest.TestCase):
    def test_two_page_pagination_advances_cursor(self):
        page1 = json.dumps([{"fundingTime": 1700000000000 + i * 8 * 3600 * 1000,
                             "fundingRate": "0.0001"} for i in range(1000)]).encode()
        page2 = json.dumps([{"fundingTime": 1728800000000 + i * 8 * 3600 * 1000,
                             "fundingRate": "-0.0002"} for i in range(500)]).encode()
        calls = {"n": 0}

        def fake_cached_get(feed_id, url, **kw):
            calls["n"] += 1
            class R:
                payload = page1 if calls["n"] == 1 else page2
                stale = False
                fetched_at = "t"
                sha256_12 = "ab"
                dead_note = None
            return R()

        with mock.patch.object(sent_mod.httpc, "cached_get", side_effect=fake_cached_get):
            res = sent_mod.funding_history("BTCUSDT", start_ms=1700000000000,
                                           end_ms=1730300000000, polite_sleep=0)
        self.assertEqual(res["status"], "ok")
        self.assertEqual(res["n"], 1500)
        self.assertEqual(res["rate"][-1], -0.0002)
        self.assertGreaterEqual(calls["n"], 2)

    def test_funding_dead_after_no_cache_raises_stale_result(self):
        with mock.patch.object(sent_mod.httpc, "cached_get",
                               side_effect=httpc.FeedDead("f", "u", "HTTPError 418 teapot", 418)):
            res = sent_mod.funding_history("BTCUSDT", start_ms=1, end_ms=2)
        self.assertEqual(res["status"], "wait")
        self.assertIn("418", res["dead_note"])


class TestEvidenceGating(unittest.TestCase):
    def test_positioning_funding_contrarian(self):
        fv = {"status": "ok", "rate": [0.0001] * 100 + [0.0009], "n": 101,
              "ts_ms": [0] * 101}
        with mock.patch.object(evidence, "funding_view", return_value=fv):
            long_score = evidence.positioning_score("BTCUSDT", direction=1)
            self.assertLess(long_score["score"], 0.5, "extreme crowded long funding penalizes longs")
        with mock.patch.object(evidence, "funding_view", return_value=fv):
            short_score = evidence.positioning_score("BTCUSDT", direction=-1)
            self.assertGreater(short_score["score"], 0.5)

    def test_positioning_none_when_feeds_dead(self):
        with mock.patch.object(evidence, "funding_view",
                               return_value={"status": "wait", "detail": "dead", "rate": []}):
            res = evidence.positioning_score("BTCUSDT", direction=1)
            self.assertIsNone(res["score"])
            self.assertEqual(res["status"], "wait")

    def test_cot_zscore_alignment(self):
        series = [{"date": "d%d" % i, "net": v, "noncomm_net": v, "class": "tff_leveraged_money"}
                  for i, v in enumerate([0, 1, 2, 3, 4, 5, 6, 7, 8, 20])]
        cv = {"status": "ok", "contract": "EURO FX", "report": "tff_fin",
              "series": cot.zscore_series(series), "last": cot.zscore_series(series)[-1]}
        with mock.patch.object(evidence, "cot_view", return_value=cv):
            long_score = evidence.positioning_score("EURUSD", direction=1)
            self.assertLess(long_score["score"], 0.5, "crowded long z=+2.9 penalizes longs")
            self.assertIn("blocked", long_score["detail"], "retail-feed fallback disclosed")

    def test_news_blocked_fallback_on_fetch_failure(self):
        with mock.patch.object(evidence.fx_calendar, "news_window",
                               side_effect=Exception("HTTPError 500")):
            res = evidence.news_blocked("EURUSD")
        self.assertFalse(res["blocked"])
        self.assertEqual(res["status"], "wait")

    def test_to_gate_extra_maps_both_gates(self):
        bundle_sym = {"news_window": {"blocked": True, "detail": "USD CPI", "status": "ok"},
                      "positioning": {"score_long": 0.7, "detail": "COT z=-1.2", "status": "ok"}}
        extra = evidence.to_gate_extra(bundle_sym, direction=1)
        self.assertTrue(extra["news_blocked"])
        self.assertAlmostEqual(extra["sentiment_score"], 0.7)
        extra_short = evidence.to_gate_extra(bundle_sym, direction=-1)
        self.assertAlmostEqual(extra_short["sentiment_score"], 0.3)


class TestStaleness(unittest.TestCase):
    def test_feed_status_from_manifest(self):
        ent = {"fetched_at_ts": __import__("time").time() - 10,
               "fetched_at": "now", "sha256_12": "abc123", "url": "u"}
        man = {"entries": {"ff_calendar_thisweek": ent}}
        with mock.patch.object(intelcore, "read_manifest", return_value=man):
            st = intelcore.feed_status("ff_calendar_thisweek")
        self.assertEqual(st["status"], "ok")
        self.assertFalse(st["stale"])
        self.assertEqual(st["sha256_12"], "abc123")

    def test_stale_flag_when_older_than_ttl(self):
        ent = {"fetched_at_ts": __import__("time").time() - 100000,
               "fetched_at": "old", "sha256_12": "abc", "url": "u"}
        man = {"entries": {"ff_calendar_thisweek": ent}}
        with mock.patch.object(intelcore, "read_manifest", return_value=man):
            st = intelcore.feed_status("ff_calendar_thisweek")
        self.assertTrue(st["stale"])

    def test_never_fetched_is_stale_unknown(self):
        with mock.patch.object(intelcore, "read_manifest", return_value={"entries": {}}):
            st = intelcore.feed_status("ff_calendar_thisweek")
        self.assertTrue(st["stale"])
        self.assertIsNone(st["sha256_12"])


import sentiment as sent_mod  # noqa: E402  (imported after bootstrap paths set)


if __name__ == "__main__":
    unittest.main()


class TestGateWiringF4(unittest.TestCase):
    """v9 F4: intel evidence -> GateEngine G6/G11 with per-gate provenance."""

    def _decision(self, extra):
        from common.models import Account
        import gate_engine
        cfg = {"gate_strictness": "standard", "min_rr": 3.0,
               "risk_per_trade_pct": 1.0, "max_effective_leverage": 10.0}
        cand = {"symbol": "EURUSD", "direction": "long", "entry": 1.1000,
                "stop": 1.0950, "target": 1.1200, "hit_prob": 0.6,
                "zones": [{"kind": "demand", "top": 1.1005, "bottom": 1.0950}],
                "confluence_evidence": ["fvg"], "zone_tf": "H1", "trigger_tf": "M15",
                "costs": {"total": 0.0002}}
        acct = Account(balance=3000.0, equity=3000.0, min_balance=5.0,
                       broker_min_notional=5.0)
        return gate_engine.GateEngine(cfg).evaluate(cand, acct, extra=extra)

    def test_g6_blocks_with_calendar_detail(self):
        d = self._decision({"news_blocked": True,
                            "news_detail": "USD CPI (High, T-12min) [ff_calendar]"})
        g6 = next(g for g in d.gates if g.gate_id == "G6")
        self.assertFalse(g6.passed)
        self.assertIn("USD CPI", g6.reason)
        self.assertEqual(d.status, "BLOCK")  # news window is a HARD block

    def test_g11_reason_carries_provenance(self):
        d = self._decision({"sentiment_score": 0.34,
                            "sentiment_detail": "tff_fin EURO FX net=+1117 z=0.66"})
        g11 = next(g for g in d.gates if g.gate_id == "G11")
        self.assertFalse(g11.passed)
        self.assertIn("z=0.66", g11.reason)
        self.assertEqual(d.status, "WAIT")  # soft gate -> WAIT, never auto-block

    def test_news_window_calendar_adapter_blocked_and_stale(self):
        import datetime as dt
        cal = evidence.NewsWindowCalendar(calendar={"stale": False, "status": "ok", "events": [
            {"title": "CPI y/y", "currency": "USD", "impact": 3, "impact_label": "High",
             "ts_utc": 1_700_000_000, "forecast": "", "previous": "", "actual": ""}]})
        self.assertTrue(cal.is_blocked("EURUSD", dt.datetime.fromtimestamp(1_700_000_000, dt.timezone.utc)))
        self.assertEqual(cal.last_status, "ok")
        stale = evidence.NewsWindowCalendar(calendar={"stale": True, "status": "stale", "events": []})
        self.assertFalse(stale.is_blocked("EURUSD", dt.datetime.fromtimestamp(1_700_000_000, dt.timezone.utc)))
        self.assertIn("stale", stale.last_detail.lower())

    def test_adapter_failure_never_claims_clean_window(self):
        import datetime as dt
        cal = evidence.NewsWindowCalendar(cfg=None)
        with mock.patch.object(evidence, "news_blocked", side_effect=RuntimeError("boom")):
            self.assertFalse(cal.is_blocked("EURUSD", dt.datetime.fromtimestamp(1, dt.timezone.utc)))
        self.assertEqual(cal.last_status, "wait")

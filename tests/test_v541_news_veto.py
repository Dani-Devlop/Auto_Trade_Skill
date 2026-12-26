"""PHASE 6A-FULL (v54.1) — NV news-veto stack pins (R207/R208/R209/R210).

Synthetic fixtures ONLY; deterministic seeds; NO network; NO device-domain
writes (provenance-incident guard). Fail-closed behavior is asserted.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v541_news_veto as nv  # noqa: E402


class TestR207Hierarchy(unittest.TestCase):
    def test_tiers(self):
        self.assertEqual(nv.classify_source("https://www.federalreserve.gov/new-events.htm"), nv.TIER_PRIMARY)
        self.assertEqual(nv.classify_source("https://www.sec.gov/cgi-bin/browse-edgar"), nv.TIER_PRIMARY)
        self.assertEqual(nv.classify_source("https://www.reuters.com/markets/"), nv.TIER_SECONDARY)
        self.assertEqual(nv.classify_source("https://apnews.com/article/x"), nv.TIER_SECONDARY)
        self.assertEqual(nv.classify_source("https://x.com/someone/status/1"), nv.TIER_TERTIARY)
        self.assertEqual(nv.classify_source("https://reddit.com/r/wallstreetbets"), nv.TIER_TERTIARY)
        self.assertEqual(nv.classify_source("https://unknown.example.net/post"), nv.TIER_TERTIARY)

    def test_social_never_signal_source(self):
        # a single social post can never become a verified signal (R207)
        item = nv.SocialItem(text="whale bought 5000 BTC", source_url="https://x.com/w",
                             author="@w", author_account_age_days=500,
                             author_verified=True, author_followers=100000,
                             author_following=100)
        v = nv.credibility(item, [])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")


class TestR208Credibility(unittest.TestCase):
    def _good_item(self):
        return nv.SocialItem(text="Fed statement change noted",
                             source_url="https://x.com/observer", author="@observer",
                             author_account_age_days=900, author_verified=False,
                             author_followers=5000, author_following=300)

    def test_two_independent_primary_secondary_pass(self):
        item = self._good_item()
        corr = [{"url": "https://www.reuters.com/a", "publisher": "Reuters"},
                {"url": "https://apnews.com/b", "publisher": "AP"}]
        v = nv.credibility(item, corr)
        self.assertEqual(v.verdict, "VERIFIED")

    def test_two_same_domain_do_not_count(self):
        v = nv.credibility(self._good_item(),
                           [{"url": "https://www.reuters.com/a"},
                            {"url": "https://www.reuters.com/b"}])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")

    def test_one_primary_one_tertiary_fails(self):
        v = nv.credibility(self._good_item(),
                           [{"url": "https://apnews.com/b"},
                            {"url": "https://x.com/z"}])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")

    def test_official_anchor(self):
        item = nv.SocialItem(text="official", source_url="https://x.com/federalreserve",
                             author="@federalreserve", author_account_age_days=3000)
        v = nv.credibility(item, [])
        self.assertEqual(v.verdict, "OFFICIAL_ANCHOR")

    def test_bot_markers_reject(self):
        item = nv.SocialItem(text="100x guaranteed profit airdrop join",
                             source_url="https://x.com/spam", author="@spam",
                             author_account_age_days=10, author_followers=10,
                             author_following=5000)
        v = nv.credibility(item, [{"url": "https://apnews.com/x"},
                                  {"url": "https://www.reuters.com/y"}])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")
        self.assertTrue(any("bot_marker" in r for r in v.reasons))

    def test_young_account_reject(self):
        item = nv.SocialItem(text="nothing", source_url="https://x.com/new",
                             author="@new", author_account_age_days=5)
        v = nv.credibility(item, [])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")

    def test_unverified_ignored_has_reason(self):
        v = nv.credibility(self._good_item(), [])
        self.assertEqual(v.verdict, "UNVERIFIED_IGNORED")
        self.assertTrue(any("corroboration" in r for r in v.reasons))


class TestNV0Calendar(unittest.TestCase):
    def test_parse_and_veto_window(self):
        rows = [{"timestamp": "1700000000", "country": "USD", "impact": "High",
                 "title": "FOMC Statement", "date": "2026-12-27"}]
        evs = nv.parse_ff_calendar(rows, "2026-12-26T00:00:00Z")
        self.assertEqual(len(evs), 1)
        self.assertTrue(evs[0]["high_impact"])
        self.assertEqual(evs[0]["source"], "forexfactory_weekly_json(nfs.faireconomy.media)")
        # inside window => veto, USD event hits EURUSD and BTCUSDT
        r = nv.news_veto("EURUSD", 1700000000 + 600, evs, window_min=30)
        self.assertTrue(r["veto"])
        self.assertIn("FOMC Statement", r["reason"])
        r2 = nv.news_veto("BTCUSDT", 1700000000 - 1200, evs, window_min=30)
        self.assertTrue(r2["veto"])

    def test_outside_window_no_veto(self):
        rows = [{"timestamp": "1700000000", "country": "USD", "impact": "High",
                 "title": "FOMC Statement"}]
        evs = nv.parse_ff_calendar(rows, "fetched")
        r = nv.news_veto("EURUSD", 1700000000 + 3600, evs, window_min=30)
        self.assertFalse(r["veto"])

    def test_low_impact_no_veto(self):
        rows = [{"timestamp": "1700000000", "country": "USD", "impact": "Low",
                 "title": "something minor"}]
        evs = nv.parse_ff_calendar(rows, "fetched")
        r = nv.news_veto("EURUSD", 1700000000, evs)
        self.assertFalse(r["veto"])

    def test_currency_mapping_specificity(self):
        rows = [{"timestamp": "1700000000", "country": "JPY", "impact": "High",
                 "title": "BoJ Decision"}]
        evs = nv.parse_ff_calendar(rows, "fetched")
        self.assertTrue(nv.news_veto("USDJPY", 1700000000, evs)["veto"])
        self.assertFalse(nv.news_veto("EURUSD", 1700000000, evs)["veto"])

    def test_fail_closed_unknown_calendar(self):
        r = nv.news_veto("EURUSD", 1700000000, [], calendar_status="UNAVAILABLE")
        self.assertTrue(r["veto"])  # stricter-only: unknown => block

    def test_bad_rows_dropped(self):
        rows = [{"timestamp": "0", "country": "USD", "impact": "High", "title": "x"},
                {"country": "USD", "impact": "High", "title": "no-ts"},
                {"timestamp": "1700000000", "country": "USD", "impact": "High",
                 "title": "ok"}]
        evs = nv.parse_ff_calendar(rows, "fetched")
        self.assertEqual(len(evs), 1)


class TestNV4VolRegime(unittest.TestCase):
    def _series(self, n=400, seed=7, spike_at=None, jump_at=None):
        rng = np.random.default_rng(seed)
        c = 100 * np.exp(np.cumsum(rng.normal(0, 0.0005, n)))
        if spike_at is not None:
            c[spike_at:] *= 1.0
            c[spike_at:spike_at + 5] *= np.linspace(1.0, 1.02, 5)
        h = c * (1 + 0.001)
        l = c * (1 - 0.001)
        if spike_at is not None:
            h[spike_at - 5:spike_at] = c[spike_at - 5:spike_at] * 1.02
        return h, l, c

    def test_normal_series_no_veto(self):
        h, l, c = self._series()
        r = nv.vol_veto(h, l, c)
        self.assertFalse(r["veto"])

    def test_spike_blocks(self):
        h, l, c = self._series()
        # inject a violent final expansion
        c[-6:] *= 1.01
        h[-6:] = c[-6:] * 1.01
        l[-6:] = c[-6:] * 0.985
        r = nv.vol_veto(h, l, c, z_thresh=3.0)
        self.assertTrue(r["veto"])
        self.assertIn("VOL_SPIKE", r["reason"])

    def test_regime_shift(self):
        c = np.concatenate([np.full(150, 100.0),
                            100 * np.exp(np.cumsum(np.full(120, 0.01)))])
        r = nv.regime_shift_veto(c)
        self.assertTrue(r["veto"])
        self.assertIn("REGIME_SHIFT", r["reason"])
        self.assertIn(r["action"], ("de_risk", "flatten"))

    def test_stable_regime(self):
        rng = np.random.default_rng(3)
        c = 100 * np.exp(np.cumsum(rng.normal(0, 0.0004, 300)))
        r = nv.regime_shift_veto(c)
        self.assertFalse(r["veto"])

    def test_insufficient_bars_fail_closed(self):
        c = np.full(50, 100.0)
        r = nv.vol_veto(c, c, c)
        self.assertTrue(r["veto"])
        r2 = nv.regime_shift_veto(np.full(40, 100.0))
        self.assertTrue(r2["veto"])


class TestNV5Sentiment(unittest.TestCase):
    def test_scores(self):
        self.assertGreater(nv.sentiment_score("BTC surges after approval"), 0)
        self.assertLess(nv.sentiment_score("exchange hack, withdrawals halted"), 0)
        s = nv.sentiment_score("this is not a surge")
        self.assertLessEqual(s, 0.0)  # negation flips

    def test_confluence_block_only_stricter(self):
        r = nv.sentiment_confluence(+1, "major exchange hack reported")
        self.assertTrue(r["block"])
        r2 = nv.sentiment_confluence(+1, "network upgrade adopted, inflows rise")
        self.assertFalse(r2["block"])
        # short against strongly positive news is ALSO a conflict (stricter-only
        # confluence applies to both directions) => block expected
        r3 = nv.sentiment_confluence(-1, "network upgrade adopted, inflows rise")
        self.assertTrue(r3["block"])

    def test_never_relaxes(self):
        # sentiment layer can only add blocks; empty text => no block
        self.assertFalse(nv.sentiment_confluence(1, "")["block"])


class TestNV6HonestOdds(unittest.TestCase):
    def test_probabilities_partition(self):
        rng = np.random.default_rng(11)
        c = 100 * np.exp(np.cumsum(rng.normal(0, 0.0006, 5000)))
        out = nv.honest_odds(100.0, 98.0, 103.0, c, horizon=240, n=2000, seed=19)
        self.assertTrue(out["ok"])
        tot = out["p_target_first"] + out["p_stop_first"] + out["p_neither"]
        self.assertAlmostEqual(tot, 1.0, places=9)
        for k in ("p_target_first", "p_stop_first", "p_neither"):
            self.assertGreaterEqual(out[k], 0.0)
            self.assertLessEqual(out[k], 1.0)

    def test_deterministic_seed(self):
        rng = np.random.default_rng(5)
        c = 100 * np.exp(np.cumsum(rng.normal(0, 0.0006, 3000)))
        a = nv.honest_odds(100.0, 97.0, 104.0, c, n=500, seed=19)
        b = nv.honest_odds(100.0, 97.0, 104.0, c, n=500, seed=19)
        self.assertEqual(a["p_target_first"], b["p_target_first"])

    def test_invalid_input_honest(self):
        out = nv.honest_odds(0, 98, 103, np.ones(500))
        self.assertFalse(out["ok"])
        out2 = nv.honest_odds(100, 101, 103, np.ones(500))  # stop above entry
        self.assertFalse(out2["ok"])


class TestNV8Invariants(unittest.TestCase):
    def test_layer_invariants(self):
        inv = nv.layer_invariants()
        self.assertTrue(inv["places_no_orders"])
        self.assertTrue(inv["stricter_only"])
        self.assertTrue(inv["sentiment_never_primary"])
        self.assertTrue(inv["social_never_signal_source"])
        self.assertTrue(inv["fail_closed_calendar_unknown"])

    def test_no_order_path_in_module(self):
        import inspect
        names = [n for n, _ in inspect.getmembers(nv, inspect.isfunction)]
        bad = [n for n in names if any(p in n for p in
               ("send_order", "place_order", "submit_order", "post_order"))]
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()

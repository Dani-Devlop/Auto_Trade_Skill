"""PHASE 6C-FULL (v56.1) — RC six-F defense primitive pins (synthetic only).

Deterministic; NO network; NO device-domain writes. R222 discipline is pinned:
primitives never loosen gates; enforcement requires the held-out ON/OFF proof.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v561_sixf as sf  # noqa: E402


class TestF2Sweep(unittest.TestCase):
    def bars(self):
        o = np.array([1.0] * 20)
        h = np.array([1.01] * 20)
        l = np.array([0.99] * 20)
        c = np.array([1.0] * 20)
        return o, h, l, c

    def test_sweep_detected_long(self):
        o, h, l, c = self.bars()
        l[19] = 0.98      # sweep below prior 12-bar low (0.99)
        c[19] = 0.995     # close back above the swept low
        self.assertTrue(sf.sweep_veto(o, h, l, c, 19, +1))

    def test_no_sweep_normal_bar(self):
        o, h, l, c = self.bars()
        self.assertFalse(sf.sweep_veto(o, h, l, c, 19, +1))

    def test_fail_closed_short_history(self):
        o, h, l, c = self.bars()
        self.assertIsNone(sf.sweep_veto(o, h, l, c, 5, +1))


class TestF3SpoofThin(unittest.TestCase):
    def test_spoof_prev_detected(self):
        n = 260
        rng = np.random.default_rng(3)
        o = np.full(n, 1.0); h = np.full(n, 1.001); l = np.full(n, 0.999)
        c = np.full(n, 1.0); v = rng.lognormal(4, 0.2, n)
        j = n - 2
        v[j - 1] = v.mean() * 30  # volume spike
        h[j - 1], l[j - 1] = 1.01, 0.98   # wide bar
        c[j - 1] = o[j - 1]               # closes back at open (full retrace)
        self.assertTrue(sf.spoof_prev_veto(o, h, l, c, v, j))

    def test_no_volume_fail_open_disclosed(self):
        o = np.full(20, 1.0); h = o + 0.001; l = o - 0.001; c = o
        self.assertIsNone(sf.spoof_prev_veto(o, h, l, c, None, 18))

    def test_thin_detected_and_fail_open(self):
        v = np.full(250, 10.0); v[249] = 0.5
        self.assertTrue(sf.thin_veto(v, 249))
        self.assertIsNone(sf.thin_veto(None, 100))


class TestF1DecayRetire(unittest.TestCase):
    def test_retire_after_rolling_negative(self):
        seq = [(i, 1.0) for i in range(5)] + [(10 + i, -2.0) for i in range(5)]
        mask = sf.decay_retire_mask(seq, w=5)
        self.assertEqual(mask[:5], [True] * 5)
        self.assertIn(False, mask[5:])
        self.assertEqual(mask[-1], False)  # retired to the end (no re-entry)

    def test_no_retire_when_positive(self):
        seq = [(i, 1.0) for i in range(10)]
        self.assertEqual(sf.decay_retire_mask(seq, w=5), [True] * 10)


class TestF1Crowding(unittest.TestCase):
    def test_burst_density(self):
        ts = [0, 10, 20, 86400, 86410, 90000]
        cp = sf.crowding_proxy(ts, [0.1] * 6, [1.0] * 6)
        # inclusive 24h window: 0,10,20 and 86400 fall in one window
        self.assertEqual(cp["max_entries_per_24h"], 4)
        self.assertIsNone(cp["eq_vs_price_corr_last60"])


class TestF2StopOffset(unittest.TestCase):
    def test_offset_beyond_cluster(self):
        res = sf.stop_offset_from_clusters(entry=100.0, stop=98.0, side=+1,
                                           swing_highs=[], swing_lows=[98.5],
                                           atr=1.0, k=2.0, max_shift_atr=2.0)
        # cluster at 98.5 (below entry): stop must go to 98.5 - 2*1.0 = 96.5
        self.assertAlmostEqual(res["new_stop"], 96.5)
        self.assertFalse(res["capped"])

    def test_cap(self):
        res = sf.stop_offset_from_clusters(entry=100.0, stop=98.0, side=+1,
                                           swing_highs=[], swing_lows=[99.0],
                                           atr=1.0, k=2.0, max_shift_atr=0.5)
        # uncapped want = 97.0 (shift 1.0 ATR) but capped at 0.5 ATR -> 97.5
        self.assertAlmostEqual(res["new_stop"], 97.5)
        self.assertTrue(res["capped"])


class TestF6Divergence(unittest.TestCase):
    def test_alert_after_consecutive_bad(self):
        st = None
        fired = False
        for i in range(4):
            r = sf.divergence_alert(live_exp_R=0.0, shadow_exp_R=1.0,
                                    live_slip_atr=0.3, ref_slip_atr=0.1,
                                    state=st)
            st = r.get("_state") or st
        # stateful semantics: pass explicit state dict
        state = {"run": 0, "alerted": False}
        alerts = []
        for i in range(4):
            r = sf.divergence_alert(0.0, 1.0, 0.3, 0.1, state=state)
            alerts.append(r["alert"])
        self.assertEqual(alerts, [False, False, True, False])
        self.assertTrue(alerts[2])


class TestF5Chaos(unittest.TestCase):
    def test_flash_signature(self):
        m = sf.market_attack_scenarios("flash", n=300, seed=7)
        i = 150
        self.assertLess(m["c"][i + 3], m["c"][i - 1] * 0.95)

    def test_sweep_signature(self):
        m = sf.market_attack_scenarios("sweep", n=300, seed=7)
        i = 150
        self.assertLess(m["l"][i], float(np.min(m["l"][:i])))

    def test_spoof_signature(self):
        m = sf.market_attack_scenarios("spoof", n=300, seed=7)
        i = 150
        self.assertGreater(m["v"][i - 1], 20 * float(np.median(m["v"][:i - 1])))

    def test_stale_signature(self):
        m = sf.market_attack_scenarios("stale", n=300, seed=7)
        i = 150
        self.assertTrue(np.all(m["c"][i:] == m["c"][i]))

    def test_unknown_kind_raises(self):
        with self.assertRaises(ValueError):
            sf.market_attack_scenarios("nope")


class TestLayerInvariants(unittest.TestCase):
    def test_stricter_only_no_orders(self):
        inv = sf.layer_invariants()
        self.assertTrue(inv["places_no_orders"])
        self.assertTrue(inv["stricter_only"])
        self.assertTrue(inv["r222_gated_enforcement"])
        self.assertTrue(inv["rc7_compatible"])

    def test_enforcement_ledger_honest_zero(self):
        import json
        led = json.loads((ROOT / "data/battery/v561_rc6_defense_ledger.json").read_text())
        for d, v in led["defenses"].items():
            self.assertEqual(v["enforcement"], "MONITOR_ONLY",
                             "cycle-1 honest zero: no defense without R222 proof")
        self.assertIn("OFF", led["monitor_only_modules"]["F2_stop_offset"])


if __name__ == "__main__":
    unittest.main()

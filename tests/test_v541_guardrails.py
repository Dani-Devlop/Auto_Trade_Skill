"""PHASE 6A-FULL (v54.1) — GA guardrails pins (R211).

Synthetic fixtures ONLY; deterministic; NO network; NO device-domain writes.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v541_guardrails as ga  # noqa: E402


class TestGA1Normalize(unittest.TestCase):
    def test_pips(self):
        self.assertEqual(ga.pip_size("EURUSD"), 0.0001)
        self.assertEqual(ga.pip_size("USDJPY"), 0.01)
        self.assertEqual(ga.pip_size("XAUUSD"), 0.01)
        m = ga.normalize_move("EURUSD", 0.0015, 1.10)
        self.assertEqual(m, {"unit": "pips", "value": 15.0})

    def test_crypto_bps(self):
        m = ga.normalize_move("BTCUSDT", 50.0, 100000.0)
        self.assertEqual(m["unit"], "bps")
        self.assertAlmostEqual(m["value"], 5.0)

    def test_unknown_symbol_rejected(self):
        with self.assertRaises(ValueError):
            ga.pip_size("NOPEUSD")
        with self.assertRaises(ValueError):
            ga.pip_size("BTCUSDT")   # crypto uses bps_pct, not pips


class TestGA2RiskManager(unittest.TestCase):
    def _state(self, equity=10000.0):
        return ga.RiskState(equity=equity, day_start_equity=equity)

    def test_pass_basic(self):
        rm = ga.RiskManager()
        v = rm.pre_order({"order_id": 1, "size": 0.1, "price": 1.10,
                          "risk_frac": 0.005, "heat_add": 0.005},
                         self._state(), ref_price=1.10)
        self.assertEqual(v["verdict"], "PASS")

    def test_duplicate_order_blocked(self):
        rm = ga.RiskManager()
        st = self._state()
        o = {"order_id": 42, "size": 0.1, "price": 1.10, "risk_frac": 0.005,
             "heat_add": 0.005}
        self.assertEqual(rm.pre_order(o, st, 1.10)["verdict"], "PASS")
        self.assertEqual(rm.pre_order(o, st, 1.10)["verdict"], "BLOCK")
        self.assertTrue(any("duplicate" in r for r in rm.verdicts[-1]["reasons"]))

    def test_fat_finger_blocked(self):
        rm = ga.RiskManager()
        v = rm.pre_order({"order_id": 2, "size": 0.1, "price": 1.20,
                          "risk_frac": 0.005, "heat_add": 0.005},
                         self._state(), ref_price=1.10)
        self.assertEqual(v["verdict"], "BLOCK")
        self.assertTrue(any("fat_finger" in r for r in v["reasons"]))

    def test_heat_cap_blocked(self):
        rm = ga.RiskManager(ga.RiskLimits(heat_cap=0.03))
        st = self._state()
        st.open_heat = 0.028
        v = rm.pre_order({"order_id": 3, "size": 0.1, "price": 1.10,
                          "risk_frac": 0.005, "heat_add": 0.01}, st, 1.10)
        self.assertEqual(v["verdict"], "BLOCK")
        self.assertTrue(any("heat_cap" in r for r in v["reasons"]))

    def test_daily_loss_halt_blocked(self):
        rm = ga.RiskManager()
        st = ga.RiskState(equity=9400.0, day_start_equity=10000.0)
        v = rm.pre_order({"order_id": 4, "size": 0.1, "price": 1.10,
                          "risk_frac": 0.005, "heat_add": 0.005}, st, 1.10)
        self.assertEqual(v["verdict"], "BLOCK")
        self.assertTrue(any("daily_loss_halt" in r for r in v["reasons"]))

    def test_size_and_risk_caps(self):
        rm = ga.RiskManager()
        v = rm.pre_order({"order_id": 5, "size": 5.0, "price": 1.10,
                          "risk_frac": 0.02, "heat_add": 0.001},
                         self._state(), 1.10)
        self.assertEqual(v["verdict"], "BLOCK")
        self.assertTrue(any("size_out" in r for r in v["reasons"]))
        self.assertTrue(any("risk_frac" in r for r in v["reasons"]))

    def test_verdicts_recorded_independent(self):
        rm = ga.RiskManager()
        rm.pre_order({"order_id": 6, "size": 0.1, "price": 1.10,
                      "risk_frac": 0.005, "heat_add": 0.005},
                     self._state(), 1.10)
        self.assertEqual(len(rm.verdicts), 1)
        self.assertIn("ts", rm.verdicts[0])


class TestGA3KillSwitch(unittest.TestCase):
    def test_daily_loss_halts(self):
        ks = ga.KillSwitchState(day_start_equity=10000.0, equity=9499.0)
        r = ga.kill_switch_evaluate(ks, ga.FeedState(last_bar_ts=1, ),
                                    now_ts=2)
        self.assertTrue(r["halted"])
        self.assertTrue(r["flatten_positions"])
        self.assertTrue(any("daily_loss" in x for x in r["reasons"]))

    def test_stale_feed_halts(self):
        ks = ga.KillSwitchState(day_start_equity=10000.0, equity=9999.0)
        r = ga.kill_switch_evaluate(ks, ga.FeedState(last_bar_ts=1000.0,
                                                     max_lag_s=120.0),
                                    now_ts=2000.0)
        self.assertTrue(r["halted"])
        self.assertTrue(any("stale_feed" in x for x in r["reasons"]))

    def test_duplicate_stream_halts(self):
        ks = ga.KillSwitchState(day_start_equity=10000.0, equity=9999.0)
        r = ga.kill_switch_evaluate(ks, ga.FeedState(last_bar_ts=1000.0),
                                    now_ts=1050.0, duplicate_order_seen=True)
        self.assertTrue(r["halted"])
        self.assertTrue(any("duplicate" in x for x in r["reasons"]))

    def test_healthy_no_halt(self):
        ks = ga.KillSwitchState(day_start_equity=10000.0, equity=9995.0)
        r = ga.kill_switch_evaluate(ks, ga.FeedState(last_bar_ts=1000.0),
                                    now_ts=1050.0)
        self.assertFalse(r["halted"])
        self.assertFalse(r["flatten_positions"])

    def test_exit_never_blocked_note(self):
        ks = ga.KillSwitchState(day_start_equity=10000.0, equity=9400.0)
        r = ga.kill_switch_evaluate(ks, ga.FeedState(last_bar_ts=1), 2)
        self.assertIn("never blocked", r["note"])


class TestGA4OutageSlippage(unittest.TestCase):
    def test_outage(self):
        self.assertTrue(ga.outage_check(1000.0, 1400.0, max_lag_s=120)["outage"])
        self.assertFalse(ga.outage_check(1000.0, 1050.0)["outage"])

    def test_buffers(self):
        self.assertLess(ga.slippage_buffer("EURUSD"), ga.slippage_buffer("BTCUSDT"))
        self.assertEqual(ga.slippage_buffer("XAUUSD"), 0.0003)
        self.assertEqual(ga.slippage_buffer("BTCUSDT"), 0.001)


class TestGA5Hardening(unittest.TestCase):
    def test_api_config_full_pass(self):
        cfg = {"trade_only": True, "withdrawals_disabled": True,
               "ip_whitelist": True, "ip_whitelist_nonempty": True}
        self.assertTrue(ga.validate_exchange_api_config(cfg)["ok"])

    def test_api_config_withdrawals_on_rejected(self):
        cfg = {"trade_only": True, "withdrawals_disabled": False,
               "ip_whitelist": True, "ip_whitelist_nonempty": True}
        r = ga.validate_exchange_api_config(cfg)
        self.assertFalse(r["ok"])
        self.assertIn("withdrawals_disabled", r["missing"])

    def test_sshd_key_only(self):
        good = {"password_auth_disabled": True, "key_auth_only": True,
                "root_login": "prohibit-password"}
        self.assertTrue(ga.validate_sshd_config(good)["ok"])
        bad = {"password_auth_disabled": False, "key_auth_only": False,
               "root_login": "yes"}
        self.assertFalse(ga.validate_sshd_config(bad)["ok"])


class TestGA6PaperFirst(unittest.TestCase):
    def test_no_order_path(self):
        r = ga.assert_no_order_path()
        self.assertTrue(r["no_order_path"], r["offenders"])

    def test_module_imports_clean(self):
        # both v541 modules import without side effects or network
        import v541_news_veto as nv
        self.assertTrue(nv.layer_invariants()["rc7_compatible"])


if __name__ == "__main__":
    unittest.main()

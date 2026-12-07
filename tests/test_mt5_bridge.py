"""MT5 bridge tests with a fake MetaTrader5 module (offline, mocked)."""
import unittest

from mt5_bridge import MT5Bridge


class FakeMT5:
    TRADE_ACTION_DEAL = 1
    ORDER_TYPE_BUY = 0
    ORDER_TYPE_SELL = 1
    ORDER_TIME_GTC = 0
    ORDER_FILLING_IOC = 3

    def __init__(self, fail_initialize=False, fail_login=False, retcode=10009):
        self.fail_initialize = fail_initialize
        self.fail_login = fail_login
        self.retcode = retcode
        self.calls = []

    def initialize(self, path=None):
        self.calls.append(("initialize", path))
        return not self.fail_initialize

    def last_error(self):
        return (1, "fake error")

    def login(self, login, password="", server=""):
        self.calls.append(("login", login, "REDACTED-CHECK", server))
        return not self.fail_login

    def account_info(self):
        class Info:
            login = 99900011122
            margin_mode = "hedging"
            leverage = 100
            balance = 3000.0
        return Info()

    def order_send(self, req):
        self.calls.append(("order_send", req))
        class Res:
            retcode = self.retcode
            order = 12345
        return Res()

    def copy_rates_from_pos(self, symbol, tf, start, count):
        class R:
            time, open, high, low, close, tick_volume = 1.0, 2.0, 3.0, 1.5, 2.5, 10
        return [R() for _ in range(count)]


class TestConnect(unittest.TestCase):
    def test_connect_success_and_no_password_leak(self):
        fake = FakeMT5()
        bridge = MT5Bridge(mt5_module=fake, env={"MT5_LOGIN": "99900011122",
                                                 "MT5_PASSWORD": "demo-fixture-pw",
                                                 "MT5_SERVER": "MetaQuotes-Demo"})
        self.assertTrue(bridge.available())
        res = bridge.connect()
        self.assertTrue(res["ok"])
        self.assertEqual(res["account"]["login"], 99900011122)
        # password never appears anywhere in bridge outputs
        import json
        blob = json.dumps(res) + str(bridge._account_info)
        self.assertNotIn("demo-fixture-pw", blob)

    def test_login_failure_masks_credentials(self):
        fake = FakeMT5(fail_login=True)
        bridge = MT5Bridge(mt5_module=fake, env={"MT5_LOGIN": "99900011122",
                                                 "MT5_PASSWORD": "demo-fixture-pw",
                                                 "MT5_SERVER": "MetaQuotes-Demo"})
        res = bridge.connect()
        self.assertFalse(res["ok"])
        self.assertIn("9990****122", res["error"])
        self.assertNotIn("demo-fixture-pw", res["error"])

    def test_initialize_failure(self):
        bridge = MT5Bridge(mt5_module=FakeMT5(fail_initialize=True), env={})
        res = bridge.connect()
        self.assertFalse(res["ok"])

    def test_not_available_without_module(self):
        bridge = MT5Bridge(mt5_module=None, env={})
        import sys
        has_mt5 = "MetaTrader5" in sys.modules
        if not has_mt5:
            self.assertFalse(bridge.available())


class TestOrders(unittest.TestCase):
    def test_dry_run_bracket_request_fields(self):
        fake = FakeMT5()
        bridge = MT5Bridge(mt5_module=fake, env={})
        layers = [{"entry": 1.1000, "sl": 1.0945, "tp": 1.1165, "notional": 6000.0}]
        out = bridge.order_send_bracket("EURUSD", "long", layers, dry_run=True)
        self.assertEqual(len(out), 1)
        self.assertTrue(out[0]["dry_run"])
        req = out[0]["request"]
        self.assertEqual(req["symbol"], "EURUSD")
        self.assertEqual(req["type"], fake.ORDER_TYPE_BUY)
        self.assertAlmostEqual(req["volume"], 0.06, places=3)   # 6000/100000 lots
        self.assertAlmostEqual(req["sl"], 1.0945, places=6)
        self.assertAlmostEqual(req["tp"], 1.1165, places=6)
        self.assertEqual(fake.calls, [])                        # nothing sent

    def test_live_send_and_rejection(self):
        fake = FakeMT5(retcode=10009)
        bridge = MT5Bridge(mt5_module=fake, env={})
        layers = [{"entry": 1.1, "sl": 1.0945, "tp": 1.1165, "notional": 6000.0}]
        out = bridge.order_send_bracket("EURUSD", "long", layers, dry_run=False)
        self.assertEqual(out[0]["retcode"], 10009)
        fake_bad = FakeMT5(retcode=10027)
        bridge_bad = MT5Bridge(mt5_module=fake_bad, env={})
        with self.assertRaises(RuntimeError):
            bridge_bad.order_send_bracket("EURUSD", "long", layers, dry_run=False)

    def test_short_side_type(self):
        fake = FakeMT5()
        bridge = MT5Bridge(mt5_module=fake, env={})
        layers = [{"entry": 1.1, "sl": 1.1055, "tp": 1.09, "notional": 6000.0}]
        out = bridge.order_send_bracket("EURUSD", "short", layers, dry_run=True)
        self.assertEqual(out[0]["request"]["type"], fake.ORDER_TYPE_SELL)

    def test_copy_rates_to_candles(self):
        bridge = MT5Bridge(mt5_module=FakeMT5(), env={})
        candles = bridge.copy_rates("EURUSD", "H1", 3)
        self.assertEqual(len(candles), 3)
        self.assertEqual(candles[0].open, 2.0)
        self.assertEqual(candles[0].close, 2.5)

    def test_investor_mode_read_only(self):
        bridge = MT5Bridge(mt5_module=FakeMT5(), env={"MT5_INVESTOR": "@fixture-investor"})
        self.assertTrue(bridge.investor_mode())


if __name__ == "__main__":
    unittest.main()

"""Paper broker tests: hedging/netting, brackets, partial fills, margin, SL/TP."""
import unittest

from tests.helpers import make_candidate, example_a_account
from models import Account
from paper_broker import PaperBroker, MarginError

LAYERS = [
    {"entry": 100.0, "sl": 99.5, "tp": 102.5, "notional": 4.0},
    {"entry": 100.2, "sl": 99.6, "tp": 103.2, "notional": 2.92},
]


class TestBrackets(unittest.TestCase):
    def setUp(self):
        self.acct = Account(balance=5.0, equity=5.0, broker_min_notional=1.40,
                            effective_leverage_cap=10.0)
        self.broker = PaperBroker(self.acct, slippage_frac=0.0)

    def test_place_bracket_creates_independent_layers(self):
        trades = self.broker.place_bracket("EURUSD", "long", LAYERS)
        self.assertEqual(len(trades), 2)
        self.assertEqual([t.layer for t in trades], [1, 2])
        self.assertEqual([t.sl for t in trades], [99.5, 99.6])  # own SL/TP each
        self.assertEqual([t.tp for t in trades], [102.5, 103.2])

    def test_slippage_applied_on_fill(self):
        b = PaperBroker(self.acct, slippage_frac=0.0001)
        trades = b.place_bracket("EURUSD", "long", [LAYERS[0]])
        self.assertAlmostEqual(trades[0].entry, 100.01, places=6)  # 100 + 0.001%
        short = b.place_bracket("GBPUSD", "short", [LAYERS[0]])
        self.assertAlmostEqual(short[0].entry, 99.99, places=6)

    def test_below_min_notional_rejected(self):
        trades = self.broker.place_bracket("S4", "long",
                                           [{"entry": 400.0, "sl": 384.0,
                                             "tp": 480.0, "notional": 1.25}])
        self.assertEqual(trades[0].status, "rejected")
        self.assertIn("below broker min", trades[0].close_reason)

    def test_margin_error_when_bracket_does_not_fit(self):
        with self.assertRaises(MarginError):
            self.broker.place_bracket("EURUSD", "long", [
                {"entry": 100.0, "sl": 99.5, "tp": 102.5, "notional": 60.0}])

    def test_partial_fill_and_retry(self):
        trades = self.broker.place_bracket("EURUSD", "long", [LAYERS[0]],
                                           fill_fracs=[0.5])
        self.assertEqual(trades[0].status, "partially_filled")
        self.assertAlmostEqual(trades[0].notional, 2.0, places=6)
        retried = self.broker.retry_unfilled()
        self.assertEqual(len(retried), 1)
        self.assertEqual(retried[0].status, "open")


class TestLifecycle(unittest.TestCase):
    def setUp(self):
        self.acct = Account(balance=5.0, equity=5.0, broker_min_notional=1.40,
                            effective_leverage_cap=10.0)
        self.broker = PaperBroker(self.acct, slippage_frac=0.0)

    def test_take_profit_closes_with_profit(self):
        self.broker.place_bracket("EURUSD", "long", [LAYERS[0]])
        closed = self.broker.on_price("EURUSD", price=102.5)
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0].close_reason, "take-profit")
        self.assertGreater(closed[0].pnl, 0)          # 4.0 * 2.5/100 = 0.10
        self.assertAlmostEqual(self.broker.balance, 5.0 + 0.10, places=6)

    def test_stop_loss_closes_with_loss(self):
        self.broker.place_bracket("EURUSD", "long", [LAYERS[0]])
        closed = self.broker.on_price("EURUSD", price=99.5)
        self.assertEqual(closed[0].close_reason, "stop-loss")
        self.assertLess(closed[0].pnl, 0)
        self.assertAlmostEqual(self.broker.balance, 5.0 - 0.02, places=6)

    def test_sl_priority_on_ambiguous_bar(self):
        self.broker.place_bracket("EURUSD", "long", [LAYERS[0]])
        closed = self.broker.on_price("EURUSD", price=101.0)  # between SL and TP
        self.assertEqual(closed, [])
        # a bar that SPANS both SL and TP -> conservative SL fill (on_bar)
        o = list(self.broker.orders.values())[0]
        o.sl, o.tp = 99.5, 100.0
        o.entry = 99.9
        closed = self.broker.on_bar("EURUSD", high=100.4, low=99.4)
        self.assertEqual(len(closed), 1)
        self.assertEqual(closed[0].close_reason, "stop-loss")

    def test_mfe_mae_tracked(self):
        self.broker.place_bracket("EURUSD", "long", [LAYERS[0]])
        self.broker.on_price("EURUSD", price=101.0)   # favorable excursion
        self.broker.on_price("EURUSD", price=99.8)    # adverse excursion
        o = list(self.broker.orders.values())[0]
        self.assertGreater(o.mfe, 0)
        self.assertLess(o.mae, 0)
        self.assertEqual(o.status, "open")            # neither SL nor TP hit yet


class TestHedgingNetting(unittest.TestCase):
    def _layers(self, notional=6000.0):
        return [{"entry": 1.1000, "sl": 1.0945, "tp": 1.1165, "notional": notional}]

    def test_hedging_keeps_both_sides(self):
        acct = Account(balance=3000.0, equity=3000.0, margin_mode="hedging")
        b = PaperBroker(acct, slippage_frac=0.0)
        b.place_bracket("EURUSD", "long", self._layers())
        b.place_bracket("EURUSD", "short", self._layers())
        self.assertEqual(len(b.open_trades()), 2)
        self.assertAlmostEqual(b.margin_used(), 1200.0, places=6)  # 6000/10 x2

    def test_netting_collapses_to_zero_margin(self):
        acct = Account(balance=3000.0, equity=3000.0, margin_mode="netting")
        b = PaperBroker(acct, slippage_frac=0.0)
        b.place_bracket("EURUSD", "long", self._layers())
        b.place_bracket("EURUSD", "short", self._layers())
        self.assertAlmostEqual(b.margin_used(), 0.0, places=9)
        self.assertNotIn("EURUSD", b._netting)

    def test_netting_partial_close(self):
        acct = Account(balance=3000.0, equity=3000.0, margin_mode="netting")
        b = PaperBroker(acct, slippage_frac=0.0)
        b.place_bracket("EURUSD", "long", self._layers(6000.0))
        b.place_bracket("EURUSD", "short", self._layers(2000.0))
        self.assertAlmostEqual(b._netting["EURUSD"]["notional"], 4000.0, places=6)
        self.assertAlmostEqual(b.margin_used(), 400.0, places=6)

    def test_symbols_with_positions(self):
        acct = Account(balance=5.0, equity=5.0)
        b = PaperBroker(acct, slippage_frac=0.0)
        b.place_bracket("EURUSD", "long", [LAYERS[0]])
        self.assertEqual(b.symbols_with_positions(), ["EURUSD"])
        b.on_price("EURUSD", 102.5)
        self.assertEqual(b.symbols_with_positions(), [])


if __name__ == "__main__":
    unittest.main()

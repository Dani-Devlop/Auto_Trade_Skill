"""Backtest engine tests on synthetic data with known behavior (offline)."""
import unittest

from tests.helpers import sine_candles
from backtest_engine import BacktestEngine, BandReversionRule, TrendPullbackRule


class TestKnownAnswer(unittest.TestCase):
    """Fast oscillation around a slow mean -> band reversion has a known edge.
    price = 100 + 3*sin(2*pi*i/20) with lookback 60 (3 full periods) means the
    20-bar mean is the 100 centerline; dips below 99 sit near troughs and
    revert, so a 0.5% TP / 3% SL bracket wins almost every time."""

    def _fixture(self, n=6000, noise=0.3, seed=5):
        return sine_candles(n, amplitude=3.0, period=20.0, noise=noise, seed=seed)

    def _rule(self):
        return BandReversionRule({"lookback": 60, "band": 0.99,
                                  "sl_frac": 0.03, "tp_frac": 0.005})
    def test_band_reversion_wins_on_clean_sine(self):
        eng = BacktestEngine(risk_frac=0.01, initial_balance=10000)
        res = eng.run(self._rule(), self._fixture())
        self.assertGreater(res["n_trades"], 200)
        self.assertGreater(res["win_rate"], 0.5)      # sine reversion is the known answer
        self.assertGreater(res["profit_factor"], 1.0)
        self.assertGreater(res["balance"], 10000.0)   # profitable with costs included
        for t in res["trades"][:20]:
            self.assertIn("mfe", t)
            self.assertIn("mae", t)

    def test_costs_reduce_profit(self):
        candles = self._fixture()
        eng = BacktestEngine(risk_frac=0.01, initial_balance=10000)
        free = eng.run(self._rule(), candles, cost_frac=0.0)
        costed = eng.run(self._rule(), candles, cost_frac=0.001)
        self.assertLess(costed["balance"], free["balance"])
        self.assertLessEqual(costed["profit_factor"], free["profit_factor"])

    def test_report_card_flags_small_samples(self):
        candles = self._fixture(400, noise=0.0)
        eng = BacktestEngine()
        card = eng.report_card(self._rule(), candles, cost_frac=0.0004)
        self.assertFalse(card["min_occurrences_ok"])     # < 200 occurrences
        self.assertIn("passes_own_backtest", card)

    def test_report_card_on_long_clean_sample(self):
        candles = self._fixture(9000, noise=0.0)
        eng = BacktestEngine()
        card = eng.report_card(self._rule(), candles, cost_frac=0.0002)
        self.assertTrue(card["min_occurrences_ok"])
        self.assertTrue(card["passes_own_backtest"])

    def test_trend_rule_runs_and_produces_metrics(self):
        candles = sine_candles(2000, amplitude=10.0, period=200.0, noise=0.2)
        eng = BacktestEngine()
        res = eng.run(TrendPullbackRule({"ema": 20, "sl_frac": 0.015, "tp_frac": 0.03}),
                      candles)
        self.assertIn("win_rate", res)
        self.assertIn("max_dd_pct", res)
        self.assertIn("sharpe_like", res)


def battery_fixture(n=2000, amplitude=3.0, period=20.0, noise=0.3, seed=1):
    return sine_candles(n, amplitude=amplitude, period=period, noise=noise, seed=seed)


def battery_rule(params):
    return BandReversionRule(params)


class TestValidationBattery(unittest.TestCase):
    def setUp(self):
        self.eng = BacktestEngine()
        self.factory = lambda params: BandReversionRule(params)

    def test_walk_forward(self):
        candles = battery_fixture(6000, seed=5)
        grid = [{"lookback": 45, "band": 0.99, "sl_frac": 0.03, "tp_frac": 0.005},
                {"lookback": 60, "band": 0.99, "sl_frac": 0.03, "tp_frac": 0.005},
                {"lookback": 80, "band": 0.985, "sl_frac": 0.03, "tp_frac": 0.005}]
        wf = self.eng.walk_forward(self.factory, grid, candles, folds=3)
        self.assertGreaterEqual(len(wf["folds"]), 2)
        for fold in wf["folds"]:
            self.assertIn("best_params", fold)
            self.assertIn("test", fold)
            self.assertIn("profit_factor", fold["test"])

    def test_monte_carlo_percentiles_ordered(self):
        candles = battery_fixture(6000, seed=5)
        rule = BandReversionRule({"lookback": 60, "band": 0.99,
                                  "sl_frac": 0.03, "tp_frac": 0.005})
        res = self.eng.run(rule, candles)
        mc = self.eng.monte_carlo(res["trades"], n_paths=200, seed=7)
        self.assertLessEqual(mc["p5"], mc["p50"])
        self.assertLessEqual(mc["p50"], mc["p95"])

    def test_anti_overfit_battery(self):
        sym_a = battery_fixture(2000, seed=1)
        sym_b = battery_fixture(2000, amplitude=4.0, period=18.0, seed=2)
        bat = self.eng.anti_overfit_battery(
            self.factory, {"EURUSD": sym_a, "GBPUSD": sym_b},
            {"lookback": 60, "band": 0.99, "sl_frac": 0.03, "tp_frac": 0.005})
        self.assertGreater(len(bat["cards"]), 4)          # center + ±20% per numeric param
        self.assertIn("pf_std", bat)
        self.assertIn("stable", bat)

    def test_perturbation_grid(self):
        grid = self.eng.perturb_params({"lookback": 20, "band": 0.98})
        self.assertEqual(len(grid), 5)                    # center + 2 per numeric param
        self.assertIn({"lookback": 16.0, "band": 0.98}, grid)


if __name__ == "__main__":
    unittest.main()

"""Money manager unit tests: shares policy, Kelly scaler, ranking, feasibility."""
import unittest

from tests.helpers import make_candidate, example_a_account, fixture_costs, COST_FRAC
from money_manager import MoneyManager, layer_shares, half_kelly_scaler, rank_candidates
from models import Account

CONFIG = {"risk_per_trade_pct": 1.0, "max_effective_leverage": 10.0,
          "max_layers_best_symbol": 3, "max_concurrent_trades": 4}


class TestPolicies(unittest.TestCase):
    def test_layer_shares_policy_v1(self):
        self.assertEqual(layer_shares(3), [40.0, 35.0, 25.0])
        self.assertEqual(layer_shares(2), [55.0, 45.0])
        self.assertEqual(layer_shares(1), [100.0])
        self.assertEqual(layer_shares(5), [40.0, 35.0, 25.0])  # capped at 3 zones

    def test_half_kelly_scaler_clamped(self):
        self.assertEqual(half_kelly_scaler(0.70, 5.0), 2.0)   # strong edge -> cap 2.0
        self.assertEqual(half_kelly_scaler(0.15, 5.0), 0.5)   # no edge -> floor 0.5
        self.assertAlmostEqual(half_kelly_scaler(0.35, 2.0), 1.25, places=3)
        self.assertEqual(half_kelly_scaler(0.0, 3.0), 1.0)    # degenerate -> neutral

    def test_rank_by_ev_per_dollar_risked(self):
        cands = [{"symbol": "lo", "rank_ev": 0.05, "rank_risk": 0.05},
                 {"symbol": "hi", "rank_ev": 0.12, "rank_risk": 0.05},
                 {"symbol": "mid", "rank_ev": 0.08, "rank_risk": 0.05}]
        self.assertEqual([c["symbol"] for c in rank_candidates(cands)],
                         ["hi", "mid", "lo"])


class TestAllocation(unittest.TestCase):
    def test_single_layer_plan_math(self):
        acct = Account(balance=100.0, equity=100.0)
        mm = MoneyManager(CONFIG)
        cand, _ = make_candidate("EURUSD", entry=100.0, stop=99.5, target=102.5,
                                 hit_prob=0.7, risk_amount=1.0)
        plan = mm.plan_symbol(cand, acct, cost_fn=lambda n: fixture_costs(n, COST_FRAC))
        self.assertEqual(len(plan["layers"]), 1)
        layer = plan["layers"][0]
        self.assertAlmostEqual(layer["risk_amount"], 1.0, places=6)
        self.assertAlmostEqual(layer["notional"], 200.0, places=4)   # 1.0/0.005
        self.assertAlmostEqual(layer["sl"], 99.5, places=4)
        self.assertAlmostEqual(layer["tp"], 102.5, places=4)
        self.assertAlmostEqual(layer["margin"], 20.0, places=4)      # /10x

    def test_below_min_notional_layer_dropped(self):
        acct = Account(balance=5.0, equity=5.0, broker_min_notional=1.40)
        mm = MoneyManager(CONFIG)
        cand, _ = make_candidate("S4", entry=400.0, stop=384.0, target=480.0,
                                 hit_prob=0.42, risk_amount=0.05)
        plan = mm.plan_symbol(cand, acct, cost_fn=lambda n: fixture_costs(n, COST_FRAC))
        self.assertEqual(plan["layers"], [])
        self.assertTrue(any("below broker min" in r
                            for dl in plan["dropped_layers"] for r in dl["reasons"]))

    def test_allocate_caps_concurrent_symbols(self):
        acct = Account(balance=1000.0, equity=1000.0)
        mm = MoneyManager(CONFIG)
        cands = []
        for i, sym in enumerate(["A", "B", "C", "D", "E"]):
            cand, _ = make_candidate(sym, entry=100.0, stop=99.5, target=102.5,
                                     hit_prob=0.7, risk_amount=1.0)
            cand["rank_ev"], cand["rank_risk"] = 0.1 - i * 0.01, 1.0
            cands.append(cand)
        alloc = mm.allocate(cands, acct, cost_fn=lambda n: fixture_costs(n, COST_FRAC))
        self.assertEqual(len(alloc["plans"]), 4)                    # hard cap 4
        self.assertEqual([d["symbol"] for d in alloc["dropped"]], ["E"])
        self.assertEqual(alloc["concurrent_trades"], 4)


if __name__ == "__main__":
    unittest.main()

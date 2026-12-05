"""Worked examples A, B, C (§7) — offline, reproduce the documented numbers."""
import datetime
import unittest

from tests.helpers import (COST_FRAC, example_a_account, example_a_symbols,
                           make_candidate, fixture_costs)
from models import Account
from costs import estimate_costs, expected_value
from gate_engine import GateEngine, explain
from money_manager import MoneyManager
from risk_manager import RiskManager
from paper_broker import PaperBroker, MarginError

CONFIG = {
    "version": 1, "style": "hybrid", "risk_per_trade_pct": 1.0,
    "daily_max_losing_trades": 3, "weekly_max_losing_trades": 7,
    "daily_drawdown_cap_pct": 15.0, "consecutive_loss_pause": 3,
    "max_concurrent_trades": 4, "gate_strictness": "standard",
    "min_rr": 3.0, "max_effective_leverage": 10.0, "min_strategy_consensus": 2,
    "turbo_mode": False, "news_mode": False, "session_min_quality": 0.5,
    "total_open_risk_cap_pct": 6.0, "max_layers_best_symbol": 3,
    "cooldown_policy": {"after_daily_limit": "rest_of_day",
                        "after_consecutive_losses_hours": 24},
}


class ExampleA(unittest.TestCase):
    """$5 account, broker min notional $1.40, 0.4% round-trip cost model."""

    def setUp(self):
        self.account = example_a_account()
        self.engine = GateEngine(CONFIG)
        self.mm = MoneyManager(CONFIG)
        self.cands = example_a_symbols()

    def test_gate_scores_9_9_8_8_all_pass(self):
        decisions = [self.engine.evaluate(c, self.account, extra=e)
                     for c, e in self.cands]
        self.assertEqual([d.status for d in decisions], ["PASS"] * 4)
        self.assertEqual([d.passed_count() for d in decisions], [9, 9, 8, 8])
        # consensus true everywhere (2 independent strategies agree)
        for (c, _), d in zip(self.cands, decisions):
            g9 = next(g for g in d.gates if g.gate_id == "G9")
            self.assertTrue(g9.passed)
        # S1 fails G7 (session 0.4) + G11 (sentiment 0.4) -> 9/11
        d1 = decisions[0]
        failed1 = {g.gate_id for g in d1.gates if not g.passed}
        self.assertEqual(failed1, {"G7", "G11"})
        # S3 also fails G2 (SR zone, no confluence evidence) -> 8/11
        d3 = decisions[2]
        failed3 = {g.gate_id for g in d3.gates if not g.passed}
        self.assertEqual(failed3, {"G2", "G7", "G11"})
        # S4 also fails G5 softly (its entry would fall below min notional)
        d4 = decisions[3]
        failed4 = {g.gate_id for g in d4.gates if not g.passed}
        self.assertEqual(failed4, {"G5", "G7", "G11"})
        g5 = next(g for g in d4.gates if g.gate_id == "G5")
        self.assertIn("below broker min", g5.reason)
        self.assertEqual(d4.hard_blocks, [])  # soft fail: allocator drops it

    def test_ranking_and_layered_allocation(self):
        passed = [c for c, _ in self.cands]
        alloc = self.mm.allocate(passed, self.account,
                                 cost_fn=lambda n: fixture_costs(n, COST_FRAC))
        self.assertEqual([p["symbol"] for p in alloc["plans"]], ["S1", "S2", "S3"])
        dropped = {d["symbol"]: d["reason"] for d in alloc["dropped"]}
        self.assertIn("S4", dropped)
        self.assertIn("below broker min", dropped["S4"])
        s1 = alloc["plans"][0]
        self.assertEqual(len(s1["layers"]), 3)          # 40/35/25 layering
        self.assertEqual([l["share_pct"] for l in s1["layers"]], [40.0, 35.0, 25.0])
        risks = [round(l["risk_amount"], 6) for l in s1["layers"]]
        self.assertEqual(risks, [0.02, 0.0175, 0.0125])  # 40/35/25 of $0.05
        notionals = [round(l["notional"], 4) for l in s1["layers"]]
        self.assertEqual(notionals, [4.0, 2.9167, 1.7857])
        probs = [l["prob"] for l in s1["layers"]]
        self.assertEqual(probs, [0.70, 0.60, 0.55])      # zone hit probabilities
        # each layer R:R >= 3:1 (here 5:1) with own SL + TP
        for l in s1["layers"]:
            rr = abs(l["tp"] - l["entry"]) / abs(l["entry"] - l["sl"])
            self.assertGreaterEqual(rr, 3.0)
        self.assertEqual([len(p["layers"]) for p in alloc["plans"][1:]], [1, 1])
        # per-layer EV after costs > 2x layer costs (G5 rule)
        for l in s1["layers"]:
            self.assertGreater(l["ev_after_costs"], 2 * l["costs"])
        # per-$-risked EV ranking: S1 > S2 > S3
        ratios = [p["ev_per_dollar_risked"] for p in alloc["plans"]]
        self.assertEqual(ratios, sorted(ratios, reverse=True))
        self.assertGreater(ratios[0], ratios[1])
        self.assertGreater(ratios[1], ratios[2])
        # margin sanity at effective leverage 10x on a $5 account
        self.assertLessEqual(alloc["margin_used"], self.account.equity)
        self.assertEqual(alloc["concurrent_trades"], 3)   # <= hard cap 4

    def test_refused_candidate_target_030_costs_070(self):
        cand, extra = make_candidate("REF", entry=100.0, stop=99.9, target=100.30,
                                     hit_prob=0.70, risk_amount=0.10)
        cand["costs"] = {"spread": 0.0, "commission": 0.0, "swap": 0.0,
                         "slippage": 0.0, "funding": 0.0, "total": 0.70}
        big = Account(balance=1000.0, equity=1000.0)
        extra["free_margin"] = 1000.0
        decision = self.engine.evaluate(cand, big, extra=extra)
        self.assertEqual(decision.status, "BLOCK")
        self.assertTrue(any("cost-infeasibility" in hb for hb in decision.hard_blocks))
        self.assertAlmostEqual(decision.meta["ev_after_costs"], -0.52, places=2)
        self.assertIn("G5", [g.gate_id for g in decision.gates if not g.passed])


class ExampleB(unittest.TestCase):
    """$3,000 MT5 demo, Forex Hedged USD, 1:100 broker, 10x effective cap."""

    def setUp(self):
        self.account = Account(balance=3000.0, equity=3000.0, broker_leverage=100,
                               effective_leverage_cap=10.0, broker_min_notional=1.40,
                               margin_mode="hedging")
        self.engine = GateEngine(CONFIG)
        notional = 6000.0
        self.cand, self.extra = make_candidate(
            "EURUSD", entry=1.1000, stop=1.0945, target=1.1165, hit_prob=0.70,
            risk_amount=30.0, account=self.account)
        self.cand["costs"] = fixture_costs(notional, frac=0.0008)  # majors RT 0.08%

    def test_margin_checks_at_effective_leverage_cap(self):
        decision = self.engine.evaluate(self.cand, self.account, extra=self.extra)
        self.assertEqual(decision.status, "PASS")
        sizing_notional = decision.meta["notional"]
        self.assertAlmostEqual(sizing_notional, 6000.0, places=4)
        margin_at_cap = sizing_notional / 10.0
        self.assertAlmostEqual(margin_at_cap, 600.0, places=4)   # <= free margin
        broker_margin = sizing_notional / 100.0                  # 1:100 broker
        self.assertAlmostEqual(broker_margin, 60.0, places=4)
        self.assertLessEqual(margin_at_cap, self.account.equity)
        self.assertAlmostEqual(decision.meta["ev_after_costs"], 49.2, places=2)

    def test_hedging_and_netting_accounting(self):
        layers = [{"entry": 1.1000, "sl": 1.0945, "tp": 1.1165, "notional": 6000.0}]
        hedge_acct = Account(balance=3000.0, equity=3000.0, margin_mode="hedging")
        hb = PaperBroker(hedge_acct)
        hb.place_bracket("EURUSD", "long", layers)
        hb.place_bracket("EURUSD", "short", layers)     # hedge coexists
        self.assertEqual(len(hb.open_trades()), 2)
        self.assertGreater(hb.margin_used(), 0)
        net_acct = Account(balance=3000.0, equity=3000.0, margin_mode="netting")
        nb = PaperBroker(net_acct)
        nb.place_bracket("EURUSD", "long", layers)
        nb.place_bracket("EURUSD", "short", layers)     # nets to flat
        self.assertEqual(len(nb.open_trades()), 2)
        self.assertAlmostEqual(nb.margin_used(), 0.0, places=9)

    def test_limits_3_7_and_pause_after_3_consecutive(self):
        rm = RiskManager(CONFIG)
        now = datetime.datetime(2026, 12, 5, 10, 0, tzinfo=datetime.timezone.utc)
        reasons = []
        for i in range(3):
            reasons = rm.register_close("EURUSD", pnl=-30.0, equity=2970.0, now=now)
        blocked = rm.hard_block_reasons("GBPUSD", 30.0, self.account, now=now)
        self.assertTrue(any("daily losing-trade limit" in r for r in blocked))
        self.assertTrue(any("cooldown active" in r for r in blocked))
        self.assertTrue(any("consecutive losses" in e for e in reasons["events"]))
        # cooldown expiry after 24h
        later = now + datetime.timedelta(hours=25)
        rm2 = RiskManager(CONFIG, state=dict(rm.state))
        blocked2 = rm2.hard_block_reasons("GBPUSD", 30.0, self.account, now=later)
        self.assertFalse(any("consecutive" in r for r in blocked2))
        self.assertFalse(any("daily losing-trade limit" in r for r in blocked2))
        # weekly limit: 7 losing trades inside one ISO week (same day here)
        rm3 = RiskManager(CONFIG)
        for i in range(7):
            rm3.register_close("EURUSD", pnl=-30.0, equity=2970.0, now=now)
        self.assertEqual(rm3.state["weekly_losing_trades"], 7)
        blocked3 = rm3.hard_block_reasons("GBPUSD", 30.0, self.account, now=now)
        self.assertTrue(any("weekly losing-trade limit" in r for r in blocked3))


class ExampleC(unittest.TestCase):
    """Crypto turbo refusal (default): funding+fees flip the EV negative."""

    def setUp(self):
        self.account = Account(balance=3000.0, equity=3000.0,
                               effective_leverage_cap=10.0, margin_mode="netting")
        self.engine = GateEngine(CONFIG)

    def _crypto_candidate(self, funding_rate_per_8h: float, turbo: bool):
        # 50x margin leverage scalp: $1500 notional on $30 margin (1.5x account)
        cand, extra = make_candidate(
            "BTCUSD", entry=60000.0, stop=59520.0, target=61800.0,  # rr 3
            hit_prob=0.70, risk_amount=12.0, session_quality=0.8,
            sentiment_score=0.7, margin_leverage=50, account=self.account)
        costs = estimate_costs(1500.0, spread_frac=0.0002, commission_frac=0.001,
                               slippage_frac=0.0, funding_rate_per_8h=funding_rate_per_8h,
                               hold_hours=8.0, is_crypto=True)
        cand["costs"] = costs.breakdown()
        cfg = dict(CONFIG)
        cfg["turbo_mode"] = turbo
        return cand, extra, GateEngine(cfg)

    def test_turbo_off_and_extreme_funding_blocks(self):
        cand, extra, engine = self._crypto_candidate(funding_rate_per_8h=0.014, turbo=False)
        decision = engine.evaluate(cand, self.account, extra=extra)
        self.assertEqual(decision.status, "BLOCK")
        joined = " | ".join(decision.hard_blocks)
        self.assertIn("cost-infeasibility", joined)      # G5 hard block
        self.assertIn("turbo mode disabled", joined)     # default-off gate
        # positive EV before costs, negative after funding+fees
        ev = expected_value(0.70, 12.0, 3.0, cand["costs"]["total"])
        self.assertGreater(ev["ev_before_costs"], 0.0)
        self.assertLess(ev["ev"], 0.0)

    def test_turbo_on_still_blocked_when_costs_infeasible(self):
        cand, extra, engine = self._crypto_candidate(funding_rate_per_8h=0.014, turbo=True)
        decision = engine.evaluate(cand, self.account, extra=extra)
        self.assertEqual(decision.status, "BLOCK")
        self.assertTrue(any("cost-infeasibility" in hb for hb in decision.hard_blocks))

    def test_passes_only_with_turbo_enabled_and_feasible_costs(self):
        cand, extra, engine = self._crypto_candidate(funding_rate_per_8h=0.0006, turbo=True)
        decision = engine.evaluate(cand, self.account, extra=extra)
        self.assertEqual(decision.status, "PASS")
        self.assertGreater(decision.meta["ev_after_costs"], 2 * cand["costs"]["total"])

    def test_turbo_off_blocks_even_feasible_costs(self):
        cand, extra, engine = self._crypto_candidate(funding_rate_per_8h=0.0006, turbo=False)
        decision = engine.evaluate(cand, self.account, extra=extra)
        self.assertEqual(decision.status, "BLOCK")
        self.assertTrue(any("turbo mode disabled" in hb for hb in decision.hard_blocks))


if __name__ == "__main__":
    unittest.main()

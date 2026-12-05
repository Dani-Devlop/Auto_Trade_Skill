"""Risk manager unit tests: limits, cooldowns, DD ladder, kill-switch, caps."""
import datetime
import unittest

from risk_manager import RiskManager

CONFIG = {
    "risk_per_trade_pct": 1.0, "daily_max_losing_trades": 3,
    "weekly_max_losing_trades": 7, "daily_drawdown_cap_pct": 15.0,
    "consecutive_loss_pause": 3, "max_concurrent_trades": 4,
    "max_effective_leverage": 10.0,
    "cooldown_policy": {"after_daily_limit": "rest_of_day",
                        "after_consecutive_losses_hours": 24},
}


def dt(y, m, d, h=10, mi=0):
    return datetime.datetime(y, m, d, h, mi, tzinfo=datetime.timezone.utc)


class TestLimits(unittest.TestCase):
    def test_daily_limit_after_three_losses(self):
        rm = RiskManager(CONFIG)
        now = dt(2026, 12, 1)
        for _ in range(3):
            rm.register_close("EURUSD", pnl=-10, equity=2970, now=now)
        blocked = rm.hard_block_reasons("GBPUSD", 10, None, now=now)
        self.assertTrue(any("daily losing-trade limit" in b for b in blocked))

    def test_daily_counter_resets_next_day(self):
        rm = RiskManager(CONFIG)
        rm.register_close("EURUSD", pnl=-10, equity=2970, now=dt(2026, 12, 1))
        rm.register_close("EURUSD", pnl=-10, equity=2960, now=dt(2026, 12, 1))
        rm.register_close("EURUSD", pnl=-10, equity=2950, now=dt(2026, 12, 1))
        rm.register_close("EURUSD", pnl=-10, equity=2940, now=dt(2026, 12, 2))
        self.assertEqual(rm.state["daily_losing_trades"], 1)

    def test_win_resets_consecutive_only(self):
        rm = RiskManager(CONFIG)
        now = dt(2026, 12, 1)
        rm.register_close("EURUSD", pnl=-10, equity=2990, now=now)
        rm.register_close("EURUSD", pnl=-10, equity=2980, now=now)
        rm.register_close("EURUSD", pnl=15, equity=2995, now=now)
        self.assertEqual(rm.state["consecutive_losses"], 0)
        self.assertEqual(rm.state["daily_losing_trades"], 2)

    def test_consecutive_pause_24h_cooldown(self):
        rm = RiskManager(CONFIG)
        now = dt(2026, 12, 1, 9)
        for _ in range(3):
            rm.register_close("EURUSD", pnl=-10, equity=2970, now=now)
        cd = datetime.datetime.fromtimestamp(rm.state["cooldown_until"],
                                             datetime.timezone.utc)
        self.assertAlmostEqual((cd - now).total_seconds(), 24 * 3600, delta=5)
        blocked = rm.hard_block_reasons("XAUUSD", 10, None, now=now)
        self.assertTrue(any("cooldown active" in b for b in blocked))
        after = rm.hard_block_reasons("XAUUSD", 10, None,
                                      now=now + datetime.timedelta(hours=25))
        self.assertFalse(any("cooldown active" in b for b in after))


class TestDDDeRiskLadder(unittest.TestCase):
    def test_ladder_half_then_pause_then_resume(self):
        rm = RiskManager(CONFIG)
        rm.update_dd(100.0)                      # peak 100
        st = rm.update_dd(91.0)                  # dd 9% == 60% of cap -> halve
        self.assertEqual(st["size_factor"], 0.5)
        self.assertFalse(st["paused"])
        st = rm.update_dd(84.0)                  # dd 16% >= cap -> pause
        self.assertTrue(st["paused"])
        blocked = rm.hard_block_reasons("EURUSD", 10, None, now=dt(2026, 12, 1))
        self.assertTrue(any("drawdown pause" in b for b in blocked))
        st = rm.update_dd(87.0)                  # dd 13% < cap -> resume at 50%
        self.assertFalse(st["paused"])
        self.assertEqual(st["size_factor"], 0.5)
        st = rm.update_dd(91.5)                  # equity > 90% of peak -> full size
        self.assertEqual(st["size_factor"], 1.0)

    def test_size_factor_used_by_money_manager(self):
        rm = RiskManager(CONFIG)
        rm.update_dd(100.0)
        rm.update_dd(91.0)
        self.assertEqual(rm.size_factor(), 0.5)


class TestKillSwitchAndCaps(unittest.TestCase):
    def test_kill_switch_blocks_and_releases(self):
        rm = RiskManager(CONFIG)
        rm.engage_kill_switch("manual")
        blocked = rm.hard_block_reasons("EURUSD", 10, None, now=dt(2026, 12, 1))
        self.assertTrue(any("kill-switch" in b for b in blocked))
        rm.release_kill_switch()
        blocked = rm.hard_block_reasons("EURUSD", 10, None, now=dt(2026, 12, 1))
        self.assertFalse(any("kill-switch" in b for b in blocked))

    def test_max_concurrent_trades_cap(self):
        rm = RiskManager(CONFIG)
        for s in ["A", "B", "C", "D"]:
            rm.register_open(s)
        blocked = rm.hard_block_reasons("E", 10, None, now=dt(2026, 12, 1))
        self.assertTrue(any("max concurrent" in b for b in blocked))
        # same symbol again is fine (layering on an open symbol)
        blocked = rm.hard_block_reasons("A", 10, None, now=dt(2026, 12, 1))
        self.assertFalse(any("max concurrent" in b for b in blocked))

    def test_leverage_cap_block(self):
        rm = RiskManager(CONFIG)
        blocked = rm.hard_block_reasons("EURUSD", 10, None, now=dt(2026, 12, 1),
                                        margin_leverage=12.0)
        self.assertTrue(any("leverage" in b for b in blocked))

    def test_state_persists_to_json(self):
        import tempfile, pathlib
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "state.json"
            rm = RiskManager(CONFIG, state_path=p)
            rm.register_close("EURUSD", pnl=-10, equity=2990, now=dt(2026, 12, 1))
            rm2 = RiskManager(CONFIG, state_path=p)
            self.assertEqual(rm2.state["daily_losing_trades"], 1)


if __name__ == "__main__":
    unittest.main()

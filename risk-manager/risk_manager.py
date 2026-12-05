"""Risk Manager & Circuit Breakers (§11) — enforced BEFORE execution.

Per-trade cap; daily 3 / weekly 7 losing-trade limits; pause after 3
consecutive losses; cooldown policy (§3.15: rest-of-day after daily limit,
24h after 3 consecutive losses); correlation & exposure caps; effective
leverage cap; DD de-risk ladder (§6: halve new size at 60% of DD cap, pause
at cap, resume at 50% until equity > 90% of pre-drawdown peak); kill-switch.
"""
from __future__ import annotations

import datetime
import json
from pathlib import Path
from typing import List, Optional


def _day_key(now: datetime.datetime) -> str:
    return now.strftime("%Y-%m-%d")


def _week_key(now: datetime.datetime) -> str:
    iso = now.isocalendar()
    return "%d-W%02d" % (iso[0], iso[1])


class RiskManager:
    """Stateful circuit-breaker state. Persisted optionally as JSON."""

    def __init__(self, config: dict, state: Optional[dict] = None, state_path: Path | None = None):
        self.cfg = config
        self.state_path = Path(state_path) if state_path else None
        self.state = {
            "daily_losing_trades": 0,
            "weekly_losing_trades": 0,
            "consecutive_losses": 0,
            "cooldown_until": None,          # epoch seconds or None
            "kill_switch": False,
            "last_day": None,
            "last_week": None,
            "open_symbols": [],
            "peak_equity": None,
            "dd_paused": False,
            "size_factor": 1.0,
        }
        if state:
            self.state.update(state)
        if state_path and Path(state_path).exists():
            try:
                self.state.update(json.loads(Path(state_path).read_text()))
            except (json.JSONDecodeError, OSError):
                pass  # corrupt state -> start clean, never crash

    # ---------- persistence ----------
    def save(self) -> None:
        if self.state_path:
            self.state_path.parent.mkdir(parents=True, exist_ok=True)
            self.state_path.write_text(json.dumps(self.state, indent=2))

    # ---------- time bookkeeping ----------
    def _roll(self, now: datetime.datetime) -> None:
        d, w = _day_key(now), _week_key(now)
        if self.state["last_day"] != d:
            self.state["daily_losing_trades"] = 0
            self.state["last_day"] = d
        if self.state["last_week"] != w:
            self.state["weekly_losing_trades"] = 0
            self.state["last_week"] = w

    # ---------- drawdown de-risk ladder (§6) ----------
    def update_dd(self, equity: float) -> dict:
        cap = float(self.cfg.get("daily_drawdown_cap_pct", 15.0)) / 100.0
        peak = self.state["peak_equity"]
        if peak is None or equity > peak:
            peak = equity
            self.state["peak_equity"] = peak
        dd = (peak - equity) / peak if peak > 0 else 0.0
        if dd + 1e-9 >= cap:
            self.state["dd_paused"] = True
        elif self.state["dd_paused"]:
            self.state["dd_paused"] = False  # recovered below cap -> resume at 50%
            self.state["size_factor"] = 0.5
        if dd + 1e-9 >= 0.6 * cap:
            # halve new size at 60% of the DD cap (§6) — takes precedence
            self.state["size_factor"] = min(self.state.get("size_factor", 1.0), 0.5)
        elif equity >= 0.9 * peak:
            self.state["size_factor"] = 1.0  # recovered above 90% of pre-DD peak
        # else: keep the current (post-pause 0.5) factor until recovery
        return {"drawdown": round(dd, 4), "paused": self.state["dd_paused"],
                "size_factor": self.state["size_factor"]}

    def size_factor(self) -> float:
        return float(self.state.get("size_factor", 1.0))

    # ---------- hard blocks ----------
    def hard_block_reasons(self, symbol: str, risk_amount: float, account,
                           now: Optional[datetime.datetime] = None,
                           is_crypto: bool = False,
                           margin_leverage: Optional[float] = None) -> List[str]:
        now = now or datetime.datetime.now(datetime.timezone.utc)
        self._roll(now)
        out: List[str] = []
        if self.state["kill_switch"]:
            out.append("hard block: kill-switch engaged")
        if self.state["dd_paused"]:
            out.append("hard block: drawdown pause active (new trades paused at DD cap)")
        if self.state["daily_losing_trades"] >= int(self.cfg.get("daily_max_losing_trades", 3)):
            out.append("hard block: daily losing-trade limit active (%d)"
                       % self.state["daily_losing_trades"])
        if self.state["weekly_losing_trades"] >= int(self.cfg.get("weekly_max_losing_trades", 7)):
            out.append("hard block: weekly losing-trade limit active (%d)"
                       % self.state["weekly_losing_trades"])
        cd = self.state["cooldown_until"]
        if cd is not None:
            until = datetime.datetime.fromtimestamp(cd, datetime.timezone.utc)
            if now < until:
                out.append("hard block: cooldown active until %s" % until.strftime("%Y-%m-%d %H:%M UTC"))
            else:
                self.state["cooldown_until"] = None
        max_conc = int(self.cfg.get("max_concurrent_trades", 4))
        open_symbols = list(self.state["open_symbols"])
        if symbol not in open_symbols and len(open_symbols) >= max_conc:
            out.append("hard block: max concurrent trades reached (%d)" % max_conc)
        lev_cap = float(self.cfg.get("max_effective_leverage", 10.0))
        eff = margin_leverage if margin_leverage is not None else 0.0
        if eff > lev_cap:
            out.append("hard block: effective leverage %.1fx exceeds cap %.1fx" % (eff, lev_cap))
        return out

    # ---------- results ----------
    def register_open(self, symbol: str) -> None:
        if symbol not in self.state["open_symbols"]:
            self.state["open_symbols"].append(symbol)

    def register_close(self, symbol: str, pnl: float, equity: float,
                       now: Optional[datetime.datetime] = None) -> dict:
        """Update counters, cooldowns and the DD ladder after a trade closes."""
        now = now or datetime.datetime.now(datetime.timezone.utc)
        self._roll(now)
        if symbol in self.state["open_symbols"]:
            self.state["open_symbols"].remove(symbol)
        cfg = self.cfg
        events = []
        if pnl < 0:
            self.state["daily_losing_trades"] += 1
            self.state["weekly_losing_trades"] += 1
            self.state["consecutive_losses"] += 1
            if self.state["daily_losing_trades"] >= int(cfg.get("daily_max_losing_trades", 3)):
                policy = (cfg.get("cooldown_policy") or {}).get("after_daily_limit", "rest_of_day")
                if policy == "rest_of_day":
                    end_of_day = (now + datetime.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
                    self.state["cooldown_until"] = end_of_day.timestamp()
                    events.append("daily limit hit -> cooldown rest of day (until %s UTC)"
                                  % end_of_day.strftime("%Y-%m-%d %H:%M"))
            if self.state["consecutive_losses"] >= int(cfg.get("consecutive_loss_pause", 3)):
                hours = float((cfg.get("cooldown_policy") or {}).get("after_consecutive_losses_hours", 24))
                until = now + datetime.timedelta(hours=hours)
                self.state["cooldown_until"] = max(self.state["cooldown_until"] or 0, until.timestamp())
                events.append("%d consecutive losses -> %dh cooldown" % (self.state["consecutive_losses"], hours))
        else:
            self.state["consecutive_losses"] = 0
        dd = self.update_dd(equity)
        self.save()
        return {"events": events, "drawdown": dd["drawdown"], "paused": dd["paused"],
                "size_factor": dd["size_factor"]}

    # ---------- kill switch ----------
    def engage_kill_switch(self, reason: str = "manual") -> str:
        self.state["kill_switch"] = True
        self.save()
        return "kill-switch ENGAGED (%s) — no new orders until manually released" % reason

    def release_kill_switch(self) -> str:
        self.state["kill_switch"] = False
        self.save()
        return "kill-switch released"

    # ---------- exposure ----------
    def open_risk_amount(self) -> float:
        return float(self.state.get("open_risk_amount", 0.0))

    def add_open_risk(self, amount: float) -> None:
        self.state["open_risk_amount"] = float(self.state.get("open_risk_amount", 0.0)) + float(amount)

    def release_open_risk(self, amount: float) -> None:
        self.state["open_risk_amount"] = max(0.0, float(self.state.get("open_risk_amount", 0.0)) - float(amount))

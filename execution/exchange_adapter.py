"""Crypto exchange adapters (§12): STUBBED for phase 2.

Binance/Bybit live adapters are intentionally not implemented. The funding
gate is already wired: crypto candidates must include funding costs (G5) and
turbo mode stays OFF by default (§3.14).
"""
from __future__ import annotations

from typing import List


class LiveNotImplemented(NotImplementedError):
    pass


class ExchangeAdapterStub:
    """Paper-only crypto adapter skeleton with funding-rate gate ready."""

    def __init__(self, symbol: str, paper: bool = True, turbo_enabled: bool = False):
        if not paper:
            raise LiveNotImplemented(
                "live crypto adapters ship in phase 2 (§1.5); paper only for now")
        self.symbol = symbol
        self.paper = paper
        self.turbo_enabled = turbo_enabled

    def funding_cost(self, notional: float, funding_rate_per_8h: float,
                     hold_hours: float) -> float:
        """Mandatory perp funding cost — included in G5 cost feasibility."""
        periods = max(hold_hours, 0.0) / 8.0
        return notional * funding_rate_per_8h * periods

    def turbo_gate(self, margin_leverage: float, hold_minutes: int) -> dict:
        """1-min high-leverage scalp gate: extra gates when turbo is on."""
        blocked_reasons = []
        if not self.turbo_enabled:
            blocked_reasons.append("turbo mode disabled by default (§3.14)")
        if margin_leverage >= 50:
            blocked_reasons.append("margin leverage %.0fx above turbo limit 50x" % margin_leverage)
        if hold_minutes < 1:
            blocked_reasons.append("hold below 1 minute not allowed")
        return {"allowed": not blocked_reasons, "reasons": blocked_reasons}

    def place_order(self, side: str, notional: float, entry: float,
                    sl: float, tp: float) -> dict:
        """Paper simulation only. Live raises LiveNotImplemented."""
        if not self.paper:
            raise LiveNotImplemented("live crypto trading is phase 2")
        fill = entry * (1 + 0.0001) if side == "long" else entry * (1 - 0.0001)
        return {"ok": True, "paper": True, "symbol": self.symbol, "side": side,
                "notional": notional, "entry": fill, "sl": sl, "tp": tp}

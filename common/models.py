"""Shared data models for the chart-surgeon trading skill (stdlib only)."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional


@dataclass
class Candle:
    ts: float          # unix seconds or bar index as float
    open: float
    high: float
    low: float
    close: float
    volume: float = 0.0

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Zone:
    """A tradeable zone marked by chart surgery (supply/demand/OB/FVG/SR/liquidity)."""
    kind: str          # demand | supply | OB_bull | OB_bear | FVG_bull | FVG_bear | SR | liquidity
    tf: str            # W1 D1 H4 H1 M15 M5 M1
    top: float
    bottom: float
    prob: float        # historical hit probability 0..1
    note: str = ""

    def midpoint(self) -> float:
        return (self.top + self.bottom) / 2.0

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class StrategyVote:
    strategy: str
    direction: Optional[str]   # 'long' | 'short' | None (no opinion)
    confidence: float          # 0..1
    reasons: List[str] = field(default_factory=list)


@dataclass
class Costs:
    """Full cost model: spread, commission, swap, slippage, funding (crypto)."""
    spread: float = 0.0
    commission: float = 0.0
    swap: float = 0.0
    slippage: float = 0.0
    funding: float = 0.0

    def total(self) -> float:
        return self.spread + self.commission + self.swap + self.slippage + self.funding

    def breakdown(self) -> dict:
        d = asdict(self)
        d["total"] = self.total()
        return d


@dataclass
class GateResult:
    gate_id: str
    name: str
    passed: bool
    score: int          # 0 or 1
    reason: str

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Decision:
    """Engine output: PASS / WAIT / BLOCK with per-gate scores and reasons."""
    status: str                      # PASS | WAIT | BLOCK
    symbol: str
    direction: str
    gates: List[GateResult] = field(default_factory=list)
    hard_blocks: List[str] = field(default_factory=list)
    reasons: List[str] = field(default_factory=list)
    meta: Dict = field(default_factory=dict)

    def passed_count(self) -> int:
        return sum(1 for g in self.gates if g.passed)

    def to_dict(self) -> dict:
        return {
            "status": self.status,
            "symbol": self.symbol,
            "direction": self.direction,
            "passed_gates": self.passed_count(),
            "total_gates": len(self.gates),
            "gates": [g.to_dict() for g in self.gates],
            "hard_blocks": list(self.hard_blocks),
            "reasons": list(self.reasons),
            "meta": dict(self.meta),
        }


@dataclass
class SourceRecord:
    """An external signal source; usable only after G12 own-backtest validation."""
    id: str
    type: str            # telegram | youtube | instagram | x | web
    name: str
    g12_score: float = 0.0    # 0..1 from OWN backtest of that source's history
    history_n: int = 0
    live_track: Dict = field(default_factory=dict)   # rolling live outcomes

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Trade:
    id: str
    symbol: str
    side: str            # long | short
    entry: float
    sl: float
    tp: float
    notional: float
    layer: int = 1
    status: str = "open"         # open | closed | rejected | partially_filled
    exit_price: float = 0.0
    pnl: float = 0.0
    mfe: float = 0.0             # max favorable excursion ($)
    mae: float = 0.0             # max adverse excursion ($)
    opened_ts: float = 0.0
    closed_ts: float = 0.0
    close_reason: str = ""
    gate_summary: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Account:
    balance: float
    equity: float = 0.0
    currency: str = "USD"
    broker_leverage: int = 100       # what the broker offers (1:100)
    effective_leverage_cap: float = 10.0   # skill cap (§3.12)
    broker_min_notional: float = 1.40
    min_balance: float = 1.0
    mode: str = "paper"              # paper | live
    margin_mode: str = "hedging"     # hedging | netting

    def __post_init__(self):
        if self.equity <= 0:
            self.equity = self.balance

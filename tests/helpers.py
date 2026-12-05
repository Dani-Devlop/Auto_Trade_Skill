"""Shared fixture builders for tests (offline, deterministic).

Example A fixture is the single source of truth behind README/docs numbers:
- $5 account, risk 1%/trade = $0.05, broker min notional $1.40, eff leverage 10x
- round-trip cost model 0.4% of notional (spread 0.2% + slippage 0.2%)
- gate scores 9, 9, 8, 8 of 11; consensus 2; all PASS
- ranking by EV/$ risked: S1 > S2 > S3 > S4 (S4 dropped: notional 1.25 < 1.40)
"""
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401

from models import Account, Candle  # noqa: E402
from costs import estimate_costs  # noqa: E402

COST_FRAC = 0.004  # round-trip cost fraction of notional (Example A/B world)


def fixture_costs(notional: float, frac: float = COST_FRAC) -> dict:
    c = estimate_costs(notional, spread_frac=frac / 2.0, slippage_frac=frac / 2.0)
    return c.breakdown()


def bias_up() -> dict:
    return {"W1": "up", "D1": "up", "H4": "up", "H1": "up", "M15": "up", "M5": "up"}


def votes(direction="long", names=("zone-retest", "trend-pullback")) -> list:
    return [{"strategy": n, "direction": direction, "confidence": 0.7,
             "reasons": ["fixture"]} for n in names]


def make_candidate(symbol="S1", direction="long", entry=100.0, stop=99.5,
                   target=102.5, hit_prob=0.7, zone_tf="H1", trigger_tf="M5",
                   zone_kind="demand", evidence=("displacement", "fvg"),
                   strategy_votes=None, bias=None, risk_amount=0.05,
                   session_quality=0.4, sentiment_score=0.4, news_blocked=False,
                   layers=None, margin_leverage=None, account=None,
                   open_symbols=(), correlated_symbols=(), open_risk_amount=0.0):
    """Build a gate-engine candidate dict with Example-A-style evidence.
    Costs are derived from the notional the engine will compute for the
    top layer's stop fraction at the given risk amount."""
    stop_frac = abs(entry - stop) / abs(entry)
    notional = risk_amount / stop_frac if stop_frac else 0.0
    cand = {
        "symbol": symbol,
        "direction": direction,
        "entry": entry,
        "stop": stop,
        "target": target,
        "hit_prob": hit_prob,
        "rr": abs(target - entry) / max(abs(entry - stop), 1e-12),
        "zone_tf": zone_tf,
        "trigger_tf": trigger_tf,
        "zones": [{"kind": zone_kind, "tf": zone_tf, "top": entry + stop_frac * entry,
                   "bottom": entry - stop_frac * entry, "prob": hit_prob}],
        "confluence_evidence": list(evidence),
        "strategy_votes": strategy_votes if strategy_votes is not None else votes(direction),
        "bias_by_tf": bias if bias is not None else bias_up(),
        "external": False,
        "source": None,
        "costs": fixture_costs(notional),
        "layers": layers,
    }
    extra = {"session_quality": session_quality, "sentiment_score": sentiment_score,
             "news_blocked": news_blocked, "open_symbols": list(open_symbols),
             "open_risk_amount": open_risk_amount,
             "correlated_symbols": list(correlated_symbols), "risk_amount": risk_amount,
             "free_margin": (account.equity if account else 5.0)}
    if margin_leverage:
        extra["margin_leverage"] = margin_leverage
    return cand, extra


def example_a_account() -> Account:
    return Account(balance=5.0, equity=5.0, broker_min_notional=1.40,
                   effective_leverage_cap=10.0, margin_mode="hedging")


def example_a_symbols():
    """The four Example A candidates (+ per-layer specs for S1)."""
    s1_layers = [
        {"prob": 0.70, "stop_frac": 0.005, "entry": 100.0, "rr": 5.0},
        {"prob": 0.60, "stop_frac": 0.006, "entry": 100.2, "rr": 5.0},
        {"prob": 0.55, "stop_frac": 0.007, "entry": 100.4, "rr": 5.0},
    ]
    c1, e1 = make_candidate("S1", hit_prob=0.70, entry=100.0, stop=99.5, target=102.5,
                            layers=s1_layers)
    c1["rank_ev"], c1["rank_risk"] = 0.12, 0.05  # EV after costs at top-layer stop
    c2, e2 = make_candidate("S2", hit_prob=0.55, entry=200.0, stop=198.6, target=207.0,
                            evidence=("liquidity_sweep",))
    c2["rank_ev"], c2["rank_risk"] = 0.0864286, 0.05
    c3, e3 = make_candidate("S3", hit_prob=0.50, entry=300.0, stop=297.6, target=312.0,
                            zone_kind="SR", evidence=())
    c3["rank_ev"], c3["rank_risk"] = 0.0775, 0.05
    c4, e4 = make_candidate("S4", hit_prob=0.42, entry=400.0, stop=384.0, target=480.0,
                            zone_kind="OB_bull", evidence=("displacement",))
    c4["rank_ev"], c4["rank_risk"] = 0.071, 0.05
    return [(c1, e1), (c2, e2), (c3, e3), (c4, e4)]


def sine_candles(n: int, amplitude: float = 10.0, period: float = 80.0,
                 base: float = 100.0, noise: float = 0.0, seed: int = 11,
                 start: float = 0.0) -> list:
    """Deterministic synthetic candles around a sine wave."""
    import math
    import random
    rng = random.Random(seed)
    out = []
    prev_close = base
    for i in range(n):
        mid = base + amplitude * math.sin(2 * math.pi * (i + start) / period)
        o = prev_close
        close = mid + (rng.uniform(-noise, noise) if noise else 0.0)
        high = max(o, close) + abs(rng.uniform(0, noise)) if noise else max(o, close) + 0.05
        low = min(o, close) - abs(rng.uniform(0, noise)) if noise else min(o, close) - 0.05
        out.append(Candle(ts=float(i), open=o, high=high, low=low, close=close, volume=1.0))
        prev_close = close
    return out

"""Cost model: spread + commission + swap + slippage (+ funding for crypto).

Doctrine §1.3: costs everywhere. G5 requires expected profit AFTER costs to
exceed 2x total costs, so this module is the single source of truth for cost
estimation across gate-engine, money-manager, backtest-engine and execution.
"""
from __future__ import annotations

from models import Costs


def estimate_costs(notional: float,
                   spread_frac: float = 0.0002,
                   commission_frac: float = 0.0,
                   swap_frac_per_8h: float = 0.0,
                   slippage_frac: float = 0.0001,
                   funding_rate_per_8h: float = 0.0,
                   hold_hours: float = 4.0,
                   is_crypto: bool = False) -> Costs:
    """Round-trip cost estimate in account currency.

    spread_frac / commission_frac / slippage_frac are fractions of notional
    for the full round trip. Swap and funding accrue per 8h funding period on
    notional (crypto funding is mandatory; forex swap approximated).
    """
    spread = notional * spread_frac
    commission = notional * commission_frac
    slippage = notional * slippage_frac
    periods = max(hold_hours, 0.0) / 8.0
    swap = notional * swap_frac_per_8h * periods
    funding = notional * funding_rate_per_8h * periods if is_crypto else 0.0
    return Costs(spread=round(spread, 6), commission=round(commission, 6),
                 swap=round(swap, 6), slippage=round(slippage, 6),
                 funding=round(funding, 6))


def expected_value(hit_prob: float, risk_amount: float, rr: float, costs_total: float) -> dict:
    """EV after costs in account currency + the G5 feasibility verdict.

    EV = p * (rr * risk) - (1 - p) * risk - costs
    G5 passes when EV_after_costs > 2 * costs  (§1.3 / §5-G5).
    """
    if risk_amount <= 0:
        return {"ev": 0.0, "ev_before_costs": 0.0, "costs": costs_total,
                "feasible": False, "reason": "non-positive risk amount"}
    win = rr * risk_amount
    ev_before = hit_prob * win - (1 - hit_prob) * risk_amount
    ev_after = ev_before - costs_total
    feasible = ev_after > 2 * costs_total
    return {
        "ev": round(ev_after, 6),
        "ev_before_costs": round(ev_before, 6),
        "costs": round(costs_total, 6),
        "feasible": bool(feasible),
        "reason": ("EV after costs (%.4f) > 2x costs (%.4f)" % (ev_after, 2 * costs_total))
                  if feasible else
                  ("EV after costs (%.4f) <= 2x costs (%.4f) -> cost-infeasible" % (ev_after, 2 * costs_total)),
    }

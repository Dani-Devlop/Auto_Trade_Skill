"""Money Manager (§6): priority-based, layered, multi-symbol allocation.

- Rank PASS candidates by cost-adjusted EV per $ risked.
- Best symbol may take 2-3 layered entries; others 1; min 2 layers when
  capital allows; each layer an independent bracket order (own SL+TP).
- Layer share policy v1 (docs/decisions.md AD-010): 3 zones -> [40,35,25],
  2 zones -> [55,45], 1 zone -> [100]; largest share at the highest-probability
  zone.
- Sizing: fixed-fractional base (user risk %) x half-Kelly scaler clamped to
  [0.5, 2.0] and always capped by the user risk lock.
- Tiny accounts: prefer fewer feasible orders over many infeasible ones; a
  layer below broker min notional is dropped (Example A symbol#4).
"""
from __future__ import annotations

from typing import List, Optional

from costs import expected_value


def half_kelly_scaler(hit_prob: float, rr: float, base_pct: float = 1.0,
                      lo: float = 0.5, hi: float = 2.0) -> float:
    """Half-Kelly edge expressed as a MULTIPLE of the fixed-fractional base.

    half-Kelly >= 2x base -> hi (edge strong); <= 0.5x base -> lo (edge thin);
    linear in between. The AI never scales ABOVE the user's risk lock (§16),
    so plan_symbol applies min(scaler, 1.0) — the scaler can only size DOWN.
    """
    if rr <= 0 or not (0 < hit_prob < 1) or base_pct <= 0:
        return 1.0
    kelly = max(0.0, (hit_prob * (rr + 1) - 1) / rr)
    half = kelly / 2.0
    floor = 0.5 * base_pct / 100.0
    ceil = 2.0 * base_pct / 100.0
    if half >= ceil:
        return hi
    if half <= floor:
        return lo
    t = (half - floor) / (ceil - floor)
    return lo + t * (hi - lo)


def layer_shares(n_layers: int) -> List[float]:
    """Layer share policy v1 (percent of the symbol's risk budget)."""
    if n_layers >= 3:
        shares = [40.0, 35.0, 25.0]
    elif n_layers == 2:
        shares = [55.0, 45.0]
    else:
        shares = [100.0]
    total = sum(shares)
    return [100.0 * s / total for s in shares]


def rank_candidates(candidates: List[dict]) -> List[dict]:
    """Sort PASS candidates by EV after costs per $ risked (descending)."""
    def key(c: dict):
        ev = float(c.get("rank_ev") or 0.0)
        risk = float(c.get("rank_risk") or 0.0) or 1e-9
        return ev / risk
    return sorted(candidates, key=key, reverse=True)


class MoneyManager:
    def __init__(self, config: dict):
        self.cfg = config

    def base_risk_amount(self, account, risk_manager=None) -> float:
        pct = float(self.cfg.get("risk_per_trade_pct", 1.0))
        factor = risk_manager.size_factor() if risk_manager is not None else 1.0
        return account.equity * pct / 100.0 * factor

    def plan_symbol(self, candidate: dict, account, share_of_budget: float = 1.0,
                    cost_fn=None, risk_manager=None) -> dict:
        """Build the layered bracket plan for one symbol.
        candidate['layers'] = [{'prob','stop_frac','entry','rr'?}, ...] ordered
        best-probability first; falls back to a single synthetic layer."""
        layers_in = candidate.get("layers") or [dict(
            prob=candidate.get("hit_prob", 0.5),
            stop_frac=abs(candidate["entry"] - candidate["stop"]) / abs(candidate["entry"] or 1.0),
            entry=candidate["entry"], rr=candidate.get("rr", 3.0))]
        direction = candidate["direction"]
        # hybrid sizing: fixed-fractional base x half-Kelly scaler, but the
        # user's risk lock always caps upward scaling (§16 -> never above base)
        base_pct = float(self.cfg.get("risk_per_trade_pct", 1.0))
        top = layers_in[0]
        scaler = half_kelly_scaler(float(top.get("prob", candidate.get("hit_prob", 0.5))),
                                   float(top.get("rr", candidate.get("rr", 3.0))),
                                   base_pct=base_pct)
        kelly_factor = min(scaler, 1.0)
        plans, dropped_layers = [], []
        free_margin = account.equity  # caller tracks consumed margin across symbols
        for share, layer in zip(layer_shares(len(layers_in)), layers_in):
            prob = float(layer.get("prob", candidate.get("hit_prob", 0.5)))
            rr = float(layer.get("rr", candidate.get("rr", 3.0)))
            entry = float(layer.get("entry", candidate["entry"]))
            stop_frac = float(layer.get("stop_frac") or abs(entry - candidate["stop"]) / abs(entry) or 0.01)
            risk_budget = (self.base_risk_amount(account, risk_manager)
                           * kelly_factor * (share / 100.0) * share_of_budget)
            notional = risk_budget / stop_frac if stop_frac > 0 else 0.0
            margin = notional / float(self.cfg.get("max_effective_leverage", 10.0))
            sl = entry * (1 - stop_frac) if direction == "long" else entry * (1 + stop_frac)
            tp = entry + rr * abs(entry - sl) if direction == "long" else entry - rr * abs(entry - sl)
            costs = (cost_fn(notional) if cost_fn else candidate.get("costs")) or {"total": 0.0}
            if isinstance(costs, dict):
                costs_total = float(costs.get("total", 0.0))
            else:
                costs_total = float(costs.total())
            ev = expected_value(prob, risk_budget, rr, costs_total)
            reasons = []
            if notional < account.broker_min_notional:
                reasons.append("notional $%.4f below broker min $%.2f" % (notional, account.broker_min_notional))
            if margin > free_margin:
                reasons.append("margin $%.4f exceeds free margin $%.4f" % (margin, free_margin))
            if not ev["feasible"]:
                reasons.append(ev["reason"])
            layer_plan = {"share_pct": round(share, 2), "prob": prob, "rr": rr, "entry": entry,
                          "sl": round(sl, 6), "tp": round(tp, 6), "stop_frac": stop_frac,
                          "risk_amount": round(risk_budget, 6), "notional": round(notional, 6),
                          "margin": round(margin, 6), "ev_after_costs": ev["ev"],
                          "costs": costs_total}
            if reasons:
                dropped_layers.append({"layer": layer_plan, "reasons": reasons})
            else:
                plans.append(layer_plan)
                free_margin -= margin
        return {"symbol": candidate["symbol"], "direction": direction, "layers": plans,
                "dropped_layers": dropped_layers,
                "total_margin": round(sum(l["margin"] for l in plans), 6),
                "total_risk": round(sum(l["risk_amount"] for l in plans), 6),
                "total_ev": round(sum(l["ev_after_costs"] for l in plans), 6)}

    def allocate(self, candidates: List[dict], account, risk_manager=None,
                 cost_fn=None, now=None) -> dict:
        """Full §6 allocation across ranked PASS candidates."""
        ranked = rank_candidates(candidates)
        plans, dropped = [], []
        margin_used = 0.0
        for i, cand in enumerate(ranked):
            layers_in = cand.get("layers") or []
            cand = dict(cand)
            if i == 0 and len(layers_in) >= 2:
                # best symbol: 2-3 layered entries, min 2 when capital allows (§6)
                n_take = min(int(self.cfg.get("max_layers_best_symbol", 3)), len(layers_in))
                cand["layers"] = layers_in[:max(n_take, 2)]
            else:
                cand["layers"] = layers_in[:1]
            plan = self.plan_symbol(cand, account, cost_fn=cost_fn,
                                    risk_manager=risk_manager)
            plan["rank"] = i + 1
            plan["ev_per_dollar_risked"] = round(
                plan["total_ev"] / plan["total_risk"], 4) if plan["total_risk"] > 0 else 0.0
            if not plan["layers"]:
                dropped.append({"symbol": cand["symbol"], "reason": "; ".join(
                    r for dl in plan["dropped_layers"] for r in dl["reasons"]) or "no feasible layers"})
                continue
            if margin_used + plan["total_margin"] > account.equity:
                dropped.append({"symbol": cand["symbol"], "reason": "insufficient free margin for plan"})
                continue
            margin_used += plan["total_margin"]
            plans.append(plan)
        # concurrent-trade accounting: layered brackets on one symbol = 1 trade (AD-005)
        max_conc = int(self.cfg.get("max_concurrent_trades", 4))
        if len(plans) > max_conc:
            for p in plans[max_conc:]:
                dropped.append({"symbol": p["symbol"], "reason": "max concurrent trades (%d)" % max_conc})
            plans = plans[:max_conc]
        return {"plans": plans, "dropped": dropped, "margin_used": round(margin_used, 6),
                "concurrent_trades": len(plans), "ranked_symbols": [c["symbol"] for c in ranked]}

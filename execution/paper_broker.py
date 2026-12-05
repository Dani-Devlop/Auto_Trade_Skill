"""Paper Broker (§12, default execution): zero dependencies, hedging AND
netting accounting, per-layer bracket orders, partial fills, rejections,
margin checks. Live orders NEVER happen here without typed user approval.

Netting model (simplified for paper): per symbol keep net notional (sign =
direction) and the weighted-average entry of the current net; opposite-side
orders reduce the net; a full flip adopts the new side's average entry.
"""
from __future__ import annotations

import itertools
from typing import Dict, List, Optional

from models import Account, Trade


class MarginError(Exception):
    pass


class PaperBroker:
    def __init__(self, account: Account, slippage_frac: float = 0.0001,
                 min_notional: float | None = None):
        self.account = account
        self.leverage = account.effective_leverage_cap
        self.min_notional = account.broker_min_notional if min_notional is None else min_notional
        self.slippage_frac = slippage_frac
        self.mode = account.margin_mode  # "hedging" | "netting"
        self.orders: Dict[str, Trade] = {}
        self._ids = itertools.count(1)
        self.balance = account.balance
        self._netting: Dict[str, dict] = {}

    # ---------- margin ----------
    def margin_used(self) -> float:
        if self.mode == "netting":
            return sum(abs(p["notional"]) for p in self._netting.values()) / self.leverage
        return sum(o.notional for o in self.orders.values()
                   if o.status in ("open", "partially_filled")) / self.leverage

    def free_margin(self) -> float:
        return self.equity() - self.margin_used()

    def equity(self, marks: Optional[Dict[str, float]] = None) -> float:
        unreal = 0.0
        marks = marks or {}
        if self.mode == "netting":
            for sym, p in self._netting.items():
                if sym in marks and p["notional"] != 0:
                    direction = 1 if p["notional"] > 0 else -1
                    unreal += direction * (marks[sym] - p["avg_entry"]) * abs(p["notional"]) / p["avg_entry"]
        else:
            for o in self.orders.values():
                if o.status in ("open", "partially_filled") and o.symbol in marks:
                    direction = 1 if o.side == "long" else -1
                    unreal += direction * (marks[o.symbol] - o.entry) * o.notional / o.entry
        return self.balance + unreal

    # ---------- order entry ----------
    def place_bracket(self, symbol: str, side: str, layers: List[dict],
                      meta: str = "", fill_fracs: Optional[List[float]] = None) -> List[Trade]:
        """layers: [{entry, sl, tp, notional}] — one independent bracket per layer.
        Rejects orders below broker min notional; raises MarginError when the
        whole bracket does not fit free margin."""
        if side not in ("long", "short"):
            raise ValueError("side must be long|short")
        rejected = []
        feasible = []
        for i, layer in enumerate(layers):
            notional = float(layer["notional"])
            if notional < self.min_notional:
                rejected.append({"layer": i, "reason": "notional %.4f below broker min %.2f"
                                                       % (notional, self.min_notional)})
                continue
            feasible.append((i, layer))
        planned_margin = sum(l["notional"] / self.leverage for _, l in feasible)
        if planned_margin > self.free_margin() + 1e-12:
            raise MarginError("bracket margin %.4f exceeds free margin %.4f"
                              % (planned_margin, self.free_margin()))
        created: List[Trade] = []
        filled_notional, filled_value = 0.0, 0.0
        for i, layer in enumerate(layers):
            notional = float(layer["notional"])
            if notional < self.min_notional:
                # record the rejection explicitly — never silently drop (§12)
                trade = Trade(id="PB-%04d" % next(self._ids), symbol=symbol, side=side,
                              entry=float(layer["entry"]), sl=layer["sl"], tp=layer["tp"],
                              notional=notional, layer=i + 1, status="rejected",
                              opened_ts=0.0, gate_summary=meta,
                              close_reason="rejected: notional %.4f below broker min %.2f"
                                           % (notional, self.min_notional))
                self.orders[trade.id] = trade
                created.append(trade)
                continue
            slip = layer["entry"] * self.slippage_frac
            fill = layer["entry"] + slip if side == "long" else layer["entry"] - slip
            fill_frac = 1.0 if fill_fracs is None else float(fill_fracs[i])
            if fill_frac >= 1.0:
                status = "open"
            elif fill_frac > 0:
                status = "partially_filled"
            else:
                status = "rejected"
            eff_notional = notional * fill_frac
            trade = Trade(id="PB-%04d" % next(self._ids), symbol=symbol, side=side,
                          entry=round(fill, 6), sl=layer["sl"], tp=layer["tp"],
                          notional=round(eff_notional, 6), layer=i + 1, status=status,
                          opened_ts=0.0, gate_summary=meta)
            if status == "rejected":
                trade.close_reason = "rejected: zero fill"
            self.orders[trade.id] = trade
            created.append(trade)
            if status != "rejected":
                filled_notional += eff_notional
                filled_value += eff_notional * fill
        if filled_notional > 0 and self.mode == "netting":
            avg_entry = filled_value / filled_notional
            self._apply_netting(symbol, side, filled_notional, avg_entry)
        return created

    # ---------- netting bookkeeping ----------
    def _apply_netting(self, symbol: str, side: str, notional: float, entry: float) -> None:
        signed = notional if side == "long" else -notional
        pos = self._netting.setdefault(symbol, {"notional": 0.0, "avg_entry": entry})
        if pos["notional"] == 0:
            pos["notional"], pos["avg_entry"] = signed, entry
        elif (pos["notional"] > 0) == (signed > 0):  # same direction: weighted average
            total = pos["notional"] + signed
            pos["avg_entry"] = (pos["avg_entry"] * abs(pos["notional"]) + entry * abs(signed)) / abs(total)
            pos["notional"] = total
        else:  # opposite direction: reduce net (full flip adopts the new avg entry)
            pos["notional"] += signed
            if abs(pos["notional"]) < 1e-12:
                self._netting.pop(symbol, None)

    # ---------- lifecycle ----------
    def on_bar(self, symbol: str, high: float, low: float, ts: float = 0.0) -> List[Trade]:
        """Bar-level SL/TP check: SL wins intrabar ties (conservative)."""
        closed: List[Trade] = []
        for o in list(self.orders.values()):
            if o.symbol != symbol or o.status not in ("open", "partially_filled"):
                continue
            direction = 1 if o.side == "long" else -1
            favorable = (high - o.entry) * direction * o.notional / o.entry
            adverse = (low - o.entry) * direction * o.notional / o.entry
            o.mfe = max(o.mfe, favorable, adverse if direction < 0 else o.mfe)
            o.mae = min(o.mae, adverse, favorable if direction < 0 else o.mae)
            hit_sl = low <= o.sl if o.side == "long" else high >= o.sl
            hit_tp = high >= o.tp if o.side == "long" else low <= o.tp
            if hit_sl:
                exit_price, reason = o.sl, "stop-loss"      # conservative tie-break
            elif hit_tp:
                exit_price, reason = o.tp, "take-profit"
            else:
                continue
            pnl = direction * (exit_price - o.entry) * o.notional / o.entry
            self._settle(o, pnl, exit_price, reason, ts)
            closed.append(o)
        return closed

    def on_price(self, symbol: str, price: float, ts: float = 0.0) -> List[Trade]:
        """Check SL/TP for every open order of symbol at one price mark,
        track MFE/MAE, close hits, settle balance."""
        closed: List[Trade] = []
        for o in list(self.orders.values()):
            if o.symbol != symbol or o.status not in ("open", "partially_filled"):
                continue
            direction = 1 if o.side == "long" else -1
            favorable = (price - o.entry) * direction * o.notional / o.entry
            o.mfe = max(o.mfe, favorable)
            o.mae = min(o.mae, favorable)
            hit_sl = price <= o.sl if o.side == "long" else price >= o.sl
            hit_tp = price >= o.tp if o.side == "long" else price <= o.tp
            if hit_sl:
                exit_price, reason = o.sl, "stop-loss"      # conservative tie-break
            elif hit_tp:
                exit_price, reason = o.tp, "take-profit"
            else:
                continue
            pnl = direction * (exit_price - o.entry) * o.notional / o.entry
            self._settle(o, pnl, exit_price, reason, ts)
            closed.append(o)
        return closed

    def close_market(self, order_id: str, price: float, ts: float = 0.0) -> Trade:
        o = self.orders[order_id]
        direction = 1 if o.side == "long" else -1
        pnl = direction * (price - o.entry) * o.notional / o.entry
        self._settle(o, pnl, price, "manual close", ts)
        return o

    def _settle(self, o: Trade, pnl: float, exit_price: float, reason: str, ts: float) -> None:
        exit_cost = o.notional * self.slippage_frac
        o.pnl = round(pnl - exit_cost, 6)
        o.exit_price = exit_price
        o.status = "closed"
        o.closed_ts = ts
        o.close_reason = reason
        self.balance += o.pnl
        if self.mode == "netting":
            signed = o.notional if o.side == "long" else -o.notional
            pos = self._netting.get(o.symbol)
            if pos:
                pos["notional"] = pos["notional"] - signed
                if abs(pos["notional"]) < 1e-12:
                    self._netting.pop(o.symbol, None)

    def retry_unfilled(self, new_fill_fracs: Optional[dict] = None) -> List[Trade]:
        """Safe retry of partially-filled/rejected orders (§12): explicit, logged."""
        retried = []
        for o in self.orders.values():
            if o.status in ("partially_filled", "rejected"):
                frac = (new_fill_fracs or {}).get(o.id, 1.0)
                o.status = "open" if frac >= 1.0 else "partially_filled"
                o.close_reason = "retried fill %.2f" % frac
                retried.append(o)
        return retried

    def open_trades(self) -> List[Trade]:
        return [o for o in self.orders.values() if o.status in ("open", "partially_filled")]

    def symbols_with_positions(self) -> List[str]:
        return sorted({o.symbol for o in self.open_trades()})

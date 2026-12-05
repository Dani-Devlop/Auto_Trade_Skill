"""Backtest Engine (§10): event-driven, full cost model, walk-forward
optimization, Monte Carlo equity paths, anti-overfit battery, per-rule
report card. Stdlib only; streaming per-bar loop keeps memory O(1) per
trade, so million-trade runs are batch-capable.
"""
from __future__ import annotations

import math
import random
from typing import Callable, Dict, List, Optional

from models import Candle


class Rule:
    """A testable rule candidate: params + signal(i, candles) -> dict|None.
    signal returns {"side": "long"|"short", "sl_frac": x, "tp_frac": y} when a
    trade should open at the NEXT bar's open; None otherwise."""

    name = "rule"

    def __init__(self, params: Optional[dict] = None):
        self.params = dict(params or {})

    def signal(self, i: int, candles: List[Candle]) -> Optional[dict]:
        raise NotImplementedError


class BandReversionRule(Rule):
    """Mean-reversion: trade against stretch from the N-bar mean (sine-friendly)."""

    name = "band-reversion"

    def signal(self, i: int, candles: List[Candle]) -> Optional[dict]:
        n = int(self.params.get("lookback", 20))
        band = float(self.params.get("band", 0.98))
        if i < n:
            return None
        window = [c.close for c in candles[i - n:i]]
        mean = sum(window) / n
        price = candles[i].close
        sl = self.params.get("sl_frac", 0.02)
        tp = self.params.get("tp_frac", 0.02)
        if price < mean * band:
            return {"side": "long", "sl_frac": sl, "tp_frac": tp}
        if price > mean * (2 - band):
            return {"side": "short", "sl_frac": sl, "tp_frac": tp}
        return None


class TrendPullbackRule(Rule):
    """EMA-trend pullback: with-the-trend entries after retracement."""

    name = "trend-pullback"

    def _ema(self, values: List[float], period: int) -> List[float]:
        k = 2 / (period + 1)
        out, e = [], values[0]
        for v in values:
            e = v * k + e * (1 - k)
            out.append(e)
        return out

    def signal(self, i: int, candles: List[Candle]) -> Optional[dict]:
        period = int(self.params.get("ema", 20))
        depth = float(self.params.get("pullback", 0.5))
        if i < period + 2:
            return None
        closes = [c.close for c in candles[:i + 1]]
        ema = self._ema(closes, period)[-1]
        price = candles[i].close
        sl = self.params.get("sl_frac", 0.015)
        tp = self.params.get("tp_frac", 0.03)
        if price > ema * (1 - depth * 0.01) and closes[i] > closes[i - period]:
            return {"side": "long", "sl_frac": sl, "tp_frac": tp}
        if price < ema * (1 + depth * 0.01) and closes[i] < closes[i - period]:
            return {"side": "short", "sl_frac": sl, "tp_frac": tp}
        return None


class BacktestResult(dict):
    pass


class BacktestEngine:
    """Event-driven bar loop; fills at next open; SL checked before TP
    (conservative); costs charged per round trip on notional."""

    def __init__(self, risk_frac: float = 0.01, initial_balance: float = 10000.0):
        self.risk_frac = risk_frac
        self.initial_balance = initial_balance

    def run(self, rule: Rule, candles: List[Candle], cost_frac: float = 0.0004) -> BacktestResult:
        balance = self.initial_balance
        equity_curve: List[float] = [balance]
        trades: List[dict] = []
        open_pos: Optional[dict] = None
        for i in range(1, len(candles) - 1):
            if open_pos is None:
                sig = rule.signal(i, candles[:i + 1])
                if sig:
                    entry = candles[i + 1].open
                    sl = entry * (1 - sig["sl_frac"]) if sig["side"] == "long" else entry * (1 + sig["sl_frac"])
                    tp = entry * (1 + sig["tp_frac"]) if sig["side"] == "long" else entry * (1 - sig["tp_frac"])
                    open_pos = {"side": sig["side"], "entry": entry, "sl": sl, "tp": tp,
                                "open_i": i + 1, "mfe": 0.0, "mae": 0.0}
                continue
            c = candles[i]
            direction = 1 if open_pos["side"] == "long" else -1
            favorable = (c.high - open_pos["entry"]) * direction / open_pos["entry"]
            adverse = (c.low - open_pos["entry"]) * direction / open_pos["entry"]
            open_pos["mfe"] = max(open_pos["mfe"], favorable)
            open_pos["mae"] = min(open_pos["mae"], adverse)
            hit_sl = (c.low <= open_pos["sl"]) if open_pos["side"] == "long" else (c.high >= open_pos["sl"])
            hit_tp = (c.high >= open_pos["tp"]) if open_pos["side"] == "long" else (c.low <= open_pos["tp"])
            exit_price = None
            if hit_sl:                      # conservative: SL wins ties
                exit_price = open_pos["sl"]
            elif hit_tp:
                exit_price = open_pos["tp"]
            if exit_price is not None:
                ret = direction * (exit_price - open_pos["entry"]) / open_pos["entry"] - cost_frac
                risk_ret = abs(open_pos["entry"] - open_pos["sl"]) / open_pos["entry"]
                pnl = balance * self.risk_frac * ret / risk_ret
                balance += pnl
                trades.append({"side": open_pos["side"], "ret": ret, "pnl": pnl,
                               "mfe": round(open_pos["mfe"], 6), "mae": round(open_pos["mae"], 6),
                               "bars": i - open_pos["open_i"]})
                equity_curve.append(balance)
                open_pos = None
        metrics = self.metrics(trades, equity_curve)
        return BacktestResult(trades=trades, equity=equity_curve, balance=balance, **metrics)

    # ---------- metrics ----------
    def metrics(self, trades: List[dict], equity_curve: List[float]) -> dict:
        n = len(trades)
        if n == 0:
            return {"n_trades": 0, "win_rate": 0.0, "profit_factor": 0.0, "expectancy": 0.0,
                    "max_dd_pct": 0.0, "sharpe_like": 0.0}
        wins = [t["pnl"] for t in trades if t["pnl"] > 0]
        losses = [t["pnl"] for t in trades if t["pnl"] <= 0]
        gross_w, gross_l = sum(wins), abs(sum(losses))
        pf = gross_w / gross_l if gross_l > 0 else (float("inf") if gross_w > 0 else 0.0)
        wr = len(wins) / n
        expectancy = (sum(t["pnl"] for t in trades)) / n
        peak, max_dd = equity_curve[0], 0.0
        for v in equity_curve:
            peak = max(peak, v)
            max_dd = max(max_dd, (peak - v) / peak if peak > 0 else 0.0)
        rets = [t["ret"] for t in trades]
        mu = sum(rets) / n
        var = sum((r - mu) ** 2 for r in rets) / max(n - 1, 1)
        sharpe = mu / math.sqrt(var) if var > 0 else 0.0
        return {"n_trades": n, "win_rate": round(wr, 4), "profit_factor": round(min(pf, 1e6), 4),
                "expectancy": round(expectancy, 6), "max_dd_pct": round(max_dd * 100, 2),
                "sharpe_like": round(sharpe, 4)}

    # ---------- walk-forward ----------
    def walk_forward(self, rule_factory: Callable[[dict], Rule], param_grid: List[dict],
                     candles: List[Candle], folds: int = 3, cost_frac: float = 0.0004) -> dict:
        n = len(candles)
        fold_len = n // (folds + 1)
        results = []
        for f in range(folds):
            train = candles[f * fold_len:(f + 2) * fold_len]
            test = candles[(f + 2) * fold_len:(f + 3) * fold_len]
            if len(test) < 10:
                continue
            best, best_pf = None, -1.0
            for params in param_grid:
                r = self.run(rule_factory(params), train, cost_frac)
                pf = r["profit_factor"]
                if pf > best_pf:
                    best, best_pf = params, pf
            test_res = self.run(rule_factory(best or {}), test, cost_frac)
            results.append({"fold": f, "best_params": best, "train_pf": best_pf,
                            "test": dict(test_res)})
        return {"folds": results,
                "test_pfs": [r["test"]["profit_factor"] for r in results]}

    # ---------- Monte Carlo ----------
    def monte_carlo(self, trades: List[dict], n_paths: int = 500, seed: int = 7) -> dict:
        rng = random.Random(seed)
        if not trades:
            return {"p5": 0.0, "p50": 0.0, "p95": 0.0, "median_max_dd_pct": 0.0}
        finals, dds = [], []
        for _ in range(n_paths):
            seq = trades[:]
            rng.shuffle(seq)
            bal = self.initial_balance
            peak, dd = bal, 0.0
            for t in seq:
                bal += t["pnl"]
                peak = max(peak, bal)
                dd = max(dd, (peak - bal) / peak if peak > 0 else 0.0)
            finals.append(bal)
            dds.append(dd)
        finals.sort()
        dds.sort()
        pick = lambda arr, q: arr[int(q * (len(arr) - 1))]
        return {"p5": round(pick(finals, 0.05), 2), "p50": round(pick(finals, 0.5), 2),
                "p95": round(pick(finals, 0.95), 2), "median_max_dd_pct": round(pick(dds, 0.5) * 100, 2)}

    # ---------- anti-overfit battery ----------
    def perturb_params(self, params: dict) -> List[dict]:
        out = [dict(params)]
        for key, value in params.items():
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                out.append({**params, key: value * 0.8})
                out.append({**params, key: value * 1.2})
        return out

    def anti_overfit_battery(self, rule_factory: Callable[[dict], Rule], candles_by_symbol: Dict[str, List[Candle]],
                             param_center: dict, cost_frac: float = 0.0004) -> dict:
        cards = []
        for sym, candles in candles_by_symbol.items():
            for params in self.perturb_params(param_center):
                res = self.run(rule_factory(params), candles, cost_frac)
                cards.append({"symbol": sym, "params": params, "pf": res["profit_factor"],
                              "win_rate": res["win_rate"], "n_trades": res["n_trades"]})
        pfs = [c["pf"] for c in cards if c["n_trades"] >= 5]
        mean_pf = sum(pfs) / len(pfs) if pfs else 0.0
        std_pf = (sum((p - mean_pf) ** 2 for p in pfs) / max(len(pfs) - 1, 1)) ** 0.5 if len(pfs) > 1 else 0.0
        return {"cards": cards, "mean_pf": round(mean_pf, 4), "pf_std": round(std_pf, 4),
                "stable": bool(pfs) and std_pf <= max(0.5, 0.5 * mean_pf)}

    # ---------- report card ----------
    def report_card(self, rule: Rule, candles: List[Candle], cost_frac: float = 0.0004) -> dict:
        base = self.run(rule, candles, cost_frac)
        stressed = self.run(rule, candles, cost_frac * 2)
        m = self.metrics(base["trades"], base["equity"])
        cost_sensitivity = 0.0
        if m["profit_factor"] > 0 and stressed["profit_factor"] >= 0:
            cost_sensitivity = max(0.0, 1.0 - stressed["profit_factor"] / max(m["profit_factor"], 1e-9))
        verdict = (m["n_trades"] >= 200 and m["win_rate"] >= 0.5 and
                   m["profit_factor"] >= 1.3 and cost_sensitivity < 0.5)
        return {"metrics": m, "cost_sensitivity": round(cost_sensitivity, 4),
                "min_occurrences_ok": m["n_trades"] >= 200,
                "passes_own_backtest": bool(verdict)}

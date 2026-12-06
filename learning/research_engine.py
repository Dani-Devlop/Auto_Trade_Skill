"""Research backtest engine (R4/R5). Event-driven, conservative fills,
MetaQuotes-Demo-typical costs, stdlib-only (repo ethos).

Semantics (identical to shipped backtest-engine, extended):
- Signal evaluated on bars <= i (no lookahead); fill at NEXT bar open
  (close-only universes: fill at next bar close, flagged honestly).
- Intra-bar: stop-loss checked BEFORE take-profit; ties resolve to SL.
- Trailing exits: band updated per bar from ATR; exit on close-through.
- Costs: cost_frac charged on notional per round trip + swap_frac per bar held
  (multi-day holds pay swap). Cost tables per source documented in COSTS.
- Sizing: risk_frac of current balance / risk per unit, compounding.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
from dataclasses import dataclass, field
from typing import Callable, Optional

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

# ---------------------------------------------------------------- costs -----
# Round-trip cost as fraction of notional + per-bar swap as fraction of price.
# Values are MetaQuotes-Demo / venue typicals documented in docs/research/costs.md.
COSTS = {
    "frankfurter": {"cost_frac": 0.0017, "swap_per_bar": 0.00004,
                    "note": "ECB reference fills are mid; 17bp RT = ~1.2 pip spread+slip+commission on majors at 1.10; swap 0.4bp/day conservative"},
    "binance": {"cost_frac": 0.0012, "swap_per_bar": 0.00001,
                "note": "~4bp spread+slip + 10bp taker x2 round trip on BTC/ETH 2026 fee tier"},
    "paxg": {"cost_frac": 0.0015, "swap_per_bar": 0.00002,
             "note": "tokenized gold on exchange: ~5bp spread + 10bp fee x2; XAU-equivalent proxy"},
}


def cost_key(source: str) -> str:
    if source == "frankfurter":
        return "frankfurter"
    if source == "binance" and "PAXG" in source.upper():
        return "paxg"
    return "binance" if source == "binance" else source


# ---------------------------------------------------------------- data ------
@dataclass
class Series:
    symbol: str
    source: str            # frankfurter | binance
    interval: str          # 1d | 1h | 15m
    ts: list[int]
    o: list[float]
    h: list[float]
    l: list[float]
    c: list[float]
    v: list[float]
    close_only: bool = False
    ind: dict = field(default_factory=dict)   # cached indicator arrays

    @property
    def n(self) -> int:
        return len(self.c)

    def atr(self, i: int, period: int = 14) -> float:
        """True-range ATR when wicks exist; close-to-close range proxy when not."""
        key = "atr%d" % period
        if key not in self.ind:
            self.ind[key] = self._atr_arr(period)
        arr = self.ind[key]
        return arr[i] if i < len(arr) else 0.0

    def _atr_arr(self, period: int) -> list[float]:
        out, prev_close = [], self.c[0]
        trs = []
        for i in range(self.n):
            if self.close_only:
                tr = abs(self.c[i] - prev_close)
            else:
                tr = max(self.h[i] - self.l[i],
                         abs(self.h[i] - prev_close),
                         abs(self.l[i] - prev_close))
            prev_close = self.c[i]
            trs.append(tr)
            if len(trs) > period:
                trs.pop(0)
            out.append(sum(trs) / len(trs))
        return out


def load_series(symbol_file: pathlib.Path, symbol: str, source: str,
                interval: str) -> Series:
    ts, o, h, l, c, v = [], [], [], [], [], []
    with open(symbol_file, newline="") as fh:
        for row in csv.DictReader(fh):
            ts.append(int(row["ts"]))
            o.append(float(row["open"])); h.append(float(row["high"]))
            l.append(float(row["low"])); c.append(float(row["close"]))
            v.append(float(row["volume"]))
    close_only = all(hi == lo for hi, lo in zip(h[:50], l[:50]))
    return Series(symbol=symbol, source=source, interval=interval, ts=ts, o=o,
                  h=h, l=l, c=c, v=v, close_only=close_only)


def available_universes() -> list[Series]:
    out = []
    for path in sorted(RAW.glob("frankfurter/*_1d.csv")):
        out.append(load_series(path, path.stem.rsplit("_", 1)[0], "frankfurter", "1d"))
    for path in sorted(RAW.glob("binance/*_1h.csv")):
        out.append(load_series(path, path.stem.rsplit("_", 1)[0], "binance", "1h"))
    for path in sorted(RAW.glob("binance/*_1d.csv")):
        out.append(load_series(path, path.stem.rsplit("_", 1)[0], "binance", "1d"))
    for path in sorted(RAW.glob("yahoo/*_1h.csv")):
        out.append(load_series(path, path.stem.rsplit("_", 1)[0].replace("X", "") + "=X", "yahoo", "1h"))
    for path in sorted(RAW.glob("yahoo/*_1d.csv")):
        out.append(load_series(path, path.stem.rsplit("_", 1)[0], "yahoo", "1d"))
    return out


# ------------------------------------------------------------- indicators ---
def sma(arr: list[float], period: int) -> list[float]:
    out, s = [0.0] * len(arr), 0.0
    for i, x in enumerate(arr):
        s += x
        if i >= period:
            s -= arr[i - period]
        out[i] = s / period if i >= period - 1 else float("nan")
    return out


def ema(arr: list[float], period: int) -> list[float]:
    k = 2.0 / (period + 1)
    out = [float("nan")] * len(arr)
    e = arr[0]
    for i, x in enumerate(arr):
        e = x * k + e * (1 - k)
        out[i] = e
    return out


def get_series_ind(s: Series, kind: str, period: int) -> list[float]:
    key = "%s%d" % (kind, period)
    if key not in s.ind:
        if kind == "sma":
            s.ind[key] = sma(s.c, period)
        elif kind == "ema":
            s.ind[key] = ema(s.c, period)
        elif kind == "atr":
            s.ind[key] = s._atr_arr(period)
    return s.ind[key]


def get_adx(s: Series, period: int = 14) -> list[float]:
    key = "adx%d" % period
    if key in s.ind:
        return s.ind[key]
    n = s.n
    plus_dm, minus_dm, tr = [0.0] * n, [0.0] * n, [0.0] * n
    for i in range(1, n):
        up, dn = s.h[i] - s.h[i - 1], s.l[i - 1] - s.l[i]
        plus_dm[i] = up if up > dn and up > 0 else 0.0
        minus_dm[i] = dn if dn > up and dn > 0 else 0.0
        prev_c = s.c[i - 1]
        tr[i] = max(s.h[i] - s.l[i], abs(s.h[i] - prev_c), abs(s.l[i] - prev_c))
    out = [float("nan")] * n
    atr_p = get_series_ind(s, "atr", period)
    for i in range(period * 2, n):
        p = sum(plus_dm[i - period + 1:i + 1]) / max(sum(tr[i - period + 1:i + 1]), 1e-12)
        m = sum(minus_dm[i - period + 1:i + 1]) / max(sum(tr[i - period + 1:i + 1]), 1e-12)
        d = abs(p - m) / max(p + m, 1e-12)
        window = [None]
        out[i] = 100.0 * d
    # Wilder-ish smoothing: average the raw DX over the period for stability
    sm = sma([0.0 if math.isnan(x) else x for x in out], period)
    s.ind[key] = [float("nan") if math.isnan(out[i]) else sm[i] for i in range(n)]
    return s.ind[key]


def supertrend_band(s: Series, period: int = 10, mult: float = 3.0) -> list[tuple[float, int]]:
    """Canonical SuperTrend: returns (band_value, direction) per bar.
    dir=1 up (band below price, ratchets up), -1 down (band above, ratchets
    down). Flip when close crosses the previous band; band RE-SEEDS at the
    current ATR distance on flip (no stale opposite-side values)."""
    atr = get_series_ind(s, "atr", period)
    key = "st%d_%s" % (period, mult)
    if key in s.ind:
        return s.ind[key]
    n = s.n
    out = [(0.0, 1)] * n
    prev_band = None
    prev_dir = 1
    for i in range(n):
        mid = (s.h[i] + s.l[i]) / 2.0
        bu, bl = mid + mult * atr[i], mid - mult * atr[i]
        if i == 0 or prev_band is None:
            direction = 1
            band = bl
        elif prev_dir == 1 and s.c[i] < prev_band:
            direction = -1
            band = bu          # re-seed on flip
        elif prev_dir == -1 and s.c[i] > prev_band:
            direction = 1
            band = bl          # re-seed on flip
        else:
            direction = prev_dir
            band = max(prev_band, bl) if direction == 1 else min(prev_band, bu)
        out[i] = (band, direction)
        prev_band, prev_dir = band, direction
    s.ind[key] = out
    return out


# ---------------------------------------------------------------- runner ----
def run_rule(s: Series, signal_fn: Callable, params: dict,
             cost_frac: float, swap_per_bar: float = 0.0,
             risk_frac: float = 0.01, initial_balance: float = 10000.0,
             start_i: int = 0, end_i: Optional[int] = None,
             seed: int = 0) -> dict:
    """signal_fn(s, i, params) -> None | dict(side='long'|'short',
      sl_price=..., tp_price=..., trail={'period','mult'} | None, max_bars=int|None)
    Entry at bar i+1 open (or close in close-only mode)."""
    end = end_i if end_i is not None else s.n
    balance = initial_balance
    trades = []
    equity = [balance]
    pos = None
    for i in range(start_i, end - 1):
        if balance <= 0:
            break  # account blown: trading stops (realistic margin call)
        if pos is None:
            sig = signal_fn(s, i, params)
            if sig is None:
                continue
            entry_i = i + 1
            entry = s.o[entry_i] if not s.close_only else s.c[entry_i]
            if sig.get("trail"):
                band, bdir = supertrend_band(s, sig["trail"]["period"],
                                             sig["trail"]["mult"])[entry_i]
                side = 1 if sig["side"] == "long" else -1
                if bdir == side:
                    sl = band
                else:
                    # supertrend already flipped to the opposite side on the
                    # entry bar: seed the side-appropriate band instead of
                    # taking a wrong-side stop (which would instantly stop out)
                    mid = (s.h[entry_i] + s.l[entry_i]) / 2.0
                    a = get_series_ind(s, "atr", sig["trail"]["period"])[entry_i]
                    sl = mid - sig["trail"]["mult"] * a if side == 1 \
                        else mid + sig["trail"]["mult"] * a
            else:
                sl = sig["sl_price"]
            tp = sig.get("tp_price")
            if tp is None and sig.get("tp_r") is not None:
                # target defined as R-multiple of the stop distance from the fill
                risk = (entry - sl) if sig["side"] == "long" else (sl - entry)
                tp = entry + (entry - sl) * sig["tp_r"] if sig["side"] == "long" \
                    else entry - (sl - entry) * sig["tp_r"]
            risk = abs(entry - sl) / entry if entry else 0.0
            if risk < 0.0002:  # degenerate stop (== fill): not a trade, skip
                pos = None
                continue
            pos = {"side": sig["side"], "entry": entry, "sl": sl, "tp": tp,
                   "open_i": entry_i, "mfe": 0.0, "mae": 0.0, "risk_ret": risk,
                   "max_bars": sig.get("max_bars"), "trail": sig.get("trail")}
            continue
        # manage open position at bar i (pos opened at open_i <= i)
        j = i
        c = s.c[j]
        direction = 1 if pos["side"] == "long" else -1
        fav = (s.h[j] - pos["entry"]) * direction / pos["entry"] if not s.close_only else (c - pos["entry"]) * direction / pos["entry"]
        adv = (s.l[j] - pos["entry"]) * direction / pos["entry"] if not s.close_only else (c - pos["entry"]) * direction / pos["entry"]
        pos["mfe"] = max(pos["mfe"], fav)
        pos["mae"] = min(pos["mae"], adv)
        # trailing band update
        if pos["trail"]:
            band, band_dir = supertrend_band(s, pos["trail"]["period"], pos["trail"]["mult"])[j]
            if band_dir == direction:
                if direction == 1:
                    pos["sl"] = max(pos["sl"], band)
                else:
                    pos["sl"] = min(pos["sl"], band)
        exit_price, reason = None, None
        if not s.close_only:
            hit_sl = s.l[j] <= pos["sl"] if direction == 1 else s.h[j] >= pos["sl"]
            hit_tp = pos["tp"] is not None and (s.h[j] >= pos["tp"] if direction == 1 else s.l[j] <= pos["tp"])
        else:  # close-only: evaluate on close
            hit_sl = c <= pos["sl"] if direction == 1 else c >= pos["sl"]
            hit_tp = pos["tp"] is not None and (c >= pos["tp"] if direction == 1 else c <= pos["tp"])
        bars_held = j - pos["open_i"]
        if hit_sl:                                  # conservative: SL first on ties
            # close-only honest fill: the only observable price gapped through
            # the stop, so fill AT THE CLOSE, not at the stale stop level
            if s.close_only:
                exit_price = min(pos["sl"], c) if direction == 1 else max(pos["sl"], c)
            else:
                exit_price = pos["sl"]
            reason = "sl"
        elif hit_tp:
            exit_price, reason = pos["tp"], "tp"
        elif pos["max_bars"] is not None and bars_held >= pos["max_bars"]:
            exit_price, reason = c, "time"
        elif pos["trail"] and j + 1 < end:
            nb_dir = supertrend_band(s, pos["trail"]["period"], pos["trail"]["mult"])[j][1]
            if nb_dir != direction:
                exit_price, reason = c, "trail_flip"
        if exit_price is not None:
            ret = direction * (exit_price - pos["entry"]) / pos["entry"] - cost_frac - swap_per_bar * bars_held
            risk_ret = pos.get("risk_ret") or max(abs(pos["entry"] - pos["sl"]) / pos["entry"], 1e-9)
            pnl = balance * risk_frac * ret / max(risk_ret, 1e-9)
            balance += pnl
            trades.append({"side": pos["side"], "ret": ret, "pnl": pnl,
                           "risk_ret": max(risk_ret, 1e-9),
                           "bars": bars_held, "mfe": round(pos["mfe"], 6),
                           "mae": round(pos["mae"], 6), "reason": reason,
                           "entry_ts": s.ts[pos["open_i"]], "exit_ts": s.ts[j],
                           "symbol": s.symbol, "interval": s.interval})
            equity.append(balance)
            pos = None
    return {"trades": trades, "equity": equity, "balance": balance}


def metrics(trades: list[dict], equity: list[float], initial: float = 10000.0) -> dict:
    """PF/WR/expectancy computed on R-multiples (ret / risk_per_unit): path-
    independent and standard practice. DD from the virtual equity walk."""
    n = len(trades)
    if n == 0:
        return {"n_trades": 0, "win_rate": 0.0, "profit_factor": 0.0,
                "expectancy": 0.0, "max_dd_pct": 0.0, "sharpe_like": 0.0,
                "avg_bars": 0.0}
    rs = [t["ret"] / t.get("risk_ret", 0.01) for t in trades]
    wins = [r for r in rs if r > 0]
    losses = [r for r in rs if r <= 0]
    gross_w, gross_l = sum(wins), abs(sum(losses))
    pf = gross_w / gross_l if gross_l > 0 else (float("inf") if gross_w > 0 else 0.0)
    eq = equity if equity else [initial]
    peak, max_dd = eq[0], 0.0
    for x in eq:
        peak = max(peak, x)
        max_dd = max(max_dd, (peak - x) / peak if peak > 0 else 0.0)
    mu = sum(rs) / n
    var = sum((r - mu) ** 2 for r in rs) / max(n - 1, 1)
    return {"n_trades": n, "win_rate": round(len(wins) / n, 4),
            "profit_factor": round(min(pf, 1e6), 4),
            "expectancy_r": round(mu, 4),
            "expectancy": round(sum(t["pnl"] for t in trades) / n, 6),
            "max_dd_pct": round(max_dd * 100, 2),
            "sharpe_like": round(mu / math.sqrt(var), 4) if var > 0 else 0.0,
            "avg_bars": round(sum(t["bars"] for t in trades) / n, 1)}


def run_id(*parts: str) -> str:
    blob = "|".join(parts)
    return hashlib.sha256(blob.encode()).hexdigest()[:12]


def save_json(path: pathlib.Path, obj) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2))
    return run_id(json.dumps(obj, sort_keys=True)[:4000])

#!/usr/bin/env python3
"""v10 (PHASE 2E-GENERATIVE) — REPLAY BATTERY (G2/G3 execution layer).

Replays every registry_v10 scenario on real histdata M1-derived FX/CFD bars
(2024-01..2025-12) and Binance Vision 15m-derived crypto bars
(2024-12..2026-11), with exit families, session/regime/bias masks, v10
per-symbol documented costs (G1) and measured crypto funding.

Signals: p2b_primitives (56 primitives, unchanged semantics from 2B).
Costs:   cost_frac computed POST-replay per trade (entry price known) ->
         exact 0.5x/1x/2x sensitivity sweeps later without re-replay.
Gates:   FGATE (crypto, measured funding p90-contra at entry) and CGATE
         (FX/metals, COT TFF leveraged-money z-align, +4d release lag)
         are POST-filters on the base trade list (as registry_r2 in 2B-EXT).
Resume:  cells appended to data/battery/v10_cells.jsonl; done ids skipped.

Usage:
  python3 scripts/v10_battery.py --mode base            [--max N]
  python3 scripts/v10_battery.py --mode perturb --ids-file data/battery/v10_stage0_ids.json
"""
from __future__ import annotations

import argparse
import bisect
import gzip
import hashlib
import json
import math
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import p2b_primitives as prim  # noqa: E402

HIST = ROOT / "data" / "universe" / "histdata"
BNV = ROOT / "data" / "universe" / "binance_vision"
CRY = ROOT / "data" / "historical"  # v70.2 OA0: crypto single-span files
BAT = ROOT / "data" / "battery"
TRADES = BAT / "v10_trades"
REG = ROOT / "data" / "scenarios" / "registry_v10.json"


def load_registry() -> list[dict]:
    """Join scenario rows with their family definitions (params/exit/etc)."""
    reg = json.loads(REG.read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    out = []
    for s in reg["scenarios"]:
        f = fams[s["family_id"]]
        out.append({**s, "primitive": f["primitive"], "params": f["params"],
                    "exit_family": f["exit_family"], "dir": f["dir"],
                    "bias": f["bias"], "klass": f["klass"],
                    "asset_class": "crypto" if s["symbol"].endswith("USDT")
                    else "fx",
                    "parent_cite": f["parent_cite"]})
    return out
COSTS = ROOT / "data" / "universe" / "cost_model_v10.json"
FUND = ROOT / "data" / "universe" / "funding_history_v10.json"
COT = ROOT / "data" / "universe" / "cot_history_v10.json"

RISK = 0.01
LEV_CAP = 10.0
SESSION_HOURS = {
    "all": None,
    "london": (7, 16), "ny": (12, 21), "overlap": (12, 16),
    "kill_london": (7, 10), "kill_ny": (12, 15), "asia": (0, 9),
}
PAIR2COT = {"EURUSD": "EUR", "GBPUSD": "GBP", "USDJPY": "JPY", "USDCHF": "CHF",
            "AUDUSD": "AUD", "USDCAD": "CAD", "NZDUSD": "NZD",
            "EURJPY": "EUR", "GBPJPY": "GBP", "EURGBP": "EUR", "EURAUD": "EUR",
            "AUDJPY": "AUD", "CHFJPY": "JPY", "EURCHF": "EUR", "GBPCHF": "GBP",
            "CADJPY": "JPY", "XAUUSD": "XAU", "XAGUSD": "XAG"}


# ------------------------------------------------------------------ data ---
def _read_csv_gz(path: pathlib.Path) -> np.ndarray | None:
    try:
        with gzip.open(path, "rt") as fh:
            first = fh.readline()
        cols = first.strip().split(",")
        usecols = [0, 1, 2, 3, 4, 5]
        arr = np.genfromtxt(path, delimiter=",", skip_header=1,
                            usecols=usecols, dtype=np.float64)
    except Exception:
        return None
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    if arr.shape[0] < 300 or np.isnan(arr).any():
        return None
    return arr


def load_series(symbol: str, tf: str) -> dict | None:
    # v70.2 OA0 reconstruction (disclosed): crypto singles live as
    # {sym}_{tf}.csv.gz in HIST (no year suffix); the old glob
    # "{sym}_{tf}_*.csv.gz" never matched them (loader-glob defect witnessed by
    # grid_v70_results.jsonl series_missing_BTCUSDT_h1 x96 rows and fixed
    # uncommitted by the killed session). Additive fallback, FX d1 per-year
    # matching unchanged.
    if tf == "d1" or symbol.endswith("USDT"):
        paths = sorted(BNV.glob("%s_%s_full.csv.gz" % (symbol, tf))) or \
            sorted(HIST.glob("%s_%s_*.csv.gz" % (symbol, tf))) or \
            sorted(HIST.glob("%s_%s.csv.gz" % (symbol, tf))) or \
            sorted(CRY.glob("%s_%s.csv.gz" % (symbol, tf)))
        if not paths:
            return None
        # full-span crypto files are single; histdata d1 per-year -> concat
        parts = [_read_csv_gz(p) for p in paths]
        parts = [p for p in parts if p is not None]
        if not parts:
            return None
        arr = np.vstack(parts) if len(parts) > 1 else parts[0]
    else:
        paths = sorted(HIST.glob("%s_%s_*.csv.gz" % (symbol, tf)))
        parts = [_read_csv_gz(p) for p in paths]
        parts = [p for p in parts if p is not None]
        if not parts:
            return None
        arr = np.vstack(parts)
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5], arr[:, 0]
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    return {"ts": ts[keep].astype(np.int64), "o": o[keep], "h": h[keep],
            "l": l[keep], "c": c[keep], "v": np.maximum(v[keep], 0.0),
            "n": int(keep.sum()), "symbol": symbol, "tf": tf}


def indicators(s: dict) -> dict:
    """Indicator superset — identical semantics to p2b_battery.indicators()."""
    ind = {}
    c, h, l, v = s["c"], s["h"], s["l"], s["v"]
    for n in (20, 50, 200):
        if s["n"] > n:
            ind["ema%d" % n] = prim.ema(c, n)
    ind["atr"] = prim.atr(h, l, c, 14)
    ind["rsi2"] = prim.rsi(c, 2)
    ind["rsi14"] = prim.rsi(c, 14)
    ind["adx14"] = prim.adx(h, l, c, 14)
    ind["vol_ma20"] = prim.ema(v, 20) if v.std() > 0 else None
    vol_log = prim.realized_vol(np.log(np.maximum(c, 1e-12)), 20)
    ind["vol_pct_rank"] = prim.pct_rank(np.nan_to_num(vol_log, nan=0.5), 250)
    mid, up, dn = prim.bollinger(c, 20, 2.0)
    width = (up - dn) / np.maximum(mid, 1e-12)
    ind["bb_width_pct"] = prim.pct_rank(np.nan_to_num(width, nan=0.5), 100)
    return ind


def d1_bias_map(s: dict, d1: dict | None) -> np.ndarray | None:
    """+1 if last COMPLETED d1 bar closed above its ema20 else -1 (per bar)."""
    if d1 is None or d1["n"] < 25:
        return None
    ema20 = prim.ema(d1["c"], 20)
    up = d1["c"] > ema20
    idx = np.searchsorted(d1["ts"], s["ts"], side="right") - 1
    out = np.zeros(s["n"], dtype=np.int8)
    ok = idx >= 0
    out[ok] = np.where(up[idx[ok]], 1, -1).astype(np.int8)
    return out


def measured_move_target(s: dict) -> np.ndarray:
    hi = prim.roll_max_fast(s["h"], 20)
    lo = prim.roll_min_fast(s["l"], 20)
    return np.maximum(hi - lo, 1e-12)


# ------------------------------------------------------------------ costs ---
class CostEngine:
    def __init__(self):
        m = json.loads(COSTS.read_text())
        self.per_symbol = m["per_symbol"]
        self.crypto = m["crypto_tiers"]
        self.sym_tier = {}
        for tier in ("t1_core", "t1_alt"):
            for sym in self.crypto[tier]["symbols"]:
                self.sym_tier[sym] = tier
        f = json.loads(FUND.read_text())
        self.funding = {}
        for sym, d in f.get("symbols", {}).items():
            # v39.1 AF2 INTEGRITY FIX (disclosed): funding feed stamps are epoch
            # MILLISECONDS while engine bar ts are SECONDS; the raw-ms array made
            # bisect windows empty => funding_cost_frac returned 0 for every real
            # trade and FGATE never saw an entry (live-proven 2026-12-18: 22
            # positive-pay entries in a 7d BTC window, engine returned 0.0).
            # Unit-adaptive normalization at load; zero counted impact (no counted
            # crypto cell exists; Track C research metrics shift conservatively).
            ts = [r["t"] // 1000 if float(r["t"]) > 1e11 else int(r["t"]) for r in d["series"]]
            self.funding[sym] = (ts, [r["r"] for r in d["series"]])
        cot = json.loads(COT.read_text())
        self.cot = {}
        for cur, rows in cot.get("series", {}).items():
            self.cot[cur] = ([r["d"] for r in rows], [r["net"] for r in rows])
        self._cot_z: dict[str, tuple] = {}

    def funding_cost_frac(self, sym: str, side: int, t0: int, t1: int) -> float:
        if sym not in self.funding:
            return 0.0
        ts, rs = self.funding[sym]
        i0 = bisect.bisect_right(ts, t0)
        i1 = bisect.bisect_right(ts, t1)
        cost = 0.0
        for i in range(i0, i1):
            c = side * rs[i]
            if c > 0:            # conservative: pay-side only, receipt clamped
                cost += c
        return cost

    def cot_z(self, cur: str) -> tuple[list[int], np.ndarray]:
        """Trailing-52w z of leveraged-money net, release-lagged +4 days."""
        if cur in self._cot_z:
            return self._cot_z[cur]
        dates, nets = self.cot[cur]
        dts = [int(pd_date_ts(d) + 4 * 86400) for d in dates]  # +4d lag
        z = np.full(len(nets), np.nan)
        for i in range(len(nets)):
            w = nets[max(0, i - 51):i + 1]
            mu = float(np.mean(w)); sd = float(np.std(w))
            z[i] = (nets[i] - mu) / sd if sd > 0 else 0.0
        self._cot_z[cur] = (dts, z)
        return self._cot_z[cur]

    def trade_cost_frac(self, symbol: str, entry: float, t0: int, t1: int,
                        mult: float) -> float:
        """Non-funding cost as fraction of notional. Crypto: taker+slip only
        (funding added separately with trade side). FX/metal/CFD: RT + swap."""
        cfg = self.per_symbol.get(symbol)
        if cfg is None:                       # crypto tier
            tier = self.crypto[self.sym_tier[symbol]]
            return (2 * tier["taker_per_side"] + 2 * tier["slip_per_side"]) * mult
        unit = cfg["unit"]
        if unit == "pip":
            c = cfg["rt_typical_pips"] * cfg["pip_size"] / entry
        else:
            c = cfg["rt_typical"] / entry
        nights = int((t1 - t0) // 86400)
        c += cfg["swap_night_frac"] * nights * mult
        return c * mult


def pd_date_ts(d: str) -> int:
    import datetime
    y, m, dd = map(int, d.split("-"))
    return int(datetime.datetime(y, m, dd, tzinfo=datetime.timezone.utc).timestamp())


# ----------------------------------------------------------------- replay ---
def replay_fast(s: dict, dirr: np.ndarray, stops: np.ndarray, flags: dict,
                exit_family: str, ind: dict, mm_height: np.ndarray | None) -> list:
    """Position loop over signal bars; returns raw trade tuples."""
    o, h, l, c, ts = s["o"], s["h"], s["l"], s["c"], s["ts"]
    n = s["n"]
    atr = ind["atr"]
    dirr = dirr.astype(np.int8)
    sig_idx = np.nonzero(dirr)[0]
    if len(sig_idx) == 0:
        return []
    tp_r = {"R2": 2.0, "R3": 3.0, "R4": 4.0, "R5": 5.0}.get(exit_family, 0.0)
    trail_mult = flags.get("trail_mult", 2.0)
    primitive = flags.get("primitive", "")
    warm = 250 if primitive == "tsmom_daily" else (210 if "ema200" in flags else 30)
    trades = []
    day_last = -1
    skipped = 0
    lo_e = flags.get("exit_opposite", (None, None))[0]
    hi_e = flags.get("exit_opposite", (None, None))[1]
    z = flags.get("z")
    exit_z = flags.get("exit_z")
    entry_once = flags.get("entry_once")
    max_hold = flags.get("max_hold", 0)
    for i in sig_idx:
        if i <= warm or i >= n - 1:
            continue
        side = int(dirr[i])
        if entry_once:
            dk = ts[i] // 86400
            if dk == day_last:
                continue
            day_last = dk
        entry = o[i + 1]
        st = stops[i]
        if not np.isfinite(st) or st <= 0 or (side == 1 and st >= entry) or \
                (side == -1 and st <= entry):
            a = atr[i]
            if not np.isfinite(a) or a <= 0:
                continue
            st = entry - side * 1.5 * a
        risk_ret = abs(entry - st) / entry
        if risk_ret < 1e-9:
            continue
        if RISK / risk_ret > LEV_CAP:
            skipped += 1
            continue
        j = i + 1
        # exits on bar j..
        if exit_family == "mm":
            hh = mm_height[i] if mm_height is not None else 0.0
            if hh > 0:
                tp = entry + side * max(hh, 2.0 * risk_ret * entry)
            else:
                tp = entry * (1 + side * 2.0 * risk_ret)
        elif tp_r > 0:
            tp = entry * (1 + side * tp_r * risk_ret)
        else:
            tp = 0.0
        trail = st if exit_family == "atr_trail" else 0.0
        be_done = False
        leg1_done = False
        ex, exit_kind = None, None
        k = j
        limit = min(n - 1, j + 400)
        while k < limit:
            if exit_family == "atr_trail":
                if side == 1:
                    cand = h[k] - trail_mult * atr[k]
                    if cand > trail:
                        trail = cand
                    if l[k] <= trail:
                        ex, exit_kind = trail, "trail"
                else:
                    cand = l[k] + trail_mult * atr[k]
                    trail = cand if trail <= 0 else min(trail, cand)
                    if h[k] >= trail:
                        ex, exit_kind = trail, "trail"
            if ex is None and exit_family == "be1r_t":
                if not be_done:
                    mfe = (h[k] - entry) if side == 1 else (entry - l[k])
                    if mfe >= risk_ret * entry:
                        st = entry
                        be_done = True
                if k - j >= 24:
                    ex, exit_kind = c[k], "time_stop"
            if ex is None and exit_family == "partial":
                t1r = entry * (1 + side * 1.0 * risk_ret)
                t3r = entry * (1 + side * 3.0 * risk_ret)
                hit1 = (h[k] >= t1r) if side == 1 else (l[k] <= t1r)
                hit3 = (h[k] >= t3r) if side == 1 else (l[k] <= t3r)
                hit_sl = (l[k] <= st) if side == 1 else (h[k] >= st)
                if hit_sl:
                    ex, exit_kind = st, "sl"
                    sl_R = side * (st - entry) / entry / risk_ret
                    if leg1_done:
                        pass  # handled below
                elif hit3 and leg1_done:
                    ex, exit_kind = t3r, "tp3"
                elif hit1 and not leg1_done:
                    leg1_done = True   # 50% realized at +1R; leg2 continues
            if ex is None and exit_family not in ("atr_trail", "be1r_t", "partial"):
                hit_sl = (l[k] <= st) if side == 1 else (h[k] >= st)
                hit_tp = tp > 0 and ((h[k] >= tp) if side == 1 else (l[k] <= tp))
                if hit_sl:
                    ex, exit_kind = st, "sl"
                elif hit_tp:
                    ex, exit_kind = tp, "tp"
            if ex is None and lo_e is not None:
                if side == 1 and c[k] < lo_e[k]:
                    ex, exit_kind = c[k], "exit_opposite"
                elif side == -1 and c[k] > hi_e[k]:
                    ex, exit_kind = c[k], "exit_opposite"
            if ex is None and z is not None and not np.isnan(z[k]):
                if side == 1 and z[k] >= exit_z:
                    ex, exit_kind = c[k], "z_exit"
                elif side == -1 and z[k] <= -exit_z:
                    ex, exit_kind = c[k], "z_exit"
            if ex is None and max_hold and (k - j) >= max_hold:
                ex, exit_kind = c[k], "barrier"
            if ex is not None:
                break
            k += 1
        if ex is None:
            ex, exit_kind = c[min(k, n - 1)], "cap400"
        gross = side * (ex - entry) / entry
        if exit_family == "partial":
            sl_R = side * (st - entry) / entry / risk_ret if ex == st else 0.0
            if leg1_done:
                if exit_kind == "tp3":
                    pnl_r = 0.5 * 1.0 + 0.5 * 3.0
                elif exit_kind == "sl":
                    pnl_r = 0.5 * 1.0 + 0.5 * sl_R
                else:
                    mid_r = side * (ex - entry) / entry / risk_ret
                    pnl_r = 0.5 * 1.0 + 0.5 * mid_r
            else:
                pnl_r = sl_R if exit_kind == "sl" else \
                    side * (ex - entry) / entry / risk_ret
        else:
            pnl_r = side * (ex - entry) / entry / risk_ret
        trades.append((int(ts[j]), side, float(entry), float(ex),
                       float(gross), float(pnl_r), float(risk_ret),
                       int(k - j), int(ts[j] % 86400 // 3600), int(ts[k]),
                       skipped, 0))
    return trades


# --------------------------------------------------------------- metrics ---
def metrics_and_save(trades: list, s: dict, ind: dict, cost_eng: CostEngine,
                     symbol: str, scen: dict, mult: float = 1.0,
                     save_trades: bool = True, min_n_save: int = 30) -> dict:
    if not trades:
        return {"n": 0, "scenario": scen["id"], "symbol": symbol, "tf": s["tf"],
                "session": scen["session"], "regime": scen["regime"],
                "family_id": scen["family_id"], "primitive": scen["primitive"],
                "exit_family": scen["exit_family"], "dir": scen["dir"],
                "intel_gate": scen["intel_gate"], "klass": scen["klass"],
                "parent_scenario": scen.get("parent_scenario")}
    is_end = int(s["ts"][0] + 0.75 * (s["ts"][-1] - s["ts"][0]))
    adx = ind["adx14"]
    rows = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, skipped, _ = t
        c = cost_eng.trade_cost_frac(symbol, entry, ts_in, ts_out, mult)
        if symbol.endswith("USDT"):
            c += cost_eng.funding_cost_frac(symbol, side, ts_in, ts_out)
        net = gross - c
        net_r = net / risk_ret
        i_at = min(bisect.bisect_left(s["ts"], ts_in), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else \
            (2 if (np.isfinite(a) and a < 20) else 0)
        rows.append((ts_in, side, entry, ex, gross, c, net, net_r, hold,
                     risk_ret, ts_out, hour_in, reg, 1 if ts_in >= is_end else 0))
    A = np.array(rows, dtype=np.float64)
    pnl = A[:, 7]
    n = len(pnl)
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.empty(n + 1); eq[0] = 10000.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + RISK * pnl[i])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100 if n else 0.0
    is_f = A[:, 13] == 0
    n_is = int(is_f.sum()); n_oos = n - n_is
    exp_is = float(pnl[is_f].mean()) if n_is else 0.0
    exp_oos = float(pnl[~is_f].mean()) if n_oos else 0.0
    pw = pnl[~is_f]
    pf_oos = 0.0
    if n_oos:
        g = pw[pw > 0].sum(); los = abs(pw[pw <= 0].sum())
        pf_oos = float(g / los) if los > 0 else (999.0 if g > 0 else 0.0)
    q_exp = []
    t0, t_is = int(s["ts"][0]), is_end
    for qi in range(6):
        a = t0 + (t_is - t0) * qi / 6.0
        b = t0 + (t_is - t0) * (qi + 1) / 6.0
        m = is_f & (A[:, 0] >= a) & (A[:, 0] < b)
        q_exp.append({"q": qi, "n": int(m.sum()),
                      "exp_R": round(float(pnl[m].mean()), 4) if m.sum() else 0.0})
    reg_counts = {k: int((A[:, 12] == v).sum()) for k, v in (("mid", 0), ("trend", 1), ("range", 2))}
    m = {"scenario": scen["id"], "symbol": symbol, "tf": s["tf"],
         "session": scen["session"], "regime": scen["regime"],
         "family_id": scen["family_id"], "primitive": scen["primitive"],
         "exit_family": scen["exit_family"], "dir": scen["dir"],
         "intel_gate": scen["intel_gate"], "klass": scen["klass"],
         "parent_scenario": scen.get("parent_scenario"),
         "perturb_key": scen.get("perturb_key"),
         "n": n, "win_rate": round(wr, 4), "profit_factor": round(min(pf, 999), 4),
         "expectancy_R": round(float(pnl.mean()), 4),
         "max_dd_pct": round(dd, 2), "mean_cost_frac": round(float(A[:, 5].mean()), 8),
         "n_is": n_is, "exp_R_is": round(exp_is, 4),
         "n_oos": n_oos, "exp_R_oos": round(exp_oos, 4),
         "pf_oos": round(min(pf_oos, 999), 4),
         "quarters_is": q_exp, "regime_counts": reg_counts,
         "avg_hold_bars": round(float(A[:, 8].mean()), 1),
         "skipped_leverage": int(A[0, 10]) if n else 0,
         "is_end": is_end}
    if save_trades and n >= min_n_save:  # v39.1 AF4: min_n_save (executor passes 1 -> per-trade ledger for every counted cell, R36)
        TRADES.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(TRADES / ("%s.npz" % scen["id"]),
                            trades=A, allow_pickle=False)
        m["trades_file"] = "%s.npz" % scen["id"]
    return m


ADX_AT: dict = {}   # (kept for debugging; regime tags come from _ind_cache)


# ------------------------------------------------------------------ main ---
def session_mask(ts: np.ndarray, sess: str) -> np.ndarray:
    spec = SESSION_HOURS[sess]
    if spec is None:
        return np.ones(len(ts), dtype=bool)
    hh = (ts % 86400) // 3600
    lo, hi = spec
    return (hh >= lo) & (hh < hi)


def apply_masks(s: dict, scen: dict, sig: dict, ind: dict, cost_eng: CostEngine,
                bias: np.ndarray | None) -> np.ndarray:
    dirr = np.asarray(sig["dir"]).copy()
    if scen["dir"] == "long":
        dirr = np.where(dirr > 0, 1, 0)
    elif scen["dir"] == "short":
        dirr = np.where(dirr < 0, -1, 0)
    else:
        dirr = np.where(dirr > 0, 1, np.where(dirr < 0, -1, 0))
    if scen["bias"] == "d1" and bias is not None:
        dirr = np.where(dirr * bias > 0, dirr, 0)
    if scen["session"] != "all":
        dirr = np.where(session_mask(s["ts"], scen["session"]), dirr, 0)
    if scen["regime"] == "trend":
        dirr = np.where(np.nan_to_num(ind["adx14"], nan=0) >= 25, dirr, 0)
    elif scen["regime"] == "range":
        dirr = np.where(np.nan_to_num(ind["adx14"], nan=99) < 20, dirr, 0)
    return dirr


def gate_filter(cost_eng: CostEngine, scen: dict, trades: list) -> list:
    if scen["intel_gate"] == "none" or not trades:
        return trades
    out = []
    for t in trades:
        ts_in, side = t[0], t[1]
        if scen["intel_gate"] == "FGATE":
            sym = scen["symbol"]
            if sym in cost_eng.funding:
                fts, rs = cost_eng.funding[sym]
                i = bisect.bisect_right(fts, ts_in) - 1
                if i >= 0:
                    rate = rs[i]
                    if abs(rate) >= FUND_P90[sym] and side * rate > 0:
                        continue      # contra-crowd filter blocks
        else:  # CGATE
            cur = PAIR2COT.get(scen["symbol"])
            if cur and cur in cost_eng.cot:
                dts, z = cost_eng.cot_z(cur)
                i = bisect.bisect_right(dts, ts_in) - 1
                if i >= 0 and not (side * z[i] > 0):
                    continue          # require z-alignment with direction
        out.append(t)
    return out


FUND_P90: dict = {}


def load_series_cached(symbol: str, tf: str, cache: dict) -> dict | None:
    key = (symbol, tf)
    if key not in cache:
        cache[key] = load_series(symbol, tf)
    return cache[key]


def perturb_key(params: dict) -> str | None:
    for k, v in params.items():
        if k == "tp_r":
            continue
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return k
    return "tp_r" if "tp_r" in params else None


def run_scenarios(scens: list, cost_eng: CostEngine, out_path: pathlib.Path,
                  done: set, series_cache: dict, stats: dict, save_npz: bool = True) -> None:
    fh = open(out_path, "a")
    t0 = time.time()
    for k, scen in enumerate(scens):
        sid = scen["id"]
        if sid in done:
            continue
        symbol, tf = scen["symbol"], scen["tf"]
        s = load_series_cached(symbol, tf, series_cache)
        if s is None:
            r = {"scenario": sid, "symbol": symbol, "tf": tf, "n": 0,
                 "missing_data": True, "family_id": scen["family_id"],
                 "intel_gate": scen["intel_gate"], "klass": scen["klass"]}
            fh.write(json.dumps(r) + "\n")
            done.add(sid)
            continue
        ind = _ind_cache.get((symbol, tf))
        if ind is None:
            ind = indicators(s)
            _ind_cache[(symbol, tf)] = ind
        d1 = load_series_cached(symbol, "d1", series_cache)
        bias = d1_bias_map(s, d1)
        P = dict(scen["params"])
        P["_tf"] = tf
        fn = prim.PRIMITIVES.get(scen["primitive"])
        if fn is None:
            r = {"scenario": sid, "error": "unknown_primitive", "n": 0}
            fh.write(json.dumps(r) + "\n")
            done.add(sid)
            continue
        try:
            sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        except Exception as exc:  # noqa: BLE001
            r = {"scenario": sid, "error": "%s: %s" % (type(exc).__name__, exc),
                 "n": 0, "family_id": scen["family_id"],
                 "symbol": symbol, "tf": tf, "intel_gate": scen["intel_gate"]}
            fh.write(json.dumps(r) + "\n")
            done.add(sid)
            stats["errors"] += 1
            continue
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]
        dirr = apply_masks(s, scen, sig, ind, cost_eng, bias)
        mm_height = measured_move_target(s) if scen["exit_family"] == "mm" else None
        trades = replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                             sig.get("flags", {}), scen["exit_family"], ind, mm_height)
        trades = gate_filter(cost_eng, scen, trades)
        r = metrics_and_save(trades, s, ind, cost_eng, symbol, scen,
                             save_trades=save_npz)
        fh.write(json.dumps(r) + "\n")
        done.add(sid)
        stats["done"] += 1
        if stats["done"] % 200 == 0:
            fh.flush()
            el = time.time() - t0
            print("  %d/%d done (%.1fs, %.0f cells/min est)"
                  % (stats["done"], stats.get("total", stats["done"]), el,
                     stats["done"] / max(el, 1e-9) * 60), flush=True)
    fh.flush()
    fh.close()


_ind_cache: dict = {}


def main() -> int:
    global FUND_P90
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["base", "perturb"], default="base")
    ap.add_argument("--max", type=int, default=0)
    ap.add_argument("--ids-file", type=str, default="")
    args = ap.parse_args()
    BAT.mkdir(parents=True, exist_ok=True)
    reg = json.loads(REG.read_text())
    cost_eng = CostEngine()
    for sym, d in cost_eng.funding.items():
        rates = d[1]
        FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    f = json.loads(FUND.read_text())  # refresh funding structures with full series
    cost_eng.funding = {}
    for sym, d in f.get("symbols", {}).items():
        cost_eng.funding[sym] = ([r["t"] for r in d["series"]],
                                 [r["r"] for r in d["series"]])

    out_cells = BAT / ("v10_cells.jsonl" if args.mode == "base" else "v10_perturb.jsonl")
    done = set()
    if out_cells.exists():
        for line in out_cells.read_text().splitlines():
            try:
                done.add(json.loads(line)["scenario"])
            except Exception:
                pass
    if args.mode == "base":
        scens = load_registry()
        print("BASE: %d registry scenarios (%d previously done)"
              % (len(scens), len(done)), flush=True)
        stats = {"done": 0, "errors": 0, "total": len(scens)}
        run_scenarios(scens, cost_eng, out_cells, done, {}, stats)
        print("BASE COMPLETE: %d newly done, %d errors, %.1fs total"
              % (stats["done"], stats["errors"], time.time() - t_start), flush=True)
    else:
        ids = json.loads(pathlib.Path(args.ids_file).read_text())
        by_id = {s["id"]: s for s in load_registry()}
        scens = []
        for sid in ids:
            base = by_id.get(sid)
            if base is None:
                continue
            pk = perturb_key(base["params"])
            v0 = base["params"].get(pk) if pk else None
            if v0 is None:
                continue
            for f_mult, tag in ((0.8, "d20"), (1.2, "u20")):
                if isinstance(v0, int) and not isinstance(v0, bool):
                    v = max(1, int(round(v0 * f_mult)))
                else:
                    v = v0 * f_mult
                s2 = dict(base)
                s2["params"] = dict(base["params"])
                s2["params"][pk] = v
                s2["id"] = "%s__%s" % (sid, tag)
                s2["intel_gate"] = "none"   # perturbation tests the base entry
                s2["parent_scenario"] = sid
                s2["perturb_key"] = pk
                scens.append(s2)
        print("PERTURB: %d runs for %d parents (%d done)"
              % (len(scens), len(ids), len(done)), flush=True)
        stats = {"done": 0, "errors": 0, "total": len(scens)}
        run_scenarios(scens, cost_eng, out_cells, done, {}, stats)
        print("PERTURB COMPLETE: %d newly done, %d errors"
              % (stats["done"], stats["errors"]), flush=True)
    return 0


t_start = time.time()

if __name__ == "__main__":
    raise SystemExit(main())

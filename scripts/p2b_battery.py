#!/usr/bin/env python3
"""PHASE 2B / B3 — STAGED-SCALE REPLAY BATTERY (checkpointed, resume-safe).

Stage 1 SCREEN : exec scenarios x [EURUSD H1, GBPUSD H1, XAUUSD(H1), BTC M5/M15/H1,
                 ETH M5/M15/H1] (+ FX 15m 60d probe cells, labeled short-span)
                 -> prune by cost-adjusted expectancy + sub-period stability.
Stage 2 MATRIX : survivors x complete grid (FX 18 x {1h,1d,1wk}; crypto 22 x
                 {1m,5m,15m,1h,4h,1d}, T3 liquidity-gated).
MC equity paths are counted SEPARATELY from real replay trades, never summed.

Costs: session-weighted spread+commission+slippage (ASSUMED model, 2C-C4 will
replace with broker-calibrated), FX rollover swap, crypto funding 8h.
Every number traces to artifact: cells -> data/battery/cells.jsonl,
trades -> data/battery/trades/*.npz (gitignored), summary -> committed.

Usage:
  python3 scripts/p2b_battery.py --stage 1
  python3 scripts/p2b_battery.py --stage 2 --survivors data/battery/survivors.json
"""
from __future__ import annotations

import argparse
import datetime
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

UNI = ROOT / "data" / "universe"
BAT = ROOT / "data" / "battery"
TRADES_DIR = BAT / "trades"
REGISTRY = ROOT / "data" / "scenarios" / "registry.json"

RISK = 0.01
LEVERAGE_CAP = 10.0

FX = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD", "NZDUSD",
      "EURJPY", "GBPJPY", "EURGBP", "EURAUD", "AUDJPY", "CHFJPY", "EURCHF",
      "GBPCHF", "CADJPY"]
METALS = ["XAUUSD", "XAGUSD"]
CRYPTO_T1 = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT",
             "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"]
CRYPTO_T2 = ["LTCUSDT", "BCHUSDT", "TRXUSDT", "TONUSDT", "NEARUSDT", "APTUSDT", "SUIUSDT"]
CRYPTO_T3 = ["PEPEUSDT", "WIFUSDT", "SHIBUSDT", "BONKUSDT", "FLOKIUSDT"]

# ASSUMED cost model (fractions of notional). 2C-C4 replaces with real broker specs.
COSTS = {
    "fx_major":  {"spread": 0.00010, "comm": 0.00006, "slip": 0.00003, "asia_extra": 0.00006, "rollover_extra": 0.00030, "swap_per_bar": 0.0000015},
    "fx_cross":  {"spread": 0.00015, "comm": 0.00006, "slip": 0.00003, "asia_extra": 0.00008, "rollover_extra": 0.00030, "swap_per_bar": 0.0000020},
    "metal":     {"spread": 0.00035, "comm": 0.00006, "slip": 0.00005, "asia_extra": 0.00010, "rollover_extra": 0.00030, "swap_per_bar": 0.0000030},
    "crypto_t1": {"spread": 0.00040, "comm": 0.00100, "slip": 0.00015, "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},   # funding 0.01%/8h assumption
    "crypto_t2": {"spread": 0.00055, "comm": 0.00100, "slip": 0.00020, "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},
    "crypto_t3": {"spread": 0.00120, "comm": 0.00100, "slip": 0.00040, "asia_extra": 0.0, "rollover_extra": 0.0, "swap_per_bar": 0.0000125},
}


def asset_class(symbol: str) -> str:
    if symbol in FX[:7]:
        return "fx_major"
    if symbol in FX[7:]:
        return "fx_cross"
    if symbol in METALS:
        return "metal"
    if symbol in CRYPTO_T1:
        return "crypto_t1"
    if symbol in CRYPTO_T2:
        return "crypto_t2"
    if symbol in CRYPTO_T3:
        return "crypto_t3"
    return "fx_major"


def source_of(symbol: str, tf: str) -> tuple[str, str]:
    """Return (filename, source)."""
    if symbol in FX or symbol in METALS:
        return UNI / "yahoo" / ("%s_%s.csv.gz" % (symbol, tf)), "yahoo"
    return UNI / "binance" / ("%s_%s.csv.gz" % (symbol, tf)), "binance"


_series_cache: dict = {}


def load_series(symbol: str, tf: str):
    key = (symbol, tf)
    if key in _series_cache:
        return _series_cache[key]
    path, src = source_of(symbol, tf)
    if not path.exists():
        _series_cache[key] = None
        return None
    try:
        import pandas as pd
        df = pd.read_csv(path, compression="gzip")
        arr = df[["ts", "open", "high", "low", "close", "volume"]].to_numpy(dtype=np.float64)
    except Exception:
        _series_cache[key] = None
        return None
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    if len(arr) < 300:
        _series_cache[key] = None
        return None
    s = {
        "ts": arr[:, 0].astype(np.int64),
        "o": arr[:, 1], "h": arr[:, 2], "l": arr[:, 3], "c": arr[:, 4],
        "v": arr[:, 5], "n": len(arr), "source": src, "path": str(path),
    }
    _series_cache[key] = s
    return s


def indicators(s: dict) -> dict:
    ind = {}
    c, h, l, o, v = s["c"], s["h"], s["l"], s["o"], s["v"]
    for n in (20, 50, 200):
        if s["n"] > n:
            ind["ema%d" % n] = prim.ema(c, n)
    ind["atr"] = prim.atr(h, l, c, 14)
    ind["rsi2"] = prim.rsi(c, 2)
    ind["rsi14"] = prim.rsi(c, 14)
    ind["adx14"] = prim.adx(h, l, c, 14)
    ind["vol_ma20"] = prim.ema(v, 20) if s["v"].std() > 0 else None
    vol_log = prim.realized_vol(np.log(np.maximum(c, 1e-12)), 20)
    ind["vol_pct_rank"] = prim.pct_rank(np.nan_to_num(vol_log, nan=0.5), 250)
    from p2b_primitives import sliding_window_view  # v26.1 device-compat shim (math-identical)
    mid, up, dn = prim.bollinger(c, 20, 2.0)
    width = (up - dn) / np.maximum(mid, 1e-12)
    ind["bb_width_pct"] = prim.pct_rank(np.nan_to_num(width, nan=0.5), 100)
    ind["_tf"] = None
    return ind


def exec_cost(asset: str, hour_utc: int, hold_bars: int, bar_minutes: float) -> float:
    cc = COSTS[asset]
    cost = cc["spread"] + cc["comm"] + cc["slip"]
    if 22 <= hour_utc or hour_utc < 7:
        cost += cc["asia_extra"]
    if asset.startswith("fx") or asset == "metal":
        # rollover window 21:00-22:00 UTC
        if hour_utc == 21:
            cost += cc["rollover_extra"]
        n_bars = max(hold_bars, 0)
        cost += cc["swap_per_bar"] * n_bars
    else:
        # crypto funding: 0.01%/8h -> per bar (bar_minutes)
        cost += cc["swap_per_bar"] * (hold_bars * bar_minutes / 480.0)
    return cost


# ------------------------------------------------------------- replay ----
def replay(s: dict, sig: dict, asset: str, stress_mult: float = 1.0) -> dict:
    o, h, l, c, ts = s["o"], s["h"], s["l"], s["c"], s["ts"]
    n = s["n"]
    dirr = sig["dir"]; stops = sig["stop"]; tps = sig["tp"]; flags = sig["flags"]
    a = None
    atr_arr = _ind_cache[s["path"]]["atr"]
    bar_minutes = float(np.median(np.diff(ts))) / 60.0 if n > 1 else 5.0
    warm = 210 if "ema200" in flags else 30
    warm = 250 if flags.get("primitive") in ("tsmom_daily",) else warm
    trades = []
    bal = 10000.0
    equity = [bal]
    in_pos = None
    skipped_leverage = 0
    trail = 0.0
    trail_mult = flags.get("trail_mult", 2.0)
    i = warm
    day_last = None
    while i < n - 1:
        if in_pos is None:
            d = dirr[i]
            if d != 0 and i > warm:
                if flags.get("entry_once"):
                    dk = ts[i] // 86400
                    if dk == day_last:
                        i += 1
                        continue
                    day_last = dk
                entry = o[i + 1]
                side = int(d)
                st = stops[i]
                if st <= 0 or (side == 1 and st >= entry) or (side == -1 and st <= entry):
                    # invalid stop geometry -> use ATR fallback
                    st = entry - side * 1.5 * atr_arr[i]
                tp = tps[i]
                risk_ret = abs(entry - st) / entry
                if risk_ret < 1e-9:
                    i += 1
                    continue
                notional_frac = RISK / risk_ret
                if notional_frac > LEVERAGE_CAP:
                    skipped_leverage += 1
                    i += 1
                    continue
                in_pos = {"side": side, "entry": entry, "st": st, "tp": tp,
                          "open_i": i + 1, "risk_ret": risk_ret,
                          "trail": st if flags.get("trail") else 0.0,
                          "hour_in": int((ts[i + 1] % 86400) // 3600)}
                if in_pos["tp"] <= 0 and not flags.get("trail"):
                    tp_r = flags.get("tp_r", 2.0)
                    if tp_r and tp_r > 0:
                        in_pos["tp"] = entry * (1 + side * tp_r * risk_ret)
            i += 1
            continue
        # --- manage open position from bar i ---
        p = in_pos
        side = p["side"]
        ex = None
        exit_kind = None
        # trail update first
        if flags.get("trail"):
            if side == 1:
                p["trail"] = max(p["trail"], h[i] - trail_mult * atr_arr[i])
                if l[i] <= p["trail"]:
                    ex, exit_kind = p["trail"], "trail"
            else:
                p["trail"] = min(p["trail"] if p["trail"] > 0 else h[i] + trail_mult * atr_arr[i],
                                 l[i] + trail_mult * atr_arr[i])
                if p["trail"] <= 0:
                    p["trail"] = h[i] + trail_mult * atr_arr[i]
                if h[i] >= p["trail"]:
                    ex, exit_kind = p["trail"], "trail"
        if ex is None:
            hit_sl = (l[i] <= p["st"]) if side == 1 else (h[i] >= p["st"])
            hit_tp = p["tp"] > 0 and ((h[i] >= p["tp"]) if side == 1 else (l[i] <= p["tp"]))
            if hit_sl:                                  # conservative: SL wins ties
                ex, exit_kind = p["st"], "sl"
            elif hit_tp:
                ex, exit_kind = p["tp"], "tp"
        if ex is None and flags.get("exit_opposite"):
            lo_e, hi_e = flags["exit_opposite"]
            if side == 1 and c[i] < lo_e[i]:
                ex, exit_kind = c[i], "exit_opposite"
            elif side == -1 and c[i] > hi_e[i]:
                ex, exit_kind = c[i], "exit_opposite"
        if ex is None and flags.get("exit_z") is not None and flags.get("z") is not None:
            z = flags["z"][i]
            if not np.isnan(z):
                if side == 1 and z >= flags["exit_z"]:
                    ex, exit_kind = c[i], "z_exit"
                elif side == -1 and z <= -flags["exit_z"]:
                    ex, exit_kind = c[i], "z_exit"
        if ex is None and flags.get("exit_when") == "vol_flip":
            pass  # handled via trail/stop only in v1 (documented simplification)
        hold = i - p["open_i"]
        if ex is None and flags.get("eod_exit") and flags.get("_day") is not None:
            dk = ts[i] // 86400
            dk_next = (ts[i + 1] // 86400) if i + 1 < n else dk
            if dk_next != dk:
                ex, exit_kind = c[i], "eod"
        if ex is None and flags.get("max_hold", 0) and hold >= flags["max_hold"]:
            ex, exit_kind = c[i], "barrier"
        if ex is None and not flags.get("max_hold") and hold >= 400:
            ex, exit_kind = c[i], "time_stop"
        if ex is None and flags.get("triple_barrier"):
            # vertical barrier handled by max_hold above; R-based TP/SL already set
            pass
        if ex is None and flags.get("be_cuff") and hold >= 1:
            pass
        if ex is not None:
            gross = side * (ex - p["entry"]) / p["entry"]
            hour_out = int((ts[i] % 86400) // 3600)
            cost = exec_cost(asset, p["hour_in"], hold, bar_minutes) * stress_mult
            net = gross - cost
            pnl_r = net / p["risk_ret"]
            bal += bal * RISK * pnl_r
            equity.append(bal)
            trades.append((int(ts[p["open_i"]]), side, p["entry"], ex, gross, cost,
                           net, pnl_r, hold, p["risk_ret"]))
            in_pos = None
        i += 1
    return {"trades": trades, "equity": equity, "balance": bal,
            "skipped_leverage": skipped_leverage}


# ------------------------------------------------------------- metrics ---
def metrics_of(trades: list, equity: list) -> dict:
    n = len(trades)
    if n == 0:
        return {"n": 0}
    pnl = np.array([t[7] for t in trades])
    net = np.array([t[6] for t in trades])
    gross = np.array([t[4] for t in trades])
    cost = np.array([t[5] for t in trades])
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.array(equity)
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) if len(eq) else 0.0
    mu = pnl.mean(); sd = pnl.std() or 1e-9
    quarters = []
    ts0 = trades[0][0]; ts1 = trades[-1][0]
    for q in range(4):
        a = ts0 + (ts1 - ts0) * q / 4.0
        b = ts0 + (ts1 - ts0) * (q + 1) / 4.0
        qtr = [t for t in trades if a <= t[0] < b]
        if qtr:
            qnp = np.array([t[7] for t in qtr])
            gwq = qnp[qnp > 0].sum(); glq = abs(qnp[qnp <= 0].sum())
            qpf = float(gwq / glq) if glq > 0 else (999.0 if gwq > 0 else 0.0)
            quarters.append({"q": q, "n": len(qtr), "pf": round(min(qpf, 999), 3),
                             "exp_R": round(float(qnp.mean()), 4)})
        else:
            quarters.append({"q": q, "n": 0, "pf": 0.0, "exp_R": 0.0})
    # regimes at entry (trend/range by |z| vs ema50, volatile by vol pct)
    return {"n": n, "win_rate": round(wr, 4), "profit_factor": round(min(pf, 999), 4),
            "expectancy_R": round(float(pnl.mean()), 4),
            "expectancy_cost_adj": round(float(net.mean()), 8),
            "mean_exec_cost": round(float(cost.mean()), 8),
            "max_dd_pct": round(dd * 100, 2),
            "avg_hold_bars": round(float(np.mean([t[8] for t in trades])), 1),
            "quarters": quarters,
            "balance": round(float(equity[-1]), 2)}


def run_cell(scen: dict, symbol: str, tf: str, stress_mult: float = 1.0) -> dict | None:
    s = load_series(symbol, tf)
    if s is None:
        return None
    key = s["path"]
    if key not in _ind_cache:
        _ind_cache[key] = indicators(s)
    ind = _ind_cache[key]
    P = dict(scen["params"])
    P["_tf"] = tf
    P["asset_class"] = "crypto" if symbol not in FX and symbol not in METALS else "fx"
    fn = prim.PRIMITIVES[scen["primitive"]]
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"error": "%s: %s" % (type(exc).__name__, exc), "scenario": scen["id"],
                "symbol": symbol, "tf": tf}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    sig["flags"]["tp_r"] = scen["params"].get("tp_r", 2.0) or 2.0
    res = replay(s, sig, asset_class(symbol), stress_mult)
    m = metrics_of(res["trades"], res["equity"])
    m.update({"scenario": scen["id"], "symbol": symbol, "tf": tf,
              "span_days": int((s["ts"][-1] - s["ts"][0]) / 86400),
              "rows": s["n"], "skipped_leverage": res["skipped_leverage"]})
    if res["trades"]:
        TRADES_DIR.mkdir(parents=True, exist_ok=True)
        sha = hashlib.sha256(np.asarray(res["trades"], dtype=np.float64).tobytes()).hexdigest()[:12]
        m["trades_sha12"] = sha
        np.save(TRADES_DIR / ("%s__%s__%s.npy" % (scen["id"], symbol, tf)).replace("/", "_"),
                np.array(res["trades"], dtype=np.float64), allow_pickle=False)
    return m


_ind_cache: dict = {}


# ----------------------------------------------------------------- main ---
def cells_for_stage(stage: int, scenarios: list[dict]) -> list[tuple[dict, str, str]]:
    cells = []
    if stage == 1:
        screen = [("EURUSD", "1h"), ("GBPUSD", "1h"), ("XAUUSD", "1h"),
                  ("BTCUSDT", "5m"), ("BTCUSDT", "15m"), ("BTCUSDT", "1h"),
                  ("ETHUSDT", "5m"), ("ETHUSDT", "15m"), ("ETHUSDT", "1h"),
                  ("EURUSD", "15m"), ("XAUUSD", "15m")]   # 15m FX = 60d probe cells
        for sc in scenarios:
            for sym, tf in screen:
                cells.append((sc, sym, tf))
    else:
        grid = []
        for sym in FX + METALS:
            for tf in ("1h", "1d", "1wk"):
                grid.append((sym, tf))
        for sym in CRYPTO_T1 + CRYPTO_T2:
            for tf in ("1m", "5m", "15m", "1h", "4h", "1d"):
                grid.append((sym, tf))
        for sym in CRYPTO_T3:
            for tf in ("5m", "15m", "1h", "4h", "1d"):   # T3: no M1 (liquidity gate)
                grid.append((sym, tf))
        for sc in scenarios:
            for sym, tf in grid:
                cells.append((sc, sym, tf))
    return cells


def load_cells_state() -> set:
    cells_file = BAT / ("cells1.jsonl" if STAGE == 1 else "cells2.jsonl")
    done = set()
    if cells_file.exists():
        for line in cells_file.read_text().splitlines():
            try:
                r = json.loads(line)
                done.add((r["scenario"], r["symbol"], r["tf"]))
            except Exception:
                pass
    return done


def main() -> int:
    global STAGE
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", type=int, required=True)
    ap.add_argument("--survivors", type=str, default="")
    ap.add_argument("--max-cells", type=int, default=0)
    args = ap.parse_args()
    STAGE = args.stage
    BAT.mkdir(parents=True, exist_ok=True)
    TRADES_DIR.mkdir(parents=True, exist_ok=True)
    registry = json.loads(REGISTRY.read_text())
    if STAGE == 1:
        scenarios = [s for s in registry if s.get("exec")]
    else:
        surv = json.loads(pathlib.Path(args.survivors).read_text())
        by_id = {s["id"]: s for s in registry}
        scenarios = [by_id[i] for i in surv["survivor_ids"] if i in by_id]
    cells = cells_for_stage(STAGE, scenarios)
    done = load_cells_state()
    todo = [c for c in cells if (c[0]["id"], c[1], c[2]) not in done]
    if args.max_cells:
        todo = todo[: args.max_cells]
    print("stage %d: %d cells todo (%d done previously)" % (STAGE, len(todo), len(done)), flush=True)
    out = BAT / ("cells1.jsonl" if STAGE == 1 else "cells2.jsonl")
    t0 = time.time()
    for k, (sc, sym, tf) in enumerate(todo):
        r = run_cell(sc, sym, tf)
        if r is None:
            r = {"scenario": sc["id"], "symbol": sym, "tf": tf, "n": 0, "missing_data": True}
        with open(out, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        if k % 25 == 0 or k == len(todo) - 1:
            el = time.time() - t0
            print("[%d/%d] %s %s %s n=%s PF=%s (%.1fs elapsed)"
                  % (k + 1, len(todo), sc["id"], sym, tf, r.get("n"),
                     r.get("profit_factor", "-"), el), flush=True)
    print("STAGE %d COMPLETE: %d cells in %.1fs" % (STAGE, len(todo), time.time() - t0))
    return 0


STAGE = 1

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Phase 2D-INTEL+ (v9 F5) — 2B-EXT battery re-run with intel gates ACTIVE.

r2 scenario variants (data/scenarios/registry_r2.json, origin=agent_derived_intel):
  <id>__FGATE : funding gate (crypto)   — entry allowed only when measured
                Binance funding percentile is NOT crowded against the trade
                (long: pct<=0.90; short: pct>=0.10). Measured series from
                intel/fetchers/sentiment.funding_history (REAL data).
  <id>__CGATE : COT gate (FX/metals)    — entry allowed only when the weekly
                TFF leveraged-money (FX) / disagg money-manager (metals) net
                z-score is not against a stretched crowd (long: z<=+1;
                short: z>=-1). Release lag +4 days (Friday 15:30 ET) enforced
                against look-ahead.

Cells: crypto screen cells x FGATE variants; FX/metal screen cells x CGATE
variants. Same screen grid as 2B stage-1; prune bar UNCHANGED (pooled cost-adj
expectancy_R>0 AND n>=100 AND >=3/4 quarters exp_R>0 at n>=20).

Costs: crypto trades get a MEASURED funding adjustment (sum of actual signed
8h funding rates over the holding window, direction-aware) applied post-replay
on top of the assumed per-bar funding in p2b_battery; FX/metal costs stay the
assumed table (histdata bid-only; MT5 calibration pending 2C-C4).

Counters: REAL replay trades (cells_ext1.jsonl, checkpointed resume-safe) are
added to the cumulative counter SEPARATELY from Monte-Carlo paths (MC = 0 this
round unless --mc N requested; never summed with real replays).
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import sys
import time

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402

import p2b_battery as base  # noqa: E402
from fetchers import cot as cot_f  # noqa: E402
from fetchers import sentiment as sent_f  # noqa: E402

BAT = base.BAT
REG_R2 = ROOT / "data" / "scenarios" / "registry_r2.json"
EXT_CELLS = BAT / "cells_ext1.jsonl"
EXT_SURV = BAT / "survivors_ext.json"

SCREEN_CRYPTO = [("BTCUSDT", "5m"), ("BTCUSDT", "15m"), ("BTCUSDT", "1h"),
                 ("ETHUSDT", "5m"), ("ETHUSDT", "15m"), ("ETHUSDT", "1h")]
SCREEN_FX = [("EURUSD", "1h"), ("GBPUSD", "1h"), ("XAUUSD", "1h"),
             ("EURUSD", "15m"), ("XAUUSD", "15m")]

COT_RELEASE_LAG_DAYS = 4.0  # Tuesday positions -> Friday 15:30 ET release


# ------------------------------------------------------------ intel series ---
_funding_cache: dict = {}


def funding_frame(symbol: str) -> pd.DataFrame | None:
    """Measured funding history -> DataFrame(ts_sec, rate) or None."""
    if symbol in _funding_cache:
        return _funding_cache[symbol]
    try:
        fh = sent_f.funding_history(symbol)
    except Exception as e:  # noqa: BLE001
        _funding_cache[symbol] = None
        return None
    if not fh.get("ts_ms"):
        _funding_cache[symbol] = None
        return None
    df = pd.DataFrame({"ts": np.array(fh["ts_ms"]) // 1000,
                       "rate": np.array(fh["rate"], dtype=np.float64)})
    df = df.sort_values("ts").reset_index(drop=True)
    # trailing 180-day percentile rank of the latest rate (expanding <60d)
    idx = pd.to_datetime(df["ts"], unit="s")
    s = pd.Series(df["rate"].values, index=idx)

    def pctl(window):
        w = window.values
        return (w <= w[-1]).mean() if len(w) else np.nan

    df["pct"] = s.rolling("180D").apply(pctl, raw=False).values
    df.loc[df.index[:1], "pct"] = 0.5
    df["pct"] = df["pct"].fillna(0.5)
    _funding_cache[symbol] = df
    return df


_cot_cache: dict = {}


def cot_frame(symbol: str) -> pd.DataFrame | None:
    """Weekly net z-score -> DataFrame(release_ts_sec, z) or None."""
    if symbol in _cot_cache:
        return _cot_cache[symbol]
    try:
        cv = cot_f.fetch_symbol(symbol)
    except Exception:  # noqa: BLE001
        _cot_cache[symbol] = None
        return None
    ser = cv.get("series") or []
    if not ser:
        _cot_cache[symbol] = None
        return None
    dts = [datetime.datetime.strptime(r["date"], "%Y-%m-%d").replace(
        tzinfo=datetime.timezone.utc).timestamp() + COT_RELEASE_LAG_DAYS * 86400
        for r in ser]
    df = pd.DataFrame({"ts": np.array(dts, dtype=np.int64),
                       "z": np.array([r.get("z", 0.0) for r in ser], dtype=np.float64)})
    df = df.sort_values("ts").reset_index(drop=True)
    _cot_cache[symbol] = df
    return df


def asof(series_ts: np.ndarray, series_val: np.ndarray, bar_ts: np.ndarray) -> np.ndarray:
    """Forward-fill (as-of) external values onto bars; NaN before first."""
    idx = np.searchsorted(series_ts, bar_ts, side="right") - 1
    out = np.full(len(bar_ts), np.nan)
    ok = idx >= 0
    out[ok] = series_val[idx[ok]]
    return out


# ------------------------------------------------------------------ gates ---
def funding_mask(df: pd.DataFrame | None, bar_ts: np.ndarray, dirs: np.ndarray,
                 mode: str = "p90_contra") -> np.ndarray:
    """1 = entry allowed. mode p90_contra: long blocked when pct>0.90,
    short blocked when pct<0.10. mode extreme_avoid: blocked when |funding|
    in top decile of its own measured history, either direction."""
    allow = np.ones(len(bar_ts), dtype=np.int8)
    if df is None or not len(df):
        return allow
    pct = asof(df["ts"].values, df["pct"].values, bar_ts)
    if mode == "p90_contra":
        long_block = np.nan_to_num(pct, nan=0.5) > 0.90
        short_block = np.nan_to_num(pct, nan=0.5) < 0.10
        allow[(dirs == 1) & long_block] = 0
        allow[(dirs == -1) & short_block] = 0
    elif mode == "extreme_avoid":
        ar = np.abs(df["rate"].values)
        thr = np.nanquantile(ar, 0.90) if len(ar) else np.inf
        fr = asof(df["ts"].values, np.abs(df["rate"].values), bar_ts)
        allow[np.nan_to_num(fr, nan=0.0) >= thr] = 0
    return allow


def cot_mask(df: pd.DataFrame | None, bar_ts: np.ndarray, dirs: np.ndarray,
             mode: str = "z_align") -> np.ndarray:
    """1 = entry allowed. mode z_align: long blocked when z>+1 (crowded long),
    short blocked when z<-1 (crowded short). mode z_extreme_contra: long ONLY
    when z<=-1, short ONLY when z>=+1 (explicit contrarian intel variant)."""
    allow = np.ones(len(bar_ts), dtype=np.int8)
    if df is None or not len(df):
        return allow
    z = np.nan_to_num(asof(df["ts"].values, df["z"].values, bar_ts), nan=0.0)
    if mode == "z_align":
        allow[(dirs == 1) & (z > 1.0)] = 0
        allow[(dirs == -1) & (z < -1.0)] = 0
    elif mode == "z_extreme_contra":
        keep_long = z <= -1.0
        keep_short = z >= 1.0
        allow[(dirs == 1) & (~keep_long)] = 0
        allow[(dirs == -1) & (~keep_short)] = 0
    return allow


# ------------------------------------------------- measured funding cost ----
def measured_funding_cost_signed(df, side, ts_open, hold_bars, bar_minutes):
    """Sum of actual signed funding rates over the holding window, from the
    perspective of the trade side (long pays positive funding). Conservative:
    only POSITIVE funding adds cost; negative funding (receipt) is clamped to
    zero — no imaginary income is ever credited."""
    if df is None or not len(df):
        return None
    end = ts_open + int(hold_bars * bar_minutes * 60)
    seg = df[(df["ts"] >= ts_open) & (df["ts"] < end)]
    if seg.empty:
        return None
    paid = float(seg["rate"].sum()) * (1 if side == 1 else -1)
    return max(paid, 0.0)


# ------------------------------------------------------------------ cells ---
def build_registry_r2() -> None:
    reg = json.loads((ROOT / "data" / "scenarios" / "registry.json").read_text())
    execs = [s for s in reg if s.get("exec")]
    r2 = []
    for s in execs:
        fg = dict(s)
        fg["id"] = s["id"] + "__FGATE"
        fg["origin"] = "agent_derived_intel"
        fg["name"] = (s.get("name") or s["id"]) + " [funding p90-contra gate, measured]"
        fg["source_cite"] = ("intel/fetchers/sentiment.py measured Binance funding history; "
                             "parent scenario " + s["id"] + " (" + str(s.get("source_cite", "")) + ")")
        fg["params"] = dict(s.get("params") or {})
        fg["params"]["intel_gate"] = "funding_p90_contra"
        fg["entry_trigger"] = (s.get("entry_trigger") or "") + \
            " | INTEL GATE: entries blocked when measured Binance funding pctile >0.90 (longs) / <0.10 (shorts)"
        r2.append(fg)
        cg = dict(s)
        cg["id"] = s["id"] + "__CGATE"
        cg["origin"] = "agent_derived_intel"
        cg["name"] = (s.get("name") or s["id"]) + " [COT z-align gate]"
        cg["source_cite"] = ("intel/fetchers/cot.py TFF leveraged-money / disagg money-manager "
                             "weekly z (release lag +4d); parent scenario " + s["id"] +
                             " (" + str(s.get("source_cite", "")) + ")")
        cg["params"] = dict(s.get("params") or {})
        cg["params"]["intel_gate"] = "cot_z_align"
        cg["entry_trigger"] = (s.get("entry_trigger") or "") + \
            " | INTEL GATE: entries blocked when weekly COT z>+1 (longs) / z<-1 (shorts)"
        r2.append(cg)
    REG_R2.write_text(json.dumps(r2, indent=1))
    print("registry_r2: %d variants -> %s" % (len(r2), REG_R2.name), flush=True)


def load_cells_done(path: pathlib.Path) -> set:
    done = set()
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                r = json.loads(line)
                done.add((r["scenario"], r["symbol"], r["tf"]))
            except Exception:
                pass
    return done


def run_ext_cell(scen: dict, symbol: str, tf: str) -> dict | None:
    s = base.load_series(symbol, tf)
    if s is None:
        return {"scenario": scen["id"], "symbol": symbol, "tf": tf,
                "n": 0, "missing_data": True}
    key = s["path"]
    if key not in base._ind_cache:
        base._ind_cache[key] = base.indicators(s)
    ind = base._ind_cache[key]
    P = dict(scen["params"])
    P["_tf"] = tf
    P["asset_class"] = "crypto" if symbol not in base.FX and symbol not in base.METALS else "fx"
    fn = base.prim.PRIMITIVES[scen["primitive"]]
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"error": "%s: %s" % (type(exc).__name__, exc), "scenario": scen["id"],
                "symbol": symbol, "tf": tf}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    sig["flags"]["tp_r"] = scen["params"].get("tp_r", 2.0) or 2.0

    # ---- intel gate mask ----
    gate = scen["params"].get("intel_gate", "")
    dirs = np.asarray(sig["dir"], dtype=np.int8)
    if gate == "funding_p90_contra":
        df = funding_frame(symbol)
        mask = funding_mask(df, s["ts"], dirs, "p90_contra")
        sig["dir"] = (dirs * mask).astype(np.int64)
    elif gate == "cot_z_align":
        df = cot_frame(symbol)
        mask = cot_mask(df, s["ts"], dirs, "z_align")
        sig["dir"] = (dirs * mask).astype(np.int64)

    res = base.replay(s, sig, base.asset_class(symbol))
    trades = res["trades"]
    equity = res["equity"]
    gate_note = None
    # ---- measured funding cost adjustment (crypto only) ----
    if symbol.endswith("USDT") or symbol in ("BTCUSD", "ETHUSD"):
        fdf = funding_frame(symbol)
        if fdf is not None and trades:
            bar_minutes = float(np.median(np.diff(s["ts"]))) / 60.0 if s["n"] > 1 else 5.0
            adj = []
            for t in trades:
                extra = measured_funding_cost_signed(fdf, int(t[1]), int(t[0]),
                                                     int(t[8]), bar_minutes)
                if extra is None:
                    adj.append(t)
                    continue
                gross = t[4]
                cost = t[5] + extra          # assumed funding replaced by measured on top
                net = gross - cost
                pnl_r = net / t[9] if t[9] > 0 else t[7]
                adj.append((t[0], t[1], t[2], t[3], gross, cost, net, pnl_r, t[8], t[9]))
            trades = adj
            bal = 10000.0
            equity = [bal]
            for t in trades:
                bal += bal * base.RISK * t[7]
                equity.append(bal)
            gate_note = "measured_funding_costs_applied"
    m = base.metrics_of(trades, equity)
    m.update({"scenario": scen["id"], "symbol": symbol, "tf": tf,
              "span_days": int((s["ts"][-1] - s["ts"][0]) / 86400),
              "rows": s["n"], "skipped_leverage": res["skipped_leverage"],
              "intel_gate": gate or None, "gate_note": gate_note})
    if trades:
        import hashlib
        sha = hashlib.sha256(np.asarray(trades, dtype=np.float64).tobytes()).hexdigest()[:12]
        m["trades_sha12"] = sha
        base.TRADES_DIR.mkdir(parents=True, exist_ok=True)
        np.save(base.TRADES_DIR / ("%s__%s__%s.npy" % (scen["id"], symbol, tf)).replace("/", "_"),
                np.array(trades, dtype=np.float64), allow_pickle=False)
    return m


def prune_bar(cells: list[dict]) -> list[str]:
    """UNCHANGED 2B bar: pooled cost-adj expectancy_R>0 AND n>=100 AND
    >=3/4 quarters exp_R>0 at n>=20."""
    by_scen: dict = {}
    for c in cells:
        if c.get("error") or c.get("missing_data"):
            continue
        by_scen.setdefault(c["scenario"], []).append(c)
    survivors = []
    for sid, cs in by_scen.items():
        tot_n = sum(c.get("n", 0) for c in cs)
        if tot_n < 100:
            continue
        pnl = []
        for c in cs:
            pnl.append(c.get("expectancy_cost_adj", 0.0) * c.get("n", 0))
        pooled = sum(pnl) / tot_n if tot_n else 0.0
        if pooled <= 0:
            continue
        qs = [q for c in cs for q in (c.get("quarters") or [])]
        qmap: dict = {}
        for q in qs:
            qmap.setdefault(q["q"], []).append(q)
        good = 0
        for q, qs_ in qmap.items():
            nq = sum(x["n"] for x in qs_)
            exp = (sum(x["exp_R"] * x["n"] for x in qs_) / nq) if nq else 0.0
            if nq >= 20 and exp > 0:
                good += 1
        if good >= 3:
            survivors.append(sid)
    return sorted(survivors)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--build-registry", action="store_true")
    ap.add_argument("--stage", type=int, choices=(1, 2), default=1)
    ap.add_argument("--max-cells", type=int, default=0)
    ap.add_argument("--survivors", type=str, default="")
    args = ap.parse_args()

    if args.build_registry:
        build_registry_r2()
        return 0

    if not REG_R2.exists():
        build_registry_r2()
    r2 = json.loads(REG_R2.read_text())
    t0 = time.time()
    done = load_cells_done(EXT_CELLS)
    if args.stage == 1:
        todo = []
        for sc in r2:
            cells = SCREEN_CRYPTO if sc["params"].get("intel_gate") == "funding_p90_contra" else SCREEN_FX
            for sym, tf in cells:
                if (sc["id"], sym, tf) not in done:
                    todo.append((sc, sym, tf))
    else:
        surv = json.loads(pathlib.Path(args.survivors).read_text())
        by_id = {s["id"]: s for s in r2}
        grid = []
        for sym in base.FX + base.METALS:
            for tf in ("1h", "1d", "1wk"):
                grid.append((sym, tf))
        for sym in base.CRYPTO_T1 + base.CRYPTO_T2:
            for tf in ("1m", "5m", "15m", "1h", "4h", "1d"):
                grid.append((sym, tf))
        for sym in base.CRYPTO_T3:
            for tf in ("5m", "15m", "1h", "4h", "1d"):
                grid.append((sym, tf))
        todo = []
        for sid in surv["survivor_ids"]:
            sc = by_id.get(sid)
            if not sc:
                continue
            cells = (base.CRYPTO_T1 + base.CRYPTO_T2 + base.CRYPTO_T3) \
                if sc["params"].get("intel_gate") == "funding_p90_contra" \
                else (base.FX + base.METALS)
            for sym in cells:
                for tf in ("1m", "5m", "15m", "1h", "4h", "1d"):
                    if (sc["id"], sym, tf) not in done:
                        todo.append((sc, sym, tf))
    if args.max_cells:
        todo = todo[: args.max_cells]
    print("stage %d: %d cells todo (%d done previously)" % (args.stage, len(todo), len(done)),
          flush=True)
    out = EXT_CELLS if args.stage == 1 else (BAT / "cells_ext2.jsonl")
    for k, (sc, sym, tf) in enumerate(todo):
        r = run_ext_cell(sc, sym, tf)
        if r is None:
            r = {"scenario": sc["id"], "symbol": sym, "tf": tf, "n": 0, "missing_data": True}
        with open(out, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        if k % 50 == 0 or k == len(todo) - 1:
            print("[%d/%d] %s %s %s n=%s PF=%s exp=%.5f (%.0fs)"
                  % (k + 1, len(todo), sc["id"], sym, tf, r.get("n"),
                     r.get("profit_factor", "-"), r.get("expectancy_cost_adj", 0.0),
                     time.time() - t0), flush=True)
    print("EXT stage %d COMPLETE: %d cells in %.0fs" % (args.stage, len(todo), time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

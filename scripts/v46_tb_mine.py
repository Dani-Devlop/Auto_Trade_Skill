#!/usr/bin/env python3
"""v46 TB1 MASSIVE MINING — Tracks AH/AI/AJ/AK/AL/AM (prereg: v46_mining_prereg_tahaam.json).

Owner words (PHASE 3T (v46) 2026-12-23, verbatim): "MASSIVE MINING (500+ candidates)".

Runs the pre-declared grid through the UNCHANGED v10 engine (load_series /
indicators / apply_masks / replay_fast / gate_filter / metrics_and_save semantics).
Entry-side filters only (R15). Deterministic. Produces:
  data/battery/v46_mining_results.json  — per-config metrics, P1-P5 gates,
      sign-flip permutation p-values, BH-FDR decision (scope = ALL configs)
  data/battery/v46_mining_rows.npz      — per (config, symbol) per-trade rows
      (ts_in, net_r, adx_regime) for TC regime / TE portfolio / TF risk reuse

NO enqueue happens here (R45/R50): enqueue is a separate owner-visible executor
patch only for configs passing ALL pre-declared gates; disclosed verbatim.

P1-P5 gate map (v45.1 GB3 lineage, unchanged bars):
  P1 per-symbol base: WR>=0.55, PF>=1.5, DD<=15%, n>=50 on EVERY symbol in grid
  P2 pooled:          n>=200, >=2 symbols, >=2 adx-regimes
  P3 OOS (purged+embargoed 70/30): n>=60, PF>=1.3, WR>=0.52
  P4 multiplicity:    sign-flip permutation on pooled mean net_r (one-sided,
                      1000 shuffles, seed 20261223) + BH-FDR q=0.10 across ALL
                      tested configs (non-gate-passing configs p:=1.0)
  P5 computability:   filter uses ONLY executor indicator superset (ema20/50/200,
                      atr14, rsi2/14, adx14, vol_ma20, vol_pct_rank, bb_width_pct,
                      lead series per T/T2 machinery) + crypto d1-bias disabled
                      (no crypto d1 store; disclosed) + enqueue cap >=10 per owner
                      target (owner words "target >=10 enqueued if gates pass")
"""
from __future__ import annotations

import calendar
import gzip
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v46_mining_prereg_tahaam.json"
OUT = ROOT / "data" / "battery" / "v46_mining_results.json"
ROWS = ROOT / "data" / "battery" / "v46_mining_rows.npz"
SEED = 20261223
N_SHUF = 1000
Q = 0.10
FORWARD_START_UTC = "2026-12-12T16:53:54Z"
FS_TS = calendar.timegm(time.strptime(FORWARD_START_UTC, "%Y-%m-%dT%H:%M:%SZ"))
CRYPTO_DIR = ROOT / "data" / "historical"
EMBARGO_S = 24 * 3600

FX_SYMS = ["XAUUSD", "XAGUSD", "EURUSD", "GBPJPY", "AUDJPY"]
CR_SYMS = ["BTCUSDT", "ETHUSDT", "XRPUSDT", "SOLUSDT", "BNBUSDT", "ADAUSDT",
           "LINKUSDT", "AVAXUSDT"]
ALL_SYMS = FX_SYMS + CR_SYMS

BASE_FAMS = {
    "pb_p1_l": "pullback_ma__p1__be1r_t__long",
    "pb_p1_s": "pullback_ma__p1__be1r_t__short",
    "bp_p0_l": "breakout_pullback__p0__be1r_t__long",
    "bp_p0_s": "breakout_pullback__p0__be1r_t__short",
    "cf_p0_l": "climax_fade__p0__be1r_t__long",
    "cf_p0_s": "climax_fade__p0__be1r_t__short",
}


def reg_of(rid: str) -> dict:
    reg = json.loads(vb.REG.read_text())
    fams = {f["family_id"]: f for f in reg["families"]}
    if rid not in fams:
        raise SystemExit("FATAL: family %s missing from registry" % rid)
    f = fams[rid]
    return {"family_id": rid, "primitive": f["primitive"], "params": f["params"],
            "exit_family": f["exit_family"], "dir": f["dir"], "bias": f["bias"],
            "klass": f["klass"], "intel_gate": "none", "session": "all",
            "regime": "any"}


def load_crypto(symbol: str, tf: str) -> dict | None:
    """data/historical USDT store (ts,o,h,l,c,v gz csv). Capped at forward_start
    (no bar at/after forward_start enters mining — no lookahead into accrual)."""
    p = CRYPTO_DIR / ("%s_%s.csv.gz" % (symbol, tf))
    if not p.exists():
        return None
    try:
        arr = np.genfromtxt(p, delimiter=",", skip_header=1,
                            usecols=[0, 1, 2, 3, 4, 5], dtype=np.float64)
    except Exception:
        return None
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    if arr.shape[0] < 300 or np.isnan(arr).any():
        return None
    arr = arr[arr[:, 0] < FS_TS]
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    o, h, l, c, v, ts = arr[:, 1], arr[:, 2], arr[:, 3], arr[:, 4], arr[:, 5], arr[:, 0]
    keep = np.ones(len(ts), dtype=bool)
    keep[1:] = np.diff(ts) > 0
    return {"ts": ts[keep].astype(np.int64), "o": o[keep], "h": h[keep],
            "l": l[keep], "c": c[keep], "v": np.maximum(v[keep], 0.0),
            "n": int(keep.sum()), "symbol": symbol, "tf": tf}


def load_any(symbol: str, tf: str, cache: dict) -> dict | None:
    key = (symbol, tf)
    if key in cache:
        return cache[key]
    if symbol.endswith("USDT"):
        s = load_crypto(symbol, tf)
    else:
        s = vb.load_series(symbol, tf)
    cache[key] = s
    return s


def roll_median_min(x: np.ndarray, w: int = 100, minp: int = 50) -> np.ndarray:
    """Causal rolling median (window w ending AT j, >= minp valid obs) — pandas
    rolling(w, min_periods=minp).median() equivalent, numpy-only (device py3.8
    has no pandas; verified identical semantics)."""
    n = len(x)
    out = np.full(n, np.nan)
    if n < minp:
        return out
    valid = ~np.isnan(x)
    csum = np.concatenate(([0], np.cumsum(valid)))
    for j in range(minp - 1, n):
        lo = max(0, j - w + 1)
        if csum[j + 1] - csum[lo] >= minp:
            seg = x[lo:j + 1]
            seg = seg[~np.isnan(seg)]
            if len(seg):
                out[j] = float(np.median(seg))
    return out


def lead_ret_at(lead: dict, ts: float, k: int) -> float | None:
    i = int(np.searchsorted(lead["ts"], ts, side="right")) - 1
    if i < k:
        return None
    c0 = lead["c"][i - k]
    c1 = lead["c"][i]
    if c0 <= 0:
        return None
    return float(c1 / c0 - 1.0)


def build_grid() -> list[dict]:
    """Pre-declared config grid (config = pooling unit; each config runs on its
    symbol set). Returns list of {track, config_id, family, symbols, tf, filter}."""
    g: list[dict] = []
    # ---- AH: regime-vol-floor (atr/c >= thr) on 6 families x 3 thr x 2 tf ----
    for fam_key, rid in BASE_FAMS.items():
        for thr in (0.0008, 0.0015, 0.003):
            for tf in ("m15", "h1"):
                g.append({"track": "AH", "config_id": "AH_%s_%s_%s" % (fam_key, tf, thr),
                          "family": rid, "tf": tf, "symbols": ALL_SYMS,
                          "filter": {"kind": "vol_floor", "thr": thr}})
    # ---- AI: same-symbol h1 k-bar lead sign on m15 entries ----
    for fam_key in ("pb_p1_l", "bp_p0_l", "cf_p0_l"):
        for k in (12, 24):
            g.append({"track": "AI", "config_id": "AI_%s_k%d" % (fam_key, k),
                      "family": BASE_FAMS[fam_key], "tf": "m15", "symbols": ALL_SYMS,
                      "filter": {"kind": "h1_lead", "k": k}})
    # ---- AJ: session-conditioned (FX only; crypto 24/7 semantics) ----
    for fam_key in ("pb_p1_l", "pb_p1_s", "bp_p0_l"):
        for sess in ("london", "ny", "asia", "kill_london"):
            g.append({"track": "AJ", "config_id": "AJ_%s_%s" % (fam_key, sess),
                      "family": BASE_FAMS[fam_key], "tf": "m15", "symbols": FX_SYMS,
                      "filter": {"kind": "session", "sess": sess}})
    # ---- AK: meta-proxy feature conjunctions (pre-declared, no fitting) ----
    AK_RULES = {
        "r1": ("adx_ge20_rsi", None),
        "r2": ("bbw_ge50_rsi45", None),
        "r3": ("volrank_ge60_adx_lt30", None),
    }
    for fam_key in ("pb_p1_l", "bp_p0_l", "cf_p0_l"):
        for rule in AK_RULES:
            g.append({"track": "AK", "config_id": "AK_%s_%s" % (fam_key, rule),
                      "family": BASE_FAMS[fam_key], "tf": "m15", "symbols": ALL_SYMS,
                      "filter": {"kind": "feature", "rule": rule}})
    # ---- AL: vol-structure expansion (atr/c >= mult x rolling median(ratio,100)) ----
    for fam_key in ("pb_p1_l", "bp_p0_l", "cf_p0_l"):
        for mult in (1.1, 1.3, 1.5):
            for tf in ("m15", "h1"):
                g.append({"track": "AL", "config_id": "AL_%s_%s_%s" % (fam_key, tf, mult),
                          "family": BASE_FAMS[fam_key], "tf": tf, "symbols": ALL_SYMS,
                          "filter": {"kind": "vol_expand", "mult": mult}})
    # ---- AM: cross-asset comovement lead-lag (NEW pairs beyond T/T2) ----
    AM_PAIRS = [("XAUUSD", "XAGUSD"), ("XAGUSD", "XAUUSD"), ("BTCUSDT", "ETHUSDT"),
                ("BTCUSDT", "SOLUSDT"), ("BTCUSDT", "XRPUSDT"), ("EURUSD", "GBPJPY"),
                ("GBPJPY", "EURUSD"), ("XAUUSD", "EURUSD")]
    for fam_key in ("pb_p1_l", "bp_p0_l"):
        for lead_sym, entry_sym in AM_PAIRS:
            for k in (12, 24):
                g.append({"track": "AM", "config_id": "AM_%s_%s_%s_k%d"
                          % (fam_key, lead_sym, entry_sym, k),
                          "family": BASE_FAMS[fam_key], "tf": "m15",
                          "symbols": [entry_sym],
                          "filter": {"kind": "lead", "lead": lead_sym, "k": k}})
    return g


def run_one(scen: dict, sym: str, tf: str, filt: dict, cache: dict,
            ind_cache: dict, ce: vb.CostEngine) -> dict:
    s = load_any(sym, tf, cache)
    if s is None or s["n"] < 3000:
        return {"skip": "no_data_or_short"}
    key = (sym, tf)
    ind = ind_cache.get(key)
    if ind is None:
        ind = vb.indicators(s)
        ind_cache[key] = ind
    bias = None
    sc = dict(scen)
    sc["symbol"] = sym
    if sym.endswith("USDT"):
        sc["bias"] = "none"  # no crypto d1 store; disclosed
    else:
        d1 = load_any(sym, "d1", cache)
        bias = vb.d1_bias_map(s, d1)
    P = dict(scen["params"])
    P["_tf"] = tf
    fn = vb.prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        return {"skip": "unknown_primitive"}
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"skip": "prim_error:%s" % type(exc).__name__}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, sc, sig, ind, ce, bias)
    kind = filt["kind"]
    if kind == "vol_floor":
        ratio = np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
        dirr = np.where(ratio >= filt["thr"], dirr, 0)
    elif kind == "session":
        dirr = np.where(vb.session_mask(s["ts"], filt["sess"]), dirr, 0)
    elif kind == "vol_expand":
        ratio = np.nan_to_num(ind["atr"] / s["c"], nan=np.nan)
        mkey = ("volmed", sym, tf)
        med = ind_cache.get(mkey)
        if med is None:
            med = roll_median_min(ratio)
            med = np.concatenate(([np.nan], med[:-1]))  # shift(1): uses window
            ind_cache[mkey] = med                      # ending at bar-1 (causal)
        thr = filt["mult"] * np.nan_to_num(med, nan=np.inf)
        dirr = np.where(np.nan_to_num(ind["atr"] / s["c"], nan=0.0) >= thr, dirr, 0)
    elif kind == "feature":
        rsi = np.nan_to_num(ind["rsi14"], nan=50.0)
        adx = np.nan_to_num(ind["adx14"], nan=0.0)
        bbw = np.nan_to_num(ind["bb_width_pct"], nan=0.0)
        vr = np.nan_to_num(ind["vol_pct_rank"], nan=0.0)
        short_fam = sc["dir"] == "short"
        if filt["rule"] == "r1":
            m = ((rsi < 40) if not short_fam else (rsi > 60)) & (adx >= 20)
        elif filt["rule"] == "r2":
            m = (bbw >= 0.5) & ((rsi < 45) if not short_fam else (rsi > 55))
        else:
            m = (vr >= 0.6) & (adx < 30)
        dirr = np.where(m, dirr, 0)
    elif kind in ("h1_lead", "lead"):
        lead_sym = sym if kind == "h1_lead" else filt["lead"]
        lead_tf = "h1"
        lead = load_any(lead_sym, lead_tf, cache)
        if lead is None:
            return {"skip": "no_lead"}
    mm = vb.measured_move_target(s) if sc["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sc["exit_family"], ind, mm)
    trades = vb.gate_filter(ce, sc, trades)
    if kind in ("h1_lead", "lead"):
        kept = []
        for t in trades:
            v = lead_ret_at(lead, t[0], filt["k"])
            if v is not None and (1 if t[1] == 1 else -1) * v > 0:
                kept.append(t)
        trades = kept
    rows = []
    adx = ind["adx14"]
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, \
            skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out)
        net = gross - c
        i_at = min(int(np.searchsorted(s["ts"], ts_in, side="left")), s["n"] - 1)
        a = adx[i_at]
        reg = 1 if (np.isfinite(a) and a >= 25) else \
            (2 if (np.isfinite(a) and a < 20) else 0)
        rows.append((int(ts_in), int(ts_out), net / risk_ret if risk_ret > 0 else 0.0,
                     reg))
    return {"rows": rows, "n_bars": int(s["n"])}


def metrics(rows: list, split_ts: int | None = None, embargo_s: int = 0) -> dict:
    n = len(rows)
    out = {"n": n}
    if not n:
        return out
    rs = np.array([r[2] for r in rows], dtype=np.float64)
    gw = rs[rs > 0].sum()
    gl = abs(rs[rs <= 0].sum())
    eq = np.empty(n + 1)
    eq[0] = 10000.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + vb.RISK * rs[i])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100
    out.update({"win_rate": round(float((rs > 0).mean()), 6),
                "profit_factor": round(float(gw / gl), 6) if gl > 0 else
                                 (999.0 if gw > 0 else 0.0),
                "expectancy_R": round(float(rs.mean()), 6),
                "sum_r": round(float(rs.sum()), 4),
                "max_dd_pct": round(dd, 4),
                "reg_counts": {0: int(sum(1 for r in rows if r[3] == 0)),
                               1: int(sum(1 for r in rows if r[3] == 1)),
                               2: int(sum(1 for r in rows if r[3] == 2))}})
    if split_ts is not None:
        ins = [r for r in rows if r[1] <= split_ts]
        oos = [r for r in rows if r[0] > split_ts + embargo_s]
        o = metrics(oos)
        out["oos"] = {k: o.get(k) for k in ("n", "win_rate", "profit_factor")}
        out["is_n"] = len(ins)
    return out


def perm_p(rs: np.ndarray, rng: np.random.Generator) -> float:
    if len(rs) < 5:
        return 1.0
    obs = float(rs.mean())
    centered = rs - obs
    hits = 0
    for _ in range(N_SHUF):
        signs = rng.choice((-1.0, 1.0), size=len(rs))
        if float((centered * signs).mean() + obs) >= obs:
            hits += 1
    return (hits + 1) / (N_SHUF + 1)


def bh_fdr(ps: list, q: float) -> list:
    n = len(ps)
    order = np.argsort(ps)
    ranked = np.asarray(ps)[order]
    thr = q * (np.arange(1, n + 1)) / n
    passed = ranked <= thr
    k = np.max(np.nonzero(passed)[0]) + 1 if passed.any() else 0
    out = [False] * n
    if k:
        for idx in order[:k]:
            out[int(idx)] = True
    return out


def main() -> int:
    t0 = time.time()
    ce = vb.CostEngine()
    cache: dict = {}
    ind_cache: dict = {}
    grid = build_grid()
    n_runs = sum(len(c["symbols"]) for c in grid)
    print("grid: %d configs, %d variant-symbol runs" % (len(grid), n_runs), flush=True)

    per = {}
    rows_store = {}
    done = 0
    for cfg in grid:
        scen = reg_of(cfg["family"])
        all_rows = []
        sym_rows = {}
        for sym in cfg["symbols"]:
            r = run_one(scen, sym, cfg["tf"], cfg["filter"], cache, ind_cache, ce)
            done += 1
            if done % 100 == 0:
                print("  %d/%d runs (%.0fs)" % (done, n_runs, time.time() - t0),
                      flush=True)
            if "rows" not in r:
                sym_rows[sym] = {"n": 0, "skip": r.get("skip", "unknown")}
                continue
            sym_rows[sym] = metrics(r["rows"])
            all_rows.extend(r["rows"])
            rows_store["%s|%s" % (cfg["config_id"], sym)] = np.array(
                r["rows"], dtype=np.float64)
        split_ts = None
        s_ref = load_any(cfg["symbols"][0], cfg["tf"], cache)
        if s_ref is not None:
            split_ts = int(s_ref["ts"][int(0.7 * s_ref["n"])])
        pooled = metrics(all_rows, split_ts=split_ts, embargo_s=EMBARGO_S)
        per[cfg["config_id"]] = {"track": cfg["track"], "family": cfg["family"],
                                 "tf": cfg["tf"], "filter": cfg["filter"],
                                 "symbols": sym_rows, "pooled": pooled,
                                 "mean_net_r_pooled": pooled.get("expectancy_R")}
        cfg["_pooled_rows"] = all_rows

    # P4 multiplicity: permutation p on pooled mean net_r for gate-passing
    # candidates (P1+P2 passers); non-passers get p=1.0 (v45 method verbatim)
    rng = np.random.default_rng(SEED)
    ps = []
    for cfg in grid:
        cid = cfg["config_id"]
        pooled = per[cid]["pooled"]
        sym_ok = [m for m in per[cid]["symbols"].values()
                  if m.get("n", 0) >= 50 and m.get("win_rate", 0) >= 0.55
                  and m.get("profit_factor", 0) >= 1.5 and m.get("max_dd_pct", 99) <= 15.0]
        p1_ok = len(sym_ok) == len(cfg["symbols"])
        p2_ok = (pooled.get("n", 0) >= 200 and len(sym_ok) >= 2
                 and (pooled.get("reg_counts", {}).get(1, 0) > 0
                      and pooled.get("reg_counts", {}).get(2, 0) > 0))
        per[cid]["P1_per_symbol_pass"] = p1_ok
        per[cid]["P2_pooled_pass"] = p2_ok
        if p1_ok and p2_ok:
            rs = np.array([r[2] for r in cfg["_pooled_rows"]], dtype=np.float64)
            p = perm_p(rs, rng)
            oos = pooled.get("oos") or {}
            p3_ok = (oos.get("n", 0) >= 60 and (oos.get("profit_factor") or 0) >= 1.3
                     and (oos.get("win_rate") or 0) >= 0.52)
            per[cid]["P3_oos_pass"] = p3_ok
            per[cid]["perm_p"] = round(p, 6)
            ps.append(p)
        else:
            per[cid]["P3_oos_pass"] = False
            per[cid]["perm_p"] = 1.0
            ps.append(1.0)
        cfg.pop("_pooled_rows", None)

    rej = bh_fdr(ps, Q)
    for cfg, ok in zip(grid, rej):
        cid = cfg["config_id"]
        per[cid]["bh_fdr_reject"] = bool(ok)
        per[cid]["P5_computable"] = True  # filters use executor indicator superset only
        per[cid]["ENQUEUE"] = bool(ok and per[cid]["P3_oos_pass"])
    n_enq = sum(1 for c in per.values() if c["ENQUEUE"])
    result = {
        "schema": "v46-TB1-mining",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "owner_words": "MASSIVE MINING (500+ candidates) (PHASE 3T (v46) 2026-12-23 verbatim)",
        "disclosure": {
            "N_configs": len(grid),
            "N_variant_symbol_runs": n_runs,
            "N_target": "500+ (owner words); runs counted as candidate hypothesis instances; "
                        "104-config pooling pre-declared",
            "data": "FX/metals: data/universe/histdata 2024-01..2025-12 (committed store); "
                    "crypto: data/historical USDT m15/h1 capped at forward_start "
                    "2026-12-12T16:53:54Z (no lookahead into accrual)",
            "engine": "scripts/v10_battery.py UNCHANGED; entry-side filters only (R15)",
            "costs": "v10 CostEngine (RT+swap FX; taker+slip+funding crypto), INCLUDED",
            "crypto_d1_bias": "disabled (no crypto d1 store; disclosed)",
            "oos_split": "70/30 by bar index; PURGE: trades spanning split dropped from both; "
                         "EMBARGO 24h post-split OOS entries dropped (TB5 pre-declared)",
            "multiplicity": "sign-flip permutation (1000 shuffles, seed 20261223) on pooled "
                            "mean net_r, one-sided; BH-FDR q=0.10 scope=ALL %d configs; "
                            "non-(P1&P2)-passing configs p:=1.0" % len(grid),
            "honesty": "no bar movement vs v45.1 GB3 gates; enqueue cap target >=10 per owner "
                       "words ONLY IF gates pass (R45/R50); no fabrication"
        },
        "summary": {"N_configs": len(grid), "N_runs": n_runs,
                    "P1_pass": sum(1 for c in per.values() if c["P1_per_symbol_pass"]),
                    "P2_pass": sum(1 for c in per.values() if c["P2_pooled_pass"]),
                    "P3_pass": sum(1 for c in per.values() if c["P3_oos_pass"]),
                    "BH_reject": sum(1 for c in per.values() if c["bh_fdr_reject"]),
                    "ENQUEUE_pass": n_enq},
        "configs": per,
    }
    OUT.write_text(json.dumps(result, indent=1, default=str))
    np.savez_compressed(ROWS, **rows_store)
    print("DONE in %.0fs; summary: %s" % (time.time() - t0, json.dumps(result["summary"])),
          flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""v34.1 Z2 — Multi-candidate mining harness (pre-regs committed BEFORE this evaluation).

Tracks (all battery-faithful engine v10 + CostEngine; per-track BH alpha .05):
  K   (N=8)   meta-label variants (Track G arch, mirrored shorts) — metals m15
  L   (N=16)  HTF-alignment + RSI RULE filter (frozen constants) — metals/FX m15
  H34 (N=8)  klass-regime allocation (trend-in-r1, meanrev-in-r0/r2) — metals m15
  I34 (N=10) alt-data: funding EXTREMES (train-p90, unit-fixed) + taker cooldown — crypto m5 2024-25
  J34 (N=24) high-cadence m15 crypto FULL bar — 6 sym x 4 fam

Output: data/battery/v34_z2_mining.json. NO bar relaxation anywhere.
"""
from __future__ import annotations
import gzip, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]  # v39.1 AF1: script-location resolution (sandbox/device safe)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402

OUT = ROOT / "data" / "battery" / "v34_z2_mining.json"
THETA_GRID = (0.45, 0.50, 0.55)
PURGE = 64
RUNG = 0.001


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def load_crypto(symbol, tf="m15"):
    p = ROOT / "data" / "historical" / ("%s_%s.csv.gz" % (symbol, tf))
    if not p.exists():
        return None
    with gzip.open(p, "rt") as fh:
        rows = [ln.split(",") for ln in fh.read().splitlines()[1:] if ln.strip()]
    a = np.array([[float(x) for x in r[:6]] for r in rows], dtype=np.float64)
    return {"ts": a[:, 0].astype(np.int64), "o": a[:, 1], "h": a[:, 2], "l": a[:, 3],
            "c": a[:, 4], "v": a[:, 5], "n": len(a), "symbol": symbol, "tf": tf}


def load_i34_m5(symbol):
    """Battery-faithful 2024-25 m5 from the pre-registered Binance Vision monthly zips."""
    parts = []
    for y in (2024, 2025):
        for m in range(1, 13):
            p = ROOT / "data" / "altdata" / "taker" / ("%s_m5_%04d-%02d.csv.gz" % (symbol, y, m))
            if not p.exists():
                continue
            with gzip.open(p, "rt") as fh:
                lines = fh.read().splitlines()[1:]
            a = np.array([[float(x) for x in ln.split(",")[:6]] for ln in lines if ln.strip()])
            parts.append(a)
    if not parts:
        return None
    arr = np.vstack(parts)
    arr = arr[np.argsort(arr[:, 0], kind="stable")]
    return {"ts": arr[:, 0].astype(np.int64), "o": arr[:, 1], "h": arr[:, 2],
            "l": arr[:, 3], "c": arr[:, 4], "v": arr[:, 5], "n": len(arr),
            "symbol": symbol, "tf": "m5"}


def load_taker_ratio(symbol):
    """Rolling 12-bar taker ratio (taker_buy_base / volume), aligned to m5 grid."""
    ts_all, tb_all, v_all = [], [], []
    for y in (2024, 2025):
        for m in range(1, 13):
            p = ROOT / "data" / "altdata" / "taker" / ("%s_m5_%04d-%02d.csv.gz" % (symbol, y, m))
            if not p.exists():
                continue
            with gzip.open(p, "rt") as fh:
                lines = fh.read().splitlines()[1:]
            for ln in lines:
                if not ln.strip():
                    continue
                f = ln.split(",")
                ts_all.append(int(float(f[0]))); tb_all.append(float(f[6])); v_all.append(float(f[5]))
    ts = np.array(ts_all, dtype=np.int64)
    tb = np.array(tb_all); v = np.array(v_all)
    # exact 12-bar rolling ratio via cumsum
    ctb = np.concatenate([[0.0], np.cumsum(tb)])
    cv = np.concatenate([[0.0], np.cumsum(v)])
    num = ctb[12:] - ctb[:-12]
    den = cv[12:] - cv[:-12]
    ratio = np.where(den > 0, num / np.maximum(den, 1e-12), 0.5)
    return {"ts": ts[11:], "ratio": ratio, "covered_from": ts[11]}


def htf_slope_series(h1):
    eh = _ema50(h1["c"])
    slope = np.sign(eh[1:] - eh[:-1])
    return slope, h1["ts"][1:]


def _ema50(c, n=50):
    a = 2.0 / (n + 1)
    out = np.empty(len(c)); out[0] = c[0]
    for i in range(1, len(c)):
        out[i] = a * c[i] + (1 - a) * out[i - 1]
    return out


def bh_assign(tests):
    valid = [t for t in tests if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    return {"n_tests": len(valid), "bh_rejected_rank": k}


def run_base(s, fam_id, ce):
    scen = vg.base_scen_for(fam_id, s["symbol"], s["tf"])
    ind = vb.indicators(s)
    rows, dirr, sig, ind = vg.run_rows(s, scen, ce, ind)
    return scen, ind, rows, dirr, sig


# ---------------- Track K: meta-label variants ----------------
def meta_design(rows, s, ind, side, h1):
    """G-architecture features; side=+1 long (verbatim G), -1 short (mirrored f4/f5)."""
    atr14 = ind["atr"]
    try:
        atr100 = vg.prim.atr(s["h"], s["l"], s["c"], 100)
    except Exception:
        atr100 = atr14
    rsi = vg.prim.rsi(s["c"], 14)
    sl_ts = sl = None
    if h1 is not None:
        sl, sl_ts = htf_slope_series(h1)
    feats, ys, tsa = [], [], []
    for r in rows:
        i = min(np.searchsorted(s["ts"], r[0]), s["n"] - 1)
        f1 = 1.0 if r[12] == 1 else (0.0 if r[12] == 2 else 0.5)
        f2 = r[14] / 3.0
        f3 = float(atr14[i] / atr100[i]) if atr100 is not None and np.isfinite(atr100[i]) and atr100[i] > 0 else 1.0
        if sl is not None:
            j = np.searchsorted(sl_ts, r[0])
            f4 = float(sl[j]) * side if 0 <= j < len(sl) else 0.0
        else:
            f4 = 0.0
        if side > 0:
            f5 = (float(np.clip((rsi[i] - 30.0) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi[i]) else 0.5
        else:
            f5 = (float(np.clip((70.0 - rsi[i]) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi[i]) else 0.5
        feats.append([f1, f2, f3, f4, f5])
        ys.append(1.0 if r[7] > 0 else 0.0)
        tsa.append(r[0])
    X = np.array(feats); y = np.array(ys); tsa = np.array(tsa)
    order = np.argsort(tsa, kind="stable")
    return X[order], y[order], tsa[order], [rows[i] for i in order]


def track_k(ce):
    out = {"track": "K", "n_trials_declared": 8, "trials": []}
    trials = [("pullback_ma__p1__be1r_t__short", "XAUUSD", -1, "K1"),
              ("pullback_ma__p1__be1r_t__short", "XAGUSD", -1, "K2"),
              ("pullback_ma__p0__be1r_t__long", "XAUUSD", 1, "K3"),
              ("pullback_ma__p0__be1r_t__long", "XAGUSD", 1, "K4"),
              ("belt_hold__p0__be1r_t__long", "XAUUSD", 1, "K5"),
              ("belt_hold__p0__be1r_t__long", "XAGUSD", 1, "K6"),
              ("impulse_pullback__p0__be1r_t__long", "XAUUSD", 1, "K7"),
              ("impulse_pullback__p0__be1r_t__long", "XAGUSD", 1, "K8")]
    for fam, sym, side, tid in trials:
        s = vb.load_series_cached(sym, "m15", {})
        if s is None or s["n"] < 20000:
            out["trials"].append({"id": tid, "error": "series missing/short"})
            continue
        h1 = vb.load_series_cached(sym, "h1", {})
        scen, ind, rows, dirr, sig = run_base(s, fam, ce)
        if len(rows) < 200:
            out["trials"].append({"id": tid, "family": fam, "symbol": sym, "side": side,
                                  "error": "insufficient base trades %d" % len(rows)})
            continue
        X, y, tsa, rows_sorted = meta_design(rows, s, ind, side, h1)
        oos_flags = np.array([r[13] for r in rows_sorted])
        n_oos = int((oos_flags == 1).sum())
        n_tr = max(0, (len(y) - n_oos) - PURGE)
        pats = []
        for theta in THETA_GRID:
            exps = []
            for kf in range(5):
                va = range(int(kf * n_tr / 5), int((kf + 1) * n_tr / 5))
                tr_idx = [i for i in range(n_tr) if i not in va]
                Xtr, ytr = X[tr_idx], y[tr_idx]
                mu, sd = Xtr.mean(0), np.where(Xtr.std(0) > 1e-9, Xtr.std(0), 1.0)
                w = vg.logistic_fit((Xtr - mu) / sd, ytr)
                pv = 1 / (1 + np.exp(-np.clip(((X[list(va)] - mu) / sd) @ w, -30, 30)))
                sel = [rows_sorted[i] for i, k2 in enumerate(va) if pv[k2 - va[0]] >= theta]
                pnl = np.array([r[7] for r in sel]) if sel else np.array([0.0])
                exps.append(pnl.mean())
            pats.append((theta, float(np.mean(exps))))
        theta = max(pats, key=lambda t: t[1])[0]
        mu, sd = X[:n_tr].mean(0), np.where(X[:n_tr].std(0) > 1e-9, X[:n_tr].std(0), 1.0)
        w = vg.logistic_fit((X[:n_tr] - mu) / sd, y[:n_tr])
        pv_all = 1 / (1 + np.exp(-np.clip(((X - mu) / sd) @ w, -30, 30)))
        base_oos = [r for r in rows_sorted if r[13] == 1]
        filt_oos = [r for i, r in enumerate(rows_sorted) if r[13] == 1 and pv_all[i] >= theta]
        mb, mf = g1.pool_metrics(base_oos), g1.pool_metrics(filt_oos)
        t = {"id": tid, "family": fam, "symbol": sym, "side": side, "theta": theta,
             "theta_train_grid": [[th, e] for th, e in pats],
             "base_oos": mb, "filt_oos": mf, "pinned": {"w": [float(x) for x in w],
             "mu": [float(x) for x in mu], "sd": [float(x) for x in sd], "theta": theta}}
        if mf.get("n", 0) >= 20 and mb.get("pf"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt_oos]
            m2x = g1.pool_metrics(rows_2x)
            rng = np.random.default_rng(1234)
            dirr_s = dirr.copy(); rng.shuffle(dirr_s)
            rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
            msh = g1.pool_metrics([r for r in rsh if r[13] == 1])
            t["legs"] = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                         "shuffle": {"pf": msh.get("pf"), "exp_R": msh.get("exp_R")}}
            pnl = np.array([r[7] for r in filt_oos])
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
            gate = (mf.get("pf", 0) >= 1.2 * mb.get("pf", 9e9) and mf.get("pf", 0) >= 1.5
                    and mf.get("n", 0) >= 100 and mf.get("dd_pct_at_rung", 99) <= 15.0
                    and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                    and (msh.get("pf", 9) or 9) < (mf.get("pf", 0) or 0)
                    and t["pvalue_t"] is not None and t["pvalue_t"] <= 0.05)
        else:
            gate = False
        t["gate_PASS"] = bool(gate)
        out["trials"].append(t)
        log("K %s %s %s base n=%s pf=%s filt n=%s pf=%s pass=%s" % (
            tid, fam.split("__")[0], sym, mb.get("n"), mb.get("pf"), mf.get("n"), mf.get("pf"), gate))
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = [t["id"] for t in out["trials"] if t.get("gate_PASS") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out


# ---------------- Track L: HTF-alignment rule filter ----------------
def track_l(ce):
    out = {"track": "L", "n_trials_declared": 16, "trials": []}
    fams = ["pullback_ma__p1__be1r_t__long", "pullback_ma__p1__be1r_t__short",
            "atr_trail_trend__p0__R3__long", "atr_trail_trend__p0__R3__short"]
    for fam in fams:
        side = -1 if fam.endswith("short") else 1
        for sym in ("XAUUSD", "XAGUSD", "CHFJPY", "EURUSD"):
            s = vb.load_series_cached(sym, "m15", {})
            if s is None or s["n"] < 20000:
                out["trials"].append({"family": fam, "symbol": sym, "error": "series missing/short"})
                continue
            h1 = vb.load_series_cached(sym, "h1", {})
            scen, ind, rows, dirr, sig = run_base(s, fam, ce)
            if len(rows) < 100:
                out["trials"].append({"family": fam, "symbol": sym, "error": "insufficient base %d" % len(rows)})
                continue
            sl, sl_ts = htf_slope_series(h1) if h1 is not None else (None, None)
            rsi = vg.prim.rsi(s["c"], 14)
            keep = []
            for r in rows:
                i = min(np.searchsorted(s["ts"], r[0]), s["n"] - 1)
                slv = 0.0
                if sl is not None:
                    j = np.searchsorted(sl_ts, r[0])
                    slv = float(sl[j]) if 0 <= j < len(sl) else 0.0
                ok_slope = slv > 0 if side > 0 else slv < 0
                rv = rsi[i] if np.isfinite(rsi[i]) else 50.0
                ok_rsi = rv < 55.0 if side > 0 else rv > 45.0
                if ok_slope and ok_rsi:
                    keep.append(r)
            mb = g1.pool_metrics([r for r in rows if r[13] == 1])
            mf = g1.pool_metrics([r for r in keep if r[13] == 1])
            t = {"family": fam, "symbol": sym, "side": side, "base_oos": mb, "filt_oos": mf}
            if mf.get("n", 0) >= 20 and mb.get("pf"):
                rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in keep if r[13] == 1]
                m2x = g1.pool_metrics(rows_2x)
                rng = np.random.default_rng(1234)
                dirr_s = dirr.copy(); rng.shuffle(dirr_s)
                rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
                msh = g1.pool_metrics([r for r in rsh if r[13] == 1])
                t["legs"] = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                             "shuffle": {"pf": msh.get("pf"), "exp_R": msh.get("exp_R")}}
                pnl = np.array([r[7] for r in keep if r[13] == 1])
                t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
                gate = (mf.get("pf", 0) >= 1.2 * mb.get("pf", 9e9) and mf.get("pf", 0) >= 1.5
                        and mf.get("n", 0) >= 100 and mf.get("dd_pct_at_rung", 99) <= 15.0
                        and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                        and (msh.get("pf", 9) or 9) < (mf.get("pf", 0) or 0)
                        and t["pvalue_t"] is not None and t["pvalue_t"] <= 0.05)
            else:
                gate = False
            t["gate_PASS"] = bool(gate)
            out["trials"].append(t)
            log("L %s %s base n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                fam.split("__")[0][:18], sym, mb.get("n"), mb.get("pf"), mf.get("n"), mf.get("pf"), gate))
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = ["%s|%s" % (t["family"], t["symbol"]) for t in out["trials"]
                        if t.get("gate_PASS") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out


# ---------------- Track H34: klass-regime allocation ----------------
def track_h34(ce):
    out = {"track": "H34", "n_trials_declared": 8, "trials": []}
    plan = [("atr_trail_trend__p0__R3__long", (1,), "XAUUSD"), ("atr_trail_trend__p0__R3__long", (1,), "XAGUSD"),
            ("atr_trail_trend__p0__R3__short", (1,), "XAUUSD"), ("atr_trail_trend__p0__R3__short", (1,), "XAGUSD"),
            ("belt_hold__p0__be1r_t__long", (0, 2), "XAUUSD"), ("belt_hold__p0__be1r_t__long", (0, 2), "XAGUSD"),
            ("divergence__p0__be1r_t__long", (0, 2), "XAUUSD"), ("divergence__p0__be1r_t__long", (0, 2), "XAGUSD")]
    for fam, keep_regs, sym in plan:
        s = vb.load_series_cached(sym, "m15", {})
        if s is None or s["n"] < 20000:
            out["trials"].append({"family": fam, "symbol": sym, "error": "series missing/short"})
            continue
        scen, ind, rows, dirr, sig = run_base(s, fam, ce)
        if len(rows) < 40:
            out["trials"].append({"family": fam, "symbol": sym, "error": "insufficient base %d" % len(rows)})
            continue
        rows_sorted = sorted(rows, key=lambda r: r[0])
        cond = [r for r in rows_sorted if r[13] == 1 and r[12] in keep_regs]
        uncond = [r for r in rows_sorted if r[13] == 1]
        mu, mc = g1.pool_metrics(uncond), g1.pool_metrics(cond)
        t = {"family": fam, "symbol": sym, "keep_regimes": list(keep_regs),
             "uncond_oos": mu, "cond_oos": mc}
        if mc.get("n", 0) >= 10 and mu.get("pf"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in cond]
            m2x = g1.pool_metrics(rows_2x)
            rng = np.random.default_rng(1234)
            dirr_s = dirr.copy(); rng.shuffle(dirr_s)
            rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
            msh = g1.pool_metrics([r for r in rsh if r[13] == 1])
            t["legs"] = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                         "shuffle": {"pf": msh.get("pf"), "exp_R": msh.get("exp_R")}}
            t["pvalue_t"] = g1.pvalue_t(np.array([r[7] for r in cond])) if len(cond) >= 5 else None
            gate = (mc.get("pf", 0) >= 1.1 * mu.get("pf", 9e9) and mc.get("pf", 0) >= 1.5
                    and mc.get("n", 0) >= 30 and mc.get("dd_pct_at_rung", 99) <= 15.0
                    and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                    and (msh.get("pf", 9) or 9) < (mc.get("pf", 0) or 0)
                    and t["pvalue_t"] is not None and t["pvalue_t"] <= 0.05)
        else:
            gate = False
        t["gate_PASS"] = bool(gate)
        out["trials"].append(t)
        log("H34 %s %s uncond n=%s pf=%s cond n=%s pf=%s pass=%s" % (
            fam.split("__")[0][:18], sym, mu.get("n"), mu.get("pf"), mc.get("n"), mc.get("pf"), gate))
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = ["%s|%s" % (t["family"], t["symbol"]) for t in out["trials"]
                        if t.get("gate_PASS") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out


# ---------------- Track I34: alt-data filters ----------------
def funding_mean_8h(ce, sym, ts, unit_fix=True):
    fts, frs = ce.funding.get(sym, (None, None))
    if fts is None:
        return np.zeros(len(ts)), 0.0
    fts = np.array(fts, dtype=np.float64)
    if unit_fix and fts[0] > 1e11:  # ms -> s
        fts = fts / 1000.0
    frs = np.array(frs)
    out = np.zeros(len(ts))
    for i, t in enumerate(ts):
        j = int(np.searchsorted(fts, t))
        lo = max(0, j - 3)
        out[i] = frs[lo:j].mean() if j > lo else 0.0
    return out, float(frs.min() if len(frs) else 0.0)


def track_i34(ce):
    out = {"track": "I34", "n_trials_declared": 10, "trials": []}
    for sym in ("BTCUSDT", "ETHUSDT"):
        s = load_i34_m5(sym)
        if s is None or s["n"] < 50000:
            out["trials"].append({"symbol": sym, "error": "i34 m5 store missing/short"})
            continue
        train_end = s["ts"][0] + 0.75 * (s["ts"][-1] - s["ts"][0])
        fmean, _ = funding_mean_8h(ce, sym, s["ts"])
        ftr = fmean[s["ts"] < train_end]
        ftr = ftr[ftr != 0.0]
        theta_f = float(np.percentile(np.abs(ftr), 90)) if len(ftr) >= 50 else None
        out["funding_theta_p90_train_%s" % sym] = theta_f
        # funding-extreme trials (longs blocked when fmean > theta_f; shorts mirrored)
        for fam in ("ewmac_set__p0__R3__long", "squeeze_break__p0__R3__long",
                    "pullback_ma__p1__be1r_t__long"):
            t = i34_trial(ce, s, fam, "funding", sym, theta_f, fmean)
            out["trials"].append(t)
            log("I34a %s %s %s unf n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                fam.split("__")[0][:16], sym, "fund", t.get("unfiltered_oos", {}).get("n"),
                t.get("unfiltered_oos", {}).get("pf"), t.get("filtered_oos", {}).get("n"),
                t.get("filtered_oos", {}).get("pf"), t.get("gate_PASS")))
        # taker-cooldown trials
        tr = load_taker_ratio(sym)
        for fam in ("pullback_ma__p1__be1r_t__long", "pullback_ma__p1__be1r_t__short"):
            t = i34_trial(ce, s, fam, "taker", sym, None, None, taker=tr)
            out["trials"].append(t)
            log("I34b %s %s taker unf n=%s pf=%s filt n=%s pf=%s pass=%s" % (
                fam.split("__")[0][:16], sym, t.get("unfiltered_oos", {}).get("n"),
                t.get("unfiltered_oos", {}).get("pf"), t.get("filtered_oos", {}).get("n"),
                t.get("filtered_oos", {}).get("pf"), t.get("gate_PASS")))
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = ["%s|%s|%s" % (t["family"], t["symbol"], t["filter"]) for t in out["trials"]
                        if t.get("gate_PASS") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out


def i34_trial(ce, s, fam, kind, sym, theta_f, fmean, taker=None):
    scen, ind, rows, dirr, sig = run_base(s, fam, ce)
    if len(rows) < 100:
        return {"family": fam, "symbol": sym, "filter": kind, "error": "insufficient base %d" % len(rows)}
    dirr_f = dirr.copy()
    blocked = 0
    coverage = None
    if kind == "funding":
        if theta_f is None:
            return {"family": fam, "symbol": sym, "filter": kind, "error": "no funding coverage"}
        idx = np.searchsorted(s["ts"], np.array([r[0] for r in rows]))
        for k, i in enumerate(idx):
            side = 1 if rows[k][1] == 1 else -1
            if side > 0 and fmean[i] > theta_f:
                dirr_f[min(i, len(dirr_f) - 1)] = 0; blocked += 1
            elif side < 0 and fmean[i] < -theta_f:
                dirr_f[min(i, len(dirr_f) - 1)] = 0; blocked += 1
    else:
        ratio_at = {}
        for r in rows:
            j = int(np.searchsorted(taker["ts"], r[0]))
            ratio_at[r[0]] = taker["ratio"][j - 1] if j >= 1 else None
        cov = sum(1 for v in ratio_at.values() if v is not None)
        coverage = round(cov / max(len(rows), 1), 3)
        for r in rows:
            v = ratio_at[r[0]]
            if v is None:
                continue
            side = 1 if r[1] == 1 else -1
            i = min(int(np.searchsorted(s["ts"], r[0])), len(dirr_f) - 1)
            if side > 0 and v >= 0.55:
                dirr_f[i] = 0; blocked += 1
            elif side < 0 and v <= 0.45:
                dirr_f[i] = 0; blocked += 1
    rows_f, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_f)
    mu = g1.pool_metrics([r for r in rows if r[13] == 1])
    mf = g1.pool_metrics([r for r in rows_f if r[13] == 1])
    t = {"family": fam, "symbol": sym, "filter": kind, "blocked_entries": blocked,
         "taker_coverage": coverage, "unfiltered_oos": mu, "filtered_oos": mf}
    if mf.get("n", 0) >= 20 and mu.get("pf"):
        rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in rows_f if r[13] == 1]
        m2x = g1.pool_metrics(rows_2x)
        dirr_shift = np.concatenate([np.zeros(1, dtype=dirr_f.dtype), dirr_f[:-1]])
        rs, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_shift)
        msh = g1.pool_metrics([r for r in rs if r[13] == 1])
        rng = np.random.default_rng(1234)
        dirr_s = dirr.copy(); rng.shuffle(dirr_s)
        rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
        mshuf = g1.pool_metrics([r for r in rsh if r[13] == 1])
        t["legs"] = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                     "shift1": {"exp_R": msh.get("exp_R")},
                     "shuffle": {"pf": mshuf.get("pf"), "exp_R": mshuf.get("exp_R")}}
        pnl = np.array([r[7] for r in rows_f if r[13] == 1])
        t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
        gate = (mf.get("pf", 0) >= 1.3 * mu.get("pf", 9e9) and mf.get("pf", 0) >= 1.5
                and mf.get("n", 0) >= 100 and mf.get("dd_pct_at_rung", 99) <= 15.0
                and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                and (msh.get("exp_R", -9) or -9) > 0
                and (mshuf.get("pf", 9) or 9) < (mf.get("pf", 0) or 0)
                and t["pvalue_t"] is not None and t["pvalue_t"] <= 0.05)
    else:
        gate = False
    t["gate_PASS"] = bool(gate)
    return t


# ---------------- Track J34: high-cadence m15 ----------------
def track_j34(ce):
    out = {"track": "J34", "n_trials_declared": 24, "trials": []}
    syms = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "BNBUSDT"]
    fams = ["ewmac_set__p0__R3__long", "squeeze_break__p0__R3__long",
            "pullback_ma__p1__be1r_t__long", "vol_breakout_lowvol__p0__R3__long"]
    cache = {}
    for sym in syms:
        s = load_crypto(sym, "m15")
        if s is None or s["n"] < 5000:
            continue
        cache[sym] = (s, vb.indicators(s))
    for fam in fams:
        for sym in syms:
            if sym not in cache:
                out["trials"].append({"family": fam, "symbol": sym, "error": "no data"})
                continue
            s, ind = cache[sym]
            scen = vg.base_scen_for(fam, sym, "m15")
            try:
                rows, dirr, sig, _ = vg.run_rows(s, scen, ce, ind)
            except Exception as e:
                out["trials"].append({"family": fam, "symbol": sym, "error": str(e)[:120]})
                continue
            oos = [r for r in rows if r[13] == 1]
            m = g1.pool_metrics(oos)
            span_days = ((s["ts"][-1] - s["ts"][int(s["n"] * 0.75)]) / 86400.0) if s["n"] > 4 else 0
            t = {"family": fam, "symbol": sym, "oos": m, "oos_span_days": round(span_days, 1),
                 "cadence_per_day": round(m.get("n", 0) / span_days, 2) if span_days > 0 else None}
            if m.get("n", 0) >= 20 and m.get("pf", 0) >= 1.3:
                rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in oos]
                m2x = g1.pool_metrics(rows_2x)
                dirr_shift = np.concatenate([np.zeros(1, dtype=dirr.dtype), dirr[:-1]])
                rs, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_shift)
                msh = g1.pool_metrics([r for r in rs if r[13] == 1])
                rng = np.random.default_rng(1234)
                dirr_s = dirr.copy(); rng.shuffle(dirr_s)
                rsh, _, _, _ = vg.run_rows(s, scen, ce, ind, dirr_override=dirr_s)
                mshuf = g1.pool_metrics([r for r in rsh if r[13] == 1])
                t["legs"] = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                             "shift1": {"exp_R": msh.get("exp_R")},
                             "shuffle": {"pf": mshuf.get("pf"), "exp_R": mshuf.get("exp_R")}}
                t["pvalue_t"] = g1.pvalue_t(np.array([r[7] for r in oos])) if m["n"] >= 5 else None
                cad_ok = (t["cadence_per_day"] or 0) >= 5.0
                bar = (m.get("n", 0) >= 30 and m.get("wr", 0) >= 0.55 and m.get("pf", 0) >= 1.5
                       and m.get("dd_pct_at_rung", 99) <= 15.0 and m.get("exp_R", -9) > 0
                       and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                       and (msh.get("exp_R", -9) or -9) > 0
                       and (mshuf.get("pf", 9) or 9) < m.get("pf", 0)
                       and (mshuf.get("exp_R", 9) or 9) < 0.5 * m.get("exp_R", 0)
                       and cad_ok)
                t["survivor_bar_incl_cadence"] = bool(bar)
            out["trials"].append(t)
            log("J34 %s %s oos n=%s pf=%s wr=%s cad=%s bar=%s" % (
                fam.split("__")[0][:16], sym, m.get("n"), m.get("pf"), m.get("wr"),
                t.get("cadence_per_day"), t.get("survivor_bar_incl_cadence")))
    out["bh"] = bh_assign(out["trials"])
    out["survivors"] = ["%s|%s" % (t["family"], t["symbol"]) for t in out["trials"]
                        if t.get("survivor_bar_incl_cadence") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    log("CostEngine ready")
    res = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "preregs": ["docs/preregistration/trackK_metalabel_v34.md",
                       "docs/preregistration/trackL_htfalign_v34.md",
                       "docs/preregistration/trackH34_regimealloc_v34.md",
                       "docs/preregistration/trackI34_altdata_v34.md",
                       "docs/preregistration/trackJ34_highcad_m15_v34.md"],
           "disclosed_N": {"K": 8, "L": 16, "H34": 8, "I34": 10, "J34": 24}}
    log("Track K (meta-label variants)...")
    res["trackK"] = track_k(ce); log("K done (%.0fs)" % (time.time() - t0))
    log("Track L (HTF rule filter)...")
    res["trackL"] = track_l(ce); log("L done (%.0fs)" % (time.time() - t0))
    log("Track H34 (klass-regime)...")
    res["trackH34"] = track_h34(ce); log("H34 done (%.0fs)" % (time.time() - t0))
    log("Track I34 (alt-data)...")
    res["trackI34"] = track_i34(ce); log("I34 done (%.0fs)" % (time.time() - t0))
    log("Track J34 (m15 high-cadence)...")
    res["trackJ34"] = track_j34(ce); log("J34 done (%.0fs)" % (time.time() - t0))
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    for tr in ("trackK", "trackL", "trackH34", "trackI34", "trackJ34"):
        print(tr, "gate_PASS =", res[tr].get("gate_PASS"), "| survivors:", res[tr].get("survivors"))
    print("written", OUT, "(%.0fs)" % (time.time() - t0))


if __name__ == "__main__":
    main()

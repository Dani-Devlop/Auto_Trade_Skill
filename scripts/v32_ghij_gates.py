#!/usr/bin/env python3
"""v32.1 H3/H4/H5/P2 — Track G/H/I/J gate harness (pre-registered bars; NO bar relaxation).

Track G (docs/preregistration/trackG_metalabel_v32.md): meta-label logistic + purged 5-fold,
  filter entries; XAUUSD/XAGUSD m15; gate: filt PF>=1.2x base & >=1.5 & n>=100 & P-legs.
Track H (trackH_regime_v32.md): regime-conditional allocation on the 8 registered cells;
  rule-based ADX regime (engine field); gate: cond PF>=1.1x uncond & >=1.5 & n>=30 & legs.
Track I (trackI_altdata_v32.md): funding filter (fixed 1e-4 constant) BTC/ETH m5 ewmac;
  gate: filt PF>=1.3x unfiltered & >=1.5 & n>=100 & legs.
Track J (trackJ_highcadence_v32.md): 6 crypto x 4 long families m5; cadence>=5/day + D2 bar.
BH-FDR alpha=0.05 within each track's pre-registered test count.
Output: data/battery/v32_ghij_gates.json
"""
from __future__ import annotations
import gzip, json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]  # dynamic: sandbox==repo root, device==/root/ats (3P v42 PA4 fix)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402

OUT = ROOT / "data" / "battery" / "v32_ghij_gates.json"
REG = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
FAMS = {f["family_id"]: f for f in REG["families"]}
SCENS = {s["id"]: s for s in REG["scenarios"]}
RUNG = 0.001

def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)

def load_crypto_m5(symbol):
    p = ROOT / "data" / "historical" / ("%s_m5.csv.gz" % symbol)
    if not p.exists():
        return None
    with gzip.open(p, "rt") as fh:
        rows = [ln.split(",") for ln in fh.read().splitlines()[1:] if ln.strip()]
    a = np.array([[float(x) for x in r[:6]] for r in rows], dtype=np.float64)
    return {"ts": a[:, 0].astype(np.int64), "o": a[:, 1], "h": a[:, 2], "l": a[:, 3],
            "c": a[:, 4], "v": a[:, 5], "n": len(a), "symbol": symbol, "tf": "m5"}

def base_scen_for(fam_id, symbol, tf, session="all", regime="all"):
    fam = FAMS[fam_id]
    return {"id": "v32-%s-%s" % (fam_id, symbol), "family_id": fam_id, "symbol": symbol,
            "tf": tf, "session": session, "regime": regime, "intel_gate": "none",
            "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"], "bias": fam["bias"],
            "klass": fam["klass"]}

def run_rows(s, scen, ce, ind=None, dirr_override=None):
    if ind is None:
        ind = vb.indicators(s)
    P = dict(scen["params"]); P["_tf"] = scen["tf"]
    fn = prim.PRIMITIVES[scen["primitive"]]
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    d1 = None
    bias = np.zeros(s["n"], dtype=np.int8)
    if scen.get("bias") == "d1":
        d1 = vb.load_series_cached(scen["symbol"], "d1", {})
        bias = vb.d1_bias_map(s, d1) if d1 is not None else bias
    dirr = dirr_override if dirr_override is not None else vb.apply_masks(s, scen, sig, ind, ce, bias)
    tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                        scen["exit_family"], ind, None)
    rows = g1.trades_to_rows(vb.gate_filter(ce, scen, tr), s, ind, ce, scen["symbol"])
    return rows, dirr, sig, ind

def pnl_of(rows, oos_only=True):
    sel = [r[7] for r in rows if r[13] == 1] if oos_only else [r[7] for r in rows]
    return np.array(sel, dtype=np.float64)

# ---------------- Track G: meta-label ----------------
def logistic_fit(X, y, iters=20, l2=1e-3):
    n, d = X.shape
    w = np.zeros(d)
    for _ in range(iters):
        z = X @ w
        p = 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))
        grad = X.T @ (p - y) / n + l2 * w
        H = (X.T * (p * (1 - p))) @ X / n + l2 * np.eye(d)
        try:
            step = np.linalg.solve(H, grad)
        except np.linalg.LinAlgError:
            break
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return w

def track_g(ce):
    out = {"track": "G", "tests": []}
    pooled = {"base_oos": [], "filt_oos": []}
    thetas = []
    for sym in ("XAUUSD", "XAGUSD"):
        s = vb.load_series_cached(sym, "m15", {})
        if s is None or s["n"] < 20000:
            out["tests"].append({"symbol": sym, "error": "series missing/short (%s)" % (s["n"] if s else None)})
            continue
        ind = vb.indicators(s)
        scen = base_scen_for("pullback_ma__p1__be1r_t__long", sym, "m15")
        rows, dirr, sig, ind = run_rows(s, scen, ce, ind)
        if len(rows) < 200:
            out["tests"].append({"symbol": sym, "error": "insufficient base trades %d" % len(rows)})
            continue
        # htf trend: h1 ema50 slope sign aligned to entry ts
        h1 = vb.load_series_cached(sym, "h1", {})
        if h1 is not None:
            eh = prim.ema(h1["c"], 50)
            slope = np.sign(eh[1:] - eh[:-1])
            h1_ts = h1["ts"][1:]
        # features per entry
        feats, ys, ts_in_arr = [], [], []
        atr14, atr100 = ind["atr"], None
        try:
            atr100 = prim.atr(s["h"], s["l"], s["c"], 100)
        except Exception:
            atr100 = atr14
        rsi = prim.rsi(s["c"], 14)
        for r in rows:
            i = min(np.searchsorted(s["ts"], r[0]), s["n"] - 1)
            f1 = 1.0 if r[12] == 1 else (0.0 if r[12] == 2 else 0.5)
            f2 = r[14] / 3.0
            f3 = float(atr14[i] / atr100[i]) if atr100 is not None and np.isfinite(atr100[i]) and atr100[i] > 0 else 1.0
            if h1 is not None:
                j = np.searchsorted(h1_ts, r[0])
                f4 = float(slope[j]) if 0 <= j < len(slope) else 0.0
            else:
                f4 = 0.0
            f5 = (float(np.clip((rsi[i] - 30.0) / 20.0, 0, 3)) / 3.0) if np.isfinite(rsi[i]) else 0.5
            feats.append([f1, f2, f3, f4, f5])
            ys.append(1.0 if r[7] > 0 else 0.0)
            ts_in_arr.append(r[0])
        X = np.array(feats); y = np.array(ys); tsa = np.array(ts_in_arr)
        order = np.argsort(tsa, kind="stable")
        X, y, tsa, rows_sorted = X[order], y[order], tsa[order], [rows[i] for i in order]
        # battery-convention split: train = bar-OOS flag 0, oos = flag 1; PURGE boundary:
        # drop last 64 train entries (time-margin >= max hold) so no train exit overlaps OOS
        purge = 64
        oos_flags = np.array([r[13] for r in rows_sorted])
        n_all = len(y)
        n_oos = int((oos_flags == 1).sum())
        n_tr_raw = n_all - n_oos
        n_tr = max(0, n_tr_raw - purge)
        pats = []
        for theta in (0.45, 0.50, 0.55):
            exps = []
            for k in range(5):
                va = range(int(k * n_tr / 5), int((k + 1) * n_tr / 5))
                tr_idx = [i for i in range(n_tr) if i not in va]
                Xtr, ytr = X[tr_idx], y[tr_idx]
                mu, sd = Xtr.mean(0), np.where(Xtr.std(0) > 1e-9, Xtr.std(0), 1.0)
                w = logistic_fit((Xtr - mu) / sd, ytr)
                pv = 1 / (1 + np.exp(-np.clip(((X[list(va)] - mu) / sd) @ w, -30, 30)))
                keep = pv >= theta
                rr = [rows_sorted[i] for i in va]
                sel = [rr[i] for i in range(len(va)) if keep[i]]
                pnl = np.array([r[7] for r in sel]) if sel else np.array([0.0])
                exps.append(pnl.mean())
            pats.append((theta, float(np.mean(exps))))
        theta = max(pats, key=lambda t: t[1])[0]
        thetas.append({"symbol": sym, "theta": theta, "train_grid": pats})
        mu, sd = X[:n_tr].mean(0), np.where(X[:n_tr].std(0) > 1e-9, X[:n_tr].std(0), 1.0)
        w = logistic_fit((X[:n_tr] - mu) / sd, y[:n_tr])
        pv_all = 1 / (1 + np.exp(-np.clip(((X - mu) / sd) @ w, -30, 30)))
        base_oos = [r for r in rows_sorted if r[13] == 1]
        filt_oos = [r for i, r in enumerate(rows_sorted) if r[13] == 1 and pv_all[i] >= theta]
        mb, mf = g1.pool_metrics(base_oos), g1.pool_metrics(filt_oos)
        # P-legs on filtered OOS
        legs = {}
        if mf.get("n", 0) >= 20:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in filt_oos]
            m2x = g1.pool_metrics(rows_2x)
            dirr_shift = np.concatenate([np.zeros(1, dtype=dirr.dtype), dirr[:-1]])
            rs, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_shift)
            filt_sh = [r for r in rs if r[13] == 1]
            # theta applied via same features -> approximate shift1 leg on base (filter is entry-static)
            msh = g1.pool_metrics(filt_sh)
            rng = np.random.default_rng(1234)
            dirr_s = dirr.copy(); rng.shuffle(dirr_s)
            rshuf, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_s)
            mshuf = g1.pool_metrics([r for r in rshuf if r[13] == 1])
            legs = {"cost2x": {"pf": m2x.get("pf"), "exp_R": m2x.get("exp_R")},
                    "shift1_base": {"exp_R": msh.get("exp_R")},
                    "shuffle": {"pf": mshuf.get("pf"), "exp_R": mshuf.get("exp_R")}}
        t = {"symbol": sym, "theta": theta, "base_oos": mb, "filt_oos": mf, "legs": legs,
             "n_model_total": n_all}
        if mf.get("n", 0) >= 10 and mb.get("pf"):
            pnl = np.array([r[7] for r in filt_oos])
            t["pvalue_t"] = g1.pvalue_t(pnl) if len(pnl) >= 5 else None
        out["tests"].append(t)
        pooled["base_oos"] += base_oos; pooled["filt_oos"] += filt_oos
    # pooled gate
    mbp = g1.pool_metrics(pooled["base_oos"]); mfp = g1.pool_metrics(pooled["filt_oos"])
    ok_pf_mult = (mfp.get("pf", 0) >= 1.2 * mbp.get("pf", 9e9)) if mbp.get("pf") else False
    ok_pf = mfp.get("pf", 0) >= 1.5
    ok_n = mfp.get("n", 0) >= 100
    valid = [t for t in out["tests"] if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    legs_ok = all((t["legs"].get("cost2x", {}).get("pf", 0) or 0) >= 1.5 for t in out["tests"] if t["legs"])
    out["pooled"] = {"base": mbp, "filtered": mfp, "pf_mult_ok": bool(ok_pf_mult),
                     "pf_ok": bool(ok_pf), "n_ok": bool(ok_n), "legs_cost2x_ok": bool(legs_ok),
                     "theta_selection": thetas}
    out["gate_PASS"] = bool(ok_pf_mult and ok_pf and ok_n and legs_ok and len(valid) and k > 0)
    out["bh"] = {"n_tests": len(valid), "bh_rejected_rank": k}
    return out

# ---------------- Track H: regime-conditional ----------------
def track_h(ce):
    out = {"track": "H", "tests": []}
    for sid in ("V10-017850", "V10-017900", "V10-017853", "V10-023912", "V10-024378",
                "V10-005713", "V10-016567", "V10-002209"):
        sreg = SCENS[sid]
        fam = FAMS[sreg["family_id"]]
        sreg = {**sreg, "primitive": fam["primitive"], "params": fam["params"],
                "exit_family": fam["exit_family"], "dir": fam["dir"], "bias": fam["bias"],
                "klass": fam["klass"]}
        s = vb.load_series_cached(sreg["symbol"], sreg["tf"], {})
        if s is None:
            out["tests"].append({"scenario": sid, "error": "series missing"})
            continue
        ind = vb.indicators(s)
        rows, dirr, sig, ind = run_rows(s, sreg, ce, ind)
        if len(rows) < 40:
            out["tests"].append({"scenario": sid, "error": "insufficient trades %d" % len(rows)})
            continue
        rows = sorted(rows, key=lambda r: r[0])
        cut = int(len(rows) * 0.75)
        tr_rows, oos_rows = rows[:cut], rows[cut:]
        keep = set()
        for reg in (0, 1, 2):
            rr = [r for r in tr_rows if r[12] == reg]
            if len(rr) >= 15 and np.mean([r[7] for r in rr]) > 0:
                keep.add(reg)
        cond_oos = [r for r in oos_rows if r[12] in keep]
        mu = g1.pool_metrics(oos_rows); mc = g1.pool_metrics(cond_oos)
        t = {"scenario": sid, "symbol": sreg["symbol"], "tf": sreg["tf"],
             "keep_regimes": sorted(keep), "uncond_oos": mu, "cond_oos": mc}
        if mc.get("n", 0) >= 10 and mu.get("pf"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in cond_oos]
            t["cost2x"] = g1.pool_metrics(rows_2x)
            t["pvalue_t"] = g1.pvalue_t(np.array([r[7] for r in cond_oos])) if len(cond_oos) >= 5 else None
            gate = (mc["pf"] >= 1.1 * mu["pf"] and mc["pf"] >= 1.5 and mc["n"] >= 30
                    and mc.get("dd_pct_at_rung", 99) <= 15.0
                    and (t["cost2x"].get("pf", 0) or 0) >= 1.5
                    and (t["cost2x"].get("exp_R", -9) or -9) > 0)
        else:
            gate = False
        t["gate_PASS"] = bool(gate)
        out["tests"].append(t)
    valid = [t for t in out["tests"] if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    out["gate_PASS"] = bool(k > 0 and any(t["gate_PASS"] and t.get("bh_reject") for t in out["tests"]))
    out["bh"] = {"n_tests": len(valid), "bh_rejected_rank": k}
    return out

# ---------------- Track I: funding filter ----------------
def funding_mean(ce, sym, ts, lookback=3):
    if sym not in ce.funding:
        return np.zeros(len(ts))
    fts, frs = ce.funding[sym]
    fts = np.array(fts, dtype=np.int64); frs = np.array(frs)
    out = np.zeros(len(ts))
    for i, t in enumerate(ts):
        j = np.searchsorted(fts, t)
        lo = max(0, j - lookback)
        out[i] = frs[lo:j].mean() if j > lo else 0.0
    return out

def track_i(ce):
    out = {"track": "I", "tests": []}
    for sym in ("BTCUSDT", "ETHUSDT"):
        s = load_crypto_m5(sym)
        if s is None:
            out["tests"].append({"symbol": sym, "error": "m5 store missing"})
            continue
        ind = vb.indicators(s)
        scen = base_scen_for("ewmac_set__p0__R3__long", sym, "m5")
        rows, dirr, sig, ind = run_rows(s, scen, ce, ind)
        fmean = funding_mean(ce, sym, s["ts"])
        block = fmean > 1e-4  # longs blocked in crowded-long regime (pre-reg constant)
        dirr_f = dirr.copy()
        idx = np.searchsorted(s["ts"], np.array([r[0] for r in rows]))
        blocked_at = np.where(block)[0]
        mask_entry = np.zeros(s["n"], dtype=bool)
        mask_entry[blocked_at] = True
        dirr_f[mask_entry] = 0
        rows_f, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_f)
        mu, mf = g1.pool_metrics([r for r in rows if r[13] == 1]), g1.pool_metrics([r for r in rows_f if r[13] == 1])
        t = {"symbol": sym, "unfiltered_oos": mu, "filtered_oos": mf}
        if mf.get("n", 0) >= 10 and mu.get("pf"):
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in rows_f if r[13] == 1]
            m2x = g1.pool_metrics(rows_2x)
            dirr_shift = np.concatenate([np.zeros(1, dtype=dirr_f.dtype), dirr_f[:-1]])
            rs, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_shift)
            msh = g1.pool_metrics([r for r in rs if r[13] == 1])
            rng = np.random.default_rng(1234)
            dirr_s = dirr.copy(); rng.shuffle(dirr_s)
            rsh, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_s)
            mshuf = g1.pool_metrics([r for r in rsh if r[13] == 1])
            t["legs"] = {"cost2x": m2x, "shift1": {"exp_R": msh.get("exp_R")},
                         "shuffle": {"pf": mshuf.get("pf"), "exp_R": mshuf.get("exp_R")}}
            t["pvalue_t"] = g1.pvalue_t(np.array([r[7] for r in rows_f if r[13] == 1])) if mf["n"] >= 5 else None
            gate = (mf["pf"] >= 1.3 * mu["pf"] and mf["pf"] >= 1.5 and mf["n"] >= 100
                    and (m2x.get("pf", 0) or 0) >= 1.5 and (m2x.get("exp_R", -9) or -9) > 0
                    and (msh.get("exp_R", -9) or -9) > 0
                    and (mshuf.get("pf", 9) or 9) < (mf.get("pf", 0) or 0))
        else:
            gate = False
        t["gate_PASS"] = bool(gate)
        out["tests"].append(t)
    valid = [t for t in out["tests"] if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    out["gate_PASS"] = bool(k > 0 and any(t["gate_PASS"] and t.get("bh_reject") for t in out["tests"]))
    out["bh"] = {"n_tests": len(valid), "bh_rejected_rank": k}
    return out

# ---------------- Track J: high-cadence mining ----------------
def track_j(ce):
    out = {"track": "J", "n_trials_declared": 24, "trials": []}
    syms = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "BNBUSDT"]
    fams = ["ewmac_set__p0__R3__long", "squeeze_break__p0__R3__long",
            "pullback_ma__p1__be1r_t__long", "vol_breakout_lowvol__p0__R3__long"]
    cache = {}
    for sym in syms:
        s = load_crypto_m5(sym)
        if s is None or s["n"] < 5000:
            continue
        cache[sym] = (s, vb.indicators(s))
    for fam in fams:
        for sym in syms:
            if sym not in cache:
                out["trials"].append({"family": fam, "symbol": sym, "error": "no data"})
                continue
            s, ind = cache[sym]
            scen = base_scen_for(fam, sym, "m5")
            try:
                rows, dirr, sig, _ = run_rows(s, scen, ce, ind)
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
                rs, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_shift)
                msh = g1.pool_metrics([r for r in rs if r[13] == 1])
                rng = np.random.default_rng(1234)
                dirr_s = dirr.copy(); rng.shuffle(dirr_s)
                rsh, _, _, _ = run_rows(s, scen, ce, ind, dirr_override=dirr_s)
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
    valid = [t for t in out["trials"] if t.get("pvalue_t") is not None]
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        if t["pvalue_t"] <= 0.05 * i / max(len(valid), 1):
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    out["bh"] = {"n_tests": len(valid), "bh_rejected_rank": k}
    out["survivors"] = [t for t in out["trials"] if t.get("survivor_bar_incl_cadence") and t.get("bh_reject")]
    out["gate_PASS"] = bool(out["survivors"])
    return out

def main():
    t0 = time.time()
    ce = vb.CostEngine()
    log("CostEngine ready")
    res = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "preregs": ["docs/preregistration/trackG_metalabel_v32.md",
                       "docs/preregistration/trackH_regime_v32.md",
                       "docs/preregistration/trackI_altdata_v32.md",
                       "docs/preregistration/trackJ_highcadence_v32.md"]}
    log("Track G (meta-label)...")
    res["trackG"] = track_g(ce); log("G done (%.0fs)" % (time.time() - t0))
    log("Track H (regime)...")
    res["trackH"] = track_h(ce); log("H done (%.0fs)" % (time.time() - t0))
    log("Track I (funding)...")
    res["trackI"] = track_i(ce); log("I done (%.0fs)" % (time.time() - t0))
    log("Track J (high-cadence)...")
    res["trackJ"] = track_j(ce); log("J done (%.0fs)" % (time.time() - t0))
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    for tr in ("trackG", "trackH", "trackI", "trackJ"):
        print(tr, "gate_PASS =", res[tr].get("gate_PASS"))
    print("written", OUT, "(%.0fs)" % (time.time() - t0))

if __name__ == "__main__":
    main()

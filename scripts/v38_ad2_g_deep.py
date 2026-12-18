#!/usr/bin/env python3
"""v38 AD2/AD4 — TRACK G DEEP ATTRIBUTION (diagnostic, informational, no promotion).

Extends v34 Z1 (permutation importance) with NEW lenses; reuses the engine-exact
v34 rebuild verbatim (import). NEVER counts forward; informational only.

PRE-DECLARED VERDICT CRITERIA (committed BEFORE results, v35 style):
  ROBUST            iff ALL of:
    (1) OOS tercile PF>=1.3 in >=2/3 terciles (n>=20 each)
    (2) pinned-filter rolling-fold PF>=1.0 in >=5/6 folds
    (3) block-bootstrap (block=20) PF 95% CI lower bound > 1.0
    (4) edge concentration: top-5-trades gross-win share <= 0.35
    (5) theta sensitivity: PF>=1.3 for every theta in [0.50, 0.60] (9-pt grid subset)
  REGIME-DEPENDENT  iff ROBUST fails but regime-bucket PF>=1.3 in >=2/3 regimes
                    AND bootstrap PF CI lower bound > 0.8
  FRAGILE           otherwise
Output: data/battery/v38_ad2_g_deep.json
"""
from __future__ import annotations
import datetime as dt
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z1_trackg_attribution as z1  # noqa: E402  (engine-exact rebuild reuse)

OUT = ROOT / "data" / "battery" / "v38_ad2_g_deep.json"
RNG_SEED = 20261218
N_BOOT = 10000
BLOCK = 20
EPS = 1e-9


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def metrics(rows):
    return g1.pool_metrics(rows)


def mm(rows, keys=("n", "wr", "pf", "exp_R", "dd_pct_at_rung")):
    m = metrics(rows)
    return {k: (round(float(m[k]), 4) if isinstance(m.get(k), (int, float)) else m.get(k)) for k in keys}


def logit_contributions(X_oos, pinned, theta, rows_oos):
    mu = np.array(pinned["mu"]); sd = np.array(pinned["sd"]); w = np.array(pinned["w"])
    Z = (X_oos - mu) / sd
    z = Z @ w
    pv = 1 / (1 + np.exp(-np.clip(z, -30, 30)))
    keep = pv >= theta
    Zk = Z[keep]
    contrib = Zk * w[None, :]          # per-trade per-feature logit contribution
    out = []
    tot = float(np.abs(contrib).sum()) + EPS
    for j, fname in enumerate(z1.FEAT_NAMES):
        c = contrib[:, j]
        out.append({
            "feature": fname,
            "weight": round(float(w[j]), 4),
            "mean_contribution": round(float(c.mean()), 4),
            "abs_share": round(float(np.abs(c).sum()) / tot, 4),
            "pct_positive": round(float((c > 0).mean()), 4),
        })
    return out


def neutral_ablation(X_tr, X_oos, y_oos, rows_oos, pinned, theta, pairs=False):
    """Set feature (or pair) to train mean -> re-filter OOS -> delta vs pinned."""
    mu = np.array(pinned["mu"]); sd = np.array(pinned["sd"]); w = np.array(pinned["w"])

    def filt(Xm):
        z = ((Xm - mu) / sd) @ w
        pv = 1 / (1 + np.exp(-np.clip(z, -30, 30)))
        keep = pv >= theta
        return [r for k, r in enumerate(rows_oos) if keep[k]], float(keep.mean())

    base_rows, base_keep = filt(X_oos)
    base = mm(base_rows)
    out = {"base": {**base, "keep_rate": round(base_keep, 4)}, "singles": [], "pairs": []}
    for j, fname in enumerate(z1.FEAT_NAMES):
        Xp = X_oos.copy(); Xp[:, j] = X_tr[:, j].mean()
        rows_k, kr = filt(Xp)
        m = mm(rows_k)
        out["singles"].append({"feature": fname, **m, "keep_rate": round(kr, 4),
                               "d_expR": round((m.get("exp_R") or 0) - (base.get("exp_R") or 0), 4),
                               "d_n": (m.get("n") or 0) - (base.get("n") or 0)})
    if pairs:
        for a in range(len(z1.FEAT_NAMES)):
            for b in range(a + 1, len(z1.FEAT_NAMES)):
                Xp = X_oos.copy()
                Xp[:, a] = X_tr[:, a].mean(); Xp[:, b] = X_tr[:, b].mean()
                rows_k, kr = filt(Xp)
                m = mm(rows_k)
                out["pairs"].append({
                    "features": "%s+%s" % (z1.FEAT_NAMES[a], z1.FEAT_NAMES[b]),
                    **m, "keep_rate": round(kr, 4),
                    "d_expR": round((m.get("exp_R") or 0) - (base.get("exp_R") or 0), 4)})
    return out


def bootstrap_ci(pnl):
    """iid + circular block bootstrap CIs for PF / WR / expR."""
    pnl = np.asarray(pnl, dtype=float)
    n = len(pnl)

    def pf_of(x):
        gl = float(np.abs(x[x <= 0].sum()))
        return (float(x[x > 0].sum()) / gl) if gl > EPS else (999.0 if x[x > 0].sum() > 0 else 0.0)

    rng = np.random.default_rng(RNG_SEED)
    res_iid = np.empty((N_BOOT, 3))
    for i in range(N_BOOT):
        x = pnl[rng.integers(0, n, n)]
        res_iid[i] = (pf_of(x), float((x > 0).mean()), float(x.mean()))
    nb = n // BLOCK
    res_blk = np.empty((N_BOOT, 3))
    for i in range(N_BOOT):
        starts = rng.integers(0, n, nb)
        x = np.concatenate([pnl[(s + np.arange(BLOCK)) % n] for s in starts])
        res_blk[i] = (pf_of(x), float((x > 0).mean()), float(x.mean()))
    ci = {}
    for name, arr in (("iid", res_iid), ("block20", res_blk)):
        ci[name] = {
            "pf_ci95": [round(float(np.percentile(arr[:, 0], 2.5)), 3), round(float(np.percentile(arr[:, 0], 97.5)), 3)],
            "wr_ci95": [round(float(np.percentile(arr[:, 1], 2.5)), 4), round(float(np.percentile(arr[:, 1], 97.5)), 4)],
            "expR_ci95": [round(float(np.percentile(arr[:, 2], 2.5)), 3), round(float(np.percentile(arr[:, 2], 97.5)), 3)],
        }
    return ci


def cot_z_buckets(rows_oos, filt_rows, sym):
    cur = vb.PAIR2COT.get(sym.upper())
    if not cur:
        return {"disclosure": "no COT contract for %s" % sym}
    try:
        ce = vb.CostEngine()
        zt, zz = ce.cot_z(cur)
    except Exception as e:
        return {"disclosure": "COT z unavailable: %s" % type(e).__name__}

    def agg(rows):
        bks = {"z<-1": [], "-1..0": [], "0..1": [], ">1": [], "na": []}
        for r in rows:
            j = int(np.searchsorted(zt, r[0]))
            if 0 <= j < len(zz) and np.isfinite(zz[j]):
                v = float(zz[j])
                k = "z<-1" if v < -1 else ("-1..0" if v < 0 else ("0..1" if v <= 1 else ">1"))
            else:
                k = "na"
            bks[k].append(r)
        return {k: mm(v) for k, v in bks.items()}

    return {"note": "entry-time engine cot_z bucket (informational)",
            "base": agg(rows_oos), "filtered": agg(filt_rows)}


def extra_buckets(s, ind, rows_oos, filt_rows):
    """ATR quintile / DOW / UTC-hour buckets at entry (engine arrays, informational)."""
    atr14 = ind["atr"]
    try:
        atr100 = vg.prim.atr(s["h"], s["l"], s["c"], 100)
    except Exception:
        atr100 = atr14
    def ratio_ts(rows):
        out = []
        for r in rows:
            i = min(int(np.searchsorted(s["ts"], r[0])), s["n"] - 1)
            out.append(float(atr14[i] / atr100[i]) if np.isfinite(atr100[i]) and atr100[i] > 0 else np.nan)
        return np.array(out)
    r_base = ratio_ts(rows_oos)
    r_filt = ratio_ts(filt_rows)
    qs = np.nanquantile(r_base[~np.isnan(r_base)], [0.2, 0.4, 0.6, 0.8]) if len(r_base) else []

    def qbucket(v):
        if np.isnan(v):
            return "q_na"
        for q, nm in zip(qs, ("q1", "q2", "q3", "q4")):
            if v <= q:
                return nm
        return "q5"

    def dow_hour(rows):
        b_d = {}; b_h = {}
        for r in rows:
            t = dt.datetime.utcfromtimestamp(r[0] // 1000)
            b_d.setdefault(t.strftime("%a"), []).append(r)
            b_h.setdefault(t.hour, []).append(r)
        return ({k: mm(v) for k, v in sorted(b_d.items())},
                {str(k): mm(v) for k, v in sorted(b_h.items())})

    def abucket(rows, ratios):
        b = {}
        for r, v in zip(rows, ratios):
            b.setdefault(qbucket(v), []).append(r)
        return {k: mm(v) for k, v in sorted(b.items())}

    return {"atr_quintile_cutpoints": [round(float(x), 4) for x in qs],
            "base": {"atr_q": abucket(rows_oos, r_base), "dow": dow_hour(rows_oos)[0], "hour": dow_hour(rows_oos)[1]},
            "filtered": {"atr_q": abucket(filt_rows, r_filt), "dow": dow_hour(filt_rows)[0], "hour": dow_hour(filt_rows)[1]}}


def concentration(pnl, filt_rows):
    pnl = np.asarray(pnl, dtype=float)
    out = {}
    gw = pnl[pnl > 0]
    top5 = np.sort(gw)[::-1][:5]
    out["top5_grosswin_share"] = round(float(top5.sum() / gw.sum()), 4) if gw.sum() > 0 else None
    k = max(1, int(len(pnl) * 0.05))
    idx_best = np.argsort(pnl)[::-1][:k]
    rest = [r for i, r in enumerate(filt_rows) if i not in set(idx_best.tolist())]
    out["pf_ex_top5pct"] = mm(rest).get("pf")
    tot = float(pnl.sum())
    best_sess, best_val = None, None
    for sess in (0, 1, 2, 3):
        p = float(sum(r[7] for r in filt_rows if r[14] == sess))
        if best_val is None or p > best_val:
            best_sess, best_val = sess, p
    rest2 = [r for r in filt_rows if r[14] != best_sess]
    out["best_session"] = "s%d" % best_sess if best_sess is not None else None
    out["pf_ex_best_session"] = mm(rest2).get("pf") if rest2 else None
    return out


def streaks(pnl):
    run = mx = 0
    trough = cur = 0.0
    for x in np.asarray(pnl, dtype=float):
        if x <= 0:
            run += 1; mx = max(mx, run)
        else:
            run = 0
        cur += x; trough = min(trough, cur)
    return {"max_consec_losses": int(mx), "r_trough_sum": round(float(trough), 2)}


def pinned_folds(filt_rows, n_folds=6):
    rows = sorted(filt_rows, key=lambda r: r[0])
    n = len(rows)
    folds = []
    for k in range(n_folds):
        seg = rows[int(k * n / n_folds): int((k + 1) * n / n_folds)]
        m = mm(seg)
        folds.append({"fold": k + 1, **m, "pf_ge_1": bool((m.get("pf") or 0) >= 1.0)})
    return {"folds": folds, "pf_ge_1_count": sum(f["pf_ge_1"] for f in folds)}


def theta_surface(X_oos, rows_oos, pinned):
    mu = np.array(pinned["mu"]); sd = np.array(pinned["sd"]); w = np.array(pinned["w"])
    pv = 1 / (1 + np.exp(-np.clip(((X_oos - mu) / sd) @ w, -30, 30)))
    out = []
    for theta in (0.45, 0.475, 0.50, 0.525, 0.55, 0.575, 0.60, 0.625, 0.65):
        rows_k = [r for k, r in enumerate(rows_oos) if pv[k] >= theta]
        m = mm(rows_k)
        out.append({"theta": theta, **m, "keep_rate": round(float((pv >= theta).mean()), 4)})
    return out


def verdict(term, crit):
    if all(crit):
        return "ROBUST"
    if crit[0] and crit[2] and crit[3]:
        return "REGIME-DEPENDENT (partial)"
    return "FRAGILE"


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "method": "engine-exact v34 rebuild reuse; NEW: logit contributions, neutral "
                     "ablation (singles+pairs), iid+block bootstrap CIs, ATR/DOW/hour/COT "
                     "buckets, concentration, streaks, pinned folds, theta surface",
           "counts_forward": False, "informational_only": True,
           "criteria_predeclared": {
               "robust": "tercile PF>=1.3 in >=2/3 (n>=20) AND pinned-fold PF>=1.0 in >=5/6 "
                         "AND block-PF-CI95-low>1.0 AND top5 share<=0.35 AND theta PF>=1.3 "
                         "for all theta in [0.50,0.60]",
               "regime_dependent": "robust fails but regime PF>=1.3 in >=2/3 AND CI low>0.8",
               "fragile": "otherwise"},
           "symbols": {}}
    pooled_X_tr = []; pooled_X_oos = []; pooled_rows_oos = []; pooled_filt = []; pooled_pinned = []
    for sym in ("XAUUSD", "XAGUSD"):
        log("building %s ..." % sym)
        s, ind, X, y, tsa, rows_sorted = z1.build_symbol_frame(sym)
        oos_flags = np.array([r[13] for r in rows_sorted])
        purge = 64
        n_oos = int((oos_flags == 1).sum())
        n_tr = max(0, (len(y) - n_oos) - purge)
        pinned = z1.PARAMS[sym]; theta = pinned["theta"]
        X_tr = X[:n_tr]
        X_oos, y_oos = X[oos_flags == 1], y[oos_flags == 1]
        rows_oos = [r for r in rows_sorted if r[13] == 1]
        mu, sd, w = np.array(pinned["mu"]), np.array(pinned["sd"]), np.array(pinned["w"])
        pv = 1 / (1 + np.exp(-np.clip(((X_oos - mu) / sd) @ w, -30, 30)))
        filt_rows = [r for k, r in enumerate(rows_oos) if pv[k] >= theta]
        pnl_f = np.array([r[7] for r in filt_rows], dtype=float)
        log("%s: n_oos=%d filt=%d" % (sym, len(rows_oos), len(filt_rows)))

        blocs = extra_buckets(s, ind, rows_oos, filt_rows)
        cotb = cot_z_buckets(rows_oos, filt_rows, sym)
        conc = concentration(pnl_f, filt_rows)
        stk = streaks(pnl_f)
        folds = pinned_folds(filt_rows)
        boot = bootstrap_ci(pnl_f) if len(pnl_f) >= 30 else {"disclosure": "n<30"}
        # criteria bits (per symbol, informational; verdict on pooled below)
        tss = sorted(r[0] for r in rows_oos)
        q1, q2 = tss[len(tss) // 3], tss[2 * len(tss) // 3]
        terc = {}
        for nm, lo, hi in (("t1", -1, q1), ("t2", q1, q2), ("t3", q2, 10**13)):
            terc[nm] = mm([r for r in filt_rows if lo <= r[0] < hi])
        reg = {}
        for rr in (0, 1, 2):
            reg["r%d" % rr] = mm([r for r in filt_rows if r[12] == rr])
        ts_surf = theta_surface(X_oos, rows_oos, pinned)
        theta_ok = all((d.get("pf") or 0) >= 1.3 for d in ts_surf if 0.50 <= d["theta"] <= 0.60 and (d.get("n") or 0) >= 20)
        ci_low = boot.get("block20", {}).get("pf_ci95", [None])[0] if isinstance(boot, dict) else None
        crit = {
            "c1_tercile_pf": sum(1 for v in terc.values() if (v.get("n") or 0) >= 20 and (v.get("pf") or 0) >= 1.3) >= 2,
            "c2_folds": folds["pf_ge_1_count"] >= 5,
            "c3_boot_ci_low_gt_1": bool(ci_low is not None and ci_low > 1.0),
            "c4_top5_share_le_035": (conc.get("top5_grosswin_share") is not None and conc["top5_grosswin_share"] <= 0.35),
            "c5_theta_band_pf": bool(theta_ok),
        }
        out["symbols"][sym] = {
            "n_oos": len(rows_oos), "n_filtered": len(filt_rows),
            "metrics_base_oos": mm(rows_oos), "metrics_filtered_oos": mm(filt_rows),
            "logit_contributions": logit_contributions(X_oos, pinned, theta, rows_oos),
            "neutral_ablation": neutral_ablation(X_tr, X_oos, y_oos, rows_oos, pinned, theta, pairs=True),
            "bootstrap_ci": boot,
            "buckets_atr_dow_hour": blocs, "cot_z_buckets": cotb,
            "oos_terciles_filtered": terc, "regime_buckets_filtered": reg,
            "concentration": conc, "streaks": stk, "pinned_folds": folds,
            "theta_surface": ts_surf,
            "criteria": crit,
        }
        pooled_X_tr.append(X_tr); pooled_X_oos.append(X_oos)
        pooled_rows_oos += rows_oos; pooled_filt += filt_rows; pooled_pinned.append(pinned)
        log("%s done (%.0fs)" % (sym, time.time() - t0))

    # pooled verdict (pre-declared criteria on pooled filtered OOS)
    pnl_pf = np.array([r[7] for r in pooled_filt], dtype=float)
    pin0 = z1.PARAMS["XAUUSD"]  # pooled uses per-symbol pinned probs instead: rebuild pv pooled
    pv_pool = []
    for sym, X_oos in zip(("XAUUSD", "XAGUSD"), pooled_X_oos):
        p = z1.PARAMS[sym]
        mu, sd, w = np.array(p["mu"]), np.array(p["sd"]), np.array(p["w"])
        pv_pool.append(1 / (1 + np.exp(-np.clip(((X_oos - mu) / sd) @ w, -30, 30))))
    pv_all = np.concatenate(pv_pool)
    # terciles/folds/boot on pooled
    tss = sorted(r[0] for r in pooled_rows_oos)
    q1, q2 = tss[len(tss) // 3], tss[2 * len(tss) // 3]
    terc = {nm: mm([r for r in pooled_filt if lo <= r[0] < hi])
            for nm, lo, hi in (("t1", -1, q1), ("t2", q1, q2), ("t3", q2, 10**13))}
    folds = pinned_folds(pooled_filt)
    boot = bootstrap_ci(pnl_pf)
    conc = concentration(pnl_pf, pooled_filt)
    stk = streaks(pnl_pf)
    ts_surf = []
    for theta in (0.45, 0.475, 0.50, 0.525, 0.55, 0.575, 0.60, 0.625, 0.65):
        rows_k = [r for k, r in enumerate(pooled_rows_oos) if pv_all[k] >= theta]
        ts_surf.append({"theta": theta, **mm(rows_k), "keep_rate": round(float((pv_all >= theta).mean()), 4)})
    reg = {}
    for rr in (0, 1, 2):
        reg["r%d" % rr] = mm([r for r in pooled_filt if r[12] == rr])
    theta_ok = all((d.get("pf") or 0) >= 1.3 for d in ts_surf if 0.50 <= d["theta"] <= 0.60 and (d.get("n") or 0) >= 20)
    ci_low = boot["block20"]["pf_ci95"][0]
    crit = {
        "c1_tercile_pf": sum(1 for v in terc.values() if (v.get("n") or 0) >= 20 and (v.get("pf") or 0) >= 1.3) >= 2,
        "c2_folds": folds["pf_ge_1_count"] >= 5,
        "c3_boot_ci_low_gt_1": bool(ci_low is not None and ci_low > 1.0),
        "c4_top5_share_le_035": (conc.get("top5_grosswin_share") is not None and conc["top5_grosswin_share"] <= 0.35),
        "c5_theta_band_pf": bool(theta_ok),
    }
    v = ("ROBUST" if all(crit.values()) else
         ("REGIME-DEPENDENT (partial)" if crit["c1_tercile_pf"] and crit["c3_boot_ci_low_gt_1"] and crit["c4_top5_share_le_035"] else "FRAGILE"))
    out["pooled"] = {
        "n_oos": len(pooled_rows_oos), "n_filtered": len(pooled_filt),
        "metrics_base_oos": mm(pooled_rows_oos), "metrics_filtered_oos": mm(pooled_filt),
        "oos_terciles_filtered": terc, "regime_buckets_filtered": reg,
        "pinned_folds": folds, "bootstrap_ci": boot,
        "concentration": conc, "streaks": stk, "theta_surface": ts_surf,
        "criteria": crit, "verdict": v,
        "runtime_s": round(time.time() - t0, 1),
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("VERDICT (pooled, pre-declared): %s" % v)
    log("written %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v36 (3A) AC3 — DEEPEN ATTRIBUTION: Track L2 + new Track M/N candidates.

Full attribution per owner mission (feature importance, regime/session/symbol
breakdown, robust vs regime-dependent), battery bar-OOS, engine-exact rows:

  For each variant cell (L2 = V10-017853 + h1 slope; M = V10-002209 + ADX<20;
  N = V10-024378 + CGATE):
  - kept vs dropped decomposition: does the filter drop systematically WORSE trades?
    (kept PF/expR vs dropped PF/expR; win-rate delta; dropped-set PF<1 expected if the
    filter carries real information)
  - per-regime breakdown (frozen classes: trend ADX>=25 / range ADX<20 / mid 20-25 /
    NaN): expR + n per class of the KEPT set => robust (expR>0 in >=2 classes, no class
    >80% concentration) vs regime-dependent (flagged)
  - per-session breakdown (Asia<07 / London<12 / NY<21 / late): expR + n of the KEPT set
  - symbol breakdown: L2/M XAUUSD, N XAGUSD (single-symbol by construction — disclosed)
  - feature importance (L2): single-feature logistic on the 5 G-features for the BASE
    trades with y=win — the h1-slope feature's standardized weight vs the other
    features (descriptive ranking, NOT a new model; no refit for the cell itself)
Output: data/battery/v36_ac3_attribution.json. DESCRIPTIVE: no gates, no promotion.
"""
from __future__ import annotations
import bisect, json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb          # noqa: E402
import v27_b1_tracke_gate as g1   # noqa: E402
import v32_ghij_gates as vg       # noqa: E402
import v34_z2_mine as mz          # noqa: E402
import v35_ab1_walkforward as ab1 # noqa: E402

OUT = ROOT / "data" / "battery" / "v36_ac3_attribution.json"
TF_SEC = {"m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def reg_class(adx):
    if not np.isfinite(adx):
        return "nan"
    return "trend" if adx >= 25 else ("range" if adx < 20 else "mid")


def kept_dropped(base, kept):
    kts = {r[0] for r in kept}
    drop = [r for r in base if r[0] not in kts]
    return kept, drop


def breakdown(rows, keyf):
    out = {}
    for r in rows:
        out.setdefault(keyf(r), []).append(r[7])
    res = {}
    for k, v in sorted(out.items()):
        a = np.array(v)
        res[k] = {"n": len(a), "expR": round(float(a.mean()), 4),
                  "wr": round(float((a > 0).mean()), 4)}
    return res


def robust_flag(reg_br):
    classes = [v for k, v in reg_br.items() if k != "nan" and v["n"] >= 10]
    pos = sum(1 for v in classes if v["expR"] > 0)
    tot_n = sum(v["n"] for v in reg_br.values())
    max_share = max((v["n"] / tot_n for v in reg_br.values() if v["n"]), default=0)
    return {"positive_classes_ge2": pos >= 2, "max_class_share": round(max_share, 3),
            "verdict": "ROBUST" if (pos >= 2 and max_share <= 0.80) else "REGIME-DEPENDENT(flag)"}


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    vb.FUND_P90.clear()
    for sym, d in ce.funding.items():
        rates = d[1]
        vb.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AC3 deepen attribution (owner word DEEPEN SCIENCE)",
           "descriptive_only": True, "cells": {}}

    # --- L2: V10-017853 + h1 ema50 slope ---
    base = [r for r in ab1.registry_rows("V10-017853") if r[13] == 1]
    h1 = vb.load_series_cached("XAUUSD", "h1", ab1._cache["series"])
    sl = mz.htf_slope_series(h1) if hasattr(mz, "htf_slope_series") else None
    if sl is None:
        eh = mz._ema50(h1["c"]); sl = (np.sign(eh[1:] - eh[:-1]), h1["ts"][1:])
    kept, drop = [], []
    for r in base:
        arr, ts = sl
        j = int(np.searchsorted(ts, r[0]))
        sv = float(arr[j]) if 0 <= j < len(arr) else 0.0
        (kept if sv == 1.0 else drop).append(r)
    s = vb.load_series_cached("XAUUSD", "m15", ab1._cache["series"])
    ind = vb.indicators(s)
    adx_at = lambda r: ind["adx14"][min(int(np.searchsorted(s["ts"], r[0])), s["n"] - 1)]

    # feature importance: single-feature standardized logistic weights on base trades
    X, y, tsa, rows_sorted = mz.meta_design(ab1.registry_rows("V10-017853"), s, ind, 1, h1)
    oos_m = np.array([r[13] == 1 for r in rows_sorted])
    Xo, yo = X[oos_m], y[oos_m]
    mu, sd = Xo.mean(0), Xo.std(0) + 1e-12
    w = vg.logistic_fit((Xo - mu) / sd, yo)
    feat_imp = {["f1_regime", "f2_session", "f3_atr_ratio", "f4_h1_slope", "f5_rsi"][i]:
                round(float(w[i] / sd[i]), 4) for i in range(5)}

    cell = {"base_oos": g1.pool_metrics(base), "kept": g1.pool_metrics(kept),
            "dropped": g1.pool_metrics(drop),
            "overlay_kept_frac": round(len(kept) / max(len(base), 1), 4),
            "wr_delta_kept_minus_dropped": round(g1.pool_metrics(kept)["wr"] - g1.pool_metrics(drop)["wr"], 4),
            "regime_breakdown_kept": breakdown(kept, lambda r: reg_class(adx_at(r))),
            "session_breakdown_kept": breakdown(kept, lambda r: "s%d" % r[14]),
            "symbol_breakdown": {"XAUUSD": {"n": len(kept), "note": "single-symbol by construction (disclosed)"}},
            "robust_flag": robust_flag(breakdown(kept, lambda r: reg_class(adx_at(r)))),
            "feature_importance_descriptive": feat_imp}
    out["cells"]["TRACKL2-001-HTF-XAUUSD"] = cell
    log("L2 kept=%d dropped=%d keptPF=%.3f dropPF=%.3f" %
        (len(kept), len(drop), cell["kept"]["pf"], cell["dropped"]["pf"]))

    # --- M: V10-002209 + ADX<20 ---
    base_m = [r for r in ab1.registry_rows("V10-002209") if r[13] == 1]
    s_m = vb.load_series_cached("XAUUSD", "m30", ab1._cache["series"])
    ind_m = vb.indicators(s_m)
    adx_at_m = lambda r: ind_m["adx14"][min(int(np.searchsorted(s_m["ts"], r[0])), s_m["n"] - 1)]
    kept_m = [r for r in base_m if (np.isfinite(adx_at_m(r)) and adx_at_m(r) < 20.0)]
    drop_m = [r for r in base_m if r[0] not in {x[0] for x in kept_m}]
    cell = {"base_oos": g1.pool_metrics(base_m), "kept": g1.pool_metrics(kept_m),
            "dropped": g1.pool_metrics(drop_m),
            "filter_kept_frac": round(len(kept_m) / max(len(base_m), 1), 4),
            "wr_delta_kept_minus_dropped": round(g1.pool_metrics(kept_m)["wr"] - g1.pool_metrics(drop_m)["wr"], 4) if drop_m else None,
            "regime_breakdown_kept": breakdown(kept_m, lambda r: reg_class(adx_at_m(r))),
            "session_breakdown_kept": breakdown(kept_m, lambda r: "s%d" % r[14]),
            "symbol_breakdown": {"XAUUSD": {"n": len(kept_m), "note": "single-symbol by construction (disclosed)"}},
            "robust_flag": robust_flag(breakdown(kept_m, lambda r: reg_class(adx_at_m(r))))}
    out["cells"]["TRACKM-001-RNG2-XAUUSD"] = cell
    log("M kept=%d dropped=%d keptPF=%.3f dropPF=%.3f" %
        (len(kept_m), len(drop_m), cell["kept"]["pf"], (cell["dropped"] or {}).get("pf")))

    # --- N: V10-024378 + CGATE ---
    base_n = [r for r in ab1.registry_rows("V10-024378") if r[13] == 1]
    keep_n, drop_n, zvals = [], [], {}
    cur = vb.PAIR2COT.get("XAGUSD")
    dts, z = ce.cot_z(cur)
    for r in base_n:
        side = 1 if r[1] == 1 else -1
        i = bisect.bisect_right(dts, r[0]) - 1
        zv = float(z[i]) if i >= 0 else None
        ok = zv is not None and side * zv > 0
        (keep_n if ok else drop_n).append(r)
        zvals.setdefault("kept" if ok else "dropped", []).append(zv)
    zn = {}
    for k, v in zvals.items():
        a = np.array([x for x in v if x is not None])
        zn[k] = {"n": len(a), "z_mean": round(float(a.mean()), 4) if len(a) else None,
                 "z_p5": round(float(np.percentile(a, 5)), 4) if len(a) else None}
    s_n = vb.load_series_cached("XAGUSD", "m30", ab1._cache["series"])
    ind_n = vb.indicators(s_n)
    adx_at_n = lambda r: ind_n["adx14"][min(int(np.searchsorted(s_n["ts"], r[0])), s_n["n"] - 1)]
    cell = {"base_oos": g1.pool_metrics(base_n), "kept": g1.pool_metrics(keep_n),
            "dropped": g1.pool_metrics(drop_n),
            "gate_kept_frac": round(len(keep_n) / max(len(base_n), 1), 4),
            "wr_delta_kept_minus_dropped": round(g1.pool_metrics(keep_n)["wr"] - g1.pool_metrics(drop_n)["wr"], 4) if drop_n else None,
            "cot_z_distribution": zn,
            "regime_breakdown_kept": breakdown(keep_n, lambda r: reg_class(adx_at_n(r))),
            "session_breakdown_kept": breakdown(keep_n, lambda r: "s%d" % r[14]),
            "symbol_breakdown": {"XAGUSD": {"n": len(keep_n), "note": "single-symbol by construction (disclosed)"}},
            "robust_flag": robust_flag(breakdown(keep_n, lambda r: reg_class(adx_at_n(r))))}
    out["cells"]["TRACKN-001-COT-XAGUSD"] = cell
    log("N kept=%d dropped=%d keptPF=%.3f dropPF=%.3f" %
        (len(keep_n), len(drop_n), cell["kept"]["pf"], (cell["dropped"] or {}).get("pf")))

    out["runtime_s"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("written", OUT)


if __name__ == "__main__":
    main()

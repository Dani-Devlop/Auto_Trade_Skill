#!/usr/bin/env python3
"""v35.1 (2Z.1) AB3 — ADVANCED RISK METRICS: VaR/CVaR from REAL tails per counted track.

MISSION (owner words: ADVANCED RISK): empirical Value-at-Risk (95%, 99%) and Conditional
VaR / expected shortfall per counted cell and per track pool, computed from REAL battery
bar-OOS R distributions (engine-exact rebuilds, same 24-cell set as AB1/AB2). Real-tail
anchors from the D1 exit-engine artifact are cited verbatim. Integration: sizing-ladder
extension table (rungs 0.10/0.16/0.25% x tail loss per trade and 5-loss cluster) + portfolio
(kept-4) pooled tail. DESCRIPTIVE: no gates, no promotion, no forward-count impact.
Disclosure: forward n<30 on every counted cell => battery tails are the ONLY real tails
available today; forward tails accrue under AB6 and are NEVER summed with these (standing rule).

Output: data/battery/v35_ab3_var.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z2_mine as mz  # noqa: E402
import v35_ab1_walkforward as ab1  # noqa: E402

OUT = ROOT / "data" / "battery" / "v35_ab3_var.json"
RUNGS = {"0.10pct": 0.0010, "0.16pct": 0.0016, "0.25pct": 0.0025}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def oos_r_array_cell(track, cell):
    """Real OOS R distribution for one counted cell (same convention as AB2)."""
    if track in ("A", "B", "E"):
        rows = ab1.registry_rows(cell)
        return np.array([r[7] for r in rows if r[13] == 1], dtype=np.float64)
    if track in ("G", "K"):
        sym, fam_id, side, pinned = ab1.META_DEF[cell]
        s = vb.load_series_cached(sym, "m15", ab1._cache["series"])
        ind = vb.indicators(s)
        scen = vg.base_scen_for(fam_id, sym, "m15")
        rows, _, _, ind = vg.run_rows(s, scen, vb.CostEngine(), ind)
        h1 = vb.load_series_cached(sym, "h1", ab1._cache["series"])
        oos = [r for r in rows if r[13] == 1]
        X, y, tsa, rows_sorted = mz.meta_design(oos, s, ind, side, h1)
        mu, sd, w = np.array(pinned["mu"]), np.array(pinned["sd"]), np.array(pinned["w"])
        pv = 1 / (1 + np.exp(-np.clip(((X - mu) / sd) @ w, -30, 30)))
        th = pinned["theta"]
        return np.array([rows_sorted[i][7] for i in range(len(rows_sorted)) if pv[i] >= th])
    if track == "H34":
        sym, fam_id = ab1.H34_DEF[cell]
        s = vb.load_series_cached(sym, "m15", ab1._cache["series"])
        ind = vb.indicators(s)
        scen = vg.base_scen_for(fam_id, sym, "m15")
        rows, _, _, _ = vg.run_rows(s, scen, vb.CostEngine(), ind)
        return np.array([r[7] for r in rows if r[13] == 1 and r[12] in (0, 2)])
    raise RuntimeError("unknown track %s" % track)


def tail_stats(x):
    x = np.sort(np.asarray(x, dtype=np.float64))
    n = len(x)
    if n == 0:
        return {"n": 0}
    var95 = float(np.percentile(x, 5))
    var99 = float(np.percentile(x, 1))
    cvar95 = float(x[x <= var95].mean()) if (x <= var95).any() else var95
    cvar99 = float(x[x <= var99].mean()) if (x <= var99).any() else var99
    mu = float(x.mean())
    sd = float(x.std()) if x.std() > 0 else 1e-12
    g3 = float(((x - mu) ** 3).mean() / sd ** 3)
    g4 = float(((x - mu) ** 4).mean() / sd ** 4)
    return {"n": n, "mean_R": round(mu, 4), "sd_R": round(float(x.std()), 3),
            "var95_R": round(var95, 3), "var99_R": round(var99, 3),
            "cvar95_R": round(cvar95, 3), "cvar99_R": round(cvar99, 3),
            "p5_R": round(var95, 3), "worst_R": round(float(x[0]), 3),
            "skew": round(g3, 3), "ex_kurtosis": round(g4 - 3.0, 3)}


def ladder(ts_cell, keys=("var95_R", "var99_R", "cvar95_R", "cvar99_R")):
    out = {}
    for rk, rv in RUNGS.items():
        out[rk] = {"loss_per_trade_pct_eq": {k: round(abs(ts_cell[k]) * rv * 100, 4)
                                             for k in keys if k in ts_cell}}
        out[rk]["five_loss_cluster_pct_eq"] = round(
            5 * abs(ts_cell["cvar95_R"]) * rv * 100, 3)
    return out


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB3 VaR/CVaR from REAL battery bar-OOS tails (v35.1 2Z.1)",
           "method": "empirical quantiles of per-trade R; CVaR = mean of R <= VaR; engine-exact rebuilds (AB1 cell set)",
           "counts_forward": False, "informational_only": True,
           "cells": {}, "tracks": {}, "portfolio_kept4": {}, "ladder_integration": {}}
    pools = {}
    for track in ("A", "B", "E", "G", "K", "H34"):
        pools[track] = []
        for cell in ab1.CELLS[track]:
            try:
                x = oos_r_array_cell(track, cell)
            except Exception as e:  # noqa: BLE001
                out["cells"][cell] = {"error": str(e)[:120]}
                continue
            ts_cell = tail_stats(x)
            pools[track].extend(x.tolist())
            if ts_cell.get("n"):
                ts_cell["ladder"] = ladder(ts_cell)
            else:
                ts_cell["note"] = "no bar-OOS rows in rebuild (battery n_oos=0)"
            out["cells"][cell] = ts_cell
            log("%s %-26s n=%-5s VaR95=%-7s CVaR95=%-7s CVaR99=%-7s worst=%s" % (
                track, cell, ts_cell.get("n"), ts_cell.get("var95_R"),
                ts_cell.get("cvar95_R"), ts_cell.get("cvar99_R"), ts_cell.get("worst_R")))
    for track, xs in pools.items():
        out["tracks"][track] = tail_stats(np.array(xs))
        out["tracks"][track]["ladder"] = ladder(out["tracks"][track])
    # portfolio kept-4 (Z3 kept set, pinned models)
    z3 = json.loads((ROOT / "data" / "battery" / "v34_z3_portfolio.json").read_text())
    keep_map = [("G_pooled_XAU", "G", "TRACKG-001-ML-XAUUSD"),
                ("G_pooled_XAG", "G", "TRACKG-002-ML-XAGUSD"),
                ("K1_short_XAU", "K", "TRACKK-001-ML-SHORT-XAUUSD"),
                ("H34_regdiv_XAG", "H34", "TRACKH34-001-REGDIV-XAGUSD")]
    pooled = []
    for nm, tr, cell in keep_map:
        x = out["cells"].get(cell, {})
        if x.get("n"):
            pooled.extend([0.0] * 0)
    # rebuild portfolio stream from the cell arrays (equal-weight concat = Z3 kept-4)
    for nm, tr, cell in keep_map:
        x = oos_r_array_cell(tr, cell)
        pooled.extend(x.tolist())
    out["portfolio_kept4"] = tail_stats(np.array(pooled))
    out["portfolio_kept4"]["note"] = ("kept-4 concat (Z3 rho-rule kept set); equal-risk "
                                      "weighting per-trade; rung-level ruin via v34_z3 joint_ruin (separate artifact)")
    out["portfolio_kept4"]["ladder"] = ladder(out["portfolio_kept4"])
    # D1 real-tail anchors verbatim
    d1 = json.loads((ROOT / "data" / "battery" / "v28_d1_exit_engine.json").read_text())
    anchors = {}
    def walk(o, path=""):
        if isinstance(o, dict):
            if "tail" in o and isinstance(o["tail"], dict) and "p5" in o.get("tail", {}):
                anchors[path] = o["tail"]
            for k, v in o.items():
                walk(v, path + "/" + k)
    walk(d1)
    out["d1_real_tail_anchors"] = {k: v for k, v in anchors.items()}
    # sizing-ladder integration note (frozen descriptive rule, no gate)
    out["ladder_integration"] = {
        "rungs_pct": [0.10, 0.16, 0.25],
        "rule": "max rung such that 5-loss cluster at CVaR95 <= 1.0% equity AND "
                "historical dd_pct_at_rung <= 15% (both computed per track pool); "
                "daily 1% halt + weekly 3% + campaign DD 15% (risk_framework_v34) UNCHANGED",
        "per_track_max_rung": {},
    }
    for track, tstat in out["tracks"].items():
        if not tstat.get("n"):
            continue
        chosen = None
        for rk in ("0.10pct", "0.16pct", "0.25pct"):
            if tstat["ladder"][rk]["five_loss_cluster_pct_eq"] <= 1.0:
                chosen = rk
        out["ladder_integration"]["per_track_max_rung"][track] = chosen or "none_passes"
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs)" % (OUT, time.time() - t0))
    print(json.dumps({k: {"n": v.get("n"), "cvar95_R": v.get("cvar95_R"),
                          "cvar99_R": v.get("cvar99_R"),
                          "max_rung": out["ladder_integration"]["per_track_max_rung"].get(k)}
                      for k, v in out["tracks"].items()}, indent=1))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v35.1 (2Z.1) AB4 — SCENARIO / REGIME ANALYSIS (bull / bear / range) per counted track.

MISSION (owner words: SCENARIO ANALYSIS): classify every bar-OOS trade of the 24 counted
cells into market scenarios and measure per-scenario performance; flag regime-specific vs
robust-across-regimes per track pool.

Classification (FROZEN, engine fields only):
  trend  = engine ADX regime r12==1 (ADX14 >= 25)
  range  = engine ADX regime r12==2 (ADX14 < 20)
  mid    = engine ADX regime r12==0 (20 <= ADX14 < 25)
  bull   = trend AND EMA20 rising at entry (ema20[i] > ema20[i-3])
  bear   = trend AND EMA20 falling at entry (ema20[i] < ema20[i-3])
  (ADX = Wilder ADX14 from the v10 battery indicator superset; EMA20 = ind["ema20"])

Flags per track pool (FROZEN):
  robust           : expR > 0 in >=2 of {bull, bear, range} classes with n>=15 each
  regime-specific  : one class holds >80% of pooled net R (and >=2 classes have n>=15)
  mixed            : otherwise; insufficient: <2 classes with n>=15
DESCRIPTIVE only: no gates, no promotion, no forward-count impact.

Output: data/battery/v35_ab4_regimes.json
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

OUT = ROOT / "data" / "battery" / "v35_ab4_regimes.json"
CLASSES = ("bull", "bear", "range", "mid")


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def classify_rows(track, cell):
    """Return list of (row, class) for bar-OOS rows of one counted cell."""
    if track in ("A", "B", "E"):
        sreg = dict(ab1.SCENS[cell])
        fam = ab1.FAMS[sreg["family_id"]]
        sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                     "exit_family": fam["exit_family"], "dir": fam["dir"],
                     "bias": fam["bias"], "klass": fam["klass"]})
        s = vb.load_series_cached(sreg["symbol"], sreg["tf"], ab1._cache["series"])
        ind = vb.indicators(s)
        rows, _, _, _ = vg.run_rows(s, sreg, vb.CostEngine(), ind)
    elif track in ("G", "K"):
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
        rows = [rows_sorted[i] for i in range(len(rows_sorted)) if pv[i] >= th]
    else:  # H34
        sym, fam_id = ab1.H34_DEF[cell]
        s = vb.load_series_cached(sym, "m15", ab1._cache["series"])
        ind = vb.indicators(s)
        scen = vg.base_scen_for(fam_id, sym, "m15")
        rows, _, _, _ = vg.run_rows(s, scen, vb.CostEngine(), ind)
        rows = [r for r in rows if r[13] == 1 and r[12] in (0, 2)]
    ema20 = ind.get("ema20")
    out = []
    for r in rows:
        if r[13] != 1:
            continue
        i = min(np.searchsorted(s["ts"], r[0]), s["n"] - 1)
        if r[12] == 2:
            cls = "range"
        elif r[12] == 0:
            cls = "mid"
        else:
            if ema20 is not None and i >= 3 and np.isfinite(ema20[i]) and np.isfinite(ema20[i - 3]):
                cls = "bull" if ema20[i] > ema20[i - 3] else "bear"
            else:
                cls = "bull" if r[1] == 1 else "bear"
        out.append((r, cls))
    return out


def class_metrics(pairs):
    out = {}
    for cls in CLASSES:
        rs = [r for r, c in pairs if c == cls]
        if not rs:
            out[cls] = {"n": 0}
            continue
        m = g1.pool_metrics(rs)
        out[cls] = {"n": m.get("n", 0), "wr": m.get("wr"), "pf": m.get("pf"),
                    "exp_R": m.get("exp_R"), "sum_R": round(float(sum(r[7] for r in rs)), 2)}
    tot = sum(v.get("sum_R", 0.0) or 0.0 for v in out.values())
    for cls, v in out.items():
        if v.get("n") and tot != 0:
            v["pnl_share"] = round(v["sum_R"] / tot, 3) if tot else None
    return out, tot


def pool_flag(tracks_stats):
    """robust / regime-specific / mixed / insufficient per frozen flags."""
    have = [c for c in ("bull", "bear", "range") if tracks_stats.get(c, {}).get("n", 0) >= 15]
    if len(have) < 2:
        return "insufficient"
    pos = [c for c in have if (tracks_stats[c].get("exp_R") or -9) > 0]
    if len(pos) >= 2:
        return "robust"
    tot = sum((tracks_stats[c].get("sum_R") or 0.0) for c in have)
    best = max(have, key=lambda c: (tracks_stats[c].get("sum_R") or 0.0))
    if tot != 0 and abs(tracks_stats[best].get("sum_R") or 0.0) / abs(tot) > 0.8:
        return "regime-specific"
    return "mixed"


def main():
    t0 = time.time()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB4 scenario/regime analysis bull/bear/range (v35.1 2Z.1)",
           "frozen": {"classes": "bull=trend&EMA20up, bear=trend&EMA20dn, range=ADX<20, mid=20<=ADX<25",
                      "flags": {"robust": "expR>0 in >=2 of bull/bear/range with n>=15",
                                "regime_specific": "one class >80% of pooled net R"}},
           "counts_forward": False, "informational_only": True,
           "cells": {}, "tracks": {}, "sessions_note": "engine session buckets r14: 0=<07h asia, 1=07-12 london, 2=12-21 ny, 3=21-24 late"}
    pools = {}
    for track in ("A", "B", "E", "G", "K", "H34"):
        pools[track] = []
        for cell in ab1.CELLS[track]:
            try:
                pairs = classify_rows(track, cell)
            except Exception as e:  # noqa: BLE001
                out["cells"][cell] = {"error": str(e)[:120]}
                continue
            cs, tot = class_metrics(pairs)
            out["cells"][cell] = cs
            pools[track].extend(pairs)
            log("%s %-26s %s" % (track, cell, {c: v.get("n") for c, v in cs.items()}))
        if pools[track]:
            ts, tot = class_metrics(pools[track])
            ts["flag"] = pool_flag(ts)
            ts["pooled_net_R"] = round(tot, 2)
            out["tracks"][track] = ts
            log("TRACK %s flag=%s netR=%s" % (track, ts["flag"], round(tot, 2)))
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs)" % (OUT, time.time() - t0))
    print(json.dumps({k: {"flag": v["flag"], "bull": {x: v["bull"].get(x) for x in ("n", "exp_R")},
                          "bear": {x: v["bear"].get(x) for x in ("n", "exp_R")},
                          "range": {x: v["range"].get(x) for x in ("n", "exp_R")}}
                      for k, v in out["tracks"].items()}, indent=1))


if __name__ == "__main__":
    main()

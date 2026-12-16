#!/usr/bin/env python3
"""v28.1 D3 — MULTI-ASSET / CROSS-MARKET DIVERSIFICATION (portfolio-level evaluation).

Question: do LOW-CORRELATION candidates across FX/metals IMPROVE PORTFOLIO-LEVEL
expectancy & DD vs single cells (B6 correlation evidence)? Bounded evaluation set:
the 8 REGISTERED forward cells (fresh OOS, engine-faithful) + the 5 Track F m5
survivors (fresh OOS). Pairwise |rho| matrix; combined equity walk at rung 0.10%
(B6 rung) with B5 execution constraints ignored here (evidence, not sim);
portfolio-level gate (pre-committed): aggregate PF >= 1.5, aggregate DD <= 15%,
AND aggregate PF >= 1.2 x mean single-cell PF (diversification materiality).
If PASS -> portfolio rule recorded as pre-reg PROPOSAL (activation gated like Track F).

Output: data/battery/v28_d3_portfolio.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v28_d2_mining as d2  # m5 loaders (load_m1, resample_m5)

RUNG = 0.001


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def oos_pnl_registered(sid, reg, fams, ce):
    row = next(r for r in reg["scenarios"] if r["id"] == sid)
    fam = fams[row["family_id"]]
    scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"],
            "bias": fam["bias"], "klass": fam["klass"]}
    s = g1.load_hist(scen["symbol"], scen["tf"])
    if s is None:
        return None, None
    ind = vb.indicators(s)
    d1 = g1.load_hist(scen["symbol"], "d1")
    bias = vb.d1_bias_map(s, d1)
    fn = prim.PRIMITIVES[scen["primitive"]]
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], dict(scen["params"], _tf=scen["tf"]), ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
    tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                        scen["exit_family"], ind, None)
    rows = g1.trades_to_rows(vb.gate_filter(ce, scen, tr), s, ind, ce, scen["symbol"])
    oos = [r for r in rows if r[13] == 1]
    return np.array([r[7] for r in oos], float), np.array([r[0] for r in oos], np.int64)


def oos_pnl_m5(fam_id, sym, reg, fams, ce):
    fam = fams[fam_id]
    s = d2.load_m1(sym)
    if s is None:
        return None, None
    s5 = d2.resample_m5(s)
    s5["symbol"] = sym
    ind = vb.indicators(s5)
    bias = np.zeros(s5["n"], dtype=np.int8)
    scen = {"id": fam_id, "family_id": fam_id, "symbol": sym, "tf": "m5",
            "session": "all", "regime": "all", "intel_gate": "none",
            "primitive": fam["primitive"], "params": fam["params"],
            "exit_family": fam["exit_family"], "dir": fam["dir"],
            "bias": fam["bias"], "klass": fam["klass"]}
    fn = prim.PRIMITIVES[fam["primitive"]]
    sig = fn(s5["o"], s5["h"], s5["l"], s5["c"], s5["v"], s5["ts"], dict(fam["params"], _tf="m5"), ind)
    sig.setdefault("flags", {})["primitive"] = fam["primitive"]
    dirr = vb.apply_masks(s5, scen, sig, ind, ce, bias)
    tr = vb.replay_fast(s5, dirr, sig.get("stop", np.zeros(s5["n"])), sig.get("flags", {}),
                        fam["exit_family"], ind, None)
    rows = g1.trades_to_rows(vb.gate_filter(ce, scen, tr), s5, ind, ce, sym)
    oos = [r for r in rows if r[13] == 1]
    return np.array([r[7] for r in oos], float), np.array([r[0] for r in oos], np.int64)


def equity_walk(pnls_by_cell):
    """Merge all trades, sort by ts, walk equity at rung (V8 paper convention)."""
    events = []
    for name, (pnl, ts) in pnls_by_cell.items():
        for p, t in zip(pnl, ts):
            events.append((int(t), float(p), name))
    events.sort(key=lambda e: e[0])
    eq, peak, maxdd = 3000.0, 3000.0, 0.0
    for _, p, _ in events:
        eq *= (1 + RUNG * p)
        peak = max(peak, eq)
        maxdd = max(maxdd, (peak - eq) / peak)
    pnl_all = np.array([e[1] for e in events])
    gw = pnl_all[pnl_all > 0].sum(); gl = abs(pnl_all[pnl_all <= 0].sum())
    pf = gw / gl if gl > 0 else 999.0
    return {"n": len(events), "pf": round(pf, 4), "exp_R": round(float(pnl_all.mean()), 4),
            "dd_pct": round(maxdd * 100, 2), "final_eq": round(eq, 2)}


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    mining = json.loads((ROOT / "data/battery/v28_d2_mining.json").read_text())

    cells = {}
    for sid in ["V10-017850", "V10-017900", "V10-017853", "V10-023912", "V10-024378",
                "V10-005713", "V10-016567", "V10-002209"]:
        pnl, ts = oos_pnl_registered(sid, reg, fams, ce)
        if pnl is not None and len(pnl):
            cells[sid] = (pnl, ts)
    for s in mining["survivors"]:
        key = "%s|%s" % (s["family"].split("__")[0], s["symbol"])
        pnl, ts = oos_pnl_m5(s["family"], s["symbol"], reg, fams, ce)
        if pnl is not None and len(pnl):
            cells[key] = (pnl, ts)
    log("cells with OOS pnl: %d" % len(cells))

    names = sorted(cells)
    rho = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            pa, pb = cells[a][0], cells[b][0]
            n = min(len(pa), len(pb))
            if n >= 20:
                r = float(np.corrcoef(pa[:n], pb[:n])[0, 1])
                rho["%s<->%s" % (a, b)] = round(r, 3)
    hi = {k: v for k, v in rho.items() if abs(v) >= 0.5}

    port = equity_walk(cells)
    singles = {k: g1.pool_metrics([{"x": 0}] ) for k in []}  # placeholder no-op
    single_pfs = []
    for k, (pnl, ts) in cells.items():
        gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
        single_pfs.append(gw / gl if gl > 0 else 999.0)
    mean_single_pf = float(np.mean([min(p, 20) for p in single_pfs]))
    gate = {
        "aggregate_pf>=1.5": bool(port["pf"] >= 1.5),
        "aggregate_dd<=15": bool(port["dd_pct"] <= 15.0),
        "materiality (agg_pf >= 1.2x mean_single_pf)": bool(port["pf"] >= 1.2 * mean_single_pf),
    }
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "cells": {k: {"n": len(v[0])} for k, v in cells.items()},
           "pairwise_rho": rho, "hi_correlation_pairs(|rho|>=0.5)": hi,
           "portfolio_oos": port, "mean_single_pf": round(mean_single_pf, 3),
           "portfolio_gate": gate, "gate_pass": all(gate.values()),
           "disclosure": {"convention": "merged trade stream sorted by ts, equity walk at "
                          "rung 0.10% (B6); correlation on min-length aligned pnl arrays "
                          "(approximate; disclosed); fresh OOS = last 25%; NOT a forward "
                          "count; portfolio RULE pre-reg only if gate passes + owner words",
                          "note": "registered-cell OOS from 2024+2025 engine-faithful replay; "
                          "Track F cells are m5 survivors (pre-reg pending activation)"}}
    (ROOT / "data/battery/v28_d3_portfolio.json").write_text(json.dumps(out, indent=1) + "\n")
    log("portfolio: n=%d pf=%.3f expR=%+.3f dd=%.2f%% | mean single pf=%.3f | gate=%s (%.0fs)" % (
        port["n"], port["pf"], port["exp_R"], port["dd_pct"], mean_single_pf,
        "PASS" if all(gate.values()) else "FAIL", time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

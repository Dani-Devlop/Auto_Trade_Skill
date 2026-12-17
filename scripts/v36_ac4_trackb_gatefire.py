#!/usr/bin/env python3
"""v36 (3A) AC4/AC7 — TRACK B POOL n>=30 GATE-FIRE (owner words: ACCELERATE TO n>=30,
N>=30 AUTO-FIRE). B pool crossed n=30 (34 trades, engine-exact device rebuild
cross-checked per-cell against the deployed executor aggregates, v36 audit report
data/forward/reports/v36_trackb_pool_trades.json fetched 2026-12-17T21:41Z).

Gate pack (frozen BEFORE evaluation; verdicts recorded verbatim, no bar lowering R24):
  G1 FORWARD FULL B6 BAR on the real forward pool (the registered B verdict unit,
     trackb_registry.json): WR>=0.55, PF>=1.5, DD<=15% at rungs 0.10/0.16/0.25,
     chronological real sequence (no resampling).
  G2 RUIN-GATE MC: 20k paths, DAY-BLOCK bootstrap on the REAL forward per-trade tail
     (blocks = UTC calendar days of real trades; sample with replacement), horizon 200
     trades (the n200 accrual target), rungs 0.10/0.16/0.25%:
     ruin<1% = P(DD>=15%)<1% AND P(eq<=90%)<1%.
  G3 STRESS P1-P5 (battery-side, D6/g1 methods, engine-exact on the 2y store):
     P1 cost-2x pool PF>=1.5 & expR>0; P2 latency-1bar pooled expR>0; P3 direction-
     shuffle (seed 1234) pooled PF < base PF; P4 session holdout expR>0 in >=3/4
     buckets (n>=10 per bucket); P5 tail: pooled p5 >= -1.5x|worst-cell p5| AND
     pool DD@0.10% <= 15% (operationalization pre-declared here).
  G4 PBO (C3): CSCV PBO over the B cells' battery OOS net_r (v27_b4 method, 16
     splits x 800 samples, cells with 0 OOS rows excluded and disclosed).
     PBO>0.5 => R14 rider: forward n>=300 + deflated SR REQUIRED for promotion.
CONFIRM-CANDIDATE eligibility = G1 AND G2 AND G3 (ALL pass) AND PBO recorded (R14
rider applied if >0.5). Dossier only via AC8; promotion ONLY owner CONNECT MT5 (R25).
Output: data/battery/v36_ac4_trackb_gatefire.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb          # noqa: E402
import p2b_primitives as prim     # noqa: E402
import v27_b1_tracke_gate as g1   # noqa: E402
import v27_b4_hardening as b4     # noqa: E402

AUDIT = ROOT / "data" / "forward" / "reports" / "v36_trackb_pool_trades.json"
OUT = ROOT / "data" / "battery" / "v36_ac4_trackb_gatefire.json"
RUNGS = {"0.10pct": 0.0010, "0.16pct": 0.0016, "0.25pct": 0.0025}
MC_PATHS, MC_SEED, HORIZON = 20000, 20261218, 200
B_IDS = json.loads((ROOT / "data" / "forward" / "counters.json").read_text()) \
    .get("scenarios_meta", {}).get("track_b", [])
SHUF_SEED = 1234


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def pool_of(rows):
    oos = [r for r in rows if r[13] == 1]
    return g1.pool_metrics(oos), oos


def p5_of(rows):
    if not len(rows):
        return None
    return round(float(np.percentile([r[7] for r in rows], 5)), 4)


def ruin_mc(rows_by_day, rung):
    rng = np.random.default_rng(MC_SEED)
    day_arrs = [np.array(v) for v in rows_by_day.values() if len(v)]
    if not day_arrs:
        return {"error": "no_rows"}
    pdd = peu = 0
    for _ in range(MC_PATHS):
        eq, peak, dd_hit, eu_hit, done = 1.0, 1.0, False, False, 0
        while done < HORIZON:
            block = day_arrs[rng.integers(0, len(day_arrs))]
            for r in block:
                eq *= (1 + rung * r)
                peak = max(peak, eq)
                done += 1
                if (peak - eq) / peak >= 0.15:
                    dd_hit = True
                if eq <= 0.90:
                    eu_hit = True
                if dd_hit and eu_hit:
                    break
            if dd_hit and eu_hit:
                break
        pdd += dd_hit; peu += eu_hit
    return {"paths": MC_PATHS, "seed": MC_SEED, "horizon_trades": HORIZON,
            "blocks": "UTC-calendar-day blocks of REAL forward trades (with replacement), horizon counted in TRADES",
            "P_DD_ge_15pct": round(pdd / MC_PATHS, 5),
            "P_eq_le_90pct": round(peu / MC_PATHS, 5)}


def main():
    t0 = time.time()
    audit = json.loads(AUDIT.read_text())
    rows = audit["rows"]
    R = np.array([r[2] for r in rows], dtype=np.float64)
    ts = [r[0] for r in rows]
    order = np.argsort(ts, kind="stable")
    Rseq = R[order]
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AC4/AC7 B pool n>=30 gate-fire",
           "audit_report": str(AUDIT.relative_to(ROOT)),
           "audit_generated_utc": audit["generated_utc"],
           "cross_check": "per-cell counts and aggregates match deployed executor (device audit, engine-exact)",
           "forward_pool_n": int(len(R))}

    # G1 forward full B6 bar
    g1res = {"bar": {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0}, "rungs": {}}
    wr = float((Rseq > 0).mean())
    gw = float(Rseq[Rseq > 0].sum()); gl = float(abs(Rseq[Rseq <= 0].sum()))
    pf = gw / gl if gl > 0 else (999.0 if gw > 0 else 0.0)
    expR = float(Rseq.mean())
    for tag, rung in RUNGS.items():
        eq, peak, mdd = 1.0, 1.0, 0.0
        for r in Rseq:
            eq *= (1 + rung * r); peak = max(peak, eq); mdd = max(mdd, (peak - eq) / peak)
        g1res["rungs"][tag] = {"dd_pct": round(mdd * 100, 2)}
    g1res.update({"wr": round(wr, 4), "pf": round(min(pf, 999), 4), "expR": round(expR, 4)})
    g1_pass = bool(wr >= 0.55 and min(pf, 999) >= 1.5 and all(v["dd_pct"] <= 15.0 for v in g1res["rungs"].values()))
    g1res["verdict"] = "PASS" if g1_pass else "FAIL"
    out["G1_forward_full_B6_bar"] = g1res

    # descriptive pool SPRT (NOT pre-registered — per-cell P1 remains authoritative)
    sigma = 3.0  # p1_sequential_v32.md sigma table: Track B cells default 3.0
    import math
    LN_A, LN_B = math.log((1 - 0.20) / 0.025), math.log(0.20 / (1 - 0.025))
    w = int((Rseq > 0).sum())
    llr_wr = w * math.log(0.55 / 0.50) + (len(Rseq) - w) * math.log(0.45 / 0.50)
    llr_r = (0.10 / sigma ** 2) * (len(Rseq) * expR) - len(Rseq) * (0.10 ** 2) / (2 * sigma ** 2)
    out["G1b_pool_SPRT_descriptive"] = {
        "note": "POOL-level SPRT is NOT pre-registered (p1_sequential_v32.md is per-cell); "
                "descriptive extension only, recorded verbatim; per-cell P1 authoritative",
        "n": len(Rseq), "wins": w, "sigma_used": sigma,
        "LLR_WR": round(llr_wr, 3), "LLR_expR": round(llr_r, 3),
        "bounds": {"ln_A": round(LN_A, 4), "ln_B": round(LN_B, 4)},
        "action": "HOLD (descriptive)" if (llr_wr < LN_A and llr_r < LN_A and llr_wr > LN_B and llr_r > LN_B)
                  else ("CONFIRM-zone(descriptive)" if (llr_wr >= LN_A and llr_r >= LN_A) else "REJECT-zone(descriptive)")}

    # G2 ruin MC (REAL forward tail)
    by_day = {}
    for r in rows:
        by_day.setdefault(r[0] // 86400, []).append(r[2])
    g2 = {"rungs": {}}
    for tag, rung in RUNGS.items():
        g2["rungs"][tag] = ruin_mc(by_day, rung)
    g2["ruin_rule"] = "P(DD>=15%)<1% AND P(eq<=90%)<1%"
    g2["verdict"] = "PASS" if all(v["P_DD_ge_15pct"] < 0.01 and v["P_eq_le_90pct"] < 0.01
                                  for v in g2["rungs"].values()) else "FAIL"
    out["G2_ruin_gate_real_tail"] = g2

    # G3 stress P1-P5 (battery-side, D6/g1 methods)
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    regmap = {s["id"]: s for s in reg["scenarios"]}
    ce = vb.CostEngine()
    cells_stress, base_pool, missing = {}, [], []
    lat_pool, shuf_pool, per_cell_oos = [], [], {}
    for sid in B_IDS:
        row = regmap.get(sid)
        if row is None:
            missing.append(sid); continue
        fam = fams[row["family_id"]]
        scen = {**row, "primitive": fam["primitive"], "params": fam["params"],
                "exit_family": fam["exit_family"], "dir": fam["dir"],
                "bias": fam["bias"], "klass": fam["klass"]}
        s = g1.load_hist(scen["symbol"], scen["tf"])
        if s is None:
            missing.append(sid); continue
        ind = vb.indicators(s)
        d1 = g1.load_hist(scen["symbol"], "d1")
        bias = vb.d1_bias_map(s, d1)
        fn = prim.PRIMITIVES[scen["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], dict(scen["params"], _tf=scen["tf"]), ind)
        sig.setdefault("flags", {})["primitive"] = scen["primitive"]
        dirr = vb.apply_masks(s, scen, sig, ind, ce, bias)
        mm = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
        tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                            scen["exit_family"], ind, mm)
        base_rows = [r for r in g1.trades_to_rows(vb.gate_filter(ce, scen, tr), s, ind, ce, scen["symbol"]) if r[13] == 1]
        m0, _ = pool_of(base_rows)
        # P1 cost 2x
        m1 = g1.pool_metrics([r for r in (g1.rerow_cost(r, ce, 2.0) for r in base_rows) if r[13] == 1])
        # P2 latency 1 bar
        dirr_lat = np.concatenate([np.zeros(1, dtype=dirr.dtype), dirr[:-1]])
        trl = vb.replay_fast(s, dirr_lat, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                             scen["exit_family"], ind, mm)
        lat_rows = [r for r in g1.trades_to_rows(vb.gate_filter(ce, scen, trl), s, ind, ce, scen["symbol"]) if r[13] == 1]
        ml, _ = pool_of(lat_rows)
        lat_pool.extend(lat_rows)
        # P3 direction shuffle (seed 1234)
        rng = np.random.default_rng(SHUF_SEED)
        dirr_sh = dirr.copy()
        flip = rng.random(len(dirr_sh)) < 0.5
        dirr_sh[flip] = -dirr_sh[flip]
        trs = vb.replay_fast(s, dirr_sh, sig.get("stop", np.zeros(s["n"])), sig.get("flags", {}),
                             scen["exit_family"], ind, mm)
        shuf_rows = [r for r in g1.trades_to_rows(vb.gate_filter(ce, scen, trs), s, ind, ce, scen["symbol"]) if r[13] == 1]
        ms, _ = pool_of(shuf_rows)
        shuf_pool.extend(shuf_rows)
        cells_stress[sid] = {"symbol": scen["symbol"], "tf": scen["tf"],
                             "S0_base": m0, "P1_cost2x": m1, "P2_latency1bar": ml,
                             "P3_shuffle_pf": ms.get("pf")}
        base_pool.extend(base_rows)
        per_cell_oos[sid] = [r[7] for r in base_rows]
        log("%s base n=%s pf=%s cost2x pf=%s lat expR=%s shuf pf=%s" %
            (sid, m0.get("n"), m0.get("pf"), m1.get("pf"), ml.get("exp_R"), ms.get("pf")))
    pm, oos_rows = pool_of(base_pool)
    m1p = g1.pool_metrics([r for r in (g1.rerow_cost(r, ce, 2.0) for r in oos_rows) if r[13] == 1])
    mlp = g1.pool_metrics([r for r in lat_pool if r[13] == 1])
    msp = g1.pool_metrics([r for r in shuf_pool if r[13] == 1])
    # pooled session holdout (P4)
    sess_exp = {}
    for s_i in (0, 1, 2, 3):
        rr = [r[7] for r in oos_rows if r[14] == s_i]
        sess_exp["s%d" % s_i] = {"n": len(rr), "expR": round(float(np.mean(rr)), 4) if rr else None}
    p4_ok = sum(1 for v in sess_exp.values() if v["n"] >= 10 and v["expR"] is not None and v["expR"] > 0) >= 3
    # P5 tail
    cell_p5 = [abs(float(np.percentile(v, 5))) for v in per_cell_oos.values() if len(v) >= 5]
    worst_p5 = max(cell_p5) if cell_p5 else None
    p5_ = {}
    if len(oos_rows):
        p5_pool = float(np.percentile([r[7] for r in oos_rows], 5))
        eq, peak, mdd = 1.0, 1.0, 0.0
        for r in sorted(oos_rows, key=lambda x: x[0]):
            eq *= (1 + 0.001 * r[7]); peak = max(peak, eq); mdd = max(mdd, (peak - eq) / peak)
        p5_ = {"pool_p5_R": round(p5_pool, 3), "worst_cell_abs_p5": round(worst_p5, 3) if worst_p5 else None,
               "pool_dd_pct_at_0.10": round(mdd * 100, 2)}
    g3 = {"pool_base": pm, "pool_cost2x": m1p, "pool_latency1bar": mlp,
          "pool_shuffle": msp, "pool_session_holdout": sess_exp,
          "pool_tail": p5_, "cells": cells_stress, "series_missing": missing,
          "legs": {
              "P1_cost2x": bool(m1p.get("n") and m1p.get("pf", 0) >= 1.5 and m1p.get("exp_R", -9) > 0),
              "P2_latency1bar_pool_expR_gt0": bool(mlp.get("n") and mlp.get("exp_R", -9) > 0),
              "P3_shuffle_pf_lt_base": bool(msp.get("n") and msp.get("pf", 999) < (pm.get("pf") or 999)),
              "P4_session_3of4": p4_ok,
              "P5_tail": bool(p5_ and worst_p5 and p5_["pool_p5_R"] >= -1.5 * worst_p5
                              and p5_["pool_dd_pct_at_0.10"] <= 15.0)}}
    g3["verdict"] = "PASS" if all(g3["legs"].values()) else "FAIL"
    out["G3_stress_P1_P5_battery_side"] = g3

    # G4 PBO (C3): per-cell OOS net_r arrays (v27_b4 method)
    g4 = b4.cscv_pbo({k: np.array(v) for k, v in per_cell_oos.items() if len(v) >= 20})
    out["G4_pbo_cscv"] = {"result": g4,
                          "excluded_cells_lt20_oos": [k for k, v in per_cell_oos.items() if len(v) < 20],
                          "r14_rider": ("n>=300 forward + deflated SR REQUIRED for promotion"
                                        if (g4.get("pbo") or 0) > 0.5 else "none (PBO<=0.5)")}

    out["CONFIRM_CANDIDATE"] = bool(g1_pass and g2["verdict"] == "PASS" and g3["verdict"] == "PASS")
    out["verdict_note"] = ("CONFIRM-CANDIDATE eligibility = G1 AND G2 AND G3 all pass; "
                           "PBO recorded; R14 rider applied if PBO>0.5; promotion ONLY via "
                           "owner CONNECT MT5 (R25). No bar lowering (R24).")
    out["runtime_s"] = round(time.time() - t0, 1)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("G1 %s | G2 %s | G3 %s | PBO %s | CONFIRM_CANDIDATE=%s" %
          (g1res["verdict"], g2["verdict"], g3["verdict"], g4.get("pbo"), out["CONFIRM_CANDIDATE"]))
    print("written", OUT)


if __name__ == "__main__":
    main()

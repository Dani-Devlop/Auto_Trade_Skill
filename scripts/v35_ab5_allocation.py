#!/usr/bin/env python3
"""v35.1 (2Z.1) AB5 — CAPITAL ALLOCATION OPTIMIZATION across kept-4 candidates.

MISSION (owner words: CAPITAL ALLOCATION OPTIMIZATION): given the v34.1 Z3 portfolio rule
(kept-4 = G_pooled_XAU, G_pooled_XAG, K1_short_XAU, H34_regdiv_XAG after the rho>0.9 drop
rule; K3 dropped), the ruin budget (P(DD>=15%)<1% AND P(eq<=90%)<1%) and the AB3 VaR/CVaR
tails, optimize long-only capital weights across candidates maximizing daily Sharpe subject
to the constraints. DESCRIPTIVE/PROPOSAL: unlocks nothing (R25); default rung stays 0.10%.

FROZEN PROCEDURE (committed with results; deterministic, seeded):
  streams     : engine-exact OOS daily R per candidate (v34_z3_portfolio.oos_rows_for,
                pinned models; H34 keep_regs (0,2)); common UTC days grid.
  objective   : daily Sharpe = mean/std of weighted day-sum R on common days.
  constraints : w_i >= 0, sum w = 1, w_i <= 0.45 (concentration cap);
                chronological pooled equity DD at rung 0.10% <= 15%;
                joint_ruin (day-block bootstrap, 20k paths, seed 20261218):
                P(DD>=15%)<1% AND P(eq<=90%)<1%.
  search      : stage 1 grid step 0.05 over the capped simplex -> feasible set
                (chronological DD constraint); stage 2 joint_ruin MC on the top 50 by
                Sharpe among feasible; best passing MC wins; ties -> lower K1 weight.
  baselines   : equal-risk (0.25x4), inverse-DD (Z3), Sharpe-max.
  reporting   : allocation table + per-candidate contribution + portfolio VaR/CVaR
                (AB3 method) per allocation.
Output: data/battery/v35_ab5_allocation.json
"""
from __future__ import annotations
import itertools, json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z2_mine as mz  # noqa: E402
import v35_ab1_walkforward as ab1  # noqa: E402
import v34_z3_portfolio as z3  # noqa: E402

OUT = ROOT / "data" / "battery" / "v35_ab5_allocation.json"
NAMES = ["G_pooled_XAU", "G_pooled_XAG", "K1_short_XAU", "H34_regdiv_XAG"]
STEP, CAP, TOPK, RUNG = 0.05, 0.45, 50, 0.0010
N_PATHS, SEED = 20000, 20261218


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def build_streams():
    gx = z3.oos_rows_for("XAUUSD", "pullback_ma__p1__be1r_t__long", pinned=z3.G_PARAMS["XAUUSD"])
    ga = z3.oos_rows_for("XAGUSD", "pullback_ma__p1__be1r_t__long", pinned=z3.G_PARAMS["XAGUSD"])
    k1 = z3.K_MINE["trackK"]["trials"][0]["pinned"]
    k1r = z3.oos_rows_for("XAUUSD", "pullback_ma__p1__be1r_t__short", pinned=k1, side=-1)
    h34 = z3.oos_rows_for("XAGUSD", "divergence__p0__be1r_t__long", regime_keep=(0, 2))
    rows = {"G_pooled_XAU": gx, "G_pooled_XAG": ga, "K1_short_XAU": k1r, "H34_regdiv_XAG": h34}
    dailies = [z3.daily_series(rows[nm]) for nm in NAMES]
    days, M, C = z3.corr_matrix(dailies)
    return rows, dailies, np.array(days), M, C


def daily_sharpe(M, w):
    p = M @ np.array(w)
    return float(p.mean() / p.std()) if p.std() > 0 else -9.0


def chrono_dd(M, w, rung=RUNG):
    p = M @ np.array(w)
    eq, peak, mdd = 1.0, 1.0, 0.0
    for r in p:
        eq *= (1 + rung * r)
        peak = max(peak, eq)
        mdd = max(mdd, (peak - eq) / peak)
    return mdd * 100.0


def grid_weights(step=STEP, cap=CAP):
    n = len(NAMES)
    k = int(round(1.0 / step))
    out = []
    for combo in itertools.product(range(k + 1), repeat=n):
        if sum(combo) != k:
            continue
        w = [c * step for c in combo]
        if max(w) <= cap + 1e-9:
            out.append(w)
    return out


def main():
    t0 = time.time()
    log("rebuilding candidate streams (pinned models)...")
    rows, dailies, days, M, C = build_streams()
    log("common days=%d" % len(days))
    rho = {}
    for i in range(len(NAMES)):
        for j in range(i + 1, len(NAMES)):
            rho["%s|%s" % (NAMES[i], NAMES[j])] = round(float(C[i, j]), 3)
    cand_metrics = {nm: {k: z3.pool_metrics_rows(rows[nm]).get(k)
                         for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")} for nm in NAMES}
    # baselines
    w_eq = [0.25] * 4
    dds = [cand_metrics[nm]["dd_pct_at_rung"] or 15.0 for nm in NAMES]
    inv = [1.0 / max(d, 0.5) for d in dds]
    w_inv = [x / sum(inv) for x in inv]
    # stage 1: grid -> feasible by chronological DD
    log("stage 1: grid search (%d combos)..." % len(grid_weights()))
    feas = []
    for w in grid_weights():
        dd = chrono_dd(M, w)
        if dd <= 15.0:
            feas.append((daily_sharpe(M, w), dd, tuple(w)))
    feas.sort(key=lambda t: (-t[0], t[2]))
    log("feasible (chrono DD<=15): %d" % len(feas))
    # stage 2: ruin MC on top-K by Sharpe
    log("stage 2: joint_ruin MC on top %d ..." % TOPK)
    passing = []
    for sr, dd, w in feas[:TOPK]:
        r = z3.joint_ruin(dailies, list(w), rung=RUNG, paths=N_PATHS, seed=SEED)
        if r["p_dd_ge_15pct"] < 1.0 and r["p_eq_le_90pct"] < 1.0:
            passing.append({"weights": list(w), "daily_sharpe": round(sr, 4),
                            "chrono_dd_pct": round(dd, 3), "ruin": r})
    if passing:
        passing.sort(key=lambda p: (-p["daily_sharpe"],
                                    p["weights"][2]))  # tie -> lower K1 weight
        best = passing[0]
    else:
        best = None
    # portfolio tails per allocation (AB3 method)
    def port_tail(w):
        p = M @ np.array(w)
        x = np.sort(p)
        var95, var99 = float(np.percentile(x, 5)), float(np.percentile(x, 1))
        c95 = float(x[x <= var95].mean()) if (x <= var95).any() else var95
        c99 = float(x[x <= var99].mean()) if (x <= var99).any() else var99
        return {"var95_R": round(var95, 3), "cvar95_R": round(c95, 3),
                "var99_R": round(var99, 3), "cvar99_R": round(c99, 3)}
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB5 capital allocation optimization (v35.1 2Z.1)",
           "candidates": NAMES, "candidate_metrics": cand_metrics,
           "pairwise_daily_rho": rho, "common_days": len(days),
           "frozen": {"step": STEP, "cap": CAP, "topk": TOPK, "rung": RUNG,
                      "n_paths": N_PATHS, "seed": SEED,
                      "constraints": "w>=0, sum=1, w<=0.45, chrono DD<=15%, ruin<1% (both legs)"},
           "stage1_feasible": len(feas),
           "stage2_passing": len(passing),
           "baselines": {}, "sharpe_max": best, "allocation_table": []}
    for tag, w in (("equal_risk", w_eq), ("inverse_dd", w_inv)):
        r = z3.joint_ruin(dailies, w, rung=RUNG, paths=N_PATHS, seed=SEED)
        out["baselines"][tag] = {"weights": [round(x, 4) for x in w],
                                 "daily_sharpe": round(daily_sharpe(M, w), 4),
                                 "chrono_dd_pct": round(chrono_dd(M, w), 3),
                                 "ruin": r, "tail": port_tail(w)}
        log("baseline %s sharpe=%s dd=%s ruin=%s" % (
            tag, out["baselines"][tag]["daily_sharpe"],
            out["baselines"][tag]["chrono_dd_pct"], r["p_dd_ge_15pct"]))
    if best:
        out["sharpe_max"]["tail"] = port_tail(best["weights"])
        for nm, w in zip(NAMES, best["weights"]):
            out["allocation_table"].append({"candidate": nm, "weight": round(w, 4),
                                            "rung_default_pct": 0.10,
                                            "risk_contribution_note":
                                                "w x candidate DD@rung=%.2f" % (cand_metrics[nm]["dd_pct_at_rung"] or 0)})
        log("BEST sharpe_max: w=%s sharpe=%s dd=%s ruin=%s" % (
            [round(x, 3) for x in best["weights"]], best["daily_sharpe"],
            best["chrono_dd_pct"], best["ruin"]["p_dd_ge_15pct"]))
    else:
        out["sharpe_max"] = None
        out["note_no_pass"] = "no grid allocation passed both ruin legs at 0.10% rung (disclosed)"
    out["unlocks_nothing"] = "R25/R26: proposal only; default rung 0.10% unchanged; owner words required for any deployment"
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs)" % (OUT, time.time() - t0))
    print(json.dumps({"best": best, "baselines": {k: {"w": v["weights"], "sr": v["daily_sharpe"]}
                                                  for k, v in out["baselines"].items()}}, indent=1))


if __name__ == "__main__":
    main()

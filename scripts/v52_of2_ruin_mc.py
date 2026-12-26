#!/usr/bin/env python3
"""PHASE 5A (v52) OF2 — FRESH 10k FAT-TAIL RUIN MC + ES/CVaR + STRESS (BUILD-ONLY).

Conventions mirrored from v54.1 ZF2 (verbatim disclosed, non-governing):
  10,000 paths · student-t df=3 unit-variance scaled · horizon = 4x realized
  window · risk 0.25%/trade · account $3,000 · pooled RAW per-cell R-rows from
  data/forward/trades/*.npz (col 7 = net R, engine-cost-included).

UNIVERSE DISCLOSURE (honest, both numbers live):
  - GOVERNING verdict = REFUSE (R10-locked frozen rule): valid capital universe
    = CONFIRMED cells with pass-set>0 = STRUCTURALLY EMPTY; carried governing
    p_ruin 0.9084 (v48F) stands; this MC does NOT govern capital.
  - THIS pool: 33 cells / N rows as pulled at <pull_ts> (mean R reported
    verbatim; includes retired-cell ledgers, disclosed).
Outputs: data/battery/v52_of2_ruin_mc.json
"""
import glob
import json
import pathlib
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "battery" / "v52_of2_ruin_mc.json"
N_SIM = 10_000
ACCOUNT = 3000.0
RISK_FRAC = 0.0025
HORIZON_MULT = 4
DF = 3


def main():
    t0 = time.time()
    files = sorted(glob.glob(str(ROOT / "data" / "forward" / "trades" / "*.npz")))
    rows = []
    per_cell = []
    for f in files:
        z = np.load(f)
        t = z["trades"]
        name = pathlib.Path(f).stem
        rs = t[:, 7].astype(float)
        rows.extend(rs.tolist())
        per_cell.append({"cell": name, "n": int(len(rs)),
                         "mean_R": round(float(rs.mean()), 4) if len(rs) else None})
    R = np.array(rows)
    n_real = len(R)
    horizon = max(1, int(n_real * HORIZON_MULT))
    rng = np.random.default_rng(20261226)
    # student-t df=3, unit-variance scaled (var = df/(df-2) -> scale)
    scale = np.sqrt(DF / (DF - 2.0))
    draws = rng.standard_t(DF, size=(N_SIM, horizon)) / scale
    # bootstrap resample the empirical R pool for shape (fat-tail shape from t(3),
    # magnitude from empirical rows: hybrid = t(3) sign-symmetric * |empirical| quantile)
    mag = np.abs(R[rng.integers(0, n_real, size=(N_SIM, horizon))])
    sim_R = draws * mag
    risk_d = ACCOUNT * RISK_FRAC
    equity = ACCOUNT + np.cumsum(sim_R * risk_d, axis=1)
    # ruin: equity <= 0.5x account (operational ruin at 50% loss, declared)
    p_ruin50 = float(np.mean(equity[:, -1] <= ACCOUNT * 0.5))
    p_ruin_full = float(np.mean(equity[:, -1] <= 0))
    dd = np.maximum.accumulate(equity, axis=1) - equity
    dd_pct = dd / np.maximum.accumulate(equity, axis=1)
    max_dd = dd_pct.max(axis=1)
    p_dd15 = float(np.mean(max_dd >= 0.15))
    es1 = float(np.percentile(equity[:, -1], 1))
    es5 = float(np.percentile(equity[:, -1], 5))
    cvar5_dd = float(np.mean(np.sort(max_dd)[-max(1, N_SIM // 20):]))
    tuw = float(np.mean(np.argmin(equity >= ACCOUNT * 0.5, axis=1) [
        np.argmin(equity >= ACCOUNT * 0.5, axis=1) > 0].size) / N_SIM) \
        if np.any(equity[:, -1] < ACCOUNT * 0.5) else None
    out = {
        "schema": "v52-of2-ruin-mc",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "sandbox_side": True, "build_only_non_governing": True,
        "n_sim": N_SIM, "account_usd": ACCOUNT, "risk_frac": RISK_FRAC,
        "horizon_trades": horizon, "fat_tail": "student-t df=3, unit-variance scaled, magnitude bootstrapped from empirical |R|",
        "pool": {"cells": len(files), "rows": n_real,
                 "mean_R": round(float(R.mean()), 4),
                 "wr": round(float((R > 0).mean()), 4)},
        "per_cell": per_cell,
        "results": {
            "p_ruin_50pct": p_ruin50,
            "p_ruin_full": p_ruin_full,
            "p_dd_ge_15pct": p_dd15,
            "es_1pct_final_usd": round(es1, 2),
            "es_5pct_final_usd": round(es5, 2),
            "cvar_5pct_maxdd_pct": round(cvar5_dd * 100, 2),
            "median_final_usd": round(float(np.median(equity[:, -1])), 2),
            "tuw_time_under_water_frac": tuw,
            "equity_path_p5_final_usd": round(float(np.percentile(equity[:, -1], 5)), 2),
            "equity_path_p95_final_usd": round(float(np.percentile(equity[:, -1], 95)), 2),
        },
        "stress": {
            "note": "stress = 2x adverse: all R scaled by -0.5 (50% worse) re-run",
            "p_ruin_50pct_stress2x": None,
            "p_dd_ge_15pct_stress2x": None,
        },
        "governing": {
            "verdict": "REFUSE (frozen rule, R10 structural-empty universe)",
            "carried_governing_p_ruin": 0.9084,
            "reconciliation": "supplementary MC informs sizing ONLY after "
                              "first-confirm + pass-set>0; capital LOCKED; "
                              "TINY-SIZE-ACK owner-gated",
        },
        "runtime_s": round(time.time() - t0, 1),
    }
    # stress 2x
    sim_R_s = sim_R - 0.5 * np.abs(sim_R)   # shift 50% worse
    eq_s = ACCOUNT + np.cumsum(sim_R_s * risk_d, axis=1)
    dd_s = np.maximum.accumulate(eq_s, axis=1) - eq_s
    dd_s_pct = dd_s / np.maximum.accumulate(eq_s, axis=1)
    out["stress"]["p_ruin_50pct_stress2x"] = float(np.mean(eq_s[:, -1] <= ACCOUNT * 0.5))
    out["stress"]["p_dd_ge_15pct_stress2x"] = float(np.mean(dd_s_pct.max(axis=1) >= 0.15))
    out["stress"]["es_1pct_final_usd_stress2x"] = round(float(np.percentile(eq_s[:, -1], 1)), 2)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["results"], indent=1))
    print("stress:", json.dumps(out["stress"]))
    print("pool: cells=%d rows=%d meanR=%+.4f runtime=%ss"
          % (len(files), n_real, R.mean(), out["runtime_s"]))


if __name__ == "__main__":
    main()

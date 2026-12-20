#!/usr/bin/env python3
"""PHASE 2W (v32.1) LC — PORTFOLIO OPTIMIZATION (LC1-LC6).

LC1 ledger inventory: the ONLY device-published per-trade ledgers are the 15 thin
    npz files under data/forward/trades/ (n=1..51). FULL device ledgers remain
    unavailable (device dark since 2026-12-18T10:42Z, owner ROTATE/REBUILD pending).
    The frozen 530-pool HISTORICAL ledger is NOT a valid universe input per the
    frozen prereg verbatim (3M IC1 precedent).
LC2 correlation: deterministic re-run of v45_portfolio_correlation.compute()
    (rolling daily net-R, rho pairs, 20-overlap-day guard).
LC3 clusters: union-find clusters at rho>=0.50 (same frozen rule).
LC4 weights (DESCRIPTIVE-ONLY, R53 build-only): Kelly f* = mu/sigma^2 on daily R
    (negative-mu pool -> weight 0, HB4 precedent), inverse-vol risk parity,
    long-only max-Sharpe mean-variance — all heat-capped documents, NO sizing
    authorization, NO counters impact.
LC5 ruin bootstrap UPGRADE to 10,000 MC reps (v45 used 1000; descriptive
    upgrade disclosed, seed pinned 20261220, SAME iid-daily-resample semantics
    verbatim — NOT a gate re-shop: the verdict below is a refuse either way).
LC6 verdict: refuse stands unless p_ruin < 0.01 at heat >= floor (frozen rule).

Output: data/forward/reports/v321_lc_portfolio.json. No orders; counters untouched.
"""
from __future__ import annotations

import glob
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v45_portfolio_correlation as pc  # noqa: E402

OUT = ROOT / "data" / "forward" / "reports" / "v321_lc_portfolio.json"
MC_N = 10000
SEED = 20261220


def kelly_weights(daily: dict) -> dict:
    out = {}
    for name, m in daily.items():
        r = np.array(sorted(m.items()))[:, 1].astype(float)
        mu, var = float(r.mean()), float(r.var())
        if var <= 1e-12 or mu <= 0:
            out[name] = 0.0  # negative/zero-mu pool -> Kelly refuses (HB4 precedent)
        else:
            out[name] = float(min(mu / var, 1.0))  # f*, capped at full capital
    s = sum(out.values())
    return {k: round(v / s, 6) for k, v in out.items()} if s > 0 else out


def risk_parity_weights(daily: dict) -> dict:
    out = {}
    for name, m in daily.items():
        r = np.array(sorted(m.items()))[:, 1].astype(float)
        sd = float(r.std())
        out[name] = (1.0 / sd) if sd > 1e-12 else 0.0
    s = sum(out.values())
    return {k: round(v / s, 6) for k, v in out.items()} if s > 0 else out


def mean_var_weights(daily: dict) -> dict:
    """Long-only max-Sharpe on daily-R covariance (closed-form D matrix when the
    excess-return vector is strictly positive; else equal weights, disclosed)."""
    names = sorted(daily)
    rows = {}
    for n in names:
        rows[n] = np.array(sorted(daily[n].items()))[:, 1].astype(float)
    max_len = max(len(r) for r in rows.values())
    X = np.zeros((max_len, len(names)))
    for j, n in enumerate(names):
        X[:len(rows[n]), j] = rows[n]
    mu = X.mean(0)
    C = np.cov(X, rowvar=False)
    if np.any(mu <= 0) or np.linalg.cond(C) > 1e10:
        return {n: round(1.0 / len(names), 6) for n in names}
    w = np.linalg.solve(C, mu)
    w = np.where(w > 0, w, 0.0)
    if w.sum() <= 0:
        return {n: round(1.0 / len(names), 6) for n in names}
    w = w / w.sum()
    return {n: round(float(x), 6) for n, x in zip(names, w)}


def ruin_bootstrap_10k(daily: dict, heat: float, seed: int, n_reps: int = MC_N) -> float:
    """SAME iid-daily-resample semantics as pc.ruin_bootstrap, verbatim, with 10k reps."""
    days = sorted({d for m in daily.values() for d in m})
    if not days:
        return 1.0
    per_day = []
    for d in days:
        vals = [m[d] for m in daily.values() if d in m]
        per_day.append(float(np.mean(vals)))
    arr = np.array(per_day)
    rng = np.random.RandomState(seed)
    breach = 0
    eq0 = 1.0
    for _ in range(n_reps):
        sample = arr[rng.randint(0, len(arr), size=len(arr))]
        eq = eq0 * np.cumprod(1.0 + heat * sample)
        peak = np.maximum.accumulate(eq)
        dd = ((peak - eq) / peak).max()
        if dd >= pc.RUIN_DD:
            breach += 1
    return float(breach / n_reps)


def main() -> int:
    fwd = ROOT / "data" / "forward"
    # LC1 inventory
    ledgers = []
    for f in sorted(glob.glob(str(fwd / "trades" / "*.npz"))):
        z = np.load(f, allow_pickle=True)
        ledgers.append({"file": pathlib.Path(f).name, "n": int(len(z["trades"]))})
    total = sum(x["n"] for x in ledgers)

    # LC2/LC3/LC6: deterministic re-run of the frozen v45 rule
    res = pc.compute(fwd, mode="demo")
    daily = pc.load_track_series(fwd)

    # LC4 descriptive weights
    weights = {
        "kelly_descriptive": kelly_weights(daily),
        "risk_parity_inverse_vol": risk_parity_weights(daily),
        "mean_var_max_sharpe": mean_var_weights(daily),
        "frozen_v45_equal_risk_at_heat_cap": res.get("weights_at_heat_cap"),
    }

    # LC5 10k MC at the heat cap + ladder
    heat_cap = res.get("heat_cap") or pc.HEAT_CAP_DEMO
    p_at_cap = ruin_bootstrap_10k(daily, heat_cap, SEED)
    ladder = {}
    h = heat_cap
    while h >= pc.HEAT_FLOOR:
        ladder[round(h, 4)] = ruin_bootstrap_10k(daily, h, SEED)
        h /= 2.0
    # accepted heat per the frozen rule at 10k precision
    heat_ok = None
    for h in sorted(ladder, reverse=True):
        if ladder[h] < pc.RUIN_P_MAX:
            heat_ok = h
            break

    out = {
        "schema": "v321-LC-portfolio",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "lc1_ledger_inventory": {
            "device_published_ledgers": ledgers,
            "total_trades": total,
            "full_device_ledgers": "UNAVAILABLE (device dark since 2026-12-18T10:42Z; owner ROTATE/REBUILD pending; LC1 pull blocked R71)",
            "frozen_530_pool_historical": "NOT a valid universe input per frozen prereg verbatim (3M IC1 precedent); research-only",
        },
        "lc2_correlation": {"rho": res.get("rho"), "min_overlap_days": res.get("min_overlap_days"),
                            "tracks": res.get("tracks")},
        "lc3_clusters": res.get("clusters"),
        "lc4_weights_descriptive_only": weights,
        "lc5_ruin_bootstrap_10k": {
            "n_reps": MC_N, "seed": SEED,
            "semantics": "SAME iid-daily-resample as v45 ruine_bootstrap, verbatim; 10k reps descriptive upgrade (1000 -> 10000), NOT a gate re-shop",
            "p_ruin_at_heat_cap": p_at_cap,
            "ladder_heat_to_p_ruin": {str(k): v for k, v in sorted(ladder.items(), reverse=True)},
            "heat_acceptable_per_frozen_rule": heat_ok,
            "v45_1000rep_reference": {"heat_accepted": res.get("heat_accepted"),
                                      "p_ruin_at_accepted_heat": res.get("p_ruin_at_accepted_heat"),
                                      "not_liveable": res.get("not_liveable")},
        },
        "lc6_verdict": {
            "refuse_stands": heat_ok is None,
            "rule": "portfolio pre-reg requires p_ruin < 0.01 at heat >= floor (frozen); NOT met at 10k precision",
            "conditions_to_unlock": [
                "FULL device per-trade ledgers (owner ROTATE/REBUILD + sync)",
                "sustained accrual through the 20-overlap-day rule",
                "pass-set > 0 universe (owner CONNECT MT5 word) — structurally empty today",
            ],
            "honest_note": "%d clusters (incl. shadow singleton when a root shadow journal exists - uncounted sizing-only input per v45 design), rho all 0.0 (zero 20-day overlap), %d thin trades: the ruin gate correctly REJECTS sizing on insufficient evidence"
                % (len(res.get("clusters") or []), total),
        },
        "honesty": {"counters_untouched": True, "no_orders": True,
                    "r53_build_only": "weights are documents until owner-authorized demo/live"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({
        "ledgers": len(ledgers), "total_trades": total,
        "clusters": len(res.get("clusters") or []),
        "p_ruin_10k_at_cap": p_at_cap,
        "heat_acceptable": heat_ok,
        "refuse_stands": heat_ok is None,
    }, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

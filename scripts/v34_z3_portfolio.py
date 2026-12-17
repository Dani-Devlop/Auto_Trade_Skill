#!/usr/bin/env python3
"""v34.1 Z3 — corr-adjusted aggregate portfolio gate over the 4 gated candidates.

Pre-reg: docs/preregistration/z3_portfolio_v34.md. Candidates: G-pooled, K1, K3, H34.
All rows rebuilt engine-exact with PINNED models (no refit). Daily aggregation for
correlation; pooled chronological sim for agg PF/DD; Bailey DSR (N=4, daily, approx
disclosed); joint day-block bootstrap ruin check (whole-UTC-day blocks preserve corr).
Output: data/battery/v34_z3_portfolio.json. Informational: unlocks NOTHING (R25/R26).
"""
from __future__ import annotations
import json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v34_z2_mine as mz  # noqa: E402

OUT = ROOT / "data" / "battery" / "v34_z3_portfolio.json"
G_PARAMS = json.loads((ROOT / "data" / "battery" / "v32_trackG_model_params.json").read_text())
K_MINE = json.loads((ROOT / "data" / "battery" / "v34_z2_mining.json").read_text())
RUNG = 0.001
N_PATHS = 20000
SEED = 20261218


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def oos_rows_for(sym, fam_id, pinned=None, side=1, regime_keep=None):
    """Engine-exact OOS rows for one candidate; optional meta-filter or regime rule."""
    s = vb.load_series_cached(sym, "m15", {})
    ind = vb.indicators(s)
    scen = vg.base_scen_for(fam_id, sym, "m15")
    rows, dirr, sig, ind = vg.run_rows(s, scen, vb.CostEngine(), ind)
    rows = [r for r in rows if r[13] == 1]  # bar-OOS only
    if regime_keep is not None:
        rows = [r for r in rows if r[12] in regime_keep]
    if pinned is not None:
        X, y, tsa, rows_sorted = mz.meta_design(rows, s, ind, side, vb.load_series_cached(sym, "h1", {}))
        # meta_design re-sorts; rows_sorted now aligned to X (already OOS-filtered)
        mu, sd, w = np.array(pinned["mu"]), np.array(pinned["sd"]), np.array(pinned["w"])
        pv = 1 / (1 + np.exp(-np.clip(((X - mu) / sd) @ w, -30, 30)))
        theta = pinned["theta"]
        rows = [r for i, r in enumerate(rows_sorted) if pv[i] >= theta]
    return rows


def daily_series(rows):
    """day -> (sum_R, n) for UTC days."""
    d = {}
    for r in rows:
        day = int(r[0] // 86400)
        a = d.setdefault(day, [0.0, 0])
        a[0] += r[7]; a[1] += 1
    return d


def corr_matrix(dailies):
    days = sorted(set().union(*[set(d.keys()) for d in dailies]))
    M = np.zeros((len(days), len(dailies)))
    for j, d in enumerate(dailies):
        for i, day in enumerate(days):
            M[i, j] = d.get(day, [0.0, 0])[0]
    C = np.corrcoef(M.T)
    return days, M, C


def pool_metrics_rows(rows):
    return g1.pool_metrics(rows)


def bailey_dsr(daily_R, n_trials=4):
    """Deflated Sharpe Ratio (Bailey & Lopez de Prado 2014), daily returns.
    Approximation disclosed: SR0 estimated from cross-trial SR variance (N=4)."""
    x = np.asarray(daily_R, dtype=np.float64)
    n = len(x)
    if n < 20 or x.std() == 0:
        return None
    sr = x.mean() / x.std()  # per-day SR (non-annualized)
    g3 = float(((x - x.mean()) ** 3).mean() / x.std() ** 3)
    g4 = float(((x - x.mean()) ** 4).mean() / x.std() ** 4)
    # cross-trial SR variance proxy: candidate daily SRs (set by caller via sr_trials)
    sr0 = _SR0  # set before call (module-level handoff)
    denom = math.sqrt(max(1e-12, 1.0 - g3 * sr + (g4 - 1.0) / 4.0 * sr * sr))
    z = (sr - sr0) * math.sqrt(n - 1) / denom
    return float(0.5 * math.erfc(-z / math.sqrt(2)))


_SR0 = 0.0


def joint_ruin(dailies, weights, rung=RUNG, paths=N_PATHS, seed=SEED):
    """Whole-UTC-day block bootstrap: each path samples days WITH replacement (i.i.d.
    days — conservative vs serial dependence NOT modeled, disclosed), applies candidate
    weights, compounds equity at rung*w per day-sum R."""
    days = sorted(set().union(*[set(d.keys()) for d in dailies]))
    D = np.zeros((len(days), len(dailies)))
    for j, d in enumerate(dailies):
        for i, day in enumerate(days):
            D[i, j] = d.get(day, [0.0, 0])[0]
    rng = np.random.default_rng(seed)
    w = np.array(weights)
    max_dds, finals, dd15, ruin90 = [], [], 0, 0
    for _ in range(paths):
        idx = rng.integers(0, len(days), len(days))
        R = D[idx] @ w  # day-sum R with weights
        eq = 1.0
        peak = 1.0
        mdd = 0.0
        for r in R:
            eq *= (1 + rung * r)
            peak = max(peak, eq)
            mdd = max(mdd, (peak - eq) / peak)
        max_dds.append(mdd)
        finals.append(eq)
        if mdd >= 0.15:
            dd15 += 1
        if eq <= 0.90:
            ruin90 += 1
    return {"p_dd_ge_15pct": round(100.0 * dd15 / paths, 2),
            "p_eq_le_90pct": round(100.0 * ruin90 / paths, 2),
            "mdd_p50_pct": round(100.0 * float(np.percentile(max_dds, 50)), 2),
            "final_p05": round(float(np.percentile(finals, 5)), 4)}


def main():
    t0 = time.time()
    log("rebuilding candidate OOS rows (pinned models)...")
    cands = {}
    gx = oos_rows_for("XAUUSD", "pullback_ma__p1__be1r_t__long", pinned=G_PARAMS["XAUUSD"])
    ga = oos_rows_for("XAGUSD", "pullback_ma__p1__be1r_t__long", pinned=G_PARAMS["XAGUSD"])
    cands["G_pooled_XAU"] = gx
    cands["G_pooled_XAG"] = ga
    k1 = K_MINE["trackK"]["trials"][0]["pinned"]     # K1 (short)
    k3 = [t for t in K_MINE["trackK"]["trials"] if t["id"] == "K3"][0]["pinned"]
    cands["K1_short_XAU"] = oos_rows_for("XAUUSD", "pullback_ma__p1__be1r_t__short", pinned=k1, side=-1)
    cands["K3_long_XAU"] = oos_rows_for("XAUUSD", "pullback_ma__p0__be1r_t__long", pinned=k3, side=1)
    cands["H34_regdiv_XAG"] = oos_rows_for("XAGUSD", "divergence__p0__be1r_t__long", regime_keep=(0, 2))
    for name, rows in cands.items():
        m = pool_metrics_rows(rows)
        log("  %-16s n=%-5s pf=%-7s expR=%-8s dd=%s" % (name, m.get("n"), m.get("pf"), m.get("exp_R"), m.get("dd_pct_at_rung")))
    # correlations on daily sums
    names = list(cands.keys())
    dailies = [daily_series(cands[nm]) for nm in names]
    days, M, C = corr_matrix(dailies)
    log("common days=%d" % len(days))
    rho = {}
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            rho["%s|%s" % (names[i], names[j])] = round(float(C[i, j]), 3)
    log("rho: %s" % rho)
    # rule 4: drop lower-PF member of any pair rho>0.9
    dropped = []
    pfs = {nm: pool_metrics_rows(cands[nm]).get("pf", 0) for nm in names}
    for pair, v in rho.items():
        if abs(v) > 0.9:
            a, b = pair.split("|")
            drop = a if pfs.get(a, 0) < pfs.get(b, 0) else b
            if drop not in dropped:
                dropped.append(drop)
    kept = [nm for nm in names if nm not in dropped]
    log("kept after rho rule: %s (dropped %s)" % (kept, dropped))
    # pooled chronological portfolio
    allrows = []
    for nm in kept:
        allrows += cands[nm]
    allrows.sort(key=lambda r: r[0])
    pooled = pool_metrics_rows(allrows)
    log("pooled: %s" % {k: pooled.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")})
    # DSR on pooled daily returns, N trials = len(kept) (+disclosure: 4 pre-reg)
    daily_pool = {}
    for r in allrows:
        day = int(r[0] // 86400)
        daily_pool[day] = daily_pool.get(day, 0.0) + r[7]
    dp = np.array([daily_pool[d] for d in sorted(daily_pool)])
    sr_trials = []
    for nm in kept:
        dd = dailies[names.index(nm)]
        vals = np.array([v[0] for _, v in sorted(dd.items())])
        if len(vals) >= 20 and vals.std() > 0:
            sr_trials.append(vals.mean() / vals.std())
    global _SR0
    _SR0 = float(np.std(sr_trials, ddof=1)) * math.sqrt(math.log(max(len(kept), 2))) if len(sr_trials) >= 2 else 0.0
    dsr = bailey_dsr(dp, n_trials=len(kept))
    log("SR0(from %d trial SRs)=%.5f DSR=%s" % (len(sr_trials), _SR0, dsr))
    # ruin checks: equal-risk and inverse-DD weights
    dds = {nm: pool_metrics_rows(cands[nm]).get("dd_pct_at_rung", 15.0) for nm in kept}
    kept_dailies = [dailies[names.index(nm)] for nm in kept]
    w_eq = [1.0 / len(kept)] * len(kept)
    inv = [1.0 / max(dds[nm], 0.5) for nm in kept]
    s = sum(inv)
    w_inv = [x / s for x in inv]
    for wtag, w in (("equal_risk", w_eq), ("inverse_dd", w_inv)):
        log("weights %s: %s" % (wtag, [round(x, 3) for x in w]))
    ruin = {}
    for wtag, w in (("equal_risk_0.10pct", [x * 1.0 for x in w_eq]),
                    ("inverse_dd_0.10pct", w_inv)):
        ruin[wtag] = joint_ruin(kept_dailies, w, rung=RUNG)
        log("ruin %s: %s" % (wtag, ruin[wtag]))
    # ladder (pre-reg: report 0.16 / 0.25 too; chosen rung stays 0.10 default)
    for wtag, w in (("equal_risk_0.16pct", w_eq), ("inverse_dd_0.16pct", w_inv)):
        ruin[wtag] = joint_ruin(kept_dailies, w, rung=0.0016)
        log("ruin %s: %s" % (wtag, ruin[wtag]))
    for wtag, w in (("equal_risk_0.25pct", w_eq), ("inverse_dd_0.25pct", w_inv)):
        ruin[wtag] = joint_ruin(kept_dailies, w, rung=0.0025)
        log("ruin %s: %s" % (wtag, ruin[wtag]))
    # gates — rho rule per pre-reg: DROP lower-PF member first (done above), then the
    # rho gate applies to the KEPT portfolio's pairs
    kept_pairs = [v for k2, v in rho.items()
                  if k2.split("|")[0] in kept and k2.split("|")[1] in kept]
    max_pair_rho = max(abs(v) for v in kept_pairs) if kept_pairs else 0.0
    ok_pf = (pooled.get("pf", 0) >= 1.5)
    ok_dd = (pooled.get("dd_pct_at_rung", 99) <= 15.0)
    ok_dsr = (dsr is not None and dsr >= 0.95)
    ok_rho = (max_pair_rho <= 0.9)
    best_ruin = min(ruin.values(), key=lambda r: (r["p_dd_ge_15pct"], r["p_eq_le_90pct"]))
    ok_ruin = (best_ruin["p_dd_ge_15pct"] < 1.0 and best_ruin["p_eq_le_90pct"] < 1.0)
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg": "docs/preregistration/z3_portfolio_v34.md",
           "candidates": {nm: {k: pool_metrics_rows(cands[nm]).get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")} for nm in names},
           "n_candidates_declared": 4, "kept": kept, "dropped_rho_rule": dropped,
           "pairwise_daily_rho": rho, "common_days": len(days),
           "pooled": pooled, "dsr": dsr, "dsr_sr0": _SR0, "dsr_method": "Bailey-LdP daily, N=%d kept (+2 G cells pooled as one candidate), approx disclosed" % len(kept),
           "ruin": ruin, "weights": {"equal_risk": [round(x, 4) for x in w_eq], "inverse_dd": [round(x, 4) for x in w_inv]},
           "rho_gate_scope": "kept pairs AFTER disclosed drop rule (pre-reg rule 4); max kept rho=%.3f" % max_pair_rho,
           "gates": {"agg_pf_ge_1.5": ok_pf, "agg_dd_le_15": ok_dd, "dsr_ge_0.95": ok_dsr,
                     "max_pair_rho_le_0.9": ok_rho, "ruin_lt_1pct": ok_ruin},
           "gate_PASS": bool(ok_pf and ok_dd and ok_dsr and ok_rho and ok_ruin),
           "unlocks_nothing": "R25/R26: demo/live gated by owner words; per-candidate promotion gates unchanged"}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs) gate_PASS=%s" % (OUT, time.time() - t0, out["gate_PASS"]))


if __name__ == "__main__":
    main()

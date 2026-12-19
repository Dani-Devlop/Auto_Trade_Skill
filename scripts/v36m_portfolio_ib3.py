#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB3 — PORTFOLIO DEEP (prereg ed52583 committed BEFORE run).

BUILD-ONLY / LOCKED (R53/R58). Adds to the v36k HB4 machinery (imported
verbatim): (1) IB1 config pools from the committed row store, (2) rolling-90d
correlation, (3) CVaR95-optimal weights, (4) ruin bootstrap UPGRADED to 10k MC
(chunked 10x1000 with one RandomState — iid semantics preserved, disclosed),
(5) CVaR95/99 reporting. rc=7 guard kept. NOTHING applied; no orders.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

if __import__("os").environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R53 BUILD-ONLY)\n")
    sys.exit(7)

import v36k_portfolio_optimize as po  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v36m_portfolio_prereg_ib3.json"
OUT = ROOT / "data" / "battery" / "v36m_ib3_portfolio.json"
ROWS = ROOT / "data" / "battery" / "v36m_ib1_rows.npz"
ROLL_WINDOW = 90
ROLL_STEP = 30
BOOT_10K = 10000
BOOT_CHUNK = 1000
SEED = 20261219


def ib1_pools() -> dict:
    """Daily net-R sums per IB1 config from the committed row store."""
    z = np.load(ROWS, allow_pickle=True)
    ids, ts, rs = z["ids"], z["ts"], z["net_r"]
    per_cfg: dict = {}
    for i in range(len(ids)):
        vid = str(ids[i])
        cfg = vid.split("-", 1)[0] + "CFG-" + vid.split("-", 1)[1].rsplit(
            "-", 0)[0] if False else None
        # config = variant id minus the symbol segment (ids are
        # "<FAM>-<tf>-<SYM>-<dir>-<params>[-tag]"); strip sym = parts[2]
        parts = vid.split("-")
        cfg = "-".join(parts[:2] + parts[3:])
        per_cfg.setdefault(cfg, [[], []])
        per_cfg[cfg][0].append(int(ts[i]))
        per_cfg[cfg][1].append(float(rs[i]))
    out = {}
    for cfg, (t, r) in per_cfg.items():
        out["ib1:" + cfg] = po.daily_map(np.array(t), np.array(r))
    return out


def rolling_rho(daily: dict) -> dict:
    """Nan-aware rolling 90d correlation (30d step) across all series."""
    names = sorted(daily)
    S = len(names)
    dayset = sorted(set().union(*[set(daily[m]) for m in names]))
    didx = {d: i for i, d in enumerate(dayset)}
    M = np.full((len(dayset), S), np.nan)
    for j, m in enumerate(names):
        for d, r in daily[m].items():
            M[didx[d], j] = r
    T = len(dayset)
    stats = {(i, j): [] for i in range(S) for j in range(i + 1, S)}
    w0 = 0
    while w0 + ROLL_WINDOW <= T:
        W = M[w0:w0 + ROLL_WINDOW]
        C = np.isnan(W)
        n = (~C).sum(axis=0)
        X = np.where(C, 0.0, W)
        ok = n >= 20
        if ok.sum() >= 2:
            Xc = X - np.where(ok, X.sum(axis=0) / np.maximum(n, 1), 0.0)
            Xc[:, ~ok] = 0.0
            cov = Xc.T @ Xc / np.maximum(n[None, :] * n[:, None] - 1, 1)
            sd = np.sqrt(np.diag(cov).copy())
            with np.errstate(divide="ignore", invalid="ignore"):
                corr = cov / np.outer(sd, sd)
            for i, j in stats:
                if ok[i] and ok[j] and i != j and np.isfinite(corr[i, j]):
                    stats[(i, j)].append(float(corr[i, j]))
        w0 += ROLL_STEP
    out = []
    for (i, j), vals in stats.items():
        if len(vals) >= 3:
            out.append({
                "pair": "%s|%s" % (names[i], names[j]),
                "n_windows": len(vals),
                "latest": round(vals[-1], 4),
                "mean": round(float(np.mean(vals)), 4),
                "min": round(float(np.min(vals)), 4),
                "max": round(float(np.max(vals)), 4),
                "n_windows_abs_rho_ge_0.5": int(sum(1 for v in vals
                                                    if abs(v) >= 0.5)),
            })
    return {"window": ROLL_WINDOW, "step": ROLL_STEP, "pairs": out}


def cvar95_optimal(daily: dict) -> dict:
    """Minimize 95% CVaR on the empirical union-day matrix (proj. gradient)."""
    members, days, mat = po.union_matrix(daily)
    n = len(members)
    if n == 0:
        return {}
    w = np.full(n, 1.0 / n)
    for _ in range(2000):
        port = mat @ w
        q = np.quantile(port, 0.05)
        tail = port <= q
        if not tail.any():
            break
        grad = -(mat[tail].mean(axis=0))  # d CVaR / d w (subgradient)
        w = w - 0.05 * grad
        w = np.clip(w, 0.0, 0.5)
        ex = w.sum() - 1.0
        if ex > 0:
            mask = w > 0
            w[mask] -= ex * (w[mask] / w[mask].sum())
            w = np.clip(w, 0.0, 0.5)
    return {m: round(float(wi), 6) for m, wi in zip(members, w)}


def cvar_of(daily: dict, w_member: dict) -> dict:
    members, days, mat = po.union_matrix(daily)
    w = np.array([w_member.get(m, 0.0) for m in members], dtype=np.float64)
    s = w.sum()
    if s <= 0:
        return {}
    w = w / s
    port = mat @ w
    q95, q99 = np.quantile(port, 0.05), np.quantile(port, 0.01)
    return {"n_days": int(len(port)),
            "cvar95_daily_R": round(float(port[port <= q95].mean()), 6),
            "cvar99_daily_R": round(float(port[port <= q99].mean()), 6),
            "worst_day_R": round(float(port.min()), 6)}


def ruin_bootstrap_10k(daily: dict, heat: float, w_member: dict):
    """v45 halving semantics at 10k MC, chunked 10x1000 with ONE rng."""
    members, days, mat = po.union_matrix(daily)
    if len(days) < 30 or not members:
        return None, None, "insufficient_days"
    w = np.array([w_member.get(m, 0.0) for m in members], dtype=np.float64)
    wsum = w.sum()
    if wsum <= 0:
        return None, None, "zero_weights"
    w = w / wsum
    rng = np.random.RandomState(SEED)
    heat_try = heat
    while True:
        exceed = 0
        for _ in range(BOOT_10K // BOOT_CHUNK):
            idx = rng.randint(0, len(days), (BOOT_CHUNK, len(days)))
            port = heat_try * (mat[idx] @ w)
            peaks = np.maximum.accumulate(port, axis=1)
            dds = (peaks - port).max(axis=1)
            exceed += int((dds >= po.RUIN_DD).sum())
        p = exceed / BOOT_10K
        if p < po.RUIN_P_MAX:
            return round(heat_try, 6), round(p, 4), "accepted"
        if heat_try / 2.0 >= po.HEAT_FLOOR:
            heat_try = heat_try / 2.0
            continue
        return None, round(p, 4), "floor_violation_NOT_LIVEABLE"


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())

    # ---- universe: HB4 rebuild + IB1 pools ----------------------------------
    series = po.load_universe()
    n_hb4 = len(series)
    series.update(ib1_pools())
    n_total = len(series)
    print("universe: %d HB4 series + %d IB1 pools = %d (%.0fs)" % (
        n_hb4, n_total - n_hb4, n_total, time.time() - t0), flush=True)

    # ---- full-window rho + clusters (verbatim) ------------------------------
    names = sorted(series)
    rhos = {}
    excl = 0
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            r, ov = po.rho_pair(series[names[i]], series[names[j]])
            if r is None:
                excl += 1
            else:
                rhos[(names[i], names[j])] = r
    groups = po.cluster(names, rhos)
    multi = [g for g in groups if len(g) > 1]
    print("rho pairs %d (excluded %d); clusters %d (multi %d)" % (
        len(rhos), excl, len(groups), len(multi)), flush=True)

    # ---- rolling 90d rho ----------------------------------------------------
    roll = rolling_rho(series)
    persist = [p for p in roll["pairs"]
               if p["n_windows_abs_rho_ge_0.5"] >= max(1, p["n_windows"] // 2)]
    print("rolling rho: %d pairs, %d persistent |rho|>=0.5" % (
        len(roll["pairs"]), len(persist)), flush=True)

    # ---- per-cluster weights + ruin + CVaR ----------------------------------
    cluster_results = []
    for g in groups:
        if len(g) < 2:
            continue
        daily = {m: series[m] for m in g}
        w_eq = po.w_equal_risk(g, po.HEAT_DEMO)
        w_kelly = {m: 0.0 for m in g}
        members, days, mat = po.union_matrix(daily)
        mu, var = mat.mean(axis=0), mat.var(axis=0)
        for m, mv, vv in zip(members, mu, var):
            if vv > 0 and mv > 0:
                w_kelly[m] = round(float(0.25 * mv / vv), 6)
        w_rp = po.w_risk_parity(g, daily)
        w_mv = po.w_mean_variance(g, daily)
        w_cv = cvar95_optimal(daily)
        schemes = {}
        for tag, wm in (("equal_risk", w_eq), ("quarter_Kelly", w_kelly),
                        ("risk_parity", w_rp), ("mean_variance", w_mv),
                        ("cvar95_optimal", w_cv)):
            a, p, v = ruin_bootstrap_10k(daily, po.HEAT_DEMO, wm)
            schemes[tag] = {"weights": wm, "heat_accepted": a, "p_ruin": p,
                            "verdict": v,
                            "cvar": cvar_of(daily, wm) if v == "accepted"
                            else None}
        cluster_results.append({
            "members": g, "n_members": len(g),
            "label": "DEMONSTRATION-ONLY",
            "schemes": schemes,
        })
        print("  cluster %d members: %s" % (len(g), ", ".join(
            m.split(":")[0] for m in g[:4])), flush=True)

    fwd_gate = {"investable_clusters": 0,
                "reason": "pass-set=0 (honest refuse; device FULL ledgers "
                          "PENDING_DEVICE per IA1-IA5 a681fdb); portfolio rule "
                          "LOCKED R53/R58",
                "confirmed_candidates": 0}

    out = {
        "schema": "v36m-IB3-portfolio-deep-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": PREREG.name,
        "prereg_commit": "ed52583",
        "locked": True,
        "locked_reason": prereg["status"],
        "universe": {"n_hb4_series": n_hb4, "n_ib1_pools": n_total - n_hb4,
                     "n_total": n_total},
        "full_window_rho": {"pairs": len(rhos), "excluded_below_20_overlap": excl,
                            "cluster_rho": po.CLUSTER_RHO,
                            "clusters": len(groups), "multi_member": len(multi)},
        "rolling_90d_rho": {"n_pairs": len(roll["pairs"]),
                            "n_persistent_abs_rho_ge_0.5": len(persist),
                            "top_persistent_pairs": sorted(
                                persist, key=lambda p: -p[
                                    "n_windows_abs_rho_ge_0.5"])[:12]},
        "cluster_results": cluster_results,
        "investable": fwd_gate,
        "honesty": {"demonstration_only": True,
                    "investable_universe_empty": True,
                    "real_demo_record_exists": False,
                    "rc7_guard": True,
                    "ruin_bootstrap_n": BOOT_10K,
                    "ruin_chunking": "10 x 1000 with one RandomState (iid "
                                     "semantics preserved, disclosed)",
                    "cvar_optimal_method": "empirical worst-5%-day subgradient "
                                           "projected gradient (deterministic)",
                    "no_orders": True, "never_summed": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    n_accept = sum(1 for c in cluster_results
                   for s in c["schemes"].values() if s["verdict"] == "accepted")
    print("scheme acceptances (DEMO): %d / %d" % (
        n_accept, sum(len(c["schemes"]) for c in cluster_results)))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

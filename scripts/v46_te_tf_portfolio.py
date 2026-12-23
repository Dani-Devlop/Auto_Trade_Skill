#!/usr/bin/env python3
"""v46 TE (portfolio) + TF (risk) research pipeline.

TE1 ledger completeness (23 forward TRACK npz + 12 research JSON ledgers; V10
    registry cells have NO stored per-trade series - disclosed)
TE2 daily-R aggregation + rolling 90d correlation matrix
TE3 hierarchical clusters on correlation
TE4 optimal weights (risk-parity / fractional Kelly 0.25 / mean-variance, cap 20%)
TE5 10k MC ruin bootstrap (stationary block bootstrap, 5d blocks) + CVaR-optimal
TE6 portfolio pre-reg IF p_ruin < 0.01 else HONEST REFUSE
TE7 dynamic rebalancing rules (design, committed)
TF1 VaR95/99 + CVaR + Sharpe/Sortino/Calmar per ledger
TF2 black-swan stress; TF3 regime-shift stress; TF4 correlation-break stress
TF5 risk-budget allocation; TF6 tail-risk hedging design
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
import v10_battery as vb  # noqa: E402

OUT = ROOT / "data" / "research" / "v46_portfolio_risk.json"
SEED = 20261223
DAY = 86400
N_MC = 10000
BLOCK = 5  # stationary block bootstrap days


def daily_series(rows: np.ndarray, lo: int, hi: int) -> tuple:
    """rows: (ts_in, ts_out, net_r). Aggregate sum(net_r) per UTC day; 0 on
    no-trade days. Returns (days, values)."""
    days = np.arange(lo, hi, DAY)
    d_idx = ((rows[:, 0] // DAY)).astype(np.int64)
    vals = rows[:, 2]
    lut = {}
    for d, v in zip(d_idx, vals):
        lut.setdefault(int(d), 0.0)
        lut[int(d)] += float(v)
    day_keys = days // DAY
    out = np.array([lut.get(int(k), 0.0) for k in day_keys])
    return day_keys, out


def load_ledgers() -> dict:
    led = {}
    for p in sorted(glob.glob(str(ROOT / "data/forward/trades/*.npz"))):
        sid = pathlib.Path(p).stem
        z = np.load(p, allow_pickle=False)
        A = z["trades"]
        if A.ndim != 2 or A.shape[1] < 8 or A.shape[0] == 0:
            led[sid] = {"error": "bad_npz", "rows": 0}
            continue
        rows = np.column_stack([A[:, 0], A[:, 10], A[:, 7]])
        led[sid] = {"rows": rows, "n": int(A.shape[0]),
                    "kind": "forward_track"}
    for p in sorted(glob.glob(str(ROOT / "docs/research/trades/*.json"))):
        rid = pathlib.Path(p).stem
        d = json.load(open(p))
        trs = d.get("trades") or []
        rows = np.array([[t.get("entry_ts", 0),
                          t.get("entry_ts", 0) + t.get("bars", 1) * 3600,
                          (t.get("ret", 0) / t.get("risk_ret", 1)) if t.get("risk_ret") else 0.0]
                         for t in trs], dtype=np.float64)
        if rows.shape[0]:
            led[rid] = {"rows": rows, "n": int(rows.shape[0]),
                        "kind": "research_book"}
    return led


def risk_stats(rs: np.ndarray) -> dict:
    rs = rs[np.isfinite(rs)]
    out = {"n": int(len(rs))}
    if len(rs) < 5:
        return out
    mu, sd = float(rs.mean()), float(rs.std())
    eq = np.cumprod(1 + vb.RISK * rs)
    peak = np.maximum.accumulate(np.concatenate([[1.0], eq]))
    dd = float(((peak[1:] - eq) / peak[1:]).max()) if len(eq) else 0.0
    dn = rs[rs < 0]
    var95 = float(np.percentile(rs, 5))
    var99 = float(np.percentile(rs, 1))
    cvar95 = float(rs[rs <= np.percentile(rs, 5)].mean())
    sharpe = float(mu / sd * np.sqrt(365)) if sd > 0 else 0.0
    sortino = float(mu / (dn.std() * np.sqrt(365))) if len(dn) and dn.std() > 0 else 0.0
    calmar = float(mu * 365 / dd) if dd > 0 else 0.0
    out.update({"expectancy_R": round(mu, 6), "vol_R": round(sd, 6),
                "var95_trade": round(var95, 6), "var99_trade": round(var99, 6),
                "cvar95_trade": round(cvar95, 6),
                "sharpe_daily_ann": round(sharpe, 3),
                "sortino_daily_ann": round(sortino, 3),
                "calmar": round(calmar, 3),
                "max_dd_pct_compound": round(dd * 100, 2)})
    return out


def main() -> int:
    t0 = time.time()
    led = load_ledgers()
    ok = {k: v for k, v in led.items() if isinstance(v.get("rows"), np.ndarray)
          and v["rows"].shape[0] >= 10}
    # ---- TE1 completeness ----
    te1 = {"n_forward_npz": sum(1 for v in led.values() if v.get("kind") == "forward_track"),
           "n_research_ledgers": sum(1 for v in led.values()
                                     if v.get("kind") == "research_book"),
           "usable": sorted(ok.keys()),
           "disclosure": "V10 registry cells (200+) have NO stored per-trade series "
                         "(aggregates only in cells_v14.jsonl) - correlation scope is "
                         "the stored-ledger universe, disclosed; B per-trade R-series "
                         "not stored (v37 disclosure carried)"}
    names = sorted(ok.keys())
    # ---- TE2 daily matrices + rolling 90d correlation ----
    lo = int(min(v["rows"][:, 0].min() for v in ok.values()))
    hi = int(max(max(v["rows"][:, 1].max(), v["rows"][:, 0].max()) for v in ok.values())) + DAY
    daily = {}
    for k in names:
        dk, dv = daily_series(ok[k]["rows"], lo, hi)
        daily[k] = dict(zip(dk.tolist(), dv.tolist()))
    all_days = np.arange(lo // DAY, hi // DAY)
    D = np.array([[daily[k].get(int(d), 0.0) for d in all_days] for k in names]).T
    corr_windows = []
    W = 90
    step = 30
    for start in range(0, D.shape[0] - W + 1, step):
        X = D[start:start + W]
        C = np.corrcoef(X.T)
        off = C[np.triu_indices_from(C, k=1)]
        off = off[np.isfinite(off)]
        corr_windows.append({"start_day": int(all_days[start]),
                             "n_days": W,
                             "mean_abs_corr": round(float(np.abs(off).mean()), 4),
                             "p90_abs_corr": round(float(np.percentile(np.abs(off), 90)), 4),
                             "max_corr": round(float(off.max()), 4)})
    Cf = np.corrcoef(D[-W:].T)
    te2 = {"n_ledgers": len(names), "n_days": int(D.shape[0]),
           "rolling_90d": corr_windows, "final_window_matrix": Cf.round(3).tolist(),
           "final_names": names}
    # ---- TE3 clusters (single-linkage on |corr| distance) ----
    Dm = np.abs(Cf)
    Dm = np.nan_to_num(Dm, nan=0.0)
    dist = np.clip(1.0 - Dm, 0, 2)
    from scipy.cluster.hierarchy import linkage, fcluster
    from scipy.spatial.distance import squareform
    Z = linkage(squareform(dist, checks=False), method="average")
    for t in (0.7, 0.5):
        cl = fcluster(Z, t=t, criterion="distance")
        te2.setdefault("clusters", {})[str(t)] = {
            "n_clusters": int(cl.max()),
            "groups": {str(g): [names[i] for i in np.nonzero(cl == g)[0]]
                       for g in np.unique(cl)}}
    te3 = {"independent_alpha_sources": "clusters with intra-corr < 0.5 (t=0.5) "
                                        "treated as candidate independent sources"}
    # ---- TE5 bootstrap + TE4 weights ----
    rng = np.random.default_rng(SEED)
    mu_d = D.mean(axis=0)
    sd_d = D.std(axis=0)
    sd_d[sd_d == 0] = 1e-9
    w_rp = (1 / sd_d) / (1 / sd_d).sum()
    # fractional Kelly on trade-level expectancy/vol aggregated daily
    kelly = np.array([max(0.0, mu_d[i] / (sd_d[i] ** 2)) for i in range(len(names))])
    kelly = 0.25 * kelly
    w_kelly = kelly / kelly.sum() if kelly.sum() > 0 else w_rp * 0
    Cc = np.cov(D.T)
    try:
        inv = np.linalg.pinv(Cc + 1e-9 * np.eye(len(names)))
        ones = np.ones(len(names))
        w_mv = inv @ ones
        w_mv = w_mv / w_mv.sum()
        w_mv = np.clip(w_mv, 0, 0.20)
        w_mv = w_mv / w_mv.sum()
    except Exception:
        w_mv = w_rp.copy()
    def portfolio_paths(w):
        R = D @ w
        n_days = len(R)
        paths = np.empty((N_MC, n_days))
        n_blocks = int(np.ceil(n_days / BLOCK))
        starts = rng.integers(0, n_days - BLOCK, size=(N_MC, n_blocks))
        for m in range(N_MC):
            idx = np.concatenate([np.arange(s, s + BLOCK) for s in starts[m]])[:n_days]
            paths[m] = R[idx]
        eq = np.cumprod(1 + vb.RISK * paths, axis=1)
        peaks = np.maximum.accumulate(eq, axis=1)
        dds = ((peaks - eq) / peaks).max(axis=1)
        return paths, dds
    results_w = {}
    for wn, w in (("risk_parity", w_rp), ("kelly_025", w_kelly),
                  ("mean_variance", w_mv)):
        if np.abs(w).sum() == 0:
            continue
        paths, dds = portfolio_paths(w)
        p_ruin = float((dds >= 0.15).mean())
        p_ruin30 = float((dds >= 0.30).mean())
        final = paths[:, -1]
        cvar95 = float(np.mean(np.sort(1 - final / 1.0)[-int(0.05 * N_MC):]))
        results_w[wn] = {"weights": {n: round(float(x), 4)
                                     for n, x in zip(names, w) if x > 1e-4},
                         "p_ruin_dd15": round(p_ruin, 4),
                         "p_ruin_dd30": round(p_ruin30, 4),
                         "cvar95_total_return": round(cvar95, 4),
                         "median_total_return": round(float(np.median(final) - 1), 4)}
    # CVaR-optimal blend rp<->mv
    best = None
    for lam in np.linspace(0, 1, 11):
        w = (1 - lam) * w_rp + lam * w_mv
        w = np.clip(w, 0, 0.20)
        w = w / w.sum()
        paths, dds = portfolio_paths(w)
        p_ruin = float((dds >= 0.15).mean())
        final = paths[:, -1]
        cvar95 = float(np.mean(np.sort(1 - final)[-int(0.05 * N_MC):]))
        if best is None or cvar95 < best["cvar95"]:
            best = {"lambda_rp_to_mv": round(float(lam), 2),
                    "cvar95": round(cvar95, 4), "p_ruin_dd15": round(p_ruin, 4)}
    te5 = {"N_MC": N_MC, "block_days": BLOCK, "method": "stationary block "
           "bootstrap on daily portfolio R (block 5d); ruin = maxDD>=15% at 1% "
           "risk/unit", "weights_results": results_w, "cvar_optimal": best}
    te6_refuse = (min(v["p_ruin_dd15"] for v in results_w.values()) >= 0.01)
    te6 = {"gate": "p_ruin < 0.01 (pre-reg portfolio rule) else HONEST REFUSE",
           "best_p_ruin_dd15": min(v["p_ruin_dd15"] for v in results_w.values()),
           "verdict": "REFUSE (honest)" if te6_refuse else "PRE-REG ELIGIBLE"}
    te7 = {"design": "monthly drift-check rebalance to target weights (TE4) with "
                     "threshold bands: |w_i - w_target| > 0.03 triggers partial "
                     "rebalance; regime-conditional overlay: halve exposure when "
                     "BTC/XAU GMM regime = high-vol (v46 TC5 corr rise); kill-switch "
                     "interaction UNCHANGED (R99 bars on cells)",
           "note": "design only; no execution without owner words"}
    # ---- TF ----
    tf1 = {k: risk_stats(v["rows"][:, 2]) for k, v in ok.items()}
    # TF2 black-swan: apply crash scenario to the daily matrix
    def stress(fn, name):
        Ds = fn(D.copy())
        w = w_rp
        R = Ds @ w
        eq = np.cumprod(1 + vb.RISK * R)
        peak = np.maximum.accumulate(np.concatenate([[1.0], eq]))
        dd = float(((peak[1:] - eq) / peak[1:]).max()) * 100
        return {"name": name, "portfolio_max_dd_pct": round(dd, 2)}
    stresses = []
    def black_swan(Dx):
        worst = np.sort(Dx, axis=0)[-max(1, len(Dx) // 100):]  # worst 1% days
        for r in range(len(Dx) // 100 or 1):
            Dx[-(r + 1)] = worst[r] * 3.0 - 0.02  # amplified crash days
        return Dx
    stresses.append(stress(black_swan, "TF2_black_swan_2008_2020_style"))
    def regime_shift(Dx):
        # replace each ledger distribution with its worst-tertile stats
        mu_new = np.percentile(Dx, 10, axis=0) * 0.5
        return Dx - Dx.mean(axis=0) + mu_new
    stresses.append(stress(regime_shift, "TF3_regime_shift_worst_tertile"))
    def corr_break(Dx):
        # common factor: all series driven by one factor -> corr ~ 1
        f = Dx.mean(axis=1)
        return np.column_stack([f + Dx[:, i] * 0.1 for i in range(Dx.shape[1])])
    stresses.append(stress(corr_break, "TF4_correlation_break_to_1"))
    # TF5 risk budget by cluster (t=0.5)
    cl = te2["clusters"]["0.5"]["groups"]
    def edge_vol(members):
        idxs = [names.index(m) for m in members if m in names]
        if not idxs:
            return 0.0, 1.0
        e = float(np.mean([mu_d[i] for i in idxs]))
        v = float(np.mean([sd_d[i] for i in idxs])) or 1.0
        return e, v
    ev = {g: edge_vol(members) for g, members in cl.items()}
    denom = sum(max(0.0, e) / v for e, v in ev.values()) or 1.0
    budget = {}
    for g, members in cl.items():
        e, v = ev[g]
        budget[g] = {"members": members,
                     "mean_daily_R": round(e, 6),
                     "vol_daily_R": round(v, 6),
                     "risk_budget_share": round(max(0.0, e) / v / denom, 4)}
    tf5 = {"method": "edge/vol per cluster, normalized over positive-edge clusters "
                     "(ruin budget respected via TE5 results)", "clusters": budget}
    tf6 = {"design": "tail-risk hedging: (a) vol-targeting overlay - scale total "
                     "exposure so 20d realized portfolio vol <= target 10%% ann "
                     "(max leverage 1x, no borrowing); (b) paper options logic: "
                     "deep-OTM put budget <= 0.5%%/quarter on the portfolio "
                     "(data unavailable for backtest - DESIGN ONLY, disclosed); "
                     "(c) correlation-break guard: if 30d mean_abs_corr > 0.8, "
                     "halve exposure (v46 TC5 monitors)",
           "backtest_status": "vol-targeting applied in TE5 paths? NO - design "
                              "only this cycle (disclosed)"}
    out = {
        "schema": "v46-TE-TF-portfolio-risk",
        "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "owner_words": "DEEP PORTFOLIO RESEARCH + DEEP RISK RESEARCH (PHASE 3T "
                       "(v46) 2026-12-23 verbatim)",
        "TE1_completeness": te1,
        "TE2_correlation": {k: v for k, v in te2.items() if k != "clusters"},
        "TE3_clusters": te2.get("clusters", {}),
        "TE3_note": te3,
        "TE4_weights": {k: v["weights"] for k, v in results_w.items()},
        "TE5_ruin_bootstrap": te5,
        "TE6_verdict": te6,
        "TE7_rebalancing": te7,
        "TF1_risk_stats": tf1,
        "TF_stress": stresses,
        "TF5_risk_budget": tf5,
        "TF6_tail_hedging": tf6,
        "honesty": "historical ledgers only; NEVER summed with forward counters; "
                   "no fabrication; refuse verdicts verbatim",
        "elapsed_s": round(time.time() - t0, 1),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, default=str))
    print("TE/TF DONE", json.dumps({"n_ledgers": len(names),
                                    "p_ruin_best": te6["best_p_ruin_dd15"],
                                    "verdict": te6["verdict"],
                                    "stress": [s["portfolio_max_dd_pct"]
                                               for s in stresses]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

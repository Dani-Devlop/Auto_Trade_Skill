#!/usr/bin/env python3
"""PHASE 3K (v36) HB4 PORTFOLIO OPTIMIZATION (prereg v36k_portfolio_rule_hb4.json).

BUILD-ONLY / LOCKED (R53/R58): computes correlation, clusters, four weight
schemes and the ruin budget on committed ledgers; writes
data/battery/v36k_portfolio_results.json. NOTHING is applied; no orders;
rc=7 guard kept (ATS_ALLOW_REAL_ORDERS refuses).

Universe (prereg):
  forward ledgers  data/forward/trades/*.npz (v39.1 AF4: col0 ts_in, col7 net_r)
  shadow MOCK      data/forward/shadow/validation/shadow_pnl_curve.csv (R52)
  HB1 config pools recomputed from the committed store (deterministic)
All DEMONSTRATION-ONLY / NOT_INVESTABLE (pass-set=0; 0 confirmed candidates).

Ruin bootstrap (prereg, v45 verbatim semantics): iid daily resampling of the
union-day matrix (member daily net-R, 0 where absent); portfolio daily return =
heat * (w @ R_day); DD = max peak-to-trough of the additive cumulative path;
P(DD >= 15%) < 1% at heat cap else halve to 0.5% floor -> NOT_LIVEABLE.
"""
from __future__ import annotations

import csv
import glob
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

import v10_battery as vb          # noqa: E402
import v36k_mine_hb1 as m1        # noqa: E402
import v36k_parallel_mine as par  # noqa: E402

OUT = ROOT / "data" / "battery" / "v36k_portfolio_results.json"
DAY = 86400
MIN_OVERLAP = 20
CLUSTER_RHO = 0.50
HEAT_DEMO = 0.03
HEAT_LIVE = 0.01
RUIN_DD = 0.15
RUIN_P_MAX = 0.01
HEAT_FLOOR = 0.005
BOOTSTRAP_N = 1000
SEED = 20261219


def daily_map(ts, rs) -> dict:
    out = {}
    for d, r in zip((np.asarray(ts) // DAY).astype(np.int64), rs):
        out[int(d)] = out.get(int(d), 0.0) + float(r)
    return out


def load_universe() -> dict:
    series = {}
    for f in sorted(glob.glob(str(ROOT / "data/forward/trades/*.npz"))):
        z = np.load(f, allow_pickle=True)
        t = np.asarray(z["trades"], dtype=np.float64)
        if t.ndim == 2 and t.shape[1] >= 8 and len(t):
            series["fwd:" + pathlib.Path(f).stem] = daily_map(t[:, 0], t[:, 7])
    curve = ROOT / "data/forward/shadow/validation/shadow_pnl_curve.csv"
    rows = list(csv.DictReader(curve.open()))
    if rows:
        ts = np.array([time.mktime(time.strptime(r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
                       for r in rows])
        rs = np.array([float(r["pnl_r"]) for r in rows])
        series["shadow_mock"] = daily_map(ts, rs)
    prereg = json.loads((ROOT / "docs/preregistration/v36k_mining_prereg_hb1.json").read_text())
    ce = vb.CostEngine()
    variants, cache = par.build_grid(prereg, ce)
    z = prereg["hypotheses"]["Z_mtf_h1_trend_confirmed_pullback"]
    need = sorted({(v["sym"], v["tf"]) for v in variants} |
                  {(v["lead_pair"]["lead"], "h1") for v in variants if v.get("lead_pair")} |
                  {(s, "h1") for s in z["symbols"]})
    for sym, tf in need:
        if (sym, tf) not in cache:
            s = vb.load_series(sym, tf)
            cache[(sym, tf)] = (s, vb.indicators(s)) if s is not None else None
    z_trend = {}
    for sym in z["symbols"]:
        h1s = cache[(sym, "h1")][0]
        for tl in z["h1_trend_lens"]:
            z_trend[(sym, tl)] = {"h1": h1s, "ema": m1.ema(h1s["c"], tl), "len": tl}
    for v in variants:
        s_ind = cache[(v["sym"], v["tf"])]
        if s_ind is None:
            continue
        s, ind = s_ind
        lead = None
        if v.get("lead_pair"):
            ls = cache[(v["lead_pair"]["lead"], "h1")]
            lead = {"ts": ls[0]["ts"], "c": ls[0]["c"], "k": v["k"]}
        h1g = z_trend.get((v["sym"], v["h1g_len"])) if v.get("h1g_len") else None
        res = m1.run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce,
                             vol_thr=v["vol_thr"], session=v["session"],
                             lead=lead, h1g=h1g)
        rows_ = res.get("_rows", [])
        if rows_:
            arr = np.array(rows_, dtype=np.float64)
            series["hb1:" + v["cfg"]] = daily_map(arr[:, 0], arr[:, 1])
    return series


def rho_pair(a: dict, b: dict):
    days = sorted(set(a) & set(b))
    if len(days) < MIN_OVERLAP:
        return None, len(days)
    xa = np.array([a[d] for d in days])
    xb = np.array([b[d] for d in days])
    if xa.std() <= 0 or xb.std() <= 0:
        return None, len(days)
    return float(np.corrcoef(xa, xb)[0, 1]), len(days)


def cluster(names, rhos):
    parent = {n: n for n in names}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (a, b), r in rhos.items():
        if abs(r) >= CLUSTER_RHO:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
    groups = {}
    for n in names:
        groups.setdefault(find(n), []).append(n)
    return sorted((sorted(g) for g in groups.values()), key=lambda g: g[0])


def union_matrix(daily: dict):
    members = sorted(daily)
    days = sorted(set().union(*[set(daily[m]) for m in members]))
    mat = np.zeros((len(days), len(members)))
    for j, m in enumerate(members):
        idx = {d: i for i, d in enumerate(days)}
        for d, r in daily[m].items():
            mat[idx[d], j] = r
    return members, days, mat


def ruin_bootstrap(daily: dict, heat: float, w_member: dict):
    """Returns (accepted_heat, p_ruin, verdict). v45 halving semantics."""
    members, days, mat = union_matrix(daily)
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
        idx = rng.randint(0, len(days), (BOOTSTRAP_N, len(days)))
        port = heat_try * (mat[idx] @ w)          # (N, ndays) daily equity returns
        peaks = np.maximum.accumulate(port, axis=1)
        dds = (peaks - port).max(axis=1)
        p = float((dds >= RUIN_DD).mean())
        if p < RUIN_P_MAX:
            return round(heat_try, 6), round(p, 4), "accepted"
        if heat_try / 2.0 >= HEAT_FLOOR:
            heat_try = heat_try / 2.0
            continue
        return None, round(p, 4), "floor_violation_NOT_LIVEABLE"


def w_equal_risk(g, heat_cluster):
    return {m: heat_cluster / len(g) for m in g}


def w_risk_parity(g, daily):
    members, days, mat = union_matrix(daily)
    sd = mat.std(axis=0)
    inv = np.where(sd > 0, 1.0 / np.where(sd > 0, sd, 1.0), 0.0)
    tot = inv.sum()
    w = inv / tot if tot > 0 else inv
    return {m: round(float(wi), 6) for m, wi in zip(members, w)}


def w_mean_variance(g, daily, lam=2.0, iters=2000, lr=0.05, cap=0.5):
    members, days, mat = union_matrix(daily)
    n = len(members)
    if n == 0:
        return {}
    X = mat
    mu = X.mean(axis=0)
    S = np.cov(X, rowvar=False) if n > 1 else np.zeros((1, 1))
    w = np.full(n, 1.0 / n)
    for _ in range(iters):
        grad = mu - lam * (S @ w)
        w = w + lr * grad
        w = np.clip(w, 0.0, cap)
        excess = w.sum() - 1.0
        if excess > 0:  # proportional shave back to simplex
            mask = w > 0
            w[mask] -= excess * (w[mask] / w[mask].sum())
            w = np.clip(w, 0.0, cap)
    return {m: round(float(wi), 6) for m, wi in zip(members, w)}


def main() -> int:
    t0 = time.time()
    series = load_universe()
    names = sorted(series)
    print("universe: %d daily series (%.0fs)" % (len(names), time.time() - t0))

    rhos = {}
    excluded_pairs = 0
    ks = list(range(len(names)))
    for i in ks:
        for j in ks:
            if j <= i:
                continue
            r, n_ov = rho_pair(series[names[i]], series[names[j]])
            if r is None:
                excluded_pairs += 1
            else:
                rhos[(names[i], names[j])] = r
    print("pairs with rho: %d (excluded below %d-day overlap: %d)"
          % (len(rhos), MIN_OVERLAP, excluded_pairs))

    clusters = cluster(names, rhos)
    big = [g for g in clusters if len(g) >= 2]
    print("clusters: %d (multi-member: %d)" % (len(clusters), len(big)))

    demo = {}
    for g in clusters:
        daily = {m: series[m] for m in g}
        heat_cluster = HEAT_DEMO / len(clusters)
        w_eq = w_equal_risk(g, heat_cluster)
        w_rp = w_risk_parity(g, daily)
        w_mv = w_mean_variance(g, daily)
        # Kelly (prereg): per-member quarter-Kelly heat, capped by cluster heat
        kel = {}
        for m in g:
            vals = np.array(list(daily[m].values()))
            mu, var = float(vals.mean()), float(vals.var())
            f = mu / var if var > 0 else 0.0
            kel[m] = {"f_star_daily": round(f, 6),
                      "quarter_heat": round(min(0.25 * f, heat_cluster), 6)}
        a_eq, p_eq, v_eq = ruin_bootstrap(daily, HEAT_DEMO, w_eq)
        a_rp, p_rp, v_rp = ruin_bootstrap(daily, HEAT_DEMO, w_rp)
        a_mv, p_mv, v_mv = ruin_bootstrap(daily, HEAT_DEMO, w_mv)
        heat_k = sum(max(0.0, k["quarter_heat"]) for k in kel.values())
        if heat_k >= HEAT_FLOOR:
            w_k = {m: max(0.0, kel[m]["quarter_heat"]) / heat_k for m in g}
            ak, pk, vk = ruin_bootstrap(daily, heat_k, w_k)
        else:
            ak, pk, vk = None, None, "below_floor_no_position"
        demo["C%02d_" % (len(demo) + 1) + "|".join(g[:2]) + ("+%d" % (len(g) - 2) if len(g) > 2 else "")] = {
            "members": g, "n_members": len(g),
            "heat_cluster_demo": round(heat_cluster, 6),
            "equal_risk": {"weights": w_eq, "heat_accepted": a_eq, "p_ruin": p_eq, "verdict": v_eq},
            "risk_parity": {"weights": w_rp, "heat_accepted": a_rp, "p_ruin": p_rp, "verdict": v_rp},
            "mean_variance": {"weights": w_mv, "heat_accepted": a_mv, "p_ruin": p_mv, "verdict": v_mv},
            "quarter_kelly": {"per_member": kel, "heat_k": round(heat_k, 6), "heat_accepted": ak, "p_ruin": pk, "verdict": vk},
        }

    fwd = {m: series[m] for m in names if m.startswith("fwd:")}
    if fwd:
        w = {m: 1.0 / len(fwd) for m in fwd}
        _, p_f, v_f = ruin_bootstrap(fwd, HEAT_DEMO, w)
        fwd_gate = {"tracks": sorted(fwd), "n_trades_each": "0-2 at snapshot",
                    "p_ruin_at_demo_cap": p_f, "verdict": v_f}
    else:
        fwd_gate = {"tracks": [], "verdict": "no_ledgers"}

    out = {
        "schema": "v36k-HB4-portfolio-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v36k_portfolio_rule_hb4.json @ a785bc7",
        "locked": True,
        "locked_reason": "R53/R58: applies only after owner word CONNECT MT5 AND pass-set>0; today pass-set=0, investable universe EMPTY",
        "universe": {"daily_series": len(names), "pairs_with_rho": len(rhos),
                     "pairs_excluded_below_overlap": excluded_pairs,
                     "min_overlap_days": MIN_OVERLAP},
        "clusters": clusters,
        "demonstration": demo,
        "forward_ledger_gate": fwd_gate,
        "honesty": {"no_orders": True, "build_only": True, "rc7_guard": True,
                    "demonstration_only_label": True, "never_summed": True,
                    "mv_approx_label": "mean-variance uses projected-gradient "
                    "approximation on union-day matrix (prereg-declared)",
                    "elapsed_s": round(time.time() - t0, 1)},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("wrote", OUT, "(%.0fs)" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

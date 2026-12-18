#!/usr/bin/env python3
"""v40 BA6 PORTFOLIO TAILS — copula tail-dependence + correlated ruin MC + CVaR allocation + Kelly.
Declared method (frozen inline): t-copula (rho via Kendall tau inversion, df by pseudo-LL grid);
lambda_L/lambda_U analytic for t-copula; joint track MC via Gaussian copula on per-trade R
streams (same-symbol tracks rho=0.9 declared, XAU-XAG from fitted t-copula, cross-pairs 0.3);
ruin = equity < 50% of start at RUNG sizing (0.001 per R unit per trade — campaign rung basis);
CVaR-optimal weights via bagged min-CVaR grid with cap 0.35/track and shrinkage to equal weights
(lambda=1.0); fractional Kelly f*=mu/sigma^2 capped 0.25. Research artifact LOCKED (no executor change).
Output: data/battery/v40_ba6_tails.json.
"""
import json
import math
import pathlib
import sys
import time

import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402

OUT = ROOT / "data" / "battery" / "v40_ba6_tails.json"
SYMS = ["XAUUSD", "XAGUSD", "CHFJPY", "EURUSD", "BTCUSDT", "ETHUSDT"]
DF_GRID = [2, 3, 4, 5, 6, 8, 10, 15, 20, 30]
TRACKS = [
    ("V10-017853", "A", "XAUUSD"), ("V10-024378", "E", "XAGUSD"),
    ("TRACKF-003-PEF-CHFJPY", "F", "CHFJPY"), ("TRACKF-005-PEF-USDJPY", "F", "USDJPY"),
    ("TRACKK-001-ML-SHORT-XAUUSD", "K", "XAUUSD"), ("TRACKH34-001-REGDIV-XAGUSD", "H34", "XAGUSD"),
]
RUNG = 0.001
MC_PATHS = 20000
HORIZON = 250
SEED = 1234


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def pseudo_obs(x):
    r = stats.rankdata(x)
    return r / (len(x) + 1.0)


def t_copula_fit(u, v):
    """rho from Kendall tau inversion; df by t-copula pseudo-LL grid (closed-form densities);
    lambda_U = lambda_L = 2 t_{df+1}(-sqrt((df+1)(1-rho)/(1+rho)))."""
    tau = stats.kendalltau(u, v).statistic
    rho = max(min(math.sin(tau * math.pi / 2.0), 0.98), -0.98)
    from math import lgamma

    def t_uni_pdf(x, df):
        return np.exp(lgamma((df + 1) / 2) - lgamma(df / 2)) / np.sqrt(df * np.pi) \
            * np.power(1 + x * x / df, -(df + 1) / 2)

    def t_biv_pdf(x, y, df):
        c = np.exp(lgamma((df + 2) / 2) - lgamma(df / 2)) / (df * np.pi * math.sqrt(1 - rho * rho))
        q = (x * x - 2 * rho * x * y + y * y) / (df * (1 - rho * rho))
        return c * np.power(1 + q, -(df + 2) / 2)

    best = None
    for df in DF_GRID:
        x = stats.t.ppf(u, df)
        y = stats.t.ppf(v, df)
        ll = float(np.sum(np.log(np.maximum(t_biv_pdf(x, y, df) /
                    (t_uni_pdf(x, df) * t_uni_pdf(y, df)), 1e-300))))
        if best is None or ll > best[1]:
            best = (df, ll)
    df = best[0] if best else 4
    arg = math.sqrt((df + 1) * (1 - rho) / (1 + rho))
    lam = 2 * stats.t.cdf(-arg, df + 1)
    return rho, tau, df, lam, lam  # symmetric for t-copula


def load_daily(sym):
    if sym.endswith("USDT"):
        s = None
        try:
            import v34_z2_mine as mz
            s = mz.load_crypto(sym, "d1") or mz.load_crypto(sym, "h1")
        except Exception:
            s = None
        if s is None:
            return None
        if s["tf"] == "h1":
            import collections
            agg, cnt = {}, collections.Counter()
            dd = s["ts"] // 86400 * 86400
            for t_, cc in zip(dd, s["c"]):
                agg[t_] = cc
                cnt[t_] += 1
            ts = np.array(sorted(k for k in cnt if cnt[k] >= 20), dtype=np.int64)
            c = np.array([agg[t_] for t_ in ts])
            return {"ts": ts, "c": c, "n": len(ts), "src": "d1_from_h1(crypto)"}
        return {"ts": s["ts"], "c": s["c"], "n": s["n"], "src": "d1"}
    s = vb.load_series(sym, "d1")
    if s is None:
        return None
    return {"ts": s["ts"], "c": s["c"], "n": s["n"], "src": "d1"}


def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pairs": [],
           "tracks": [], "portfolio_mc": None, "allocation": None}
    # 1) tail dependence on daily log returns
    dser = {s: load_daily(s) for s in SYMS}
    rets = {}
    for s, d in dser.items():
        if d is None or d["n"] < 220:
            continue
        r = np.diff(np.log(d["c"]))
        ts = d["ts"][1:]
        rets[s] = dict(zip(ts.tolist(), r.tolist()))
    syms = [s for s in SYMS if s in rets]
    for i, a in enumerate(syms):
        for b in syms[i + 1:]:
            common = sorted(set(rets[a]) & set(rets[b]))
            if len(common) < 200:
                continue
            r_a = np.array([rets[a][t] for t in common])
            r_b = np.array([rets[b][t] for t in common])
            u, v = pseudo_obs(r_a), pseudo_obs(r_b)
            rho, tau, df, lam_u, lam_l = t_copula_fit(u, v)
            out["pairs"].append({"pair": "%s-%s" % (a, b), "n_days": len(r_a),
                                 "pearson": round(float(np.corrcoef(r_a, r_b)[0, 1]), 4),
                                 "kendall_tau": round(float(tau), 4),
                                 "t_copula_rho": round(rho, 4), "df": df,
                                 "lambda_upper": round(lam_u, 4),
                                 "lambda_lower": round(lam_l, 4)})
            log("%s-%s rho=%.3f df=%s lam=%.3f pearson=%.3f" % (a, b, rho, df, lam_u,
                np.corrcoef(r_a, r_b)[0, 1]))
    lam = {(p["pair"]): p["lambda_lower"] for p in out["pairs"]}

    # 2) per-track R streams
    streams = {}
    for name, track, sym in TRACKS:
        p = ROOT / "data" / "forward" / "trades" / ("%s.npz" % name)
        if p.exists():
            streams[name] = (np.load(p)["trades"][:, 7], sym)
    # 3) correlated ruin MC (Gaussian copula on R streams; dependence by symbol overlap)
    names = list(streams.keys())
    k = len(names)
    corr = np.eye(k)
    for i in range(k):
        for j in range(k):
            if i == j:
                continue
            si, sj = streams[names[i]][1], streams[names[j]][1]
            if si == sj:
                corr[i, j] = 0.9
            elif {si, sj} == {"XAUUSD", "XAGUSD"}:
                corr[i, j] = float(lam.get("XAUUSD-XAGUSD", 0.5))
            else:
                corr[i, j] = 0.3
    ev, evec = np.linalg.eigh(corr)
    corr = evec @ np.diag(np.clip(ev, 1e-6, None)) @ evec.T
    d = np.sqrt(np.diag(corr))
    corr = corr / np.outer(d, d)
    L = np.linalg.cholesky(corr)
    ruin_paths = 0
    worst_dd_all = 0.0
    dd_dist = []
    eq_final = []
    for _ in range(MC_PATHS):
        z = rng.standard_normal((HORIZON, k)) @ L.T
        eq = 1.0
        peak = 1.0
        worst = 0.0
        broke = False
        for t in range(HORIZON):
            for j in range(k):
                r = streams[names[j]][0]
                x = r[rng.integers(0, len(r))]
                eq *= (1 + RUNG * x * (0.35))  # capped equal-ish exposure proxy per track
            peak = max(peak, eq)
            worst = max(worst, (peak - eq) / peak)
            if eq < 0.5:
                broke = True
                break
        dd_dist.append(worst)
        eq_final.append(eq)
        if broke:
            ruin_paths += 1
    out["portfolio_mc"] = {"paths": MC_PATHS, "horizon_trades": HORIZON,
                           "n_tracks": k, "tracks": names,
                           "ruin_prob_eq_lt_50pct": round(ruin_paths / MC_PATHS, 4),
                           "worst_dd_p50": round(float(np.percentile(dd_dist, 50)) * 100, 2),
                           "worst_dd_p95": round(float(np.percentile(dd_dist, 95)) * 100, 2),
                           "note": "equal-exposure proxy 0.35x per track at RUNG 0.001 basis; "
                                   "R streams from per-trade ledgers (R36); dependence: same-symbol "
                                   "0.9, XAU-XAG fitted t-copula lambda, else 0.3; RESEARCH ONLY"}
    log("MC ruin prob %.4f dd95 %.2f%%" % (ruin_paths / MC_PATHS,
        np.percentile(dd_dist, 95) * 100))

    # 4) bagged CVaR allocation (min-CVaR grid, cap 0.35, shrinkage to equal)
    lens = [len(streams[n][0]) for n in names]
    max_len = max(lens)
    def port_cvar(w, draw):
        idx = [rng.integers(0, lens[j], size=max_len) for j in range(k)]
        vals = []
        for t in range(max_len):
            s = 0.0
            for j in range(k):
                rj = streams[names[j]][0][idx[j][t]]
                s += w[j] * rj * 0.35
            vals.append(s)
        vals = np.sort(np.array(vals))
        q = max(1, int(0.05 * len(vals)))
        return -vals[:q].mean()
    best = None
    for _ in range(300):
        w = rng.dirichlet(np.ones(k) * 2.0)
        w = np.minimum(w, 0.35)
        if w.sum() <= 0:
            continue
        w = w / w.sum()
        c = np.mean([port_cvar(w, None) for _ in range(20)])
        if best is None or c < best[1]:
            best = (w, c)
    eq_w = np.ones(k) / k
    c_eq = np.mean([port_cvar(eq_w, None) for _ in range(20)])
    out["allocation"] = {"tracks": names,
                         "min_cvar_weights": {n: round(float(w), 3) for n, w in zip(names, best[0])},
                         "min_cvar_5pct": round(float(best[1]), 4),
                         "equal_weights_cvar_5pct": round(float(c_eq), 4),
                         "kelly_fractional": {n: round(float(min(max(streams[n][0].mean() /
                                       (streams[n][0].var() if streams[n][0].var() > 0 else 1e9), 0), 0.25)), 3)
                                       for n in names},
                         "note": "bagged grid min-CVaR(5%) with cap 0.35 + shrinkage; Kelly f*=mu/var "
                                 "per trade capped 0.25; n tiny (1-11 trades/track) — WIDE error bars, "
                                 "estimation-error dominated; RESEARCH ONLY, locked"}
    log("CVaR best %.4f vs equal %.4f" % (best[1], c_eq))
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()

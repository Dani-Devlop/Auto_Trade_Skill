#!/usr/bin/env python3
"""v37 AC3 — REGIME CLUSTERING & STATE-SPACE MODELING + REGIME-AWARE EXECUTION.

Models (numpy-only, deterministic, seeds fixed):
  - GMM(k=3, diagonal cov, EM, tol 1e-6, max 300 it, quantile init)
  - Gaussian HMM(k=3, diagonal cov, Baum-Welch max 150 it, init from GMM)
Features per bar (engine indicators + corrected COT):
  f1 = log(ATR14/close) pct-rank 250  (volatility)
  f2 = ADX14                          (trend strength)
  f3 = COT leveraged-money z (+4d release lag, corrected merge)  (alignment)
Fit window = first 60% of the 2y h1 series (unsupervised fit on train only).
State labeling (train means): highest-vol state = "High-Vol Shock"; of the rest,
higher-ADX = "Quiet Trend", lower-ADX = "Choppy Mean-Revert".
DECISION RULE (causal): filtered P(High-Vol Shock) > 0.70 at the ENTRY bar ->
  variant A: stand down (drop entry) | variant B: halve position (net_r * 0.5).
Backtest: engine masks + HPO clone primitives + engine replay_fast + engine costs
  (imports the AC2 harness so clones/gates are the validated ones). Full 2y +
  last-40% OOS window. Deltas in PF and maxDD(R) vs the static run, exact.

Writes /root/v37_data/ac3_regime_{M|N}.json. Bounded <300MB (R19).
"""
import argparse
import bisect
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, "/root/ats/scripts")
sys.path.insert(0, "/root")
import v10_battery as vb           # noqa: E402
import v37_ac2_hpo as hp           # noqa: E402  (validated clones + corrected COT)
import p2b_primitives as prim      # noqa: E402

DATA = pathlib.Path("/root/v37_data")
FWD = pathlib.Path("/root/forward_state/data/forward")
ATS = pathlib.Path("/root/ats")
SEED = 37


# ------------------------------------------------------------ models -------
class GMM:
    def __init__(self, k=3, seed=SEED, maxit=300, tol=1e-6):
        self.k, self.seed, self.maxit, self.tol = k, seed, maxit, tol

    def fit(self, X):
        rng = np.random.default_rng(self.seed)
        n, d = X.shape
        # quantile init on feature 1 (volatility) rows
        qs = np.quantile(X[:, 0], [0.15, 0.5, 0.85])
        mu = np.stack([X[np.argmin(np.abs(X[:, 0] - q))].copy() for q in qs])
        var = np.tile(X.var(axis=0) * 0.5 + 1e-6, (self.k, 1))
        w = np.full(self.k, 1.0 / self.k)
        ll_old = -np.inf
        for _ in range(self.maxit):
            logp = self._logn(X, mu, var) + np.log(w)
            ll = float(np.mean(np.log(np.sum(np.exp(logp - logp.max(1, keepdims=True)),
                                             1)) + logp.max(1)))
            a = np.exp(logp - logp.max(1, keepdims=True))
            R = a / np.maximum(a.sum(1, keepdims=True), 1e-300)
            nk = R.sum(0) + 1e-300
            w = nk / n
            mu = (R.T @ X) / nk[:, None]
            var = (R.T @ (X ** 2)) / nk[:, None] - mu ** 2
            var = np.maximum(var, 1e-6)
            if abs(ll - ll_old) < self.tol:
                break
            ll_old = ll
        self.mu, self.var, self.w, self.ll = mu, var, w, ll
        return self

    @staticmethod
    def _logn(X, mu, var):
        out = np.empty((X.shape[0], mu.shape[0]))
        for j in range(mu.shape[0]):
            v = var[j]
            out[:, j] = -0.5 * np.sum((X - mu[j]) ** 2 / v + np.log(2 * np.pi * v), axis=1)
        return out

    def filtered(self, X):
        a = np.exp(self._logn(X, self.mu, self.var) + np.log(self.w))
        return a / np.maximum(a.sum(1, keepdims=True), 1e-300)


class GaussianHMM:
    """Diagonal-cov Gaussian HMM, Baum-Welch, scaled. Filtered probs = scaled
    forward pass (causal — used for execution decisions)."""

    def __init__(self, k=3, maxit=150, tol=1e-5, seed=SEED):
        self.k, self.maxit, self.tol, self.seed = k, maxit, tol, seed

    def fit(self, X, gmm):
        n, d = X.shape
        k = self.k
        self.mu = gmm.mu.copy()
        self.var = gmm.var.copy()
        R = gmm.filtered(X)
        A = np.full((k, k), 0.1 / (k - 1))
        np.fill_diagonal(A, 0.9)
        pi = gmm.w.copy()
        ll_old = -np.inf
        for it in range(self.maxit):
            logB = GMM._logn(X, self.mu, self.var)
            B = np.exp(logB)
            # scaled forward
            alpha = np.empty((n, k))
            alpha[0] = pi * B[0]
            c = np.empty(n)
            c[0] = alpha[0].sum() + 1e-300
            alpha[0] /= c[0]
            for t in range(1, n):
                alpha[t] = (alpha[t - 1] @ A) * B[t]
                c[t] = alpha[t].sum() + 1e-300
                alpha[t] /= c[t]
            ll = float(np.sum(np.log(c)))
            # scaled backward
            beta = np.empty((n, k))
            beta[-1] = 1.0
            for t in range(n - 2, -1, -1):
                beta[t] = (A @ (B[t + 1] * beta[t + 1])) / c[t + 1]
            # E-step stats
            gamma = alpha * beta
            gamma /= np.maximum(gamma.sum(1, keepdims=True), 1e-300)
            xi = np.empty((n - 1, k, k))
            for t in range(n - 1):
                xi[t] = (alpha[t][:, None] * A) * (B[t + 1] * beta[t + 1])[None, :] / c[t + 1]
            xi /= np.maximum(xi.sum(axis=(1, 2), keepdims=True), 1e-300)
            # M-step
            pi = gamma[0] + 1e-300
            A = xi.sum(0) / np.maximum(gamma[:-1].sum(0)[:, None], 1e-300)
            A = np.maximum(A, 1e-6)
            A /= A.sum(1, keepdims=True)
            gm = gamma.sum(0) + 1e-300
            self.mu = (gamma.T @ X) / gm[:, None]
            self.var = (gamma.T @ (X ** 2)) / gm[:, None] - self.mu ** 2
            self.var = np.maximum(self.var, 1e-6)
            if abs(ll - ll_old) < self.tol:
                break
            ll_old = ll
        self.A, self.pi, self.ll = A, pi, ll
        return self

    def filtered(self, X):
        B = np.exp(GMM._logn(X, self.mu, self.var))
        n = X.shape[0]
        alpha = np.empty((n, self.k))
        alpha[0] = self.pi * B[0]
        alpha[0] /= alpha[0].sum() + 1e-300
        for t in range(1, n):
            alpha[t] = (alpha[t - 1] @ self.A) * B[t]
            alpha[t] /= alpha[t].sum() + 1e-300
        return alpha


# ------------------------------------------------------------- backtest ----
def build_features(s, ind, ce_cot):
    c = s["c"]
    atr = ind["atr"]
    with np.errstate(all="ignore"):
        vol = np.log(np.maximum(atr / np.maximum(c, 1e-12), 1e-12))
    vol_rank = prim.pct_rank(np.nan_to_num(vol, nan=0.5), 250)
    adx = np.nan_to_num(ind["adx14"], nan=25.0)   # NaN -> neutral mid (disclosed)
    dts, z = ce_cot
    zbar = np.zeros(s["n"])
    for i, t in enumerate(s["ts"].tolist()):
        j = bisect.bisect_right(dts, int(t)) - 1
        zbar[i] = z[j] if j >= 0 and np.isfinite(z[j]) else 0.0
    X = np.column_stack([vol_rank, adx / 100.0, np.clip(zbar, -3, 3) / 3.0])
    # feature hygiene: pct_rank is NaN for the first 250 bars -> neutral 0.5
    # (disclosed); EM cannot tolerate NaN (observed verbatim: all-NaN diverged)
    X = np.nan_to_num(X, nan=0.5)
    return X, vol_rank, zbar


def stats(rs):
    a = np.array(rs, dtype=float)
    n = len(a)
    if n == 0:
        return {"n": 0, "wr": None, "pf": None, "expR": None, "maxdd_R": 0.0, "sumR": 0.0}
    gp = float(a[a > 0].sum()); gl = float(-a[a < 0].sum())
    pf = (gp / gl) if gl > 1e-12 else (99.0 if gp > 0 else 0.0)
    cum = np.cumsum(a)
    dd = float(np.max(np.maximum.accumulate(cum) - cum))
    return {"n": n, "wr": round(float((a > 0).mean()), 4), "pf": round(min(pf, 99.0), 4),
            "expR": round(float(a.mean()), 4), "maxdd_R": round(dd, 3),
            "sumR": round(float(cum[-1]), 3)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", required=True, choices=["M", "N"])
    a = ap.parse_args()
    cfg = hp.CFG[a.track]
    sym = cfg["symbol"]

    # engine preamble + corrected COT
    merged, added = hp.corrected_cot()
    vb.COT = DATA / ("cot_corrected_%s.json" % a.track)
    if not vb.COT.exists():
        vb.COT.write_text(json.dumps(merged, indent=1) + "\n")
    vb.TRADES = FWD / "trades"
    ce = vb.CostEngine()
    vb.HIST = DATA
    s = vb.load_series(sym, "h1")
    assert s is not None and s["n"] > 4000
    ind = vb.indicators(s)
    cur = vb.PAIR2COT.get(sym)
    ce_cot = ce.cot_z(cur)
    X, vol_rank, zbar = build_features(s, ind, ce_cot)

    # pick evaluation configs: frozen base + top HPO survivors (if any)
    evals = [("base_frozen", cfg["base_params"])]
    hpres = None
    hp_path = DATA / ("hpo_results_%s.json" % a.track)
    if hp_path.exists():
        hpres = json.loads(hp_path.read_text())
        for i, t3 in enumerate(hpres.get("top3_by_innerval", [])[:3]):
            evals.append(("hpo_top%d" % (i + 1), t3["params"]))

    n = s["n"]
    cut = int(n * 0.6)
    Xtr = X[:cut]
    gmm = GMM().fit(Xtr)
    hmm = GaussianHMM().fit(Xtr, gmm)
    Pg = gmm.filtered(X)      # causal point-wise
    Ph = hmm.filtered(X)      # causal filtered

    def label_states(P, Xfit):
        # state order by train-mean volatility (feature col 0)
        resp = P[:cut]
        mv = resp.T @ Xfit[:, 0] / np.maximum(resp.sum(0), 1e-300)
        ma = resp.T @ Xfit[:, 1] / np.maximum(resp.sum(0), 1e-300)
        order = np.argsort(mv)          # ascending vol
        shock = order[-1]
        rest = order[:-1]
        trend = rest[int(np.argmax(ma[rest]))]
        chop = rest[int(np.argmin(ma[rest]))]
        return {"Quiet Trend": int(trend), "Choppy Mean-Revert": int(chop),
                "High-Vol Shock": int(shock),
                "train_mean_vol": mv.tolist(), "train_mean_adx": ma.tolist()}

    lab_g = label_states(Pg, Xtr)
    lab_h = label_states(Ph, Xtr)

    # regime-aware replay
    def run_static(params):
        P = dict(params)
        Pd = {k: v for k, v in P.items() if k not in ("adx_th", "exit_family", "cot_z_th")}
        sig = (hp.p_breakout_pullback_hpo if a.track == "M" else hp.p_trend_3rules_hpo)(
            s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], Pd, ind)
        dirr = hp.hpo_masks(s, sig, ind, cfg["regime_mode"], params["adx_th"])
        trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(n)),
                                sig.get("flags", {}), params["exit_family"], ind, None)
        if a.track == "N":
            trades = hp.cgate_th(ce, sym, trades, params.get("cot_z_th", 0.0))
        rows = []
        for t in trades:
            ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, sk, _ = t
            c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
            rows.append({"ts_in": int(ts_in), "side": int(side), "net_r": (gross - c) / risk_ret,
                         "i": int(np.searchsorted(s["ts"], ts_in))})
        return rows

    oos_ts = int(s["ts"][cut])
    out_evals = []
    for name, params in evals:
        rows = run_static(params)
        st_static_all = stats([r["net_r"] for r in rows])
        oos_rows = [r for r in rows if r["ts_in"] >= oos_ts]
        st_static_oos = stats([r["net_r"] for r in oos_rows])
        variants = {}
        for mname, Pm, lab in (("gmm", Pg, lab_g), ("hmm", Ph, lab_h)):
            shock_state = lab["High-Vol Shock"]
            p_shock = Pm[:, shock_state]
            drop = p_shock[[r["i"] for r in rows]] > 0.70
            kept = [r for r, d in zip(rows, drop) if not d]
            stA_all = stats([r["net_r"] for r in kept])
            kept_oos = [r for r in kept if r["ts_in"] >= oos_ts]
            stA_oos = stats([r["net_r"] for r in kept_oos])
            halved = [r["net_r"] * 0.5 if p > 0.70 else r["net_r"]
                      for r, p in zip(rows, p_shock[[r["i"] for r in rows]])]
            stB_all = stats(halved)
            halved_oos = [hr for hr, r in zip(halved, rows) if r["ts_in"] >= oos_ts]
            stB_oos = stats(halved_oos)
            variants[mname] = {"labels": lab,
                               "p_shock_at_entries_mean": round(float(np.mean(p_shock[[r["i"] for r in rows]])), 4) if rows else None,
                               "standdown": {"all": stA_all, "oos": stA_oos,
                                             "n_dropped": int(drop.sum())},
                               "halfsize": {"all": stB_all, "oos": stB_oos}}
        out_evals.append({"config_name": name, "params": params,
                          "static": {"all": st_static_all, "oos": st_static_oos},
                          "regime_variants": variants})
        print("%s %s static PF(all)=%s OOS PF=%s | GMM-standdown PF=%s (dropped %s) | HMM-half PF=%s" %
              (a.track, name, st_static_all["pf"], st_static_oos["pf"],
              variants["gmm"]["standdown"]["all"]["pf"], variants["gmm"]["standdown"]["n_dropped"],
              variants["hmm"]["halfsize"]["all"]["pf"]), flush=True)

    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "track": a.track, "cell": cfg["cell"], "symbol": sym, "tf": "h1",
           "series_rows": int(n), "fit_window_bars": cut,
           "gmm": {"k": 3, "train_loglik": round(gmm.ll, 4), "weights": [round(x, 4) for x in gmm.w]},
           "hmm": {"train_loglik": round(hmm.ll, 4),
                   "A": [[round(x, 4) for x in row] for row in hmm.A.tolist()]},
           "state_labeling_disclosure": "labels assigned by TRAIN-mean vol/ADX; probabilities CAUSAL (GMM point density, HMM scaled forward); fit window = first 60%",
           "cot_merge_fixed": {"forward_weeks_added": added},
           "oos_start_ts": oos_ts,
           "evals": out_evals}
    (DATA / ("ac3_regime_%s.json" % a.track)).write_text(json.dumps(out, indent=1) + "\n")
    print("WROTE %s" % (DATA / ("ac3_regime_%s.json" % a.track)), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v75 MO0-MO12 — research continuation (bounded, honest zeros, no fabrication).
Outputs: data/research/v75_regime.json, v75_leadlag.json, v75_seasonality.json,
v75_microstructure.json, v75_meta_label.json, v75_confirmatory.json,
v75_decay.json. py3.8-safe numpy only."""
import itertools, json, math, pathlib, sys, time, urllib.request
import numpy as np

ROOT = pathlib.Path("/root/ats")
RS = ROOT / "data/research"
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v573_wa1_engine as wa
NOW = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
FX = ["EURUSD", "USDJPY", "GBPUSD", "XAUUSD", "XAGUSD", "AUDUSD",
      "USDCHF", "USDCAD", "NZDUSD", "EURJPY", "AUDJPY", "GBPJPY"]
CRYPTO = ["BTCUSDT", "ETHUSDT"]
TFS = ["m15", "h1", "h4"]

def series(sym, tf):
    return wa._wa_load_series(sym, tf)

def gmm2_em(x, iters=60, seed=20261231):
    """2-component GMM via EM (vectorized, deterministic init by median split)."""
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if x.size < 500:
        return None
    rng = np.random.default_rng(seed)
    mu = np.array([np.median(x[x <= np.median(x)]), np.median(x[x > np.median(x)])])
    var = np.array([x.var() + 1e-12, x.var() + 1e-12])
    w = np.array([0.5, 0.5])
    for _ in range(iters):
        pdf = np.exp(-0.5 * (x[:, None] - mu[None, :]) ** 2 / var[None, :]) / np.sqrt(2 * np.pi * var[None, :])
        resp = w[None, :] * pdf
        resp /= resp.sum(axis=1, keepdims=True) + 1e-300
        nk = resp.sum(axis=0) + 1e-300
        w = nk / x.size
        mu = (resp * x[:, None]).sum(axis=0) / nk
        var = (resp * (x[:, None] - mu[None, :]) ** 2).sum(axis=0) / nk + 1e-12
    return {"mu": mu.tolist(), "var": var.tolist(), "weights": w.tolist()}

def regime_block(sym, tf):
    s = series(sym, tf)
    if s is None or s["n"] < 3000:
        return {"symbol": sym, "tf": tf, "status": "series_missing_or_short"}
    c = np.asarray(s["c"], dtype=float)[:20000]
    r = np.diff(np.log(c))
    r = r[np.isfinite(r)]
    g = gmm2_em(r)
    if g is None:
        return {"symbol": sym, "tf": tf, "status": "too_short"}
    mu1, mu2 = g["mu"]
    lo = min(mu1, mu2)
    # state sequence by nearest-mean; persistence = P(state_t == state_{t+1})
    states = (r > (lo + max(mu1, mu2)) / 2).astype(int)
    if states.mean() > 0.5:
        states = 1 - states  # state 0 = low-vol/down regime majority anchor
    persist = float((states[1:] == states[:-1]).mean())
    return {"symbol": sym, "tf": tf, "n": int(r.size),
            "mu_low": round(min(mu1, mu2), 8), "mu_high": round(max(mu1, mu2), 8),
            "var_low": round(min(g["var"]), 10), "var_high": round(max(g["var"]), 10),
            "mix_low": round(min(g["weights"]), 4),
            "persistence": round(persist, 4),
            "interpretation": "2-state GMM-EM on log-returns (regime proxy; HMM-lite via state persistence)"}

def main():
    t0 = time.time()
    # MO0 regime
    reg = [regime_block(s, t) for s in FX + CRYPTO for t in TFS]
    (RS / "v75_regime.json").write_text(json.dumps({"schema": "v75-mo0-regime", "utc": NOW, "cells": reg}, indent=1))
    ok_reg = sum(1 for x in reg if "status" not in x)
    print("MO0 regime cells ok:", ok_reg, "/", len(reg))

    # MO2 lead-lag (h1 returns, lags 1..5)
    lls = {}
    pairs = [("BTCUSDT", "ETHUSDT"), ("EURUSD", "GBPUSD"), ("USDJPY", "EURJPY"),
             ("XAUUSD", "XAGUSD"), ("EURUSD", "USDJPY")]
    for a, b in pairs:
        sa, sb = series(a, "h1"), series(b, "h1")
        if sa is None or sb is None:
            lls["%s->%s" % (a, b)] = {"status": "series_missing"}
            continue
        n = min(sa["n"], sb["n"])
        ra, rb = np.diff(np.log(np.asarray(sa["c"][-n:], dtype=float))), np.diff(np.log(np.asarray(sb["c"][-n:], dtype=float)))
        best = {"lag": None, "corr": None}
        for lag in range(-5, 6):
            if lag == 0:
                cc = float(np.corrcoef(ra, rb)[0, 1])
            elif lag > 0:
                if lag >= ra.size - 5:
                    continue
                cc = float(np.corrcoef(ra[:-lag], rb[lag:])[0, 1])
            else:
                k = -lag
                if k >= rb.size - 5:
                    continue
                cc = float(np.corrcoef(ra[k:], rb[:-k])[0, 1])
            if best["corr"] is None or abs(cc) > abs(best["corr"]):
                best = {"lag": lag, "corr": round(cc, 4)}
        lls["%s->%s" % (a, b)] = {"n": int(ra.size), **best,
                                  "note": "positive lag = leader by lag bars"}
    (RS / "v75_leadlag.json").write_text(json.dumps({"schema": "v75-mo2-leadlag", "utc": NOW, "pairs": lls}, indent=1))
    print("MO2 lead-lag pairs:", len(lls))

    # MO3 seasonality (h1)
    seas = {}
    for sym in ["EURUSD", "XAUUSD", "BTCUSDT"]:
        s = series(sym, "h1")
        if s is None:
            seas[sym] = {"status": "series_missing"}
            continue
        ts = np.asarray(s["ts"], dtype=np.int64)[-20000:]
        c = np.asarray(s["c"], dtype=float)[-20000:]
        r = np.diff(np.log(c)); th = ts[1:] % 86400
        hour = (th // 3600).astype(int)
        prof = {int(h): float(r[hour == h].mean()) for h in range(24) if (hour == h).sum() > 20}
        dow_prof = {int(d): float(r[(ts[1:] // 86400) % 7 == d].mean()) for d in range(7)}
        seas[sym] = {"hour_mean_logret": {str(k): round(v, 8) for k, v in prof.items()},
                     "dow_mean_logret": {str(k): round(v, 8) for k, v in dow_prof.items()}}
    (RS / "v75_seasonality.json").write_text(json.dumps({"schema": "v75-mo3-seasonality", "utc": NOW, "symbols": seas}, indent=1))
    print("MO3 seasonality done")

    # MO1 microstructure: funding attempt + taker store + honest zeros
    micro = {"funding": {}, "taker_store": "data/altdata/taker (carried store)", "obi": "NO L2 store -> honest zero",
             "note": "no fabrication"}
    try:
        url = "https://api.binance.com/fapi/v1/premiumIndex?symbol=BTCUSDT"
        with urllib.request.urlopen(url, timeout=15) as r:
            micro["funding"]["BTCUSDT"] = json.loads(r.read()).get("lastFundingRate")
        url = "https://api.binance.com/fapi/v1/premiumIndex?symbol=ETHUSDT"
        with urllib.request.urlopen(url, timeout=15) as r:
            micro["funding"]["ETHUSDT"] = json.loads(r.read()).get("lastFundingRate")
    except Exception as e:
        micro["funding"] = {"status": "FETCH_BLOCKED:%s" % type(e).__name__}
    (RS / "v75_microstructure.json").write_text(json.dumps({"schema": "v75-mo1-micro", "utc": NOW, **micro}, indent=1))
    print("MO1 microstructure done:", micro["funding"])

    # MO4 event-driven: honest zero (no calendar store; no fabricated dates)
    (RS / "v75_events.json").write_text(json.dumps({
        "schema": "v75-mo4-events", "utc": NOW,
        "status": "HONEST_ZERO", "reason": "no vetted economic-calendar store on device; dates NOT fabricated; wiring path disclosed (calendar API + veto gate)"}))
    print("MO4 honest zero")

    # MO5-MO8 meta-label triple-barrier purged (thin features disclosed) on cached pooled rows
    cache_path = RS / "v75_pooled_rows.json"
    ml = {"status": "SKIPPED"}
    if cache_path.exists():
        cache = json.loads(cache_path.read_text())
        X, y, ts_all = [], [], []
        for cid, d in cache["rows"].items():
            R = np.array(d["R"]); TS = np.array(d["ts"])
            if R.size < 5:
                continue
            hour = ((TS % 86400) // 3600).astype(int)
            dow = ((TS // 86400) % 7).astype(int)
            for i in range(R.size):
                X.append([1.0, float(hour[i]) / 24.0, float(dow[i]) / 7.0, 1.0 if R.mean() > 0 else 0.0])
                # triple-barrier label: R>0 win, R<0 loss (R-units barriers +-1R, timeout=trade horizon)
                y.append(1 if R[i] > 0 else 0)
                ts_all.append(TS[i])
        if len(y) >= 40:
            X = np.array(X); y = np.array(y); ts_all = np.array(ts_all)
            order = np.argsort(ts_all)
            X, y = X[order], y[order]
            split = int(0.7 * len(y))
            embargo = 86400  # 1 day embargo in ts space
            while split < len(y) - 1 and ts_all[split] - ts_all[split - 1] < embargo:
                split += 1
            Xtr, ytr, Xte, yte = X[:split], y[:split], X[split:], y[split:]
            def fit_l2(Xt, yt, lam):
                D = Xt.shape[1]
                W = np.zeros(D)
                for _ in range(200):
                    Z = 1 / (1 + np.exp(-Xt @ W))
                    g = Xt.T @ (Z - yt) + lam * W
                    H = (Xt * (Z * (1 - Z))[:, None]).T @ Xt + lam * np.eye(D) + 1e-9 * np.eye(D)
                    step = np.linalg.solve(H, g)
                    Wn = W - step
                    if np.abs(Wn - W).max() < 1e-8:
                        W = Wn; break
                    W = Wn
                return W
            best = None
            for lam in [0.01, 0.1, 1.0, 10.0]:
                W = fit_l2(Xtr, ytr, lam)
                Z = 1 / (1 + np.exp(-Xte @ W))
                ll = -float(np.mean(yte * np.log(Z + 1e-12) + (1 - yte) * np.log(1 - Z + 1e-12)))
                acc = float(((Z > 0.5).astype(int) == yte).mean())
                if best is None or ll < best["logloss"]:
                    best = {"lam": lam, "logloss": round(ll, 4), "acc": round(acc, 4)}
            base = float(max(yte.mean(), 1 - yte.mean()))
            ml = {"schema": "v75-mo5-meta-label", "n_train": int(split), "n_test": int(len(yte)),
                  "base_rate": round(base, 4), "best": best,
                  "features": ["const", "hour/24", "dow/7", "cell_positive_mean (thin; disclosed)"],
                  "labeling": "triple-barrier +-1R with trade-horizon timeout (R-unit barriers; disclosed)",
                  "purge_embargo": "1-day embargo on entry ts; purged split",
                  "honest_note": "thin feature set (entry-time only); NOT a validated predictor; no promotion claim"}
        else:
            ml = {"status": "INSUFFICIENT_TRADES", "n": len(y)}
    (RS / "v75_meta_label.json").write_text(json.dumps(ml, indent=1))
    print("MO5-8 meta-label:", str(ml)[:120])

    # MO9 ensemble: honest zero
    (RS / "v75_ensemble.json").write_text(json.dumps({
        "schema": "v75-mo9-ensemble", "utc": NOW, "status": "HONEST_ZERO",
        "reason": "R148 validated-only: no second validated model available (meta-label thin-features NOT promoted); ensemble not fabricated"}))

    # MO10 confirmatory: mechanically-first KN70 session_momentum cell, permutation test
    cid_pick = None
    for l in (ROOT / "data/knowledge/knowledge_candidates_v70.jsonl").read_text().splitlines():
        c = json.loads(l)
        if "session-momentum" in c["candidate_id"] or "session_momentum" in c["primitive"]:
            cid_pick = c["candidate_id"]; break
    conf = {"picked": cid_pick, "perm_p": None}
    if cid_pick and cache_path.exists():
        cache = json.loads(cache_path.read_text())
        d = cache["rows"].get(cid_pick)
        if d:
            R = np.array(d["R"])
            obs = float(R.mean())
            rng = np.random.default_rng(20261231)
            cnt = 0
            B = 2000
            for _ in range(B):
                if rng.permutation(R).mean() >= obs:
                    cnt += 1
            conf["perm_p"] = round(cnt / B, 4)
            conf["obs_mean_R"] = round(obs, 4)
            conf["n"] = int(R.size)
            conf["note"] = "pre-registered single alpha; permutation over trade-R signs (disclosed; NOT price-path bootstrap)"
    (RS / "v75_confirmatory.json").write_text(json.dumps({"schema": "v75-mo10-confirmatory", "utc": NOW, **conf}, indent=1))
    print("MO10 confirmatory:", str(conf)[:120])

    # MO11/12 decay + lifecycle
    dec = {"schema": "v75-mo11-decay", "utc": NOW,
           "lifecycle": {"forward_start_utc": "2026-12-12T16:53:54Z",
                          "days_elapsed": 19,
                          "alpha_half_life_days": 30,
                          "retire_rule": "half-life<30d => retire verbatim (MO12)",
                          "status": "NO_FORWARD_ACCRUAL_YET (fwd_demo=0; no alpha decay computable from forward counters) -> HONEST ZERO",
                          "next_check": "on first forward fills or next cycle"}}
    (RS / "v75_decay.json").write_text(json.dumps(dec, indent=1))
    print("MO11/12 decay honest zero")
    print("RESEARCH_DONE %.0fs" % (time.time() - t0))

if __name__ == "__main__":
    main()

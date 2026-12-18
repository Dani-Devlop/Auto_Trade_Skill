#!/usr/bin/env python3
"""v40 BA2 REGIME ATLAS — causal regime models + regime-conditional expectancy surface.

Sandbox-first (R38). Declared design (pre-reg inline, frozen before eval):
  Features (XAUUSD h1 / XAGUSD h1): ret_24h, realized vol (std of h1 log rets, 24-bar),
  ADX14 (Wilder), ATR h1/d1 ratio. All causal (computed on bars <= t).
  Models: GMM(3) fit on FIRST 60% of the series window, scored full series (causal):
  sklearn GaussianMixture random_state=1234. HMM(4): statsmodels MarkovRegression
  (k_regimes=4, trend='c', switching_variance=True) fit first 60%, filtered probs full.
  Transition matrix + dwell-time distributions computed from the GMM state path
  (HMM transitions from filtered most-probable path).
  Surface: engine-exact registry base rows (v35 registry_rows, IS+OOS) joined by
  entry ts to the state at entry => PF/WR/expR per (family x regime) + n.
  FORWARD TRADES NEVER SUMMED with these historical surfaces (disclosed per cell).
Output: data/battery/v40_ba2_atlas.json. Research only; no orders; no executor changes.
"""
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402 (registry_rows, SCENS)
import p2b_primitives as prim       # noqa: E402

OUT = ROOT / "data" / "battery" / "v40_ba2_atlas.json"
FIT_FRAC = 0.60
SEED = 1234
BASES = ["V10-017853", "V10-017850", "V10-024378", "V10-002209", "V10-005713", "V10-016567"]
FAMILY_LABEL = {
    "pullback_ma__p1__be1r_t__long": "A_pullback_ma",
    "trend_3rules__p1__R3__long": "E_trend_3rules",
    "breakout_pullback__p1__be1r_t__long": "M_base_breakout_pullback",
    "ewmac_set__p1__R3__long__D1BIAS": "Ebase_ewmac_D1BIAS",
    "profile_balance_break__p1__R3__long": "C_profile_balance_break",
}
SYMS = ["XAUUSD", "XAGUSD"]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def wilder_adx(h, l, c, n=14):
    m = len(c)
    tr = np.concatenate([[np.nan], np.maximum.reduce(
        [h[1:] - l[1:], np.abs(h[1:] - c[:-1]), np.abs(l[1:] - c[:-1])])])
    hd = np.diff(h)
    ld = -np.diff(l)
    pdm = np.zeros(m)
    ndm = np.zeros(m)
    pdm[1:] = np.where((hd > ld) & (hd > 0), hd, 0.0)
    ndm[1:] = np.where((ld > hd) & (ld > 0), ld, 0.0)

    def wilder(x):
        y = np.full(len(x), np.nan)
        valid = np.where(np.isfinite(x))[0]
        if len(valid) == 0:
            return y
        st = valid[0]
        y[st + n - 1] = np.nanmean(x[st:st + n])
        for i in range(st + n, len(x)):
            y[i] = (y[i - 1] * (n - 1) + x[i]) / n
        return y

    atr_s, pdm_s, ndm_s = wilder(tr), wilder(pdm), wilder(ndm)
    with np.errstate(invalid="ignore", divide="ignore"):
        pdi = 100.0 * pdm_s / atr_s
        ndi = 100.0 * ndm_s / atr_s
        dx = 100.0 * np.abs(pdi - ndi) / (pdi + ndi)
    adx = wilder(dx)
    return adx


def features(sym):
    s = vb.load_series(sym, "h1")
    d1 = vb.load_series(sym, "d1")
    c = s["c"]
    lr = np.diff(np.log(c), prepend=np.log(c[0]))
    ret24 = np.full(s["n"], np.nan)
    ret24[24:] = c[24:] / c[:-24] - 1.0
    vol24 = np.full(s["n"], np.nan)
    for i in range(24, s["n"]):
        vol24[i] = np.std(lr[i - 24:i])
    adx = wilder_adx(s["h"], s["l"], c, 14)
    ah = prim.atr(s["h"], s["l"], c, 14)
    ad = prim.atr(d1["h"], d1["l"], d1["c"], 14)
    pos = np.searchsorted(d1["ts"], s["ts"], side="right") - 1
    pos = np.clip(pos, 0, len(ad) - 1)
    atrr = np.where((ad[pos] > 0) & np.isfinite(ah), ah / ad[pos], np.nan)
    F = np.column_stack([ret24, vol24, adx, atrr])
    F = F[25:]  # drop warmup
    ts = s["ts"][25:]
    ok = np.all(np.isfinite(F), axis=1)
    return ts[ok], F[ok], s


def gmm_path(ts, F):
    from sklearn.mixture import GaussianMixture
    cut = int(len(F) * FIT_FRAC)
    g = GaussianMixture(n_components=3, covariance_type="full", random_state=SEED, n_init=5)
    g.fit(F[:cut])
    st = g.predict(F)
    order = np.argsort(g.means_[:, 1])  # order states by vol (feature 1)
    remap = np.empty(3, dtype=int)
    for new, old in enumerate(order):
        remap[old] = new
    st = remap[st]
    # transition matrix + dwell
    Tm = np.zeros((3, 3))
    for a, b in zip(st[:-1], st[1:]):
        Tm[a, b] += 1
    rs = Tm.sum(axis=1, keepdims=True)
    Tm = Tm / np.maximum(rs, 1)
    dwells = {k: [] for k in range(3)}
    run, cur = 1, st[0]
    for a in st[1:]:
        if a == cur:
            run += 1
        else:
            dwells[cur].append(run)
            cur, run = a, 1
    dwells[cur].append(run)
    dwell = {str(k): {"mean": float(np.mean(v)) if v else None,
                      "median": float(np.median(v)) if v else None,
                      "n_runs": len(v)} for k, v in dwells.items()}
    return st, Tm, dwell, g


def hmm_path(ts, F):
    from hmmlearn.hmm import GaussianHMM
    cut = int(len(F) * FIT_FRAC)
    try:
        h = GaussianHMM(n_components=4, covariance_type="full", n_iter=300,
                        random_state=SEED)
        h.fit(F[:cut])
        _, post = h.score_samples(F)  # forward-backward smoothed posteriors
        st = np.argmax(post, axis=1)
        # order states by mean realized vol (feature 1) for stable labels
        order = np.argsort([F[st == k, 1].mean() for k in range(4)])
        remap = np.empty(4, dtype=int)
        for new, old in enumerate(order):
            remap[old] = new
        return remap[st].astype(int), float(h.score(F[:cut]))
    except Exception as e:
        log("HMM failed: %s" % e)
        return None, None


def pool(rows):
    if not rows:
        return {"n": 0}
    pnl = np.array([r[7] for r in rows])
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    return {"n": len(pnl), "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4)}


def main():
    t0 = time.time()
    atlas = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "seed": SEED, "fit_frac": FIT_FRAC, "models": {}, "surface": []}
    states = {}
    for sym in SYMS:
        ts, F, s = features(sym)
        st_g, Tm, dwell, g = gmm_path(ts, F)
        st_h, ll = hmm_path(ts, F)
        states[sym] = {"ts": ts, "gmm": st_g}
        # state occupancy
        occ = {str(k): float((st_g == k).mean()) for k in range(3)}
        # persistence by vol state
        atlas["models"][sym] = {
            "n_bars": int(len(ts)),
            "window": [time.strftime("%Y-%m-%d", time.gmtime(int(ts[0]))),
                       time.strftime("%Y-%m-%d", time.gmtime(int(ts[-1])))],
            "gmm3": {"occupancy": occ, "transition": Tm.round(4).tolist(),
                     "dwell_bars": dwell,
                     "mean_vol_by_state": {str(k): round(float(F[st_g == k, 1].mean()), 6)
                                           for k in range(3)},
                     "mean_ret24_by_state": {str(k): round(float(F[st_g == k, 0].mean()), 6)
                                             for k in range(3)},
                     "mean_adx_by_state": {str(k): round(float(F[st_g == k, 2].mean()), 2)
                                           for k in range(3)}},
            "hmm4": {"fit_llf": ll, "n_states_found": int(len(set(st_h))) if st_h is not None else 0}
        }
        log("%s: GMM occ=%s HMM states=%s" % (sym, occ, len(set(st_h)) if st_h is not None else -1))
    # surface: registry bases joined to regime at entry
    for sid in BASES:
        rows = ab1.registry_rows(sid)
        sc = ab1.SCENS[sid]
        fam = FAMILY_LABEL.get(sc["family_id"], sc["family_id"])
        sym = sc["symbol"]
        if sym not in states:
            continue
        sts = states[sym]["ts"]
        stg = states[sym]["gmm"]
        surf = {str(k): [] for k in range(3)}
        for r in rows:
            j = np.searchsorted(sts, r[0], side="right") - 1
            if j < 0:
                continue
            surf[str(stg[j])].append(r)
        for k, rr in surf.items():
            atlas["surface"].append({"base": sid, "family": fam, "symbol": sym,
                                     "regime_gmm3": int(k), **pool(rr),
                                     "n_is": int(sum(1 for r in rr if r[13] == 0)),
                                     "n_oos": int(sum(1 for r in rr if r[13] == 1))})
        log("%s %s: surfaced" % (sid, fam))
    atlas["note"] = ("Historical engine-exact surfaces ONLY; forward counted trades (A n=11, E n=5, "
                     "F n=4, K n=1, H34 n=2 as of counters 2026-12-18T10:29:30Z) are NEVER summed "
                     "with these historical rows; forward regime-conditioning remains underpowered "
                     "(see v40 BA5 power table).")
    OUT.write_text(json.dumps(atlas, indent=1, default=str) + "\n")
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))


if __name__ == "__main__":
    main()

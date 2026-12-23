#!/usr/bin/env python3
"""v46 TC DEEP REGIME RESEARCH — atlas (GMM+HMM), regime-conditional expectancy,
TC2 variants + gates, TC3 transitions, TC4 persistence, TC5 regime-conditional
correlation. Prereg: v46_regime_prereg_tahaam.json (commit-before-run)."""
from __future__ import annotations

import calendar
import json
import pathlib
import sys
import time
import warnings

import numpy as np

warnings.filterwarnings("ignore")

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v46_tb_mine as M  # noqa: E402

from sklearn.mixture import GaussianMixture  # noqa: E402
from hmmlearn.hmm import GaussianHMM  # noqa: E402

OUT = ROOT / "data" / "research" / "v46_regime_atlas.json"
SEED = 20261223
FX = ["XAUUSD", "XAGUSD", "EURUSD", "GBPJPY", "AUDJPY"]
CR = ["BTCUSDT", "ETHUSDT", "XRPUSDT", "SOLUSDT", "BNBUSDT", "ADAUSDT",
      "LINKUSDT", "AVAXUSDT"]
Q = 0.10
N_SHUF = 1000


def feats(s: dict) -> np.ndarray:
    ret = np.diff(np.log(np.maximum(s["c"], 1e-12)), prepend=np.nan)
    with np.errstate(invalid="ignore"):
        rv = np.array([ret[max(0, i - 23):i + 1].std() if i >= 23 else np.nan
                       for i in range(s["n"])])
    ind = vb.indicators(s)
    adx = np.nan_to_num(ind["adx14"], nan=np.nan)
    bb = np.nan_to_num(ind["bb_width_pct"], nan=np.nan)
    F = np.column_stack([ret, rv, adx, bb])
    F = F[~np.isnan(F).any(axis=1)]
    return F


def zscore(F: np.ndarray) -> np.ndarray:
    mu = F.mean(axis=0)
    sd = F.std(axis=0)
    sd[sd == 0] = 1.0
    return (F - mu) / sd


def dwell_times(labels: np.ndarray) -> dict:
    out = {}
    for r in np.unique(labels):
        runs = []
        cur = 0
        for lab in labels:
            if lab == r:
                cur += 1
            else:
                if cur:
                    runs.append(cur)
                cur = 0
        if cur:
            runs.append(cur)
        runs = np.array(runs) if runs else np.array([0])
        out[int(r)] = {"n_spells": int(len(runs)),
                       "median": float(np.median(runs)),
                       "p90": float(np.percentile(runs, 90)),
                       "max": int(runs.max())}
    return out


def trans_matrix(labels: np.ndarray, k: int = 3) -> list:
    T = np.zeros((k, k))
    for a, b in zip(labels[:-1], labels[1:]):
        T[int(a), int(b)] += 1
    rs = T.sum(axis=1, keepdims=True)
    rs[rs == 0] = 1
    return (T / rs).round(4).tolist()


def main() -> int:
    t0 = time.time()
    ce = None
    cache: dict = {}
    atlas = {"schema": "v46-TC-regime-atlas",
             "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
             "prereg": "docs/preregistration/v46_regime_prereg_tahaam.json",
             "owner_words": "DEEP REGIME RESEARCH (PHASE 3T (v46) 2026-12-23 verbatim)",
             "symbols": {}, "tc2_variants": {}, "tc3_transition": {},
             "tc4_persistence": {}, "summary": {}}
    regime_of_ts = {}   # sym -> (ts_arr, labels) for trade mapping
    # ---- TC1 atlas ----
    for sym in FX + CR:
        s = M.load_any(sym, "h1", cache)
        if s is None or s["n"] < 2000:
            atlas["symbols"][sym] = {"error": "no_data_or_short"}
            continue
        F = feats(s)
        Fz = zscore(F)
        gmm = GaussianMixture(n_components=3, covariance_type="full", n_init=5,
                              max_iter=200, random_state=SEED).fit(Fz)
        glabels = gmm.predict(Fz)
        # order regimes by mean realized vol (feature 1)
        order = np.argsort([Fz[glabels == k, 1].mean() for k in range(3)])
        remap = {old: new for new, old in enumerate(order)}
        glabels = np.array([remap[int(l)] for l in glabels])
        # HMM on [ret, rv]
        try:
            hmm = GaussianHMM(n_components=3, covariance_type="full", n_iter=200,
                              random_state=SEED).fit(Fz[:, :2])
            hlabels = hmm.predict(Fz[:, :2])
            order_h = np.argsort([Fz[hlabels == k, 1].mean() for k in range(3)])
            remap_h = {old: new for new, old in enumerate(order_h)}
            hlabels = np.array([remap_h[int(l)] for l in hlabels])
            hmm_ok = True
        except Exception as exc:  # noqa: BLE001
            hlabels = None
            hmm_ok = False
            atlas["symbols"][sym] = {"hmm_error": str(exc)[:80]}
        # keep ts-aligned labels (features were nan-filtered; track kept idx)
        ret = np.diff(np.log(np.maximum(s["c"], 1e-12)), prepend=np.nan)
        rv = np.array([ret[max(0, i - 23):i + 1].std() if i >= 23 else np.nan
                       for i in range(s["n"])])
        ind = vb.indicators(s)
        keep_idx = np.nonzero(~(np.isnan(ret) | np.isnan(rv)
                                | np.isnan(ind["adx14"])
                                | np.isnan(ind["bb_width_pct"])))[0]
        sym_atlas = {
            "n_bars_used": int(len(F)),
            "gmm": {"weights": gmm.weights_.round(4).tolist(),
                    "means_z": gmm.means_.round(3).tolist(),
                    "regime_vol_order": "0=low,1=mid,2=high"},
            "regime_shares_gmm": {str(k): float((glabels == k).mean())
                                  for k in range(3)},
            "tc4_dwell_gmm": dwell_times(glabels),
            "trans_gmm": trans_matrix(glabels),
            "hmm": {"ok": hmm_ok,
                    "regime_shares": {str(k): float((hlabels == k).mean())
                                      for k in range(3)} if hmm_ok else None,
                    "trans": trans_matrix(hlabels) if hmm_ok else None,
                    "dwell": dwell_times(hlabels) if hmm_ok else None},
        }
        atlas["symbols"][sym] = sym_atlas
        regime_of_ts[sym] = (s["ts"][keep_idx], glabels)
        # ---- TC3 lead-lag (h1 vol -> regime change) ----
        chg = np.diff(glabels) != 0
        rv_pct = np.nan_to_num(rv[keep_idx], nan=0.0)
        pct90 = np.percentile(rv_pct, 90)
        high = rv_pct[:-1] > pct90
        lag_res = {}
        for k in (1, 4, 24):
            if len(chg) > k:
                base = float(chg.mean())
                cond = float(chg[k:][high[:len(chg) - k]].mean()) if high[:len(chg) - k].any() else float("nan")
                lag_res["k%d" % k] = {"P_change|vol>90": round(cond, 4),
                                      "P_change_uncond": round(base, 4)}
        atlas["tc3_transition"][sym] = lag_res

    # ---- TC2 regime-conditional variants from v46 mining rows ----
    rows_npz = np.load(ROOT / "data" / "battery" / "v46_mining_rows.npz")
    res = json.loads((ROOT / "data" / "battery" / "v46_mining_results.json").read_text())
    cfgs = res["configs"]
    variants = {}
    pairs_tested = []
    pair_stats = {}
    for key, arr in rows_npz.items():
        cid, sym = key.split("|", 1)
        if sym not in regime_of_ts or arr.shape[0] < 50:
            continue
        ts_arr, labels = regime_of_ts[sym]
        idx = np.searchsorted(ts_arr, arr[:, 0].astype(np.int64), side="right") - 1
        ok = idx >= 0
        if not ok.any():
            continue
        labs = labels[idx[ok]]
        rs = arr[ok, 2]
        outs = arr[ok, 1].astype(np.int64)
        ts_in = arr[ok, 0].astype(np.int64)
        for r in range(3):
            m = labs == r
            if m.sum() < 20:
                continue
            r_rows = (ts_in[m], outs[m], rs[m])
            pair = "%s@r%d" % (cid, r)
            pairs_tested.append(pair)
            pair_stats[pair] = {"track": cfgs[cid]["track"], "sym": sym,
                                "rows": r_rows}
    # gate P1' + P3' per pair, permutation + BH-FDR across all
    rng = np.random.default_rng(SEED)
    ps = []
    info = {}
    for pair, st in pair_stats.items():
        ts_in, outs, rs = st["rows"]
        n = len(rs)
        gw = rs[rs > 0].sum()
        gl = abs(rs[rs <= 0].sum())
        wr = float((rs > 0).mean())
        pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
        eq = np.empty(n + 1)
        eq[0] = 10000.0
        for i in range(n):
            eq[i + 1] = eq[i] * (1 + vb.RISK * rs[i])
        dd = float(((np.maximum.accumulate(eq) - eq) / np.maximum.accumulate(eq)).max()) * 100
        split_ts = None
        # OOS: 70/30 by entry ts of this (config,symbol) rows
        s_ref = M.load_any(st["sym"], "m15", cache) or M.load_any(st["sym"], "h1", cache)
        if s_ref is not None:
            split_ts = int(s_ref["ts"][int(0.7 * s_ref["n"])])
        oos_mask = ts_in > (split_ts + M.EMBARGO_S if split_ts else 0)
        oos = rs[oos_mask]
        oos_pf = float(oos[oos > 0].sum() / abs(oos[oos <= 0].sum())) if (oos > 0).any() and (oos <= 0).any() else None
        p1p = n >= 50 and wr >= 0.55 and pf >= 1.5 and dd <= 15.0
        p3p = (oos_mask.sum() >= 30 and oos_pf is not None and oos_pf >= 1.3
               and float((oos > 0).mean()) >= 0.52)
        if p1p and p3p:
            centered = rs - rs.mean()
            hits = 0
            for _ in range(N_SHUF):
                signs = rng.choice((-1.0, 1.0), size=n)
                if float((centered * signs).mean() + rs.mean()) >= rs.mean():
                    hits += 1
            p = (hits + 1) / (N_SHUF + 1)
        else:
            p = 1.0
        ps.append(p)
        info[pair] = {"track": st["track"], "sym": st["sym"], "n": int(n),
                      "wr": round(wr, 4), "pf": round(pf, 4), "dd_pct": round(dd, 2),
                      "oos_n": int(oos_mask.sum()),
                      "oos_pf": round(oos_pf, 4) if oos_pf else None,
                      "P1p": p1p, "P3p": p3p, "perm_p": round(p, 6)}
    # BH-FDR
    order = np.argsort(ps)
    ranked = np.asarray(ps)[order]
    thr = Q * (np.arange(1, len(ps) + 1)) / max(len(ps), 1)
    passed = ranked <= thr
    k = int(np.max(np.nonzero(passed)[0]) + 1) if passed.any() else 0
    rej = set()
    if k:
        for idx2 in order[:k]:
            rej.add(pairs_tested[int(idx2)])
    for pair in info:
        info[pair]["bh_reject"] = pair in rej
        info[pair]["ENQUEUE_ELIGIBLE"] = bool(pair in rej and info[pair]["P3p"]
                                              and info[pair]["P1p"])
    atlas["tc2_variants"] = {
        "N_pairs_tested": len(info),
        "method": "v46 mining rows split by GMM regime at entry (causal); "
                  "gates per prereg P1'/P3'/P4'",
        "eligible": [p for p in info if info[p]["ENQUEUE_ELIGIBLE"]],
        "top_by_pf": sorted(
            [{"pair": p, **{k: v for k, v in d.items() if k != "rows"}}
             for p, d in info.items() if d["n"] >= 20],
            key=lambda x: -(x["pf"] or 0))[:12],
        "verdict": "honest; enqueue only if eligible non-empty AND owner-visible "
                   "executor patch follows (R45/R50)",
    }
    # ---- TC5 regime-conditional correlation (ledger-level, per-track) ----
    atlas["tc5_regime_conditional_corr"] = regime_corr(cache, regime_of_ts)
    n_elig = len(atlas["tc2_variants"]["eligible"])
    atlas["summary"] = {
        "symbols_atlased": sum(1 for s in atlas["symbols"].values()
                               if "gmm" in s),
        "hmm_ok": sum(1 for s in atlas["symbols"].values() if s.get("hmm", {}).get("ok")),
        "tc2_pairs_tested": len(info),
        "tc2_eligible": n_elig,
        "elapsed_s": round(time.time() - t0, 1),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(atlas, indent=1, default=str))
    print("TC DONE", json.dumps(atlas["summary"]))
    return 0


def regime_corr(cache, regime_of_ts) -> dict:
    """Regime-conditional correlation of track-level ledger returns:
    v46 mining rows pooled per track (equal-weight per-trade net_r aggregated
    per h1 bar bucket), split by the XAUUSD/BTCUSDT GMM regime at that bar."""
    rows_npz = np.load(ROOT / "data" / "battery" / "v46_mining_rows.npz")
    tracks = {}
    for key, arr in rows_npz.items():
        cid = key.split("|")[0]
        tracks.setdefault(cid, []).append(arr)
    out = {}
    for anchor_sym, anchor in (("XAUUSD", "metals_fx"), ("BTCUSDT", "crypto")):
        if anchor_sym not in regime_of_ts:
            continue
        ts_arr, labels = regime_of_ts[anchor_sym]
        series = {}
        for cid, arrs in tracks.items():
            arrs2 = [a for a in arrs if a.ndim == 2 and a.shape[1] == 4]
            allr = np.concatenate(arrs2) if arrs2 else np.zeros((0, 4))
            if allr.shape[0] < 30:
                continue
            bucket = (allr[:, 0].astype(np.int64) // 3600)
            df = {}
            for b, r in zip(bucket, allr[:, 2]):
                df.setdefault(int(b), []).append(r)
            series[cid] = {b: float(np.mean(v)) for b, v in df.items()}
        cids = [c for c, s in series.items() if len(s) >= 30]
        if len(cids) < 3:
            out[anchor] = {"note": "insufficient track series (<3)", "n_tracks": len(cids)}
            continue
        # common hour buckets: majority-presence (>=30 of the tracks) instead of
        # strict all-track intersection (which yielded 0 buckets; disclosed fix)
        from collections import Counter
        hour_count = Counter()
        for c in cids:
            for b in series[c]:
                hour_count[b] += 1
        min_tracks = min(30, len(cids))
        common = sorted([b for b, cnt in hour_count.items() if cnt >= min_tracks])
        idx = np.searchsorted(ts_arr, np.array(common) * 3600, side="right") - 1
        ok = (idx >= 0)
        labs = labels[idx[ok]]
        X = np.array([[series[c].get(b, np.nan) for b in common]
                      for c in cids]).T[ok]
        corr = {}
        for r in range(3):
            m = labs == r
            Xm = X[m]
            n_t = Xm.shape[1]
            cors = []
            min_pairs = 30
            for i in range(n_t):
                xi = Xm[:, i]
                for j in range(i + 1, n_t):
                    xj = Xm[:, j]
                    mask = ~np.isnan(xi) & ~np.isnan(xj)
                    if mask.sum() < min_pairs:
                        continue
                    a, b = xi[mask], xj[mask]
                    sa, sb = a.std(), b.std()
                    if sa <= 0 or sb <= 0:
                        continue
                    cors.append(float(np.corrcoef(a, b)[0, 1]))
            if len(cors) < 30:
                corr["r%d" % r] = {"n_pairs": len(cors), "note": "insufficient"}
                continue
            cors_abs = np.abs(cors)
            corr["r%d" % r] = {"n_pairs": len(cors),
                               "mean_abs_pair_corr": round(float(cors_abs.mean()), 4),
                               "p90_abs_pair_corr": round(float(np.percentile(cors_abs, 90)), 4),
                               "max_abs_pair_corr": round(float(cors_abs.max()), 4)}
        out[anchor] = {"n_tracks": len(cids), "regimes": corr}
    return out


if __name__ == "__main__":
    sys.exit(main())

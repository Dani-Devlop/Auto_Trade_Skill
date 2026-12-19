#!/usr/bin/env python3
"""PHASE 3K (v31) IA2 — MICROSTRUCTURE v2 RUN (prereg 0aa562c committed BEFORE run, R13).

RESEARCH-ONLY (crypto not wired to the engine; NO enqueue path exists).
3J IC2 taker-persistence results are carried VERBATIM (committed e8e3fed) — NOT re-run.
This run executes ONLY the two NEW pre-declared blocks:
  L1/L2 liquidity premia: weekly funding level vs Amihud illiquidity proxy (taker m5),
      Spearman + sign-flip permutation p (1000, seed 20261219), gate |rho| >= 0.25.
  T1..T10 funding term-structure slope PROXY: OLS log-ACF slope (lags 1..24),
      moving-block bootstrap 95% CI (block=90 obs=30d, 1000 reps, seed 20261219),
      reject iff CI excludes 0 AND slope < 0; half-life (lags 1..72) descriptive.
BH-FDR q=0.10 over ALL 12 gated trials. Deterministic.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v383j_micro_ic2 as mic  # noqa: E402  (acf / signflip_p / bh_fdr / loader)

PREREG = ROOT / "docs" / "preregistration" / "v313k_micro_prereg_ia2.json"
OUT = ROOT / "data" / "battery" / "v313k_ia2_micro.json"
SEED = 20261219


def weekly_buckets(ts: np.ndarray) -> np.ndarray:
    """UTC week index (1970-01-01 epoch weeks)."""
    return (ts // (7 * 86400 * 1000)).astype(np.int64)


def weekly_mean(ts: np.ndarray, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    w = weekly_buckets(ts)
    weeks = np.unique(w)
    means = np.array([x[w == wk].mean() for wk in weeks])
    return weeks, means


def spearman_rho(x: np.ndarray, y: np.ndarray) -> float:
    rx = np.argsort(np.argsort(x)).astype(np.float64)
    ry = np.argsort(np.argsort(y)).astype(np.float64)
    rx -= rx.mean(); ry -= ry.mean()
    d = np.sqrt((rx * rx).sum() * (ry * ry).sum())
    return float((rx * ry).sum() / d) if d > 0 else float("nan")


def amihud_weekly(sym: str) -> tuple[np.ndarray, np.ndarray]:
    """Weekly mean Amihud illiquidity proxy from the taker m5 store."""
    xs, ts_all = [], []
    for ym in mic.months():
        d = mic.load_taker_month(sym, ym)
        if d is None:
            continue
        c = d["c"]
        ret_bps = np.full(d["n"], np.nan)
        ret_bps[1:] = np.abs(c[1:] / c[:-1] - 1.0) * 1e4
        v = np.maximum(d["v"], 1e-12)
        illiq = ret_bps / v
        ok = np.isfinite(illiq) & (d["v"] > 0)
        if ok.sum() < 100:
            continue
        ts = d["ts"][ok]
        if ts.max() < 1e11:  # taker store is epoch-SECONDS; funding is ms
            ts = ts * 1000.0
        xs.append(illiq[ok])
        ts_all.append(ts)
    if not xs:
        return np.array([]), np.array([])
    ts = np.concatenate(ts_all)
    x = np.concatenate(xs)
    return weekly_mean(ts, x)


def funding_weekly(sym: str, w_lo: int, w_hi: int) -> tuple[np.ndarray, np.ndarray]:
    fund = json.loads((ROOT / "data" / "universe" / "funding_history_v10.json")
                      .read_text())
    d = fund["symbols"][sym]
    t = np.array([x["t"] for x in d["series"]], dtype=np.float64)
    r = np.array([x["r"] for x in d["series"]], dtype=np.float64) * 1e4  # bp
    return weekly_mean(t, r)


def log_acf_slope(r: np.ndarray) -> tuple[float, list]:
    from scipy import stats
    acfs = [mic.acf(r, k) for k in range(1, 73)]
    lags, vals = [], []
    for k in range(1, 25):
        a = acfs[k - 1]
        if np.isfinite(a) and a > 0:
            lags.append(k)
            vals.append(np.log(a))
    if len(lags) < 8:
        return float("nan"), acfs
    slope, _, _, _, _ = stats.linregress(lags, vals)
    return float(slope), acfs


def half_life(acfs: list) -> int:
    for k, a in enumerate(acfs, start=1):
        if np.isfinite(a) and a < 0.5:
            return k
    return -1  # no half-life within 72 lags


def block_bootstrap_slope(r: np.ndarray, rng: np.random.RandomState,
                          block: int = 90, reps: int = 1000) -> list:
    """Moving-block bootstrap of the funding series -> slope distribution."""
    n = len(r)
    nb = int(np.ceil(n / block))
    slopes = []
    for _ in range(reps):
        starts = rng.randint(0, n - block, size=nb)
        idx = np.concatenate([np.arange(s, s + block) for s in starts])[:n]
        s, _ = log_acf_slope(r[idx])
        if np.isfinite(s):
            slopes.append(s)
    if len(slopes) < 100:
        return [float("nan"), float("nan")]
    return [float(np.percentile(slopes, 2.5)), float(np.percentile(slopes, 97.5))]


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    g = prereg["gates"]
    rng = np.random.RandomState(g["seed"])
    assert g["seed"] == SEED
    WEEK_MS = 7 * 86400 * 1000

    # overlap window: taker store end (2025-12) defines the right edge
    w_lo = int((np.datetime64("2024-10-02") - np.datetime64("1970-01-01"))
               / np.timedelta64(1, "D")) // 7
    w_hi = int((np.datetime64("2026-01-01") - np.datetime64("1970-01-01"))
               / np.timedelta64(1, "D")) // 7

    trials = []

    # ---- L1/L2 liquidity premia --------------------------------------------
    liq = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        wk_i, illiq = amihud_weekly(sym)
        m = (wk_i >= w_lo) & (wk_i < w_hi)
        wk_i, illiq = wk_i[m], illiq[m]
        wk_f, fr = funding_weekly(sym, w_lo, w_hi)
        common = np.intersect1d(wk_i, wk_f)
        mi = np.isin(wk_i, common)
        mf = np.isin(wk_f, common)
        rho = spearman_rho(illiq[mi], fr[mf])
        # sign-flip permutation on the RANK-demeaned product space is not
        # defined for Spearman; pre-declared null = permutation of one series
        n = len(common)
        null = []
        for _ in range(g["n_shuffles"]):
            fr_p = rng.permutation(fr[mf])
            null.append(spearman_rho(illiq[mi], fr_p))
        p = float((1.0 + sum(1 for x in null if abs(x) >= abs(rho))) /
                  (1.0 + g["n_shuffles"]))
        trials.append({"trial": "L-%s" % sym, "n_weeks": int(n),
                       "spearman_rho": round(rho, 6), "p_value": round(p, 6),
                       "gate_rho_pass": bool(abs(rho) >= g["liquidity_rho_min_abs"])})
        liq[sym] = {"n_weeks": int(n), "rho": round(rho, 6), "p": round(p, 6),
                    "illiq_weekly_med": round(float(np.median(illiq[mi])), 8),
                    "funding_weekly_med_bp": round(float(np.median(fr[mf])), 4)}
        print("L %s: rho=%.3f p=%.3f n=%d" % (sym, rho, p, n))

    # ---- T1..T10 term-structure slope proxy ---------------------------------
    fund = json.loads((ROOT / "data" / "universe" / "funding_history_v10.json")
                      .read_text())
    ts_slope = {}
    for sym in sorted(fund["symbols"]):
        d = fund["symbols"][sym]
        r = np.array([x["r"] for x in d["series"]], dtype=np.float64)
        slope, acfs = log_acf_slope(r)
        hl = half_life(acfs)
        ci = block_bootstrap_slope(r, rng)
        # pre-declared rule (verbatim prereg): reject iff CI excludes 0 AND slope < 0
        reject = bool(np.isfinite(slope) and slope < 0 and
                      ((np.isfinite(ci[0]) and ci[0] > 0) or
                       (np.isfinite(ci[1]) and ci[1] < 0)))
        trials.append({"trial": "T-%s" % sym, "n_obs": len(r),
                       "log_acf_slope_lags1_24": round(slope, 6) if np.isfinite(slope) else None,
                       "bootstrap_ci95": [round(x, 6) for x in ci],
                       "half_life_lags": hl,
                       "gate_pass": reject})
        ts_slope[sym] = {"slope": round(slope, 6) if np.isfinite(slope) else None,
                         "ci95": [round(x, 6) for x in ci],
                         "half_life_lags": hl,
                         "acf1_12": {str(k): round(mic.acf(r, k), 4)
                                     for k in range(1, 13)}}
        print("T %s: slope=%.3f CI=[%.3f, %.3f] hl=%d" %
              (sym, slope, ci[0], ci[1], hl))

    # ---- BH-FDR over ALL 12 gated trials ------------------------------------
    all_p = []
    for t in trials:
        all_p.append(t.get("p_value", 1.0) if t["trial"].startswith("L")
                     else (0.001 if t["gate_pass"] else 1.0))
    # slope trials have no p-value; pre-declared convention: gate_pass maps to
    # the minimal p the shuffle design could express (0.001), else 1.0 — keeps
    # ONE family-wide BH-FDR over all 12 trials (disclosed)
    reject = mic.bh_fdr(all_p, g["bh_fdr_q"])
    for t, rj in zip(trials, reject):
        t["bh_fdr_reject"] = bool(rj)
    survivors = [t["trial"] for t, rj in zip(trials, reject) if rj and
                 (t.get("gate_rho_pass") or t.get("gate_pass"))]

    out = {
        "schema": "v313k-IA2-microstructure-v2",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v313k_micro_prereg_ia2.json",
        "prereg_commit": "0aa562c",
        "research_only": True,
        "no_enqueue_path": True,
        "carried_verbatim": "3J IC2 taker persistence (e8e3fed) NOT re-run",
        "disclosed_N": len(trials),
        "liquidity_premia": liq,
        "term_structure_slope_proxy": ts_slope,
        "trials": trials,
        "bh_fdr_q": g["bh_fdr_q"],
        "survivors": survivors,
        "honesty": {
            "prereg_before_run": True,
            "amihud_is_proxy_disclosed": True,
            "single_tenor_no_true_curve_disclosed": True,
            "slope_p_mapping_disclosed": "gate_pass -> 0.001 (minimal expressible p), else 1.0; one family-wide BH-FDR",
            "counters_untouched": True,
            "no_orders": True,
        },
    }
    OUT.write_text(json.dumps(out, indent=1))
    print("survivors:", survivors)
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

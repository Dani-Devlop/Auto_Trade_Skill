#!/usr/bin/env python3
"""PHASE 3J (v38) IC2 — MICROSTRUCTURE DEEP (research-only; prereg committed BEFORE run).

Taker buy-share persistence + next-5m predictability (BTCUSDT/ETHUSDT m5, 2024-01..2025-12)
and funding-rate persistence + 8h return premia (10 USDT-perp symbols, overlap window).
RESEARCH-ONLY: crypto is NOT wired to the battery engine; NO enqueue happens here
(disclosed up front in the prereg). Deterministic: seed 20261219, 1000 sign-flip shuffles,
BH-FDR q=0.10 over ALL pre-declared trials. Cost hurdle 2x5bp round trip on signal stats.
"""
from __future__ import annotations

import gzip
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
PREREG = ROOT / "docs" / "preregistration" / "v383j_micro_prereg_ic2.json"
OUT = ROOT / "data" / "battery" / "v383j_ic2_micro.json"
TAKER = ROOT / "data" / "altdata" / "taker"
SEED = 20261219
N_SHUF = 1000
LAGS = 12


def acf(x: np.ndarray, lag: int) -> float:
    x = x[np.isfinite(x)]
    n = len(x)
    if n <= lag + 10:
        return float("nan")
    x0 = x[:n - lag] - x[:n - lag].mean()
    x1 = x[lag:] - x[lag:].mean()
    denom = (x0 * x0).sum()
    return float((x0 * x1).sum() / denom) if denom > 0 else float("nan")


def signflip_p(rs: np.ndarray, rng: np.random.RandomState) -> float:
    if len(rs) < 5:
        return 1.0
    obs = float(rs.mean())
    signs = rng.choice(np.array([-1.0, 1.0]), size=(N_SHUF, len(rs)))
    null = (signs * rs).mean(axis=1)
    return float((1.0 + float((null >= obs).sum())) / (1.0 + N_SHUF))


def bh_fdr(pvals: list, q: float) -> list:
    n = len(pvals)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / n) * q:
            kmax = rank
    reject = [False] * n
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    return reject


def load_taker_month(sym: str, ym: str):
    p = TAKER / ("%s_m5_%s.csv.gz" % (sym, ym))
    if not p.exists():
        return None
    with gzip.open(p, "rt") as f:
        header = f.readline().strip().split(",")
        assert header[:2] == ["ts", "o"], header
        rows = [ln.split(",") for ln in f if ln.strip()]
    n = len(rows)
    if n == 0:
        return None
    arr = np.array(rows, dtype=np.float64)
    return {"ts": arr[:, 0], "c": arr[:, 4], "v": arr[:, 5],
            "taker_buy": arr[:, 6], "quote": arr[:, 7], "n": n}


def months() -> list:
    out = []
    for y in (2024, 2025):
        for m in range(1, 13):
            out.append("%04d-%02d" % (y, m))
    return out


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    g = prereg["gates"]
    rng = np.random.RandomState(g["signal"]["seed"])
    assert g["signal"]["seed"] == SEED

    # ---- 1. taker imbalance persistence + signal --------------------------
    trials = []
    per_sym_pooled = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        xs_all, rets_all, ts_all = [], [], []
        for ym in months():
            d = load_taker_month(sym, ym)
            if d is None:
                trials.append({"trial": "%s-%s" % (sym, ym), "error": "no_file"})
                continue
            v = d["v"]
            ok = v > 0
            x = np.full(d["n"], np.nan)
            x[ok] = d["taker_buy"][ok] / v[ok]
            ret = np.full(d["n"], np.nan)  # next-5m return in bps
            ret[:-1] = (d["c"][1:] / d["c"][:-1] - 1.0) * 1e4
            fin = np.isfinite(x) & np.isfinite(ret)
            xs, rs_ = x[fin], ret[fin]
            a1 = acf(x, 1)
            acfs = {str(k): round(acf(x, k), 6) for k in range(1, LAGS + 1)}
            # pre-declared signal
            sig = np.where(xs >= g["signal"]["long_x_min"], 1.0,
                           np.where(xs <= g["signal"]["short_x_max"], -1.0, 0.0))
            m = sig != 0
            rs_sig = rs_[m]
            n_sig = int(m.sum())
            mean_bps = float(rs_sig.mean()) if n_sig else None
            hit = float((np.sign(rs_sig) == sig[m]).mean()) if n_sig else None
            net_bps = (mean_bps - g["signal"]["cost_round_trip_bps"]) \
                if mean_bps is not None else None
            p = signflip_p(rs_sig, rng) if n_sig else 1.0
            trials.append({"trial": "%s-%s" % (sym, ym), "n_bars": int(fin.sum()),
                           "n_sig": n_sig, "acf1": round(a1, 6),
                           "acfs": acfs, "mean_bps": round(mean_bps, 4) if mean_bps is not None else None,
                           "hit_rate": round(hit, 6) if hit is not None else None,
                           "net_bps_after_cost": round(net_bps, 4) if net_bps is not None else None,
                           "p_value": round(p, 6)})
            xs_all.append(xs)
            rets_all.append(rs_)
            ts_all.append(d["ts"][fin])
        xs_p = np.concatenate(xs_all)
        rs_p = np.concatenate(rets_all)
        sig_p = np.where(xs_p >= g["signal"]["long_x_min"], 1.0,
                         np.where(xs_p <= g["signal"]["short_x_max"], -1.0, 0.0))
        mm = sig_p != 0
        rs_sig = rs_p[mm]
        a1p = acf(xs_p, 1)
        p_pool = signflip_p(rs_sig, rng)
        per_sym_pooled[sym] = {
            "n_bars": int(len(xs_p)), "n_sig": int(mm.sum()),
            "acf1_pooled": round(a1p, 6),
            "mean_bps": round(float(rs_sig.mean()), 4),
            "hit_rate": round(float((np.sign(rs_sig) == sig_p[mm]).mean()), 6),
            "net_bps_after_cost": round(float(rs_sig.mean() - g["signal"]["cost_round_trip_bps"]), 4),
            "p_value": round(p_pool, 6),
        }
    # persistence gate + BH-FDR over ALL trials (errors -> p=1.0 whole-family scope)
    all_p = [t.get("p_value", 1.0) if "p_value" in t else 1.0 for t in trials]
    reject = bh_fdr(all_p, g["signal"]["bh_fdr_q"])
    for t, rj in zip(trials, reject):
        t["bh_fdr_reject"] = bool(rj)
    persist_pass = {s: (abs(d["acf1_pooled"]) >= g["persistence"]["taker_acf1_min_abs"])
                    for s, d in per_sym_pooled.items()}
    surv = [t["trial"] for t, rj in zip(trials, reject)
            if rj and t.get("net_bps_after_cost") is not None
            and t["net_bps_after_cost"] > 0]
    # ---- 2. funding persistence + premia ----------------------------------
    fund = json.loads((ROOT / "data" / "universe" / "funding_history_v10.json").read_text())
    funding = {}
    for sym, d in sorted(fund["symbols"].items()):
        ser = d["series"]
        r = np.array([x["r"] for x in ser], dtype=np.float64)
        t = np.array([x["t"] for x in ser], dtype=np.float64)
        acfs = {str(k): round(acf(r, k), 6) for k in range(1, LAGS + 1)}
        persist = bool(abs(acf(r, 1)) >= g["persistence"]["funding_acf1_min_abs"])
        funding[sym] = {"n": len(r), "first": d["first"], "last": d["last"],
                        "mean_rate_8h_bp": round(d["mean_rate_8h"] * 1e4, 4),
                        "acf1": round(acf(r, 1), 6), "acfs": acfs,
                        "persistence_gate_pass": persist}
    # premia: funding_t -> next-8h return on overlap window (BTC/ETH)
    premia = {}
    for sym in ("BTCUSDT", "ETHUSDT"):
        # aggregate taker m5 closes to 8h (left-closed, engine-standard rule)
        closes = []
        for ym in months():
            d = load_taker_month(sym, ym)
            if d is None:
                continue
            closes.append(np.vstack([d["ts"], d["c"]]).T)
        ca = np.vstack(closes)
        hour8 = (ca[:, 0] // 28800).astype(np.int64)
        last_idx = {}
        for i in range(len(ca)):
            last_idx[hour8[i]] = i
        bucket_ts = np.array(sorted(last_idx.keys()), dtype=np.int64)
        px = np.array([ca[last_idx[b]][1] for b in bucket_ts])
        # funding series timestamps -> bucket
        ser = fund["symbols"][sym]["series"]
        ft = np.array([x["t"] // 1000 for x in ser], dtype=np.int64)
        fr = np.array([x["r"] for x in ser], dtype=np.float64)
        fmap = {int(a): b for a, b in zip(ft, fr)}
        rows_f, rows_r = [], []
        for i in range(len(bucket_ts) - 1):
            a, b = int(bucket_ts[i]), int(bucket_ts[i + 1])
            if a * 28800 in fmap:  # bucket INDEX -> bucket START ts (seconds); funding stamps are 8h boundaries
                rows_f.append(fmap[a * 28800])
                rows_r.append(px[i + 1] / px[i] - 1.0)
        f = np.array(rows_f)
        r8 = np.array(rows_r) * 1e4
        if len(f) > 100:
            c = float(np.corrcoef(f, r8)[0, 1])
            # sign-flip on the product series (directional carry test)
            pr = f * r8
            p = signflip_p(pr, rng)
            premia[sym] = {"n_overlap_buckets": int(len(f)),
                           "corr_funding_next8h_bps": round(c, 6),
                           "p_value": round(p, 6),
                           "gate_corr_min_abs": 0.05,
                           "corr_gate_pass": bool(abs(c) >= 0.05),
                           "note": "funding_t vs next-8h close-to-close return (bps), overlap 2024-10..2025-12"}
        else:
            premia[sym] = {"n_overlap_buckets": int(len(f)), "error": "insufficient overlap"}

    out = {
        "schema": "v383j-IC2-micro-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v383j_micro_prereg_ic2.json",
        "elapsed_s": round(time.time() - t0, 1),
        "seed": SEED, "n_shuffles": N_SHUF,
        "taker_persistence_gate_pass": persist_pass,
        "taker_pooled": per_sym_pooled,
        "taker_trials": trials,
        "taker_survivors_net_of_cost": surv,
        "funding_persistence": funding,
        "funding_premia_overlap": premia,
        "honesty": {"research_only": True, "no_enqueue": True,
                    "crypto_not_wired": True, "never_summed": True,
                    "proxy_note": "taker buy-share is a PROXY for order-flow imbalance; true OBI not in store (disclosed)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    nsurv = len(surv)
    print("taker trials: %d | BH survivors net-of-cost: %d" % (len(trials), nsurv))
    print("taker pooled:", json.dumps(per_sym_pooled))
    print("funding persistence pass:", [s for s, d in funding.items() if d["persistence_gate_pass"]])
    print("premia:", json.dumps(premia))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

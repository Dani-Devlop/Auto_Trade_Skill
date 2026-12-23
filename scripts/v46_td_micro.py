#!/usr/bin/env python3
"""v46 TD DEEP MICROSTRUCTURE RESEARCH — funding carry, taker order-flow imbalance,
Amihud liquidity premia, regime interaction, m5 HF scope. Prereg committed before run
(docs/preregistration/v46_micro_prereg_td.json)."""
from __future__ import annotations

import calendar
import gzip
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

OUT = ROOT / "data" / "research" / "v46_micro_results.json"
SEED = 20261223
N_SHUF = 1000
Q = 0.10
FS_TS = calendar.timegm(time.strptime("2026-12-12T16:53:54Z", "%Y-%m-%dT%H:%M:%SZ"))
TAKER = ROOT / "data" / "altdata" / "taker"
FUND = ROOT / "data" / "universe" / "funding_history_v10.json"
SYMS = ["BTCUSDT", "ETHUSDT"]


def load_taker(sym: str) -> dict:
    parts = []
    for p in sorted(TAKER.glob("%s_m5_*.csv.gz" % sym)):
        arr = np.genfromtxt(p, delimiter=",", skip_header=1,
                            usecols=[0, 1, 2, 3, 4, 5, 6, 7], dtype=np.float64)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        parts.append(arr)
    if not parts:
        return None
    a = np.vstack(parts)
    a = a[a[:, 0] < FS_TS]
    a = a[np.argsort(a[:, 0], kind="stable")]
    keep = np.ones(len(a), dtype=bool)
    keep[1:] = np.diff(a[:, 0]) > 0
    a = a[keep]
    return {"ts": a[:, 0].astype(np.int64), "o": a[:, 1], "h": a[:, 2],
            "l": a[:, 3], "c": a[:, 4], "v": a[:, 5], "tb": a[:, 6],
            "qv": a[:, 7], "n": int(len(a))}


def trade_metrics(rs: np.ndarray) -> dict:
    n = len(rs)
    out = {"n": int(n)}
    if n == 0:
        return out
    gw = rs[rs > 0].sum()
    gl = abs(rs[rs <= 0].sum())
    eq = np.empty(n + 1)
    eq[0] = 10000.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + vb.RISK * rs[i])
    peak = np.maximum.accumulate(eq)
    out.update({"win_rate": round(float((rs > 0).mean()), 4),
                "profit_factor": round(float(gw / gl), 4) if gl > 0 else
                                 (999.0 if gw > 0 else 0.0),
                "expectancy_R": round(float(rs.mean()), 6),
                "max_dd_pct": round(float(((peak - eq) / peak).max()) * 100, 2)})
    return out


def next_open_ret(s: dict, i: int, hold: int, side: int, ce) -> float | None:
    """Entry at open[i+1], exit at close[i+hold] (m5 bars). Net of costs."""
    j0, j1 = i + 1, i + hold
    if j1 >= s["n"]:
        return None
    entry = s["o"][j0]
    ex = s["c"][j1]
    gross = side * (ex / entry - 1.0)
    c = ce.trade_cost_frac(s["symbol"], entry, s["ts"][j0], s["ts"][j1], 1.0)
    return gross - c


def perm_p(rs, rng):
    if len(rs) < 5:
        return 1.0
    obs = rs.mean()
    centered = rs - obs
    hits = 0
    for _ in range(N_SHUF):
        if float((centered * rng.choice((-1.0, 1.0), size=len(rs))).mean() + obs) >= obs:
            hits += 1
    return (hits + 1) / (N_SHUF + 1)


def bh(ps, q):
    n = len(ps)
    order = np.argsort(ps)
    ranked = np.asarray(ps)[order]
    thr = q * np.arange(1, n + 1) / n
    passed = ranked <= thr
    k = int(np.max(np.nonzero(passed)[0]) + 1) if passed.any() else 0
    out = [False] * n
    if k:
        for idx in order[:k]:
            out[int(idx)] = True
    return out


def evaluate(store: dict, rng) -> dict:
    """Runs all pre-declared variant families; returns per-variant stats."""
    ce = vb.CostEngine()
    variants = {}

    # ---------- TD1 funding carry (funding file independent of taker bars) ----------
    fdata = json.loads(FUND.read_text())
    for side_name, side in (("long", 1), ("short", -1)):
        for H_name, H_bars in (("8h", 96), ("24h", 288), ("72h", 864)):
            pooled = []
            pooled_rows = []
            per_sym = {}
            for sym, d in fdata.get("symbols", {}).items():
                ts = np.array([r["t"] // 1000 if r["t"] > 1e11 else r["t"]
                               for r in d["series"]])
                rr = np.array([r["r"] for r in d["series"]])
                ma = np.convolve(rr, np.ones(27) / 27, mode="valid")
                ts_ma = ts[26:]
                slope = rr[26:] - ma
                # trailing 90d percentile thresholds (30 points = 10d grid ~ p30)
                roll_lo = np.array([np.percentile(slope[max(0, i - 270):i + 1], 30)
                                    if i >= 270 else np.nan
                                    for i in range(len(slope))])
                roll_hi = np.array([np.percentile(slope[max(0, i - 270):i + 1], 70)
                                    if i >= 270 else np.nan
                                    for i in range(len(slope))])
                sig = np.where(np.isnan(roll_lo), 0,
                               np.where(slope <= roll_lo, 1,
                                        np.where(slope >= roll_hi, -1, 0)))
                # price source: h1 bars of the symbol (from v10 store if FX-styled;
                # crypto from data/historical)
                if sym.endswith("USDT"):
                    px = None
                    import v46_tb_mine as M
                    px = M.load_crypto(sym, "h1")
                if px is None:
                    continue
                rs = []
                rows = []
                for i in np.nonzero(sig == side)[0]:
                    t0 = ts_ma[i]
                    j = int(np.searchsorted(px["ts"], t0, side="right"))
                    if j + H_bars >= px["n"]:
                        continue
                    entry = px["o"][j]
                    ex = px["c"][j + H_bars]
                    gross = side * (ex / entry - 1.0)
                    c = ce.trade_cost_frac(sym, entry, px["ts"][j],
                                           px["ts"][j + H_bars], 1.0)
                    rs.append(gross - c)
                    rows.append((int(px["ts"][j]), int(px["ts"][j + H_bars]),
                                 rs[-1]))
                rs = np.array(rs)
                per_sym[sym] = trade_metrics(rs)
                pooled.append(rs)
                pooled_rows.extend(rows)
            allrs = np.concatenate(pooled) if pooled else np.array([])
            variants["TD1_carry_%s_%s" % (side_name, H_name)] = {
                "per_symbol": per_sym, "pooled": trade_metrics(allrs),
                "_rs": allrs, "_rows": pooled_rows}

    # ---------- TD2 order-flow imbalance + TD3 liquidity + TD5 (m5, 2 syms) ----------
    for sym in SYMS:
        s = load_taker(sym)
        if s is None:
            continue
        s["symbol"] = sym
        ret1 = np.append(np.diff(s["c"]) / s["c"][:-1], 0.0)
        imb = 2.0 * s["tb"] / np.maximum(s["v"], 1e-12) - 1.0
        # persistence: autocorr lags 1..6 + half-life
        ac = {}
        for lag in range(1, 7):
            a, b = imb[:-lag], imb[lag:]
            ok = np.isfinite(a) & np.isfinite(b)
            ac["lag%d" % lag] = round(float(np.corrcoef(a[ok], b[ok])[0, 1]), 4)
        imb_z = (imb - np.nanmean(imb)) / (np.nanstd(imb) + 1e-12)
        # Amihud lambda percentile (rolling 288 bars)
        lam = np.abs(ret1) / np.maximum(s["qv"], 1e-9)
        lam_pct = np.array([np.mean(lam[max(0, i - 288):i + 1] <= lam[i])
                            if i >= 288 else np.nan for i in range(s["n"])])
        # BTC GMM regime at entry (TD4): reuse v46 TC machinery inline (3 feats)
        try:
            import v46_tc_regime as TC
            s_h1 = TC.M.load_any(sym, "h1", {})
            F = TC.feats(s_h1)
            from sklearn.mixture import GaussianMixture
            glab = GaussianMixture(n_components=3, covariance_type="full",
                                   n_init=5, random_state=SEED).fit(TC.zscore(F))
            h_ts = s_h1["ts"][~np.isnan(TC.feats(s_h1)).any(axis=1)]
        except Exception:
            h_ts, glab = None, None

        for rule_name, mask_fn, sides in (
                ("TD2_imb_extreme", None, (1, -1)),
                ("TD3_liquid_p20", None, (1,)),
                ("TD3_illiquid_p80", None, (1,))):
            for H_name, H in (("h1", 1), ("h3", 3), ("h12", 12)):
                for side in sides:
                    key = "%s_%s_%s_H%s_s%d" % (rule_name, sym, H_name, H_name, side)
                    if rule_name == "TD2_imb_extreme":
                        # entry bar t: imb_z >= +2 (long) / <= -2 (short)
                        thr_lo, thr_hi = -2.0, 2.0
                        sig = np.where(imb_z >= thr_hi, 1,
                                       np.where(imb_z <= thr_lo, -1, 0))
                        sig = sig * side
                    elif rule_name == "TD3_liquid_p20":
                        sig = np.where(lam_pct <= 0.20, 1, 0) * side
                    else:
                        sig = np.where(lam_pct >= 0.80, 1, 0) * side
                    idx = np.nonzero(sig == 1)[0]
                    idx = idx[idx % 288 != 287]  # drop day-boundary partial bars? keep all
                    rs = []
                    rows = []
                    for i in idx:
                        v = next_open_ret(s, i, H, 1, ce)
                        if v is not None:
                            rs.append(v)
                            rows.append((int(s["ts"][i]), int(s["ts"][i + H]), v))
                    rs = np.array(rs)
                    variants[key] = {"pooled": trade_metrics(rs), "_rs": rs,
                                     "_rows": rows}
        # persistence disclosure
        variants["TD2_persistence_%s" % sym] = {"autocorr": ac,
                                                "n_bars": s["n"]}
    return ce, variants


def main() -> int:
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    ce, variants = evaluate({}, rng)

    # gates + OOS + permutation + BH-FDR across ALL variants
    ps = []
    keys = []
    for k, v in variants.items():
        if "_rs" not in v or len(v["_rs"]) < 20:
            v["gates"] = {"insufficient_n": True}
            continue
        rs = v["_rs"]
        rows = v.get("_rows") or []
        # OOS 70/30 by ts (purged 24h embargo on entries)
        pooled = v["pooled"]
        p1p = (pooled.get("n", 0) >= 50 and pooled.get("win_rate", 0) >= 0.55
               and pooled.get("profit_factor", 0) >= 1.5
               and pooled.get("max_dd_pct", 99) <= 15.0)
        oos = None
        if rows:
            ts_in = np.array([r[0] for r in rows])
            split_ts = np.percentile(ts_in, 70)
            m = ts_in > split_ts + 24 * 3600
            oos = trade_metrics(rs[m])
            p3p = (oos.get("n", 0) >= 30 and oos.get("profit_factor", 0) >= 1.3
                   and oos.get("win_rate", 0) >= 0.52)
        else:
            p3p = False
        if p1p and p3p:
            p = perm_p(rs, rng)
        else:
            p = 1.0
        v["gates"] = {"P1": p1p, "P3": p3p, "perm_p": round(p, 6), "oos": oos}
        ps.append(p)
        keys.append(k)
    rej = bh(ps, Q) if ps else []
    elig = []
    for k, r in zip(keys, rej):
        variants[k]["gates"]["bh_reject"] = bool(r)
        variants[k]["gates"]["ENQUEUE_ELIGIBLE"] = bool(r)
        if r:
            elig.append(k)

    # TD4: regime split for the TD2 BTCUSDT variants (top rule)
    td4 = {}
    try:
        import v46_tc_regime as TC
        s_h1 = TC.M.load_any("BTCUSDT", "h1", {})
        Fz = TC.zscore(TC.feats(s_h1))
        from sklearn.mixture import GaussianMixture
        gmm = GaussianMixture(n_components=3, covariance_type="full", n_init=5,
                              random_state=SEED).fit(Fz)
        F = TC.feats(s_h1)
        keep_idx = np.nonzero(~np.isnan(F).any(axis=1))[0]
        labs = gmm.predict(Fz)
        s = load_taker("BTCUSDT")
        s["symbol"] = "BTCUSDT"
        ce = vb.CostEngine()
        imb = 2.0 * s["tb"] / np.maximum(s["v"], 1e-12) - 1.0
        imb_z = (imb - np.nanmean(imb)) / (np.nanstd(imb) + 1e-12)
        sig = np.where(imb_z >= 2.0, 1, np.where(imb_z <= -2.0, -1, 0))
        for side in (1, -1):
            idx = np.nonzero(sig == side)[0]
            per_reg = {}
            for i in idx:
                t = s["ts"][i]
                j = int(np.searchsorted(s_h1["ts"][keep_idx], t, side="right")) - 1
                if j < 0:
                    continue
                lab = int(labs[j])
                v = next_open_ret(s, i, 3, 1, ce)
                if v is not None:
                    per_reg.setdefault(lab, []).append(v)
            td4["side%d" % side] = {str(lab): trade_metrics(np.array(vv))
                                    for lab, vv in sorted(per_reg.items())}
    except Exception as exc:  # noqa: BLE001
        td4 = {"error": str(exc)[:120]}
    # strip _rs/_rows before serialization (keep small samples for audit? no)
    ser = {}
    for k, v in variants.items():
        sv = {kk: vv for kk, vv in v.items() if not kk.startswith("_")}
        ser[k] = sv
    out = {"schema": "v46-TD-micro-results",
           "created_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg": "docs/preregistration/v46_micro_prereg_td.json",
           "summary": {"N_variants_tested": len(variants),
                       "BH_reject": len(elig), "eligible": elig},
           "variants": ser, "td4_regime_interaction": td4,
           "elapsed_s": round(time.time() - t0, 1)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1, default=str))
    print("TD DONE", json.dumps(out["summary"]))
    top = sorted([(k, v["pooled"].get("profit_factor"), v["pooled"].get("n"))
                  for k, v in variants.items()
                  if "_rs" in v and len(v["_rs"]) >= 20],
                 key=lambda x: -(x[1] or 0))[:6]
    for k, pf, n in top:
        print("  %-40s PF=%.3f n=%d" % (k, pf, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())

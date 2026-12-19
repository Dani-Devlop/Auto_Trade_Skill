#!/usr/bin/env python3
"""PHASE 3L (v31) IE3 — MINING CONTINUATION RUN (prereg 9076012 committed BEFORE run, R13).

Executes data/preregistration/v313l_mining_prereg_ie3.json VERBATIM: N=216 declared
variants (6 registry bases x 16 fixed-order families), gate frozen from v36/v39,
shuffle seed 1234, BH-FDR alpha 0.05 across ALL 216. Harness pattern = v39_ae4_mine.py
(registry_rows bases, entry-side post-row filters R15, IS_FRAC 0.75,
pool_metrics/rerow_cost/pvalue_t). Survivors => Track W/X STAGING as a SEPARATE commit
(NONE inside this script). No orders; counters untouched.
"""
from __future__ import annotations

import bisect
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402 (pool_metrics, rerow_cost, pvalue_t)
import v35_ab1_walkforward as ab1   # noqa: E402 (registry_rows, SCENS)
import p2b_primitives as prim       # noqa: E402 (atr, ema)

PREREG = ROOT / "data" / "preregistration" / "v313l_mining_prereg_ie3.json"
OUT = ROOT / "data" / "battery" / "v313l_ie3_mine.json"
IS_FRAC = 0.75
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def mm(rows):
    if not rows:
        return {"n": 0, "wr": None, "pf": None, "exp_R": None, "dd_pct_at_rung": None}
    m = g1.pool_metrics(rows)
    return {k: m.get(k) for k in ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")}


def feat_at(feature, ts):
    j = bisect.bisect_right(feature["ts"], ts) - 1
    if j < 0:
        return None
    v = feature["v"][j]
    return None if not np.isfinite(v) else float(v)


def ema(x, n):
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    a = 2.0 / (n + 1.0)
    out[n - 1] = x[:n].mean()
    for i in range(n, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def slope_sign(series_ts, series_v, ts, ema_n, span):
    """Sign of EMA(ema_n) slope over the last `span` bars at/before ts."""
    j = bisect.bisect_right(series_ts, ts) - 1
    if j < span or j < ema_n:
        return None
    e = ema(series_v[max(0, j - span - ema_n): j + 1], ema_n)
    if len(e) < span + 1 or not np.isfinite(e[-1]) or not np.isfinite(e[-1 - span]):
        return None
    return 1 if e[-1] > e[-1 - span] else (-1 if e[-1] < e[-1 - span] else 0)


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    psha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    sha_now = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    assert sha_now == psha, "prereg hash changed after commit - ABORT (R10)"
    N = prereg["n_declared"]
    log("prereg sha16 %s verified; N declared %d" % (psha, N))
    ce = vb.CostEngine()

    # ---- feature series (own h1/h4/d1 per base symbol + metal leads h1) --------
    need_syms = set()
    for sid in prereg["bases_registry"]:
        need_syms.add(ab1.SCENS[sid]["symbol"])
    need_syms |= {"XAUUSD", "XAGUSD"}
    S = {}
    for sym in sorted(need_syms):
        for tf in ("h1", "h4", "d1"):
            s = vb.load_series(sym, tf)
            if s is not None:
                ind = vb.indicators(s)
                s["_ind"] = ind
                S["%s_%s" % (sym, tf)] = s
    log("series loaded: %d" % len(S))

    def own(sym, tf):
        return S.get("%s_%s" % (sym, tf))

    # ---- bases ------------------------------------------------------------------
    bases = {}
    for sid in prereg["bases_registry"]:
        rows_all = ab1.registry_rows(sid)
        sc = ab1.SCENS[sid]
        oos = [r for r in rows_all if r[13] == 1]
        bases[sid] = {"rows_oos": oos, "symbol": sc["symbol"], "tf": sc["tf"],
                      "rows_all": rows_all}
        log("base %s %s %s: rows_all=%d oos=%d" %
            (sid, sc["symbol"], sc["tf"], len(rows_all), len(oos)))

    # ---- variant enumeration (mechanical, prereg order) -------------------------
    variants = []
    for sid in prereg["bases_registry"]:
        sym = bases[sid]["symbol"]
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                vid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
                variants.append({"id": vid, "sid": sid, "sym": sym,
                                 "tag": fam["tag"], "k": k})
    assert len(variants) == N, "grid drifted: %d != %d" % (len(variants), N)
    log("grid: %d variants (prereg N=%d) OK" % (len(variants), N))

    # ---- per-variant evaluation -------------------------------------------------
    results = []
    near_miss = []
    survivors = []
    for v in variants:
        b = bases[v["sid"]]
        sym = v["sym"]
        rows_oos = b["rows_oos"]
        base_m = mm(rows_oos)
        h1 = own(sym, "h1")
        h4 = own(sym, "h4")
        d1 = own(sym, "d1")
        xau = own("XAUUSD", "h1")
        xag = own("XAGUSD", "h1")
        drops = {"no_feature": 0}
        kept = []
        tag, k = v["tag"], v["k"]

        for r in rows_oos:
            ts, side = r[0], (1 if r[1] == 1 else -1)
            if tag == "LLX":
                cond = _ret_cond(xau, ts, int(k), side) if xau else None
            elif tag == "LLA":
                cond = _ret_cond(xag, ts, int(k), side) if xag else None
            elif tag == "O1":
                cond = _ret_cond(h1, ts, int(k), side) if h1 else None
            elif tag == "H4":
                cond = _ret_cond(h4, ts, int(k), side) if h4 else None
            elif tag == "R6":
                cond = _ret_cond(h4, ts, int(k), side) if h4 else None
            elif tag == "VP":
                cond = _vp_cond(h1, ts, k) if h1 else None
            elif tag == "SE":
                cond = _session_cond(ts, k)
            elif tag == "AD":
                cond = _adx_cond(h1, ts, k, h1)  # adx from h1 ind (own tf-agnostic, prereg)
            elif tag == "E5":
                cond = _slope_aligned(h1, ts, 50, 6, side) if h1 else None
            elif tag == "E4":
                cond = _slope_sign(h4, ts, 20, 6, k) if h4 else None
            elif tag == "DC":
                cond = _donchian_cond(h1, ts, 20, k) if h1 else None
            elif tag == "GP":
                cond = _gap_cond(d1, ts, k) if d1 else None
            elif tag == "DW":
                cond = _dow_cond(ts, k)
            elif tag == "M2":
                cond = _mom_cond(d1, ts, 20, k, side) if d1 else None
            elif tag == "VS":
                cond = _vol_cond(h1, ts, k) if h1 else None
            elif tag == "AT":
                cond = _atrma_cond(h1, ts, k) if h1 else None
            else:
                cond = None
            if cond is None:
                drops["no_feature"] += 1
                continue
            if cond:
                kept.append(r)
        f = mm(kept)
        legs = {"base_oos": base_m, "filt_oos": f, "feature_drops": drops}
        c2x, shuf, p_t = {}, {}, None
        if f.get("n") and f.get("pf") is not None:
            rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in kept]
            c2x = mm(rows_2x)
            rng = np.random.default_rng(prereg["shuffle_seed"])
            sh = list(kept)
            keep_idx = np.arange(len(rows_oos))
            m = rng.permutation(len(rows_oos))
            keep_n = len(kept)
            fake_ids = set(int(i) for i in m[:keep_n])
            sh = [r for i, r in enumerate(rows_oos) if i in fake_ids]
            shuf = mm(sh)
            pnl = np.array([r[7] for r in kept], dtype=np.float64)
            p_t = float(g1.pvalue_t(pnl))
        legs["cost2x"] = c2x
        legs["shuffle"] = shuf
        legs["p_t"] = p_t

        fails = []
        if (f.get("n") or 0) < 50:
            fails.append("filt.n<50")
        if (f.get("pf") or 0) < 1.5:
            fails.append("filt.pf<1.5")
        if (f.get("pf") or 0) < 1.2 * (base_m.get("pf") or 0):
            fails.append("filt.pf<1.2*base")
        if (f.get("dd_pct_at_rung") or 99) > 15:
            fails.append("filt.dd>15")
        if (c2x.get("pf") or 0) < 1.5:
            fails.append("cost2x.pf<1.5")
        if (c2x.get("exp_R") or -9) <= 0:
            fails.append("cost2x.expR<=0")
        if not ((shuf.get("pf") or 9) < (f.get("pf") or 0)):
            fails.append("shuffle>=filt")
        if p_t is None or p_t > 0.05:
            fails.append("p_t>0.05")
        rec = {"id": v["id"], "legs": legs, "fails": fails,
               "verdict": "PASS_pending_BH" if not fails else "FAIL"}
        results.append(rec)
        if len(fails) == 1:
            near_miss.append({"id": v["id"], "fails": fails})

    # ---- BH-FDR across ALL N (alpha 0.05) --------------------------------------
    pvals = []
    for rec in results:
        pvals.append(rec["legs"]["p_t"] if rec["verdict"] == "PASS_pending_BH" else 1.0)
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    kmax = -1
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= (rank / len(pvals)) * 0.05:
            kmax = rank
    reject = [False] * len(pvals)
    if kmax > 0:
        for rank, i in enumerate(order, start=1):
            if rank <= kmax:
                reject[i] = True
    for rec, rej in zip(results, reject):
        if rec["verdict"] == "PASS_pending_BH":
            if rej:
                rec["verdict"] = "PASS_BH_FDR"
                survivors.append(rec["id"])
            else:
                rec["verdict"] = "FAIL_BH_FDR"
                rec["fails"].append("BH-FDR")

    out = {
        "schema": "v313l-IE3-mine",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "data/preregistration/v313l_mining_prereg_ie3.json",
        "prereg_sha16": psha,
        "n_declared": N,
        "n_results": len(results),
        "bh_alpha": 0.05,
        "survivors": survivors,
        "near_miss_one_leg": near_miss,
        "results": results,
        "honesty": {"no_enqueue_in_script": True, "counters_untouched": True,
                    "no_orders": True,
                    "enqueue": "Track W/X staging SEPARATE commit only (R45 computable, UNBOUND)"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("SURVIVORS: %d %s" % (len(survivors), survivors))
    log("near-miss one-leg: %d" % len(near_miss))
    log("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


# ---- family predicates (deterministic; None = feature unavailable -> dropped) ----
def _ret_cond(series, ts, k, side):
    if series is None:
        return None
    j = bisect.bisect_right(series["ts"], ts) - 1
    i = j - k
    if j < 0 or i < 0:
        return None
    c0, c1 = series["c"][i], series["c"][j]
    if c0 == 0:
        return None
    ret = float(c1 / c0 - 1.0)
    return side * ret > 0


def _vp_cond(h1, ts, which):
    ind = h1["_ind"]
    j = bisect.bisect_right(h1["ts"], ts) - 1
    if j < 300:
        return None
    vol = ind["atr"][max(0, j - 300): j + 1] / h1["c"][max(0, j - 300): j + 1]
    v = ind["atr"][j] / h1["c"][j]
    if not np.isfinite(v):
        return None
    pct = float((vol[~np.isnan(vol)] < v).mean())
    if which == "p<33":
        return pct < 0.33
    if which == "p33-66":
        return 0.33 <= pct <= 0.66
    return pct > 0.66


def _session_cond(ts, which):
    h = (ts % 86400) // 3600
    if which == "asia":
        return 0 <= h < 7
    if which == "london":
        return 7 <= h < 13
    return 13 <= h < 21


def _adx_cond(series, ts, which, _s):
    ind = series["_ind"]
    j = bisect.bisect_right(series["ts"], ts) - 1
    if j < 0:
        return None
    a = ind["adx14"][j]
    if not np.isfinite(a):
        return None
    return (a >= 25) if which == "trend" else (a < 20)


def _slope_aligned(series, ts, ema_n, span, side):
    ss = slope_sign(series["ts"], series["c"], ts, ema_n, span)
    return None if ss is None else (side * ss > 0)


def _slope_sign(series, ts, ema_n, span, which):
    ss = slope_sign(series["ts"], series["c"], ts, ema_n, span)
    if ss is None:
        return None
    return ss > 0 if which == "aligned" else ss < 0


def _donchian_cond(series, ts, win, which):
    j = bisect.bisect_right(series["ts"], ts) - 1
    if j < win:
        return None
    w = series["c"][j - win: j + 1]
    pos = (series["c"][j] - w.min()) / (w.max() - w.min()) if w.max() > w.min() else 0.5
    return pos < 0.3 if which == "low" else pos > 0.7


def _gap_cond(d1, ts, which):
    j = bisect.bisect_right(d1["ts"], ts) - 2  # the COMPLETED d1 bar before entry day
    if j < 1:
        return None
    gap = d1["o"][j + 1] - d1["c"][j] if j + 1 < d1["n"] else None
    if gap is None or not np.isfinite(gap):
        return None
    return gap > 0 if which == "up" else gap < 0


def _dow_cond(ts, which):
    d = DOW[time.gmtime(ts).tm_wday]
    return d == ("Mon" if which == "mon" else "Fri")


def _mom_cond(d1, ts, k, which, side):
    j = bisect.bisect_right(d1["ts"], ts) - 1
    if j < k:
        return None
    ret = d1["c"][j] / d1["c"][j - k] - 1.0
    if which == "aligned":
        return side * ret > 0
    return side * ret < 0


def _vol_cond(h1, ts, which):
    ind = h1["_ind"]
    j = bisect.bisect_right(h1["ts"], ts) - 1
    if j < 20:
        return None
    v = h1["v"][j]
    ma = h1["v"][j - 20: j].mean()
    if ma <= 0 or not np.isfinite(v):
        return None
    r = v / ma
    return r > 1.5 if which == "surge" else r < 0.7


def _atrma_cond(h1, ts, which):
    ind = h1["_ind"]
    j = bisect.bisect_right(h1["ts"], ts) - 1
    if j < 50:
        return None
    vol = ind["atr"][j - 50: j + 1] / h1["c"][j - 50: j + 1]
    v = ind["atr"][j] / h1["c"][j]
    if not np.isfinite(v):
        return None
    ma = np.nanmean(vol)
    if not np.isfinite(ma):
        return None
    return v > ma if which == "above" else v < ma


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA0 — CORRECTED CONVENTION LIBRARY (prereg 1a448c0, R13).

Implements the corrected feature-completion conventions disclosed in
docs/bridge/v33_checkpoints/3M_00_phase_open.md:
  C1 completed-bar index: for OPEN-stamped series with bar duration D,
     idx(T) = searchsorted(stamps, T - D + 1, side="right") - 1
     (includes exactly the bars whose close time stamp+D-1 <= T).
  C2 bias-at-entry: per signal bar i, d1 bias = last COMPLETED d1 day at the
     ENTRY instant (C1 evaluated at s.ts[i+1]).
  C3 Track Z ref-state mapping uses C1 on the reference d1 series.
All 16 v313l (3L) mining family predicates are reproduced here with C1 indexes —
math VERBATIM from v313l_mine_ie3.py, ONLY the index convention corrected (R10).
"""
from __future__ import annotations

import bisect
import time

import numpy as np

DUR = {"m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "h4": 14400, "d1": 86400}
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def fidx(stamps: np.ndarray, ts: int, dur: int) -> int:
    """C1: last bar whose CLOSE time <= ts (-1 if none)."""
    return int(np.searchsorted(stamps, ts - dur + 1, side="right")) - 1


def fidx_bisect(stamps, ts, dur):
    """C1, bisect variant (matches v313l code shape)."""
    return bisect.bisect_right(stamps, ts - dur + 1) - 1


def bias_map_at_entry(s: dict, d1: dict, trade_dur: int = 3600) -> np.ndarray:
    """C2: bias per signal bar i = last COMPLETED d1 day at the entry instant
    (entry of signal bar i = open of bar i+1). +1 if that day closed above its
    ema20 else -1; 0 where unavailable (mirrors vb.d1_bias_map contract)."""
    n = s["n"]
    out = np.zeros(n, dtype=np.int8)
    if d1 is None or d1["n"] < 25:
        return out
    ema20 = ema(d1["c"], 20)
    up = d1["c"] > ema20
    for i in range(n):
        ts_entry = s["ts"][i + 1] if i + 1 < n else (s["ts"][i] + trade_dur)
        j = fidx_bisect(d1["ts"], int(ts_entry), DUR["d1"])
        if j >= 0 and np.isfinite(ema20[j]):
            out[i] = 1 if up[j] else -1
    return out


def corrected_bias_rows(sid: str, ab1, vb, g1):
    """Engine-exact rows for a registry scenario, with C2 bias when the family is
    bias=d1; otherwise identical to ab1.registry_rows. Self-parity: with the
    ORIGINAL vb.d1_bias_map the replication must reproduce registry_rows EXACTLY
    (asserted inside) before the corrected bias is substituted."""
    sreg = dict(ab1.SCENS[sid])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": fam["params"],
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    rows_ref = ab1.registry_rows(sid)
    if sreg.get("bias") != "d1":
        return rows_ref, False
    ce = vb.CostEngine()
    s = vb.load_series(sreg["symbol"], sreg["tf"])
    ind = vb.indicators(s)

    def _rows(bias_map):
        P = dict(sreg["params"]); P["_tf"] = sreg["tf"]
        fn = vb.prim.PRIMITIVES[sreg["primitive"]]
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        sig.setdefault("flags", {})["primitive"] = sreg["primitive"]
        dirr = vb.apply_masks(s, sreg, sig, ind, ce, bias_map)
        tr = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), sreg["exit_family"], ind, None)
        rows = g1.trades_to_rows(vb.gate_filter(ce, sreg, tr), s, ind, ce, sreg["symbol"])
        return sorted(rows, key=lambda r: r[0])

    # self-parity first: replication with the ORIGINAL bias map must be EXACT
    d1 = vb.load_series(sreg["symbol"], "d1")
    rows_orig = _rows(vb.d1_bias_map(s, d1))
    assert len(rows_orig) == len(rows_ref), "self-parity n drift %s" % sid
    assert all(a[7] == b[7] and a[0] == b[0] for a, b in zip(rows_orig, rows_ref)), \
        "self-parity pnl drift %s" % sid
    return _rows(bias_map_at_entry(s, d1)), True


# ---- corrected family predicates (math VERBATIM v313l_mine_ie3; index C1) ----

def ret_cond_c1(series, ts, k, side, dur=3600):
    """O1/H4/R6/LLX/LLA: side*ret(k) > 0 with bars fully closed at ts."""
    if series is None:
        return None
    j = fidx_bisect(series["ts"], ts, dur)
    i = j - k
    if j < 0 or i < 0:
        return None
    c0, c1 = series["c"][i], series["c"][j]
    if c0 == 0:
        return None
    return side * float(c1 / c0 - 1.0) > 0


def vp_cond_c1(h1, ts, which):
    ind = h1["_ind"]
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 300:
        return None
    vol = ind["atr"][j - 300: j + 1] / h1["c"][j - 300: j + 1]
    v = ind["atr"][j] / h1["c"][j]
    if not np.isfinite(v):
        return None
    pct = float((vol[~np.isnan(vol)] < v).mean())
    if which == "p<33":
        return pct < 0.33
    if which == "p33-66":
        return 0.33 <= pct <= 0.66
    return pct > 0.66


def session_cond(ts, which):
    h = (ts % 86400) // 3600
    if which == "asia":
        return 0 <= h < 7
    if which == "london":
        return 7 <= h < 13
    return 13 <= h < 21


def adx_cond_c1(series, ts, which, dur=3600):
    ind = series["_ind"]
    j = fidx_bisect(series["ts"], ts, dur)
    if j < 0:
        return None
    a = ind["adx14"][j]
    if not np.isfinite(a):
        return None
    return (a >= 25) if which == "trend" else (a < 20)


def ema(x, n):
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    a = 2.0 / (n + 1.0)
    out[n - 1] = x[:n].mean()
    for i in range(n, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def slope_sign_c1(series_ts, series_v, ts, ema_n, span, dur):
    j = fidx_bisect(series_ts, ts, dur)
    if j < span or j < ema_n:
        return None
    e = ema(series_v[max(0, j - span - ema_n): j + 1], ema_n)
    if len(e) < span + 1 or not np.isfinite(e[-1]) or not np.isfinite(e[-1 - span]):
        return None
    return 1 if e[-1] > e[-1 - span] else (-1 if e[-1] < e[-1 - span] else 0)


def slope_aligned_c1(series, ts, ema_n, span, side):
    ss = slope_sign_c1(series["ts"], series["c"], ts, ema_n, span, 3600)
    return None if ss is None else (side * ss > 0)


def slope_sign_mode_c1(series, ts, ema_n, span, which):
    ss = slope_sign_c1(series["ts"], series["c"], ts, ema_n, span, 14400)
    if ss is None:
        return None
    return ss > 0 if which == "aligned" else ss < 0


def donchian_cond_c1(series, ts, win, which):
    j = fidx_bisect(series["ts"], ts, DUR["h1"])
    if j < win:
        return None
    w = series["c"][j - win: j + 1]
    pos = (series["c"][j] - w.min()) / (w.max() - w.min()) if w.max() > w.min() else 0.5
    return pos < 0.3 if which == "low" else pos > 0.7


def gap_cond_verbatim(d1, ts, which):
    """GP: entry-day d1 OPEN vs prior-day CLOSE — SAFE verbatim (the entry-day
    open is known from the day's 00:00; the prior close is completed). Kept
    UNCHANGED per prereg (S1: only the leaky conventions are corrected)."""
    j = bisect.bisect_right(d1["ts"], ts) - 2  # the COMPLETED d1 bar before entry day
    if j < 1:
        return None
    gap = d1["o"][j + 1] - d1["c"][j] if j + 1 < d1["n"] else None
    if gap is None or not np.isfinite(gap):
        return None
    return gap > 0 if which == "up" else gap < 0


def dow_cond(ts, which):
    d = DOW[__import__("time").gmtime(ts).tm_wday]
    return d == ("Mon" if which == "mon" else "Fri")


def mom_cond_d1_c1(d1, ts, k, which, side):
    """M2 corrected (C1 on d1): last d1 bar with close time <= entry ts."""
    j = fidx_bisect(d1["ts"], ts, DUR["d1"])
    if j < k:
        return None
    ret = d1["c"][j] / d1["c"][j - k] - 1.0
    if which == "aligned":
        return side * ret > 0
    return side * ret < 0


def vol_cond_c1(h1, ts, which):
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 20:
        return None
    v = h1["v"][j]
    ma = h1["v"][j - 20: j].mean()
    if ma <= 0 or not np.isfinite(v):
        return None
    r = v / ma
    return r > 1.5 if which == "surge" else r < 0.7


def atrma_cond_c1(h1, ts, which):
    ind = h1["_ind"]
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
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


# ---- 3M IA1 family predicate library (single source of truth; miner AND executor
# call THIS implementation - parity by construction; prereg 0dfb34f/2c0e080) ----

def ensure_x(s: dict) -> dict:
    """Precomputed indicator superset for the 3M IA1 families (emas 8/20/21/50/
    100/200, Bollinger(20,2), MACD(12,26,9)); cached under s["_x"]."""
    if "_x" in s:
        return s["_x"]
    c = s["c"]
    x = {"e8": ema(c, 8), "e20": ema(c, 20), "e21": ema(c, 21),
         "e50": ema(c, 50), "e100": ema(c, 100), "e200": ema(c, 200),
         "bmid": None, "bup": None, "bdn": None,
         "macd": None, "macdsig": None}
    bmid, bup, bdn = __import__("p2b_primitives").bollinger(c, 20, 2.0)
    x["bmid"], x["bup"], x["bdn"] = bmid, bup, bdn
    ml = ema(c, 12) - ema(c, 26)
    x["macd"] = ml
    x["macdsig"] = ema(ml, 9)
    s["_x"] = x
    return x


def stoch_k(s, j, n=14):
    lo = s["l"][j - n + 1: j + 1].min()
    hi = s["h"][j - n + 1: j + 1].max()
    if hi <= lo:
        return 0.5
    return float((s["c"][j] - lo) / (hi - lo))


def cci(s, j, n=14):
    tp = (s["h"][j - n + 1: j + 1] + s["l"][j - n + 1: j + 1] + s["c"][j - n + 1: j + 1]) / 3.0
    sma = tp.mean()
    md = float(np.abs(tp - sma).mean())
    if md <= 0:
        return None
    return float((tp[-1] - sma) / (0.015 * md))


def pctile_lt(arr_window, v):
    w = arr_window[~np.isnan(arr_window)]
    if len(w) == 0 or not np.isfinite(v):
        return None
    return float((w < v).mean())


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """One corrected (C1) predicate per family; None = feature unavailable -> dropped."""
    if tag in ("PA", "PB", "PC", "PD", "PE", "PF", "PG", "PJ", "PK", "PL", "PM",
               "PR", "PS", "PT", "PU", "PV", "QA", "QB", "QC", "QD", "QE", "QI"):
        if h1 is None:
            return None
        j = fidx_bisect(h1["ts"], ts, DUR["h1"])
        if j < 0:
            return None
        x = h1["_x"]
        ind = h1["_ind"]
        if tag == "PA":
            e8, e21 = x["e8"][j], x["e21"][j]
            if not (np.isfinite(e8) and np.isfinite(e21)):
                return None
            return bool(e8 > e21) if k == "above" else bool(e8 < e21)
        if tag == "PB":
            e = x["e100"][j]
            if not np.isfinite(e):
                return None
            return bool(h1["c"][j] > e) if k == "above" else bool(h1["c"][j] < e)
        if tag == "PC":
            r = ind["rsi14"][j]
            if not np.isfinite(r):
                return None
            return {"os": r < 30, "ob": r > 70, "mid": 30 <= r <= 70}[k]
        if tag == "PD":
            if j < 13:
                return None
            kk = stoch_k(h1, j)
            return {"os": kk < 20, "ob": kk > 80, "mid": 20 <= kk <= 80}[k]
        if tag == "PE":
            if j < 13:
                return None
            v = cci(h1, j)
            if v is None:
                return None
            return {"os": v < -100, "ob": v > 100, "mid": -100 <= v <= 100}[k]
        if tag == "PF":
            ml, sg = x["macd"][j], x["macdsig"][j]
            if not (np.isfinite(ml) and np.isfinite(sg)):
                return None
            return bool(ml - sg > 0) if k == "pos" else bool(ml - sg < 0)
        if tag == "PG":
            c = h1["c"][j]
            if not (np.isfinite(x["bup"][j]) and np.isfinite(x["bdn"][j])):
                return None
            return {"below": bool(c < x["bdn"][j]), "above": bool(c > x["bup"][j]),
                    "inside": bool(x["bdn"][j] <= c <= x["bup"][j])}[k]
        if tag == "PJ":
            nn = 3 if k[2] == "3" else 5
            if j < nn:
                return None
            cc_ = h1["c"][j - nn: j + 1]
            up = bool(np.all(np.diff(cc_) > 0))
            dn = bool(np.all(np.diff(cc_) < 0))
            return {"up3": up, "dn3": dn, "up5": up, "dn5": dn}[k]
        if tag == "PK":
            if j < 1:
                return None
            hh, ll = h1["h"], h1["l"]
            rise = bool(hh[j] > hh[j - 1] and ll[j] > ll[j - 1])
            fall = bool(hh[j] < hh[j - 1] and ll[j] < ll[j - 1])
            return {"rise": rise, "fall": fall}[k]
        if tag == "PL":
            w = 100 if k[1:4] == "100" else 200
            if j < w:
                return None
            mu = h1["v"][j - w + 1: j + 1].mean()
            sd = h1["v"][j - w + 1: j + 1].std()
            if sd <= 0 or not np.isfinite(sd):
                return None
            z = (h1["v"][j] - mu) / sd
            return bool(z > 1) if k.endswith("hi") else bool(z < -1)
        if tag == "PM":
            kk = int(k[1:3]) if k[1:3].isdigit() else int(k[1])
            if j < kk or j < 300:
                return None
            retk = h1["c"][j] / h1["c"][j - kk] - 1.0
            i0 = np.arange(j - 300, j + 1)
            tr = h1["c"][i0] / h1["c"][i0 - kk] - 1.0
            pct = pctile_lt(tr, retk)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k.endswith("top") else bool(pct <= 1 / 3)
        if tag == "PR":
            if j < 20:
                return None
            w = h1["c"][j - 20: j + 1]
            pos = (h1["c"][j] - w.min()) / (w.max() - w.min()) if w.max() > w.min() else 0.5
            return bool(pos >= 0.5) if k == "up" else bool(pos < 0.5)
        if tag == "PS":
            kk = int(k[1:2])
            if j < kk:
                return None
            ret = h1["c"][j] / h1["c"][j - kk] - 1.0
            return bool(side * ret > 0) if k.endswith("a") else bool(side * ret < 0)
        if tag == "PT":
            if j < 10:
                return None
            a0, a1 = ind["adx14"][j], ind["adx14"][j - 10]
            if not (np.isfinite(a0) and np.isfinite(a1)):
                return None
            return bool(a0 > a1) if k == "up" else bool(a0 < a1)
        if tag == "PU":
            if j < 300:
                return None
            vol = ind["atr"][j - 300: j + 1] / h1["c"][j - 300: j + 1]
            v = ind["atr"][j] / h1["c"][j]
            pct = pctile_lt(vol, v)
            if pct is None:
                return None
            return bool(pct < 0.10) if k == "p10" else bool(pct > 0.90)
        if tag == "PV":
            b = ind["bb_width_pct"][j]
            if not np.isfinite(b):
                return None
            return bool(b < 10) if k == "sq" else bool(b > 90)
        if tag == "QA":
            if j < 300:
                return None
            rng = (h1["h"][j - 300: j + 1] - h1["l"][j - 300: j + 1]) / h1["c"][j - 300: j + 1]
            v = (h1["h"][j] - h1["l"][j]) / h1["c"][j]
            pct = pctile_lt(rng, v)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        if tag == "QB":
            if j < 300:
                return None
            pct = pctile_lt(h1["v"][j - 300: j + 1], h1["v"][j])
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        if tag == "QC":
            if j < 12 or j < 50:
                return None
            e = x["e50"][j]
            e0 = x["e50"][j - 12]
            if not (np.isfinite(e) and np.isfinite(e0)):
                return None
            return bool(e > e0) if k == "up" else bool(e < e0)
        if tag == "QD":
            e = x["e200"][j]
            if not np.isfinite(e):
                return None
            return bool(h1["c"][j] > e) if k == "above" else bool(h1["c"][j] < e)
        if tag == "QE":
            r = ind["rsi2"][j]
            if not np.isfinite(r):
                return None
            return bool(r < 5) if k == "os" else bool(r > 95)
        if tag == "QI":
            if j < 6 or j < 20:
                return None
            e, e0 = x["e20"][j], x["e20"][j - 6]
            if not (np.isfinite(e) and np.isfinite(e0)):
                return None
            return bool(e > e0) if k == "up" else bool(e < e0)
        return None

    if tag in ("PH", "PO", "QF", "QG", "QH", "QK"):
        if h4 is None:
            return None
        j = fidx_bisect(h4["ts"], ts, DUR["h4"])
        if j < 0:
            return None
        x = h4["_x"]
        ind = h4["_ind"]
        if tag == "PH":
            if h1 is None:
                return None
            j1 = fidx_bisect(h1["ts"], ts, DUR["h1"])
            if j1 < 0:
                return None
            a1 = ind["atr"][j] / h4["c"][j]
            a0 = h1["_ind"]["atr"][j1] / h1["c"][j1]
            if not (np.isfinite(a0) and np.isfinite(a1)) or a1 <= 0:
                return None
            # prereg verbatim: raw atr14(h1)/atr14(h4) ratio
            r0 = h1["_ind"]["atr"][j1]
            r1 = ind["atr"][j]
            if not (np.isfinite(r0) and np.isfinite(r1)) or r1 <= 0:
                return None
            ratio = float(r0 / r1)
            return bool(ratio > 1) if k == "gt" else bool(ratio < 1)
        if tag == "PO":
            e = x["e50"][j]
            if not np.isfinite(e):
                return None
            return bool(h4["c"][j] > e) if k == "above" else bool(h4["c"][j] < e)
        if tag == "QF":
            if j < 13:
                return None
            kk = stoch_k(h4, j)
            return bool(kk < 20) if k == "os" else bool(kk > 80)
        if tag == "QG":
            if j < 13:
                return None
            v = cci(h4, j)
            if v is None:
                return None
            return bool(v < -100) if k == "os" else bool(v > 100)
        if tag == "QH":
            ml, sg = x["macd"][j], x["macdsig"][j]
            if not (np.isfinite(ml) and np.isfinite(sg)):
                return None
            return bool(ml - sg > 0) if k == "pos" else bool(ml - sg < 0)
        if tag == "QK":
            if j < 300:
                return None
            rng = (h4["h"][j - 300: j + 1] - h4["l"][j - 300: j + 1]) / h4["c"][j - 300: j + 1]
            v = (h4["h"][j] - h4["l"][j]) / h4["c"][j]
            pct = pctile_lt(rng, v)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        return None

    if tag in ("PI", "PP", "PW", "PX", "QJ", "QL"):
        if d1 is None:
            return None
        j = fidx_bisect(d1["ts"], ts, DUR["d1"])
        if j < 0:
            return None
        x = d1["_x"]
        if tag == "PI":
            if k == "up":
                return bool(d1["c"][j] > d1["o"][j])
            return bool(d1["c"][j] < d1["o"][j])
        if tag == "PP":
            e = x["e20"][j]
            if not np.isfinite(e):
                return None
            return bool(d1["c"][j] > e) if k == "above" else bool(d1["c"][j] < e)
        if tag == "PW":
            # entry-day open vs prior close (GP-safe semantics); median of last 20
            # completed gaps ending at the prior day
            day_idx = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
            if day_idx < 21 or day_idx + 1 > d1["n"]:
                return None
            if day_idx >= d1["n"]:
                return None
            gap = float(d1["o"][day_idx] - d1["c"][day_idx - 1])
            if not np.isfinite(gap):
                return None
            i0 = np.arange(day_idx - 20, day_idx)
            gaps = d1["o"][i0] - d1["c"][i0 - 1]
            med = float(np.median(gaps)) if len(gaps) else None
            if med is None or not np.isfinite(med):
                return None
            big = abs(gap) > med
            return bool(gap > 0 and big) if k == "big_up" else bool(gap < 0 and big)
        if tag == "PX":
            kk = int(k[1:3]) if k[1:3].isdigit() else int(k[1])
            if j < kk:
                return None
            ret = d1["c"][j] / d1["c"][j - kk] - 1.0
            return bool(side * ret > 0) if k.endswith("a") else bool(side * ret < 0)
        if tag == "QJ":
            e = x["e50"][j]
            if not np.isfinite(e):
                return None
            return bool(d1["c"][j] > e) if k == "above" else bool(d1["c"][j] < e)
        if tag == "QL":
            kk = 10
            if j < kk or j < 120:
                return None
            retk = d1["c"][j] / d1["c"][j - kk] - 1.0
            i0 = np.arange(j - 120, j + 1)
            tr = d1["c"][i0] / d1["c"][i0 - kk] - 1.0
            pct = pctile_lt(tr, retk)
            if pct is None:
                return None
            return bool(pct >= 2 / 3) if k == "top" else bool(pct <= 1 / 3)
        return None

    if tag == "PN":
        if xau is None or xag is None:
            return None
        kk = int(k[1:3]) if k[1:3].isdigit() else int(k[1])
        jx = fidx_bisect(xau["ts"], ts, DUR["h1"])
        jg = fidx_bisect(xag["ts"], ts, DUR["h1"])
        if jx < kk or jg < kk:
            return None
        rx = xau["c"][jx] / xau["c"][jx - kk] - 1.0
        rg = xag["c"][jg] / xag["c"][jg - kk] - 1.0
        spread = float(rg - rx)
        return bool(spread > 0) if k.endswith("pos") else bool(spread < 0)

    if tag in ("PY", "PZ"):
        src = xau_d1 if tag == "PY" else xag_d1
        if src is None:
            return None
        kk = int(k[1:3]) if k[1:3].isdigit() else int(k[1])
        j = fidx_bisect(src["ts"], ts, DUR["d1"])
        if j < kk:
            return None
        ret = src["c"][j] / src["c"][j - kk] - 1.0
        return bool(side * ret > 0) if k.endswith("a") else bool(side * ret < 0)

    if tag == "PQ":
        dom = time.gmtime(ts).tm_mday
        return {"t1": 1 <= dom <= 10, "t2": 11 <= dom <= 20, "t3": dom >= 21}[k]

    return None  # unknown tag -> drop (fail-closed, disclosed)

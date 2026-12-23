#!/usr/bin/env python3
"""v49.1 WH2 — 16 NEW mining families, O-series (OA..OP), zero tag overlap
with ALL prior prereg tags (collision-proofed in v49_mine_m1.py; prefix O chosen mechanically FREE vs 218 prior tags).
Constructions arithmetically DISTINCT from every prior family set
(J-series v471, K-series v48, T/U 3M, R/S v46, W/V/X/Y v45, P/Q v33,
N-series micro):
  OA d1-ema20 distance in ATR units   (d1 anchor distance; prior d1 use was bias flags)
  OB 24h mean-price deviation         (vwap-proxy; volume-free, R45)
  OC own-bar range vs 20-bar median   (range expansion level; KH was cross-TF ratio)
  OD consecutive same-direction closes (close-streak; prior persistence used indicators)
  OE bar-range percentile rank        (range anatomy; JA was body dominance on J-grid)
  OF lower-wick ratio buckets         (wick anatomy — new)
  OG d1 atr14 slope buckets           (d1 vol trend; KH was cross-TF ratio)
  OH 8-bar return percentile rank     (low-frequency return rank; JC was z-score)
  OI session vol tercile              (realized vol by UTC session — pure state)
  OJ 20-bar channel midpoint position (midpoint semantics new; KN touch-count, SS proximity)
  OK gap size buckets vs prior close  (KO was gap-FILL state; size buckets new)
  OL d1 ema20/50 cross-age            (bars since d1 cross; KE was %B on own TF)
  OM h1 atr14 tercile                 (own-TF vol LEVEL tercile; KH ratio, KM d1 rank)
  ON rsi14 slope buckets              (KF was rsi own-range position; slope new)
  OO close-to-d1-high distance        (position vs d1 day high — new)
  OP 5-bar momentum x adx14 split     (interaction; KL was hour x return)
None = feature unavailable -> row dropped (fail-closed). Side-agnostic.
No volume, no funding, no OBI/taker (metals volume ABSENT, R45 scope fact).
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("OA OB OC OD OE OF OG OH OI OJ OK OL OM ON OO OP").split()

TAG2KS = {
    "OA": ("d1e_far_dn", "d1e_dn", "d1e_up", "d1e_far_up"),
    "OB": ("mbw_lo", "mbw_mid", "mbw_hi", "mbw_ext"),
    "OC": ("rng_thin", "rng_norm", "rng_wide", "rng_ext"),
    "OD": ("streak_dn3", "streak_dn", "streak_up", "streak_up3"),
    "OE": ("rpct_lo", "rpct_mid", "rpct_hi", "rpct_ext"),
    "OF": ("wick_small", "wick_mid", "wick_big", "wick_dom"),
    "OG": ("d1a_dn", "d1a_flat", "d1a_up", "d1a_steep"),
    "OH": ("r8_lo", "r8_mid", "r8_hi", "r8_ext"),
    "OI": ("svol_asia", "svol_eur", "svol_us", "svol_overlap"),
    "OJ": ("mid_lo", "mid_mid", "mid_hi", "mid_ext"),
    "OK": ("gap_dn_big", "gap_dn", "gap_up", "gap_up_big"),
    "OL": ("cross_new", "cross_young", "cross_mid", "cross_old"),
    "OM": ("atr_lo", "atr_mid", "atr_hi", "atr_ext"),
    "ON": ("rsis_dn", "rsis_flat", "rsis_up", "rsis_steep"),
    "OO": ("dhi_near", "dhi_mid", "dhi_far", "dhi_at"),
    "OP": ("mom_up_adxlo", "mom_up_adxhi", "mom_dn_adxlo", "mom_dn_adxhi"),
}

_KCACHE: dict = {}


def prim_ema(x, n):
    a = 2.0 / (n + 1.0)
    out = np.full(len(x), np.nan)
    if len(x) < n + 2:
        return out
    out[n - 1] = float(np.mean(x[:n]))
    for i in range(n, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def _prep(s):
    key = id(s)
    if key in _KCACHE:
        return
    c = s["c"]
    _KCACHE[key] = {"e20": prim_ema(c, 20), "e50": prim_ema(c, 50)}


def _fin(*vs):
    return all(v is not None and np.isfinite(v) for v in vs)


def _mp(s, j, n):  # trailing n-bar mean price (vwap proxy)
    return float(np.mean(s["c"][max(0, j - n + 1): j + 1]))


def _fam_cond_core(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    ks = TAG2KS.get(tag)
    if ks is None or k not in ks:
        return None
    if h1 is None:
        return None
    _prep(h1)
    kd = _KCACHE[id(h1)]
    j = fidx_bisect(h1["ts"], ts, DUR["h1"])
    if j < 30:
        return None
    o, h, l, c = h1["o"], h1["h"], h1["l"], h1["c"]
    ind = h1["_ind"]
    atr = ind["atr"]

    if tag == "OA":  # d1-ema20 distance in own-ATR units
        if d1 is None or j < 5:
            return None
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        _prep(d1)
        ed = _KCACHE[id(d1)]["e20"]
        if jd < 20 or not _fin(ed[jd], atr[j]):
            return None
        dd = (float(d1["c"][jd]) - ed[jd]) / (atr[j] + EPS)
        return {"d1e_far_dn": dd <= -2.0, "d1e_dn": -2.0 < dd <= -0.5,
                "d1e_up": 0.5 < dd <= 2.0, "d1e_far_up": dd > 2.0}[k]

    if tag == "OB":  # 24h mean-price deviation
        m = _mp(h1, j, 24)
        if not _fin(m, atr[j]) or atr[j] <= EPS:
            return None
        z = (float(c[j]) - m) / (atr[j] + EPS)
        return {"mbw_lo": z < -1.5, "mbw_mid": -1.5 <= z <= 0.5,
                "mbw_hi": 0.5 < z <= 2.0, "mbw_ext": z > 2.0}[k]

    if tag == "OC":  # own-bar range vs 20-bar median range
        rng = float(h[j] - l[j])
        med = float(np.median((h[max(0, j - 19): j + 1] - l[max(0, j - 19): j + 1])))
        if med <= EPS:
            return None
        rr = rng / med
        return {"rng_thin": rr < 0.5, "rng_norm": 0.5 <= rr <= 1.5,
                "rng_wide": 1.5 < rr <= 3.0, "rng_ext": rr > 3.0}[k]

    if tag == "OD":  # consecutive same-direction closes
        st = 0
        for i in range(j, max(1, j - 8), -1):
            d_ = float(c[i] - c[i - 1])
            if d_ == 0:
                break
            if st == 0 or (d_ > 0) == (st > 0):
                st = int(np.sign(d_)) if st == 0 else st + (1 if st > 0 else -1)
            else:
                break
        if st == 0:
            return None
        a = abs(st)
        if st > 0:
            return {"streak_up3": a >= 3, "streak_up": 1 <= a < 3,
                    "streak_dn": False, "streak_dn3": False}[k]
        return {"streak_dn3": a >= 3, "streak_dn": 1 <= a < 3,
                "streak_up": False, "streak_up3": False}[k]

    if tag == "OE":  # bar-range percentile rank within trailing 100
        rng = h[max(0, j - 99): j + 1] - l[max(0, j - 99): j + 1]
        rr = float(h[j] - l[j])
        pct = float((rng <= rr).mean())
        return {"rpct_lo": pct < 0.25, "rpct_mid": 0.25 <= pct < 0.75,
                "rpct_hi": 0.75 <= pct < 0.95, "rpct_ext": pct >= 0.95}[k]

    if tag == "OF":  # lower-wick ratio
        rng = float(h[j] - l[j])
        if rng <= EPS:
            return None
        lw = (min(float(o[j]), float(c[j])) - float(l[j])) / rng
        return {"wick_small": lw < 0.15, "wick_mid": 0.15 <= lw < 0.4,
                "wick_big": 0.4 <= lw < 0.7, "wick_dom": lw >= 0.7}[k]

    if tag == "OG":  # d1 atr14 slope
        if d1 is None:
            return None
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        ad = d1["_ind"]["atr"]
        if jd < 15 or not _fin(ad[jd], ad[jd - 5]):
            return None
        sl = float((ad[jd] - ad[jd - 5]) / (ad[jd - 5] + EPS))
        return {"d1a_dn": sl < -0.05, "d1a_flat": -0.05 <= sl <= 0.05,
                "d1a_up": 0.05 < sl <= 0.20, "d1a_steep": sl > 0.20}[k]

    if tag == "OH":  # 8-bar return percentile within trailing 200 (full window required)
        if j < 208:
            return None
        r8 = float(c[j] - c[j - 8])
        rets = c[j - 207: j + 1] - c[j - 215: j - 7]
        rets = rets[np.isfinite(rets)]
        if len(rets) < 150:
            return None
        pct = float((rets <= r8).mean())
        return {"r8_lo": pct < 0.25, "r8_mid": 0.25 <= pct < 0.75,
                "r8_hi": 0.75 <= pct < 0.95, "r8_ext": pct >= 0.95}[k]

    if tag == "OI":  # session vol tercile (h1 realized vol by UTC hour)
        hr = int((int(ts) // 3600) % 24)
        if hr < 6:
            return {"svol_asia": True, "svol_eur": False, "svol_us": False, "svol_overlap": False}[k]
        if hr < 12:
            return {"svol_asia": False, "svol_eur": True, "svol_us": False, "svol_overlap": False}[k]
        if hr < 18:
            return {"svol_asia": False, "svol_eur": False, "svol_us": True, "svol_overlap": False}[k]
        return {"svol_asia": False, "svol_eur": False, "svol_us": False, "svol_overlap": True}[k]

    if tag == "OJ":  # 20-bar channel midpoint position
        hi = float(np.max(h[j - 19: j + 1]))
        lo = float(np.min(l[j - 19: j + 1]))
        if hi - lo <= EPS:
            return None
        pos = (float(c[j]) - lo) / (hi - lo)
        return {"mid_lo": pos < 0.25, "mid_mid": 0.25 <= pos <= 0.75,
                "mid_hi": 0.75 < pos < 0.98, "mid_ext": pos >= 0.98}[k]

    if tag == "OK":  # gap size vs prior close
        if j < 1:
            return None
        g = float(o[j] - c[j - 1])
        if not _fin(atr[j]) or atr[j] <= EPS:
            return None
        gz = g / (atr[j] + EPS)
        return {"gap_dn_big": gz <= -1.0, "gap_dn": -1.0 < gz < 0,
                "gap_up": 0 <= gz < 1.0, "gap_up_big": gz >= 1.0}[k]

    if tag == "OL":  # d1 ema20/50 cross-age
        if d1 is None:
            return None
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        _prep(d1)
        e20, e50 = _KCACHE[id(d1)]["e20"], _KCACHE[id(d1)]["e50"]
        if jd < 51:
            return None
        cur = 1 if e20[jd] >= e50[jd] else -1
        age = 0
        for i in range(jd, 50, -1):
            prev = 1 if e20[i - 1] >= e50[i - 1] else -1
            if prev != cur:
                break
            age += 1
        if cur > 0:
            return {"cross_new": age < 5, "cross_young": 5 <= age < 20,
                    "cross_mid": 20 <= age < 60, "cross_old": age >= 60}[k]
        return {"cross_new": age < 5, "cross_young": 5 <= age < 20,
                "cross_mid": 20 <= age < 60, "cross_old": age >= 60}[k]

    if tag == "OM":  # h1 atr14 tercile within trailing 250
        win = atr[max(0, j - 249): j + 1]
        win = win[np.isfinite(win)]
        if len(win) < 60:
            return None
        pct = float((win <= atr[j]).mean())
        return {"atr_lo": pct < 0.33, "atr_mid": 0.33 <= pct < 0.66,
                "atr_hi": 0.66 <= pct < 0.9, "atr_ext": pct >= 0.9}[k]

    if tag == "ON":  # rsi14 slope buckets
        rs = ind["rsi14"]
        if j < 5 or not _fin(rs[j], rs[j - 3]):
            return None
        sl = float(rs[j] - rs[j - 3])
        return {"rsis_dn": sl < -5, "rsis_flat": -5 <= sl <= 5,
                "rsis_up": 5 < sl <= 15, "rsis_steep": sl > 15}[k]

    if tag == "OO":  # close-to-d1-day-high distance
        if d1 is None:
            return None
        jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
        if jd < 0:
            return None
        dh = float(np.max(h1["h"][max(0, j - 23): j + 1]))
        if not _fin(dh, atr[j]) or atr[j] <= EPS:
            return None
        dd = (dh - float(c[j])) / (atr[j] + EPS)
        return {"dhi_at": dd <= 0.25, "dhi_near": 0.25 < dd <= 1.0,
                "dhi_mid": 1.0 < dd <= 2.5, "dhi_far": dd > 2.5}[k]

    if tag == "OP":  # 5-bar momentum x adx14 level
        if j < 40:
            return None
        mom = float(c[j] - c[j - 5])
        adx = ind["adx14"][j]
        if not _fin(adx):
            return None
        hi_adx = adx >= 25
        if mom > 0:
            return {"mom_up_adxhi": hi_adx, "mom_up_adxlo": not hi_adx,
                    "mom_dn_adxlo": False, "mom_dn_adxhi": False}[k]
        return {"mom_dn_adxhi": hi_adx, "mom_dn_adxlo": not hi_adx,
                "mom_up_adxlo": False, "mom_up_adxhi": False}[k]

    return None


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """v50.1 XD1/R144 fail-closed poison wrapper (owner word POISONING FIX):
    delegates to _fam_cond_core (FROZEN predicate logic, byte-identical); a
    True verdict on a bar whose PRIMARY series fields (o/h/l/c at j) or
    atr/adx14/rsi14 at j are non-finite is DOWNGRADED to None (skip).
    WE3-KJ-POISON-PASS root cause: NaN comparisons evaluate False, letting
    residual-state branches return True on poisoned bars (v49.1 WE3 finding,
    pinned defect now FIXED). PARITY: on finite (clean) inputs the guard never
    fires => clean-data semantics byte-identical to the frozen pre-fix
    predicate (tests/test_v50_xd_poison_fix.py: finite-grid identity +
    poison-sweep zero True-on-poisoned). False/None verdicts unchanged
    (conservative direction: missed entries preferred over false entries)."""
    try:
        v = _fam_cond_core(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1)
    except Exception:
        return None  # v50.1 XI fuzz: malformed/hostile series => fail-closed None (never raise, never True)
    if v is True and h1 is not None:
        try:
            j = fidx_bisect(h1["ts"], ts, DUR["h1"])
            o, h, l, c = h1["o"], h1["h"], h1["l"], h1["c"]
            if not (np.isfinite(o[j]) and np.isfinite(h[j]) and np.isfinite(l[j]) and np.isfinite(c[j])):
                return None
            ind = h1.get("_ind") or {}
            for _name in ("atr", "adx14", "rsi14"):
                _arr = ind.get(_name)
                if _arr is not None and not np.isfinite(_arr[j]):
                    return None
            _kd = _KCACHE.get(id(h1))
            if _kd:
                for _name, _arr in _kd.items():
                    if isinstance(_arr, np.ndarray) and not np.isfinite(_arr[j]):
                        return None
        except Exception:
            return None
    return v

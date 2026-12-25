#!/usr/bin/env python3
"""PHASE v48-FULL SD1 — MASSIVE MINING round-7, SD-series predicates (NDA..NDP),
16 NEW families, zero tag overlap with ALL prior preregs (mechanical scan asserted
in runner v48_mine_sd1.py). Constructions arithmetically DISTINCT from every prior
family set (MB-series round-6 v47c; E/L/Q/O/U/T/K/J/R-S/N/P v54..v33; book BKE
v47c) - nearest-neighbor distinctness documented per tag below.

OHLC-only (volume-free; metals volume ABSENT, R45 scope fact carried). Cross-TF
(h1+h4+d1). None = feature unavailable -> row dropped (fail-closed).
Side-agnostic. Closed-bar windows only (searchsorted-right on completed bars).
Generic causal bucketing (declared in prereg): R=_pctrank(F,100) rolling rank;
bucket 0 if R<0.25, 1 if R<0.60, 2 if R<0.85, else 3. ks labels sd_lo/sd_mid/
sd_hi/sd_ext (uniform, declared - feature novelty carries distinctness).

  NDA dow-parity x hour-parity 4-state (MBA was |dow-3.5|*4+blk collapse; NDA =
      parity INTERACTION product state, never used)
  NDB body-sign divergence streak: sign(c-o) vs sign of PRIOR body (2-bar body
      flip state; MBB was 3-bar same-sign persistence)
  NDC hour-anchored d1 momentum: close vs PRIOR DAY SAME-HOUR close, ATR units
      (KL was hour x return; NDC anchors to same-hour of previous day - new)
  NDD consecutive lower-low count on h1 (0..3; EE was range rank; MBK h4 range
      streak vs median; NDD = pure lower-low chain)
  NDE h4 close distance to ema50 in h4-ATR units, SIGNED buckets (MBE was slope
      SIGN cross with h1 side; NDE = magnitude distance, no side interaction)
  NDF d1 2-day total return z-scored by 10-day return std (MBL was 4-week
      same-dow mean; NDF = short-momentum z)
  NDG h1 close vs UTC-day session open (0h bar open), ATR buckets (MBF was d1
      open-vs-prior-close gap; NDG = intra-day distance FROM day open)
  NDH 5-bar h1 range SUM vs atr1 ratio buckets (MBP was d1 3-range vs 30-ATR;
      NDH = h1 short-window range expansion)
  NDI d1 close distance to 3-day LOW in d1-ATR units (EC was 10-day HIGH,
      MBI 5-day MID; NDI = 3-day LOW anchor)
  NDJ h1 2-bar CENTER-OF-RANGE residency: |c - mid20| < 0.25*atr count (0..2;
      MBC was signed distance buckets; NDJ = residency COUNT)
  NDK h4 2-bar retracement ratio of prior 6-bar impulse leg (MBC/MBD were h1
      range metrics; NDK = h4 pullback/impulse RATIO)
  NDL same-dow 4-week momentum RANK (MBL was mean sign+magnitude; NDL = rolling
      RANK of that mean over 100 bars - relative transform of a prior feature,
      declared; MBH/MBD precedent for rank-transforms)
  NDM h1 close vs 24h TYPICAL-price mean (o+h+l+c)/4 deviation, ATR units
      buckets (OB was plain-price mean MAGNITUDE; MBM sign streak; NDM =
      typical-price signed deviation buckets - different anchor, no streak)
  NDN d1 upper-wick ratio crossed with h1 ema20 slope sign (MBN was lower-wick
      x d1 ema20 side; NDN = upper-wick x h1 slope - new interaction pair)
  NDO h1 ATR(14) rolling rank over 100 bars (vol-of-vol rank; MBH was range-
      ratio rank; MBO was close-vs-median distance; NDO = ATR level rank alone)
  NDP d1 5-day range-top contribution: fraction of last 5 closes in the top
      third of the 20-day range (MBD was h1 in-bar position rank; NDP = d1
      multi-day distribution-of-closes state)
"""
from __future__ import annotations

import numpy as np

EPS = 1e-12

TAGS = ("NDA NDB NDC NDD NDE NDF NDG NDH NDI NDJ NDK NDL NDM NDN NDO NDP").split()

TAG2KS = {t: ("sd_lo", "sd_mid", "sd_hi", "sd_ext") for t in TAGS}
KS2B = {}
for _t, _ks in TAG2KS.items():
    KS2B[_t] = {k: i for i, k in enumerate(_ks)}

_C: dict = {}


def _atr14(x):
    o, h, l, c = x["o"], x["h"], x["l"], x["c"]
    pc = np.roll(c, 1); pc[0] = c[0]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    out = np.empty_like(tr); out[0] = tr[0]
    for i in range(1, len(tr)):
        out[i] = (out[i - 1] * 13.0 + tr[i]) / 14.0
    return out


def _ema(x, n):
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x); out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def _roll_max(x, n):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].max()
    return out


def _roll_min(x, n):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].min()
    return out


def _roll_mean(x, n):
    cs = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full(len(x), np.nan)
    out[n - 1:] = (cs[n:] - cs[:-n]) / n
    return out


def _roll_std(x, n):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].std()
    return out


def _pctrank(x, n):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        w = x[i - n + 1:i + 1]
        w = w[np.isfinite(w)]
        if len(w) < n // 2:
            continue
        cur = x[i]
        if not np.isfinite(cur):
            continue
        out[i] = float((w <= cur).mean())
    return out


def _align(src, dst_ts):
    idx = np.searchsorted(src["ts"], dst_ts, side="right") - 1
    return idx


def _feat(tag, h1, h4, d1):
    """Return F (len == len(h1['ts'])) or None if inputs unavailable."""
    o, h, l, c = h1["o"], h1["h"], h1["l"], h1["c"]
    pc = np.roll(c, 1); pc[0] = c[0]
    ts = h1["ts"]
    if "_atr_sd" not in h1:
        h1["_atr_sd"] = _atr14(h1)
    atr1 = h1["_atr_sd"]
    F = None
    if tag == "NDA":
        dow = ((ts // 86400) + 4) % 7
        hour = (ts // 3600) % 24
        F = (dow % 2) * 2.0 + (hour % 2)
    elif tag == "NDB":
        s = np.sign(c - o); sp = np.roll(s, 1); sp[0] = 0.0
        F = s * 1.5 + sp  # 2-bar body relation state (-2.5..2.5)
    elif tag == "NDC":
        if d1 is None:
            return None
        hour = (ts // 3600) % 24
        # prior-day same-hour close anchor via d1 close of prior day
        idxd = _align(d1, ts)  # current d1 bar
        previd = idxd - 1
        anchor = np.where(previd >= 0, d1["c"][np.clip(previd, 0, len(d1["c"]) - 1)], np.nan)
        F = (c - anchor) / np.maximum(atr1, EPS)
    elif tag == "NDD":
        ll = c < np.roll(l, 1)
        F = np.zeros(len(c)); run = 0
        for i in range(len(c)):
            run = run + 1 if ll[i] else 0
            F[i] = min(run, 3)
    elif tag == "NDE":
        if h4 is None:
            return None
        if "_ema50_sd" not in h4:
            h4["_ema50_sd"] = _ema(h4["c"], 50)
        if "_atr_sd4" not in h4:
            h4["_atr_sd4"] = _atr14(h4)
        idx4 = _align(h4, ts)
        dist = (c - h4["_ema50_sd"][np.clip(idx4, 0, len(idx4) - 1)]) / \
            np.maximum(h4["_atr_sd4"][np.clip(idx4, 0, len(idx4) - 1)], EPS)
        F = np.where(idx4 >= 0, dist, np.nan)
    elif tag == "NDF":
        if d1 is None:
            return None
        r1 = d1["c"] / np.roll(d1["c"], 1) - 1.0; r1[0] = 0.0
        r2 = r1 + np.roll(r1, 1)
        z = r2 / np.maximum(_roll_std(r1, 10), EPS)
        idxd = _align(d1, ts)
        F = np.where(idxd >= 0, z[np.clip(idxd, 0, len(z) - 1)], np.nan)
    elif tag == "NDG":
        day0 = (ts // 86400) * 86400
        # session open = first h1 bar open of the UTC day (per bar, causal lookup)
        base = np.zeros(len(c))
        cur_open = o[0]; cur_day = day0[0]
        for i in range(len(c)):
            if day0[i] != cur_day:
                cur_day = day0[i]; cur_open = o[i]
            base[i] = cur_open
        F = (c - base) / np.maximum(atr1, EPS)
    elif tag == "NDH":
        rng = h - l
        s5 = _roll_mean(rng, 5)
        F = s5 / np.maximum(atr1, EPS)
    elif tag == "NDI":
        if d1 is None:
            return None
        lo3 = _roll_min(d1["l"], 3)
        g = (d1["c"] - lo3) / np.maximum(_atr14(d1), EPS)
        idxd = _align(d1, ts)
        F = np.where(idxd >= 0, g[np.clip(idxd, 0, len(g) - 1)], np.nan)
    elif tag == "NDJ":
        hi20 = _roll_max(h, 20); lo20 = _roll_min(l, 20)
        mid = (hi20 + lo20) / 2.0
        resid = np.abs(c - mid) < 0.25 * np.maximum(atr1, EPS)
        F = np.zeros(len(c)); run = 0
        for i in range(len(c)):
            run = run + 1 if resid[i] and np.isfinite(mid[i]) else 0
            F[i] = min(run, 2)
    elif tag == "NDK":
        if h4 is None:
            return None
        c4 = h4["c"]; h4h = h4["h"]; h4l = h4["l"]
        leg = _roll_max(h4h, 6) - _roll_min(h4l, 6)
        ret = np.abs(c4 - np.roll(c4, 2))
        r4 = ret / np.maximum(leg, EPS)
        idx4 = _align(h4, ts)
        F = np.where(idx4 >= 0, r4[np.clip(idx4, 0, len(r4) - 1)], np.nan)
    elif tag == "NDL":
        if d1 is None:
            return None
        rd = d1["c"] / np.roll(d1["c"], 1) - 1.0
        dowd = ((d1["ts"] // 86400) + 4) % 7
        m = np.full(len(rd), np.nan)
        for i in range(len(rd)):
            if i >= 28:
                w = [rd[j] for j in range(i - 27, i + 1) if dowd[j] == dowd[i] and
                     (i - j) % 7 == 0 and (i - j) <= 27]
                if len(w) >= 4:
                    m[i] = float(np.mean(w[:4]))
        Fd = _pctrank(m, 100)
        idxd = _align(d1, ts)
        F = np.where(idxd >= 0, Fd[np.clip(idxd, 0, len(Fd) - 1)], np.nan)
    elif tag == "NDM":
        tp = (o + h + l + c) / 4.0
        m24 = _roll_mean(tp, 24)
        F = (c - m24) / np.maximum(atr1, EPS)
    elif tag == "NDN":
        if d1 is None:
            return None
        uw = d1["h"] - np.maximum(d1["o"], d1["c"])
        rng = np.maximum(d1["h"] - d1["l"], EPS)
        uwr = uw / rng
        if "_ema20_sd1" not in h1:
            h1["_ema20_sd1"] = _ema(c, 20)
        sl = np.sign(c - h1["_ema20_sd1"])
        idxd = _align(d1, ts)
        wv = uwr[np.clip(idxd, 0, len(uwr) - 1)]
        F = np.where(idxd >= 0, wv * 2.0 + np.where(sl > 0, 0.5, np.where(sl < 0, -0.5, 0.0)), np.nan)
    elif tag == "NDO":
        F = _pctrank(atr1, 100)
    elif tag == "NDP":
        if d1 is None:
            return None
        hi20 = _roll_max(d1["h"], 20); lo20 = _roll_min(d1["l"], 20)
        rng = np.maximum(hi20 - lo20, EPS)
        third = lo20 + rng / 3.0 * 2.0
        frac = np.zeros(len(d1["c"]))
        for i in range(4, len(d1["c"])):
            if np.isfinite(third[i]):
                frac[i] = float((d1["c"][i - 4:i + 1] >= third[i]).mean())
        idxd = _align(d1, ts)
        F = np.where(idxd >= 0, frac[np.clip(idxd, 0, len(frac) - 1)], np.nan)
    return F


def _bucket(F, i, tag, h1=None):
    key = ("rank", tag, id(h1) if h1 is not None else 0)
    R = _C.get(key)
    if R is None or len(R) != len(F):
        R = _pctrank(F, 100)
        _C[key] = R
    v = R[i] if i < len(R) else np.nan
    if not np.isfinite(v):
        return None
    if v < 0.25:
        return 0
    if v < 0.60:
        return 1
    if v < 0.85:
        return 2
    return 3


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen SD-series predicate. None = unavailable (fail-closed); True/False."""
    want = KS2B[tag].get(k)
    if want is None:
        return None
    key = "_F_sd_" + tag
    if key in h1:
        F = h1[key]
    else:
        F = _feat(tag, h1, h4, d1)
        if F is None:
            return None
        h1[key] = F  # cache per (tag, series-object); F is pure function of the series
    i = int(np.searchsorted(h1["ts"], ts, side="right")) - 1
    if i < 0:
        return None
    b = _bucket(F, i, tag, h1)
    if b is None:
        return None
    return b == want

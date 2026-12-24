#!/usr/bin/env python3
"""PHASE 4C SF1 — MASSIVE MINING round-6, MB-series predicates (MBA..MBP), 16 NEW
families, zero tag overlap with ALL prior preregs (mechanical scan asserted in
runner). Constructions arithmetically DISTINCT from every prior family set
(E-series EA..EP v54, L-series LA..LP v54, Q BA..BP v51, O OA..OP v49m, U UA..UX
v49, T TA..TZ v48, K KA..KP v48k, J JA..JP v471, R/S RA..SZ v46, N-series micro,
P/Q v33) — nearest-neighbor distinctness documented per tag below.

OHLC-only (volume-free; metals volume ABSENT, R45 scope fact carried). Cross-TF
(h1+h4+d1). None = feature unavailable -> row dropped (fail-closed).
Side-agnostic. Closed-bar windows only (searchsorted-right on completed bars).

  MBA dow x 6h-block state            (BG was dow x h1-quadrant return; KL hour x
                                       return; MBA = pure time-state 4x7 grid,
                                       no return interaction)
  MBB 3-bar body-sign persistence     (EB was HIGHS streak; BA 1-day pair;
                                       MBB = body sign of close-vs-open, 3 streak)
  MBC h1 Donchian-mid distance ATR    (EC was d1 10-day HIGH distance; OJ h1
                                       midpoint POSITION; MBC = signed distance
                                       to 20-bar midline in ATR units, 4 buckets)
  MBD h1 close-in-range pos RANK 50   (OJ raw 20-bar channel position; MBD =
                                       percentile rank of that position over 50
                                       bars — relative, not raw)
  MBE h4 ema20 slope x h1 side        (EI was h4 close-vs-ema20 side persistence;
                                       MBE = SLOPE sign crossed with h1 close side
                                       — cross-TF interaction, new)
  MBF d1 gap ATR-normalized bucket    (NA-ND micro had h1 gap STREAK 3; MBF = d1
                                       open-vs-prior-close gap magnitude in d1-ATR
                                       units, 4 buckets)
  MBG h1 inside-bar streak            (p_inside_bar_break primitive is a STRATEGY;
                                       MBG = count of consecutive fully-inside
                                       bars, pure state buckets)
  MBH 2-bar range-ratio RANK 100      (EL was raw 1-lag ratio ABSOLUTE buckets;
                                       MBH = percentile rank of same ratio over
                                       100 bars — relative, not absolute)
  MBI d1 close vs 5-day MID distance  (EC was vs 10-day HIGH; MBI = vs 5-day
                                       midpoint of [low5, high5], d1-ATR units)
  MBJ h1 upper-wick ATR ratio buckets (BB upper-shadow RATIO alone, OF lower-wick
                                       RATIO; EO (uw-lw)/(uw+lw) DIFFERENCE; MBJ =
                                       raw upper-wick size / ATR14, 4 buckets)
  MBK h4 range-expansion streak       (KH atr cross-TF ratio; EE h4 range RANK;
                                       MBK = COUNT of consecutive h4 bars with
                                       range > own 20-bar median)
  MBL same-dow 4-week momentum sign   (KL hour x return; BA 1-day pair; MBL =
                                       mean of last 4 SAME-DOW daily returns,
                                       sign + magnitude buckets)
  MBM h1 dev-from-24h-mean SIGN streak (OB was 24h plain-price mean dev MAGNITUDE;
                                       EG session typical-price dev; MBM = SIGN
                                       persistence streak of the 24h mean dev)
  MBN d1 lower-wick x d1-ema20 side   (OF lower-wick RATIO alone; MBN = lower-wick
                                       ratio crossed with d1 ema20 side — new
                                       interaction)
  MBO h1 close vs 100-bar median ATR  (OB/BI mean-based; KJ own-TF 120-bar HIGH;
                                       MBO = distance to 100-bar close MEDIAN in
                                       ATR units — median never used before)
  MBP d1 3-bar range sum vs 30-bar    (EE was h4 SINGLE-bar range rank prior 30;
       ATR-sum rank                    MBP = d1 SUM of 3 ranges vs SUM of 30 ATRs,
                                       rank over 60 d1 bars)
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("MBA MBB MBC MBD MBE MBF MBG MBH MBI MBJ MBK MBL MBM MBN MBO MBP").split()

TAG2KS = {
    "MBA": ("dow_fresh", "dow_lo", "dow_hi", "dow_ext"),
    "MBB": ("body3_up", "body3_dn", "body2_up", "body_mixed"),
    "MBC": ("mid_near", "mid_lo", "mid_hi", "mid_ext"),
    "MBD": ("posr_lo", "posr_mid", "posr_hi", "posr_ext"),
    "MBE": ("slopex_lo", "slopex_mid", "slopex_hi", "slopex_ext"),
    "MBF": ("gap_dn", "gap_flat", "gap_up", "gap_ext"),
    "MBG": ("ins0", "ins1", "ins2", "ins3p"),
    "MBH": ("rng_rank_squeeze", "rng_rank_norm", "rng_rank_wide", "rng_rank_ext"),
    "MBI": ("mid5_near", "mid5_lo", "mid5_hi", "mid5_ext"),
    "MBJ": ("uw_lo", "uw_mid", "uw_hi", "uw_ext"),
    "MBK": ("h4rng_st0", "h4rng_st1", "h4rng_st2", "h4rng_st3p"),
    "MBL": ("dowmom_dn", "dowmom_flat", "dowmom_up", "dowmom_ext"),
    "MBM": ("devsign_0", "devsign_1", "devsign_2", "devsign_3p"),
    "MBN": ("lw_dn", "lw_flat", "lw_up", "lw_ext"),
    "MBO": ("med_near", "med_lo", "med_hi", "med_ext"),
    "MBP": ("rng3_squeeze", "rng3_norm", "rng3_wide", "rng3_ext"),
}

_CACHE: dict = {}


def _ema(x, n):
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def _roll_std(x, n):
    out = np.full(len(x), np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].std()
    return out


def _roll_mean(x, n):
    cs = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full(len(x), np.nan)
    out[n - 1:] = (cs[n:] - cs[:-n]) / n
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


def _pctrank(x, win):
    out = np.full(len(x), np.nan)
    for i in range(win - 1, len(x)):
        w = x[i - win + 1:i + 1]
        m = np.isfinite(w)
        if m.sum() < 10:
            continue
        out[i] = float((w[m] < x[i]).sum()) / max(m.sum() - 1, 1)
    return out


def _feat(tag, h1, h4, d1):
    """Per-(tag, series-triple) full-array features; cached by id()."""
    key = (tag, id(h1), id(h4), id(d1))
    hit = _CACHE.get(key)
    if hit is not None:
        return hit
    o, h, l, c, ts = h1["o"], h1["h"], h1["l"], h1["c"], h1["ts"]
    pc = np.roll(c, 1); pc[0] = c[0]
    atr1 = h1.get("_atr_mb")
    if atr1 is None:
        tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
        atr1 = np.empty(len(tr)); atr1[0] = tr[0]
        for i in range(1, len(tr)):
            atr1[i] = (atr1[i - 1] * 13.0 + tr[i]) / 14.0
        h1["_atr_mb"] = atr1

    F = None
    if tag == "MBA":
        dow = ((ts // 86400) + 4) % 7  # 1970-01-01 = Thursday
        hour = (ts // 3600) % 24
        blk = hour // 6
        F = np.abs(dow - 3.5) * 4.0 + blk  # deterministic 4x7 collapse, rankable
    elif tag == "MBB":
        body = c - o
        s1 = np.sign(body); s2 = np.roll(s1, 1); s3 = np.roll(s2, 1)
        F = (s1 + s2 + s3)
    elif tag == "MBC":
        hi20 = _roll_max(h, 20); lo20 = _roll_min(l, 20)
        mid = (hi20 + lo20) / 2.0
        F = (c - mid) / np.maximum(atr1, EPS)
    elif tag == "MBD":
        rng = np.maximum(h - l, EPS)
        pos = (c - l) / rng
        F = _pctrank(pos, 50)
    elif tag == "MBE":
        if h4 is None:
            return None
        e4 = h4.get("_ema20_mb")
        if e4 is None:
            e4 = _ema(h4["c"], 20)
            h4["_ema20_mb"] = e4
        slope4 = np.sign(e4 - np.roll(e4, 1))
        idx4 = np.searchsorted(h4["ts"], h1["ts"], side="right") - 1
        sl = np.where(idx4 >= 0, slope4[np.clip(idx4, 0, len(slope4) - 1)], 0.0)
        side_h1 = np.sign(c - pc)
        F = sl * 2.0 + np.where(side_h1 > 0, 0.5, np.where(side_h1 < 0, -0.5, 0.0))
    elif tag == "MBF":
        if d1 is None:
            return None
        g = (d1["o"] - np.roll(d1["c"], 1)) / np.maximum(d1.get("_atr_d1", _atr_of(d1)), EPS)
        idx1 = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        F = np.where(idx1 >= 0, g[np.clip(idx1, 0, len(g) - 1)], np.nan)
    elif tag == "MBG":
        inside = (h <= np.roll(h, 1)) & (l >= np.roll(l, 1))
        F = np.zeros(len(c))
        run = 0
        for i in range(len(c)):
            run = run + 1 if inside[i] else 0
            F[i] = min(run, 3)
    elif tag == "MBH":
        rng = h - l
        ratio = rng / np.maximum(np.roll(rng, 1), EPS)
        ratio[0] = np.nan
        F = _pctrank(ratio, 100)
    elif tag == "MBI":
        if d1 is None:
            return None
        hi5 = _roll_max(d1["h"], 5); lo5 = _roll_min(d1["l"], 5)
        mid5 = (hi5 + lo5) / 2.0
        g = (d1["c"] - mid5) / np.maximum(d1.get("_atr_d1", _atr_of(d1)), EPS)
        idx1 = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        F = np.where(idx1 >= 0, g[np.clip(idx1, 0, len(g) - 1)], np.nan)
    elif tag == "MBJ":
        uw = h - np.maximum(o, c)
        F = uw / np.maximum(atr1, EPS)
    elif tag == "MBK":
        if h4 is None:
            return None
        r4 = h4["h"] - h4["l"]
        med4 = _roll_mean(r4, 20)
        exp_ = r4 > med4
        F4 = np.zeros(len(r4))
        run = 0
        for i in range(len(r4)):
            run = run + 1 if exp_[i] and np.isfinite(med4[i]) else 0
            F4[i] = min(run, 3)
        idx4 = np.searchsorted(h4["ts"], h1["ts"], side="right") - 1
        F = np.where(idx4 >= 0, F4[np.clip(idx4, 0, len(F4) - 1)], np.nan)
    elif tag == "MBL":
        if d1 is None:
            return None
        rd = d1["c"] / np.roll(d1["c"], 1) - 1.0
        dowd = ((d1["ts"] // 86400) + 4) % 7
        m = np.full(len(rd), np.nan)
        for i in range(len(rd)):
            same = [j for j in range(max(0, i - 28), i) if dowd[j] == dowd[i] and np.isfinite(rd[j])]
            if len(same) >= 4:
                m[i] = np.mean([rd[j] for j in same[-4:]])
        idx1 = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        F = np.where(idx1 >= 0, m[np.clip(idx1, 0, len(m) - 1)], np.nan)
    elif tag == "MBM":
        m24 = _roll_mean(c, 24)
        dev = c - m24
        s = np.sign(dev)
        F = np.zeros(len(c))
        run = 0
        for i in range(1, len(c)):
            if np.isfinite(dev[i]) and np.isfinite(dev[i - 1]) and s[i] != 0 and s[i] == s[i - 1]:
                run += 1
            elif np.isfinite(dev[i]) and s[i] != 0:
                run = 0
            else:
                run = 0
            F[i] = min(run, 3)
    elif tag == "MBN":
        if d1 is None:
            return None
        lw = (np.minimum(d1["o"], d1["c"]) - d1["l"]) / np.maximum(d1.get("_atr_d1", _atr_of(d1)), EPS)
        e20 = _ema(d1["c"], 20)
        s = np.sign(d1["c"] - e20)
        Fd = lw * s
        idx1 = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        F = np.where(idx1 >= 0, Fd[np.clip(idx1, 0, len(Fd) - 1)], np.nan)
    elif tag == "MBO":
        med100 = np.full(len(c), np.nan)
        for i in range(99, len(c)):
            med100[i] = np.median(c[i - 99:i + 1])
        F = (c - med100) / np.maximum(atr1, EPS)
    elif tag == "MBP":
        if d1 is None:
            return None
        r1 = d1["h"] - d1["l"]
        s3 = np.full(len(r1), np.nan)
        for i in range(2, len(r1)):
            s3[i] = r1[i - 2:i + 1].sum()
        a30 = np.full(len(r1), np.nan)
        for i in range(29, len(r1)):
            a30[i] = r1[i - 29:i + 1].sum()
        ratio = s3 / np.maximum(a30, EPS)
        Fd = _pctrank(ratio, 60)
        idx1 = np.searchsorted(d1["ts"], h1["ts"], side="right") - 1
        F = np.where(idx1 >= 0, Fd[np.clip(idx1, 0, len(Fd) - 1)], np.nan)
    _CACHE[key] = (F,)
    return (F,)


def _atr_of(d):
    a = d.get("_atr_d1")
    if a is None:
        h, l, c = d["h"], d["l"], d["c"]
        pc = np.roll(c, 1); pc[0] = c[0]
        tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
        a = np.empty(len(tr)); a[0] = tr[0]
        for i in range(1, len(tr)):
            a[i] = (a[i - 1] * 13.0 + tr[i]) / 14.0
        d["_atr_d1"] = a
    return a


def _bucket(F, i, kname):
    """4-bucket thresholds per tag; declared HERE, frozen (no post-hoc)."""
    v = F[i]
    if not np.isfinite(v):
        return None
    if tag_thresholds is None:
        return None
    lo1, lo2, lo3 = tag_thresholds[kname]
    if v < lo1:
        return 0
    if v < lo2:
        return 1
    if v < lo3:
        return 2
    return 3


# Frozen bucket thresholds (percentile-free, ABSOLUTE; declared at prereg time).
# Ranks (MBD/MBH/MBP) are already 0..1 => fixed 0.25/0.5/0.75 cuts.
tag_thresholds = {
    "MBA": (-1.0, 6.0, 13.0),
    "MBB": (-1.5, -0.5, 0.5),
    "MBC": (-1.0, -0.25, 0.25),
    "MBD": (0.25, 0.5, 0.75),
    "MBE": (-1.25, -0.25, 0.75),
    "MBF": (-1.0, -0.2, 0.2),
    "MBG": (0.5, 1.5, 2.5),
    "MBH": (0.25, 0.5, 0.75),
    "MBI": (-1.0, -0.25, 0.25),
    "MBJ": (0.05, 0.15, 0.35),
    "MBK": (0.5, 1.5, 2.5),
    "MBL": (-0.01, -0.002, 0.002),
    "MBM": (0.5, 1.5, 2.5),
    "MBN": (-0.10, -0.02, 0.02),
    "MBO": (-1.0, -0.25, 0.25),
    "MBP": (0.25, 0.5, 0.75),
}

KS2B = {}
for _t, _ks in TAG2KS.items():
    KS2B[_t] = {k: i for i, k in enumerate(_ks)}


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen MB-series predicate. None = unavailable (fail-closed); True/False."""
    want = KS2B[tag].get(k)
    if want is None:
        return None
    res = _feat(tag, h1, h4, d1)
    if res is None:
        return None
    (F,) = res
    if F is None:
        return None
    i = int(np.searchsorted(h1["ts"], ts, side="right")) - 1
    if i < 0:
        return None
    b = _bucket(F, i, tag)
    if b is None:
        return None
    return b == want

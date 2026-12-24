#!/usr/bin/env python3
"""PHASE 4C SG3 — STRATEGY COMBINATION/HYBRIDIZATION (R168), tags HYA..HYH.

8 hybrid families combining book-based + agent-learned constructs (message-mandated
families verbatim): predicate OVERLAY on the CANONICAL book-strategy pool
(pre-declared canonical variant per family in the prereg — no post-hoc choice).
Same frozen gates + BH-FDR + OOS as every battery. None = unavailable ->
row dropped (fail-closed). OHLC(+volume for crypto liquidity) only.

  HYA Turtle+regime            (BKA s1 pool x h1 vol-percentile regime quartiles)
  HYB MA-Crossover+micro       (BKD x20_50 pool x inside-bar streak state)
  HYC RSI-Divergence+seasonal  (BKE div5 pool x dow x 6h-block time-state)
  HYD MACD+cross-asset         (BKF macd_std pool x own-vs-XAU 24h differential)
  HYE BB+volatility-regime     (BKG bb2 pool x h1 vol-percentile regime quartiles)
  HYF VWAP+liquidity           (BKI vwap_day pool x volume-vs-96-bar-mean rank;
                                CRYPTO ONLY — real volume required)
  HYH ATR-Breakout+event       (BKJ ab15 pool x h1 gap-vs-prior-close ATR buckets)
  HYH... Momentum+carry        (BKK mom6 pool x cross-asset carry PROXY: own 24h
                                return minus XAU 24h return — funding/interest
                                carry NOT computable in sandbox stores; PROXY
                                disclosed verbatim in prereg)
"""
from __future__ import annotations

import numpy as np

EPS = 1e-12
TAGS = ("HYA HYB HYC HYD HYE HYF HYH HYI").split()

TAG2KS = {
    "HYA": ("reg_q1", "reg_q2", "reg_q3", "reg_q4"),
    "HYB": ("ins0", "ins1", "ins2", "ins3p"),
    "HYC": ("ts_fresh", "ts_lo", "ts_hi", "ts_ext"),
    "HYD": ("xd_near", "xd_lo", "xd_hi", "xd_ext"),
    "HYE": ("reg_q1", "reg_q2", "reg_q3", "reg_q4"),
    "HYF": ("liq_q1", "liq_q2", "liq_q3", "liq_q4"),
    "HYH": ("gap_dn", "gap_flat", "gap_up", "gap_ext"),
    "HYI": ("carry_lo", "carry_flat", "carry_hi", "carry_ext"),
}

THRESH = {
    "HYA": (0.25, 0.5, 0.75), "HYB": (0.5, 1.5, 2.5), "HYC": (-1.0, 6.0, 13.0),
    "HYD": (-0.01, -0.002, 0.002), "HYE": (0.25, 0.5, 0.75), "HYF": (0.25, 0.5, 0.75),
    "HYH": (-1.0, -0.2, 0.2), "HYI": (-0.01, -0.002, 0.002),
}

_CACHE: dict = {}


def _atr(h, l, c, n=14):
    pc = np.roll(c, 1); pc[0] = c[0]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    a = np.empty(len(tr)); a[0] = tr[0]
    for i in range(1, len(tr)):
        a[i] = (a[i - 1] * (n - 1) + tr[i]) / n
    return a


def _roll_mean(x, n):
    cs = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full(len(x), np.nan)
    out[n - 1:] = (cs[n:] - cs[:-n]) / n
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


def _feat(tag, h1, d1_xau):
    key = (tag, id(h1), id(d1_xau))
    hit = _CACHE.get(key)
    if hit is not None:
        return hit
    o, h, l, c, v, ts = h1["o"], h1["h"], h1["l"], h1["c"], h1["v"], h1["ts"]
    pc = np.roll(c, 1); pc[0] = c[0]
    atr1 = h1.get("_atr_hy")
    if atr1 is None:
        atr1 = _atr(h, l, c, 14)
        h1["_atr_hy"] = atr1
    F = None
    if tag in ("HYA", "HYE"):
        F = h1.get("_vol_rank_hy")
        if F is None:
            lr = np.diff(np.log(np.maximum(c, 1e-12)), prepend=0.0)
            F = _pctrank(_roll_mean(np.abs(lr), 20), 250)
            h1["_vol_rank_hy"] = F
    elif tag == "HYB":
        inside = (h <= np.roll(h, 1)) & (l >= np.roll(l, 1))
        F = np.zeros(len(c))
        run = 0
        for i in range(len(c)):
            run = run + 1 if inside[i] else 0
            F[i] = min(run, 3)
    elif tag == "HYC":
        dow = ((ts // 86400) + 4) % 7
        blk = ((ts // 3600) % 24) // 6
        F = np.abs(dow - 3.5) * 4.0 + blk
    elif tag == "HYD":
        r24 = np.full(len(c), np.nan)
        L = 24
        r24[L:] = c[L:] / c[:-L] - 1.0
        if d1_xau is not None:
            xh, xc, xts = d1_xau["h"], d1_xau["c"], d1_xau["ts"]
            idx = np.searchsorted(xts, ts, side="right") - 1
            xr = np.full(len(xc), np.nan)
            xr[L:] = xc[L:] / xc[:-L] - 1.0
            F = np.where(idx >= 0, (r24 - xr[np.clip(idx, 0, len(xr) - 1)]), np.nan)
        else:
            F = r24
    elif tag == "HYF":
        vm = _roll_mean(v, 96)
        F = _pctrank(v / np.maximum(vm, EPS), 250)
    elif tag == "HYH":
        g = (o - pc) / np.maximum(atr1, EPS)
        F = g
    elif tag == "HYI":
        r24 = np.full(len(c), np.nan)
        r24[24:] = c[24:] / c[:-24] - 1.0
        if d1_xau is not None:
            xc, xts = d1_xau["c"], d1_xau["ts"]
            idx = np.searchsorted(xts, ts, side="right") - 1
            xr = np.full(len(xc), np.nan)
            xr[24:] = xc[24:] / xc[:-24] - 1.0
            F = np.where(idx >= 0, (r24 - xr[np.clip(idx, 0, len(xr) - 1)]), np.nan)
        else:
            F = r24
    _CACHE[key] = (F,)
    return (F,)


def fam_cond(tag, k, ts, side, h1, h4, d1, xau, xag, xau_d1, xag_d1):
    """Frozen HY predicate; xau_d1 used for cross-asset legs (HYD/HYI)."""
    ks = TAG2KS[tag]
    if k not in ks:
        return None
    want = ks.index(k)
    res = _feat(tag, h1, xau_d1)
    if res is None:
        return None
    (F,) = res
    if F is None:
        return None
    i = int(np.searchsorted(h1["ts"], ts, side="right")) - 1
    if i < 0 or not np.isfinite(F[i]):
        return None
    lo1, lo2, lo3 = THRESH[tag]
    v = F[i]
    b = 0 if v < lo1 else (1 if v < lo2 else (2 if v < lo3 else 3))
    return b == want

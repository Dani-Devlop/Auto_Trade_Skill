#!/usr/bin/env python3
"""PHASE 2B / B3 — PRIMITIVES: vectorized indicators + 37 scenario families.

Each primitive computes, for one (symbol, tf) series, per-bar arrays:
  dir   : +1 long entry / -1 short entry / 0 none  (signal bar; fill next open
          unless stop_entry=True: fill at level with gap-through model)
  stop  : protective stop price at entry
  tp    : take-profit price (0 = no fixed TP)
  flags : dict with primitive behavior (trail, eod_exit, barrier, layers...)
Approximations of book-specific subtleties are documented per family and
carried into Learned4BookAfterBackTest.md (B5 flaw loop).
"""
from __future__ import annotations

import datetime

import numpy as np

EPS = 1e-12

# v26.1 device-compat (operational, math-identical, disclosed): the on-device
# Alpine/musl python3.8 binary numpy is 1.19.5 which predates
# numpy.lib.stride_tricks.sliding_window_view (1.20+). Prefer the native
# implementation when present; fall back to an as_strided equivalent with
# IDENTICAL 1-D semantics (shape (len-n+1, n), window i = x[i:i+n]).
# No strategy/semantics change; validated A/B against the native function.
try:  # numpy >= 1.20
    from numpy.lib.stride_tricks import sliding_window_view  # noqa: F401
except ImportError:  # numpy < 1.20 (device py3.8 musl)
    def sliding_window_view(x, n):  # type: ignore[misc]
        x = np.asarray(x)
        if x.ndim != 1 or len(x) < n:
            raise ValueError("compat sliding_window_view: need 1-D array with len >= window")
        return np.lib.stride_tricks.as_strided(
            x, shape=(len(x) - n + 1, n), strides=(x.strides[0], x.strides[0]))


# ------------------------------------------------------------ indicators ---
def ema(x: np.ndarray, n: int) -> np.ndarray:
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def ema2(x: np.ndarray, n: int) -> np.ndarray:  # faster: pandas-free loop unrolled
    return ema(x, n)


def rolling_max(x: np.ndarray, n: int, shifted: bool = True) -> np.ndarray:
    out = np.full(len(x), np.nan)
    if len(x) < n + 1:
        return out
    v = x.copy()
    if shifted:
        v[n:] = x[:-n]
        v[:n] = np.nan
    for i in range(n, len(x)):
        out[i] = np.nanmax(v[i - n + 1:i + 1])
    return out


def rolling_min(x: np.ndarray, n: int, shifted: bool = True) -> np.ndarray:
    out = np.full(len(x), np.nan)
    if len(x) < n + 1:
        return out
    v = x.copy()
    if shifted:
        v[n:] = x[:-n]
        v[:n] = np.nan
    for i in range(n, len(x)):
        out[i] = np.nanmin(v[i - n + 1:i + 1])
    return out


def roll_max_fast(x: np.ndarray, n: int) -> np.ndarray:
    """strided rolling max (shifted by 1: excludes current bar)."""
    if len(x) <= n:
        return np.full(len(x), np.nan)
    w = sliding_window_view(x, n)[:-1]          # windows ending at i-1
    out = np.full(len(x), np.nan)
    out[n:] = w.max(axis=1)
    return out


def roll_min_fast(x: np.ndarray, n: int) -> np.ndarray:
    if len(x) <= n:
        return np.full(len(x), np.nan)
    w = sliding_window_view(x, n)[:-1]
    out = np.full(len(x), np.nan)
    out[n:] = w.min(axis=1)
    return out


def rsi(close: np.ndarray, n: int) -> np.ndarray:
    d = np.diff(close, prepend=close[0])
    up = np.clip(d, 0, None)
    dn = np.clip(-d, 0, None)
    au = np.empty_like(up); ad = np.empty_like(dn)
    au[0] = up.mean() if len(up) else 0.0; ad[0] = dn.mean() if len(dn) else 0.0
    a = 1.0 / n
    for i in range(1, len(d)):
        au[i] = a * up[i] + (1 - a) * au[i - 1]
        ad[i] = a * dn[i] + (1 - a) * ad[i - 1]
    rs = au / np.maximum(ad, EPS)
    return 100.0 - 100.0 / (1.0 + rs)


def atr(h: np.ndarray, l: np.ndarray, c: np.ndarray, n: int = 14) -> np.ndarray:
    tr = np.maximum(h - l, np.maximum(np.abs(h - np.roll(c, 1)), np.abs(l - np.roll(c, 1))))
    tr[0] = h[0] - l[0]
    out = np.empty_like(tr); out[0] = tr[0]
    a = 1.0 / n
    for i in range(1, len(tr)):
        out[i] = a * tr[i] + (1 - a) * out[i - 1]
    return out


def adx(h: np.ndarray, l: np.ndarray, c: np.ndarray, n: int = 14) -> np.ndarray:
    up = np.diff(h, prepend=h[0]); dn = -np.diff(l, prepend=l[0])
    plus_dm = np.where((up > dn) & (up > 0), up, 0.0)
    minus_dm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = atr(h, l, c, n)
    a = 1.0 / n
    tr_s = np.empty_like(tr); pdm = np.empty_like(tr); mdm = np.empty_like(tr)
    tr_s[0], pdm[0], mdm[0] = tr[0], plus_dm[0], minus_dm[0]
    for i in range(1, len(tr)):
        tr_s[i] = a * tr[i] + (1 - a) * tr_s[i - 1]
        pdm[i] = a * plus_dm[i] + (1 - a) * pdm[i - 1]
        mdm[i] = a * minus_dm[i] + (1 - a) * mdm[i - 1]
    pdi = 100 * pdm / np.maximum(tr_s, EPS)
    mdi = 100 * mdm / np.maximum(tr_s, EPS)
    dx = 100 * np.abs(pdi - mdi) / np.maximum(pdi + mdi, EPS)
    out = np.empty_like(dx); out[0] = dx[0]
    for i in range(1, len(dx)):
        out[i] = a * dx[i] + (1 - a) * out[i - 1]
    return out


def bollinger(c: np.ndarray, n: int = 20, k: float = 2.0):
    w = sliding_window_view(c, n)
    mid = np.full(len(c), np.nan); sd = np.full(len(c), np.nan)
    mid[n - 1:] = w.mean(axis=1)
    sd[n - 1:] = w.std(axis=1)
    return mid, mid + k * sd, mid - k * sd


def stoch(h: np.ndarray, l: np.ndarray, c: np.ndarray, n: int = 14):
    hh = roll_max_fast(h, n + 1)
    ll = roll_min_fast(l, n + 1)
    k = 100 * (c - ll) / np.maximum(hh - ll, EPS)
    d = np.full(len(c), np.nan)
    d[3:] = (k[2:-1] + k[1:-2] + k[:-3]) / 3.0
    return k, d


def kama(c: np.ndarray, n: int = 10, fast: int = 2, slow: int = 30) -> np.ndarray:
    change = np.abs(c - np.roll(c, n))
    change[:n] = np.nan
    vol = np.full(len(c), np.nan)
    d = np.abs(np.diff(c, prepend=c[0]))
    if len(c) > n:
        vol[n:] = sliding_window_view(d, n)[:-1].sum(axis=1)
    er = np.nan_to_num(change / np.maximum(vol, EPS))
    sc = (er * (2.0 / (fast + 1) - 2.0 / (slow + 1)) + 2.0 / (slow + 1)) ** 2
    out = np.empty_like(c); out[0] = c[0]
    for i in range(1, len(c)):
        out[i] = out[i - 1] + (sc[i] if not np.isnan(sc[i]) else 0.0) * (c[i] - out[i - 1])
    return out


def realized_vol(c: np.ndarray, n: int) -> np.ndarray:
    r = np.diff(np.log(np.maximum(c, EPS)), prepend=0.0)
    r[0] = 0.0
    out = np.full(len(c), np.nan)
    if len(c) > n:
        w = sliding_window_view(r, n)[:-1]      # windows ending at i-1 -> len(c)-n
        out[n:] = w.std(axis=1) * np.sqrt(n)
    return out


def pct_rank(x: np.ndarray, window: int) -> np.ndarray:
    out = np.full(len(x), np.nan)
    for i in range(window, len(x)):
        w = x[i - window:i]
        w = w[~np.isnan(w)]
        out[i] = (w < x[i]).mean() if len(w) else np.nan
    return out


def swing_high(h: np.ndarray, n: int) -> np.ndarray:
    return roll_max_fast(h, n)


def swing_low(l: np.ndarray, n: int) -> np.ndarray:
    return roll_min_fast(l, n)


# ------------------------------------------------------------ helpers ---
def body(o, c):
    return np.abs(c - o)


def rng_(h, l):
    return np.maximum(h - l, EPS)


def trend_dir(c, e):
    return np.where(c > e, 1, -1)


def _nanmax(a):
    return np.nanmax(a) if np.any(~np.isnan(a)) else 0.0


# ============================================================ primitives ===
# Each returns dict(dir=, stop=, tp=, flags={}) — arrays over the series.

def p_second_entry(o, h, l, c, v, ts, P, ind):
    e = ind["ema_%d" % P["trend_ema"]] if "ema_%d" % P["trend_ema"] in ind else ind["ema20"]
    a = ind["atr"]
    n = len(c)
    dir = np.zeros(n)
    stop = np.zeros(n)
    tp = np.zeros(n)
    prev_hi = roll_max_fast(h, 3)
    prev_lo = roll_min_fast(l, 3)
    attempts = int(P["attempts"])
    up = (c > e)
    dn = (c < e)
    # pullback recently touched EMA
    touched_up = np.zeros(n, bool); touched_dn = np.zeros(n, bool)
    for k in range(1, 6):
        touched_up[5:] |= (l[5 - k:len(l) - k] <= e[5:]) if len(l) > 6 else False
        touched_dn[5:] |= (h[5 - k:len(h) - k] >= e[5:]) if len(h) > 6 else False
    consec_up = np.zeros(n); consec_dn = np.zeros(n)
    hi_run = np.maximum.accumulate(h)
    lo_run = np.minimum.accumulate(l)
    for i in range(1, n):
        consec_up[i] = consec_up[i - 1] + 1 if c[i] > prev_hi[i] else 0
        consec_dn[i] = consec_dn[i - 1] + 1 if c[i] < prev_lo[i] else 0
        if up[i] and touched_up[i] and consec_up[i] >= attempts:
            dir[i] = 1
            stop[i] = min(np.min(l[max(0, i - attempts):i + 1]) - 0.1 * a[i], e[i])
            tp[i] = 0
        elif dn[i] and touched_dn[i] and consec_dn[i] >= attempts:
            dir[i] = -1
            stop[i] = max(np.max(h[max(0, i - attempts):i + 1]) + 0.1 * a[i], e[i])
            tp[i] = 0
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_pullback_ma(o, h, l, c, v, ts, P, ind):
    e = ind["ema20"]; a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    k_atr = P.get("pullback_atr", 1.0)
    up = c > e
    touch = (l <= e + k_atr * a) & (h >= e - k_atr * a)
    resume_up = (c > o) & (c > e)
    resume_dn = (c < o) & (c < e)
    sig_up = np.zeros(n, bool); sig_dn = np.zeros(n, bool)
    sig_up[1:] = up[1:] & touch[:-1] & resume_up[1:]
    sig_dn[1:] = (~up)[1:] & touch[:-1] & resume_dn[1:]
    if P.get("flip"):
        flip = np.sign(c - e) != np.sign(np.roll(c - e, 1))
        sig_up |= flip & (c > e); sig_dn |= flip & (c < e)
    dir[sig_up] = 1; dir[sig_dn] = -1
    stop[sig_up] = l[sig_up] - 0.1 * a[sig_up]
    stop[sig_dn] = h[sig_dn] + 0.1 * a[sig_dn]
    tp[:] = 0
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_ma_gap_test(o, h, l, c, v, ts, P, ind):
    e = ind["ema20"]; a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    gap = P.get("gap_atr", 0.5)
    ext_up = c > e + gap * a
    ext_dn = c < e - gap * a
    touch_up = (np.abs(l - e) <= 0.15 * a) & (c > e)
    touch_dn = (np.abs(h - e) <= 0.15 * a) & (c < e)
    sig_up = np.zeros(n, bool); sig_dn = np.zeros(n, bool)
    # extension then later touch within 40 bars
    for lag in (0,):
        pass
    ext_up_40 = ext_up.copy(); ext_dn_40 = ext_dn.copy()
    for k in range(1, 41):
        ext_up_40[k:] |= ext_up[:-k]
        ext_dn_40[k:] |= ext_dn[:-k]
    sig_up = touch_up & ext_up_40
    sig_dn = touch_dn & ext_dn_40
    dir[sig_up] = 1; dir[sig_dn] = -1
    stop[sig_up] = l[sig_up] - 0.2 * a[sig_up]
    stop[sig_dn] = h[sig_dn] + 0.2 * a[sig_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_breakout_pullback(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    nb = int(P.get("n_break", 20)); rb = int(P.get("retest_bars", 12))
    hi = roll_max_fast(h, nb); lo = roll_min_fast(l, nb)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    state = 0  # 0 flat-wait, 1 long-wait-retest, -1 short-wait-retest
    wait = 0
    level = 0.0
    for i in range(1, n):
        if state == 0:
            if not np.isnan(hi[i]) and c[i] > hi[i]:
                state, wait, level = 1, rb, hi[i]
            elif not np.isnan(lo[i]) and c[i] < lo[i]:
                state, wait, level = -1, rb, lo[i]
        elif state == 1:
            wait -= 1
            if c[i] < level - 0.3 * a[i] or wait <= 0:
                state = 0
            elif c[i] >= level - 0.2 * a[i] and c[i] > level:
                dir[i], stop[i], tp[i] = 1, level - 0.8 * a[i], 0
                state = 0
        elif state == -1:
            wait -= 1
            if c[i] > level + 0.3 * a[i] or wait <= 0:
                state = 0
            elif c[i] <= level + 0.2 * a[i] and c[i] < level:
                dir[i], stop[i], tp[i] = -1, level + 0.8 * a[i], 0
                state = 0
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_breakout_donchian(o, h, l, c, v, ts, P, ind):
    nb = int(P.get("n_break", 20)); n = len(c)
    hi = roll_max_fast(h, nb); lo = roll_min_fast(l, nb)
    e50 = ind.get("ema50", ind["ema20"])
    a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    if P.get("momentum_confirm"):
        mom = c > np.roll(c, nb)
    else:
        mom = np.ones(n, bool)
    trend_ok_l = (c > e50) if P.get("trend_ema", 50) else np.ones(n, bool)
    trend_ok_s = (c < e50) if P.get("trend_ema", 50) else np.ones(n, bool)
    sig_l = (c > hi) & trend_ok_l & mom
    sig_s = (c < lo) & trend_ok_s & mom
    dir[sig_l] = 1; dir[sig_s] = -1
    stop[sig_l] = lo[sig_l]; stop[sig_s] = hi[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_impulse_pullback(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    k = int(P.get("impulse_bars", 5)); mult = P.get("impulse_atr", 2.0)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    leg_up = (c - np.roll(c, k)) >= mult * a
    leg_dn = (c - np.roll(c, k)) <= -mult * a
    pull_up = (c[1:] < o[1:])  # red bar
    resume = c > o
    for i in range(1, n - 1):
        if leg_up[i] and pull_up[i] and resume[i + 1]:
            dir[i + 1] = 1
            stop[i + 1] = np.min(l[max(0, i - k):i + 2]) - 0.2 * a[i]
        elif leg_dn[i] and (c[i] > o[i]) and (c[i + 1] < o[i + 1]):
            dir[i + 1] = -1
            stop[i + 1] = np.max(h[max(0, i - k):i + 2]) + 0.2 * a[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_spike_channel(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    spike = (h - l) >= P.get("spike_atr", 2.0) * a
    chan_low = roll_min_fast(l, 5)
    for i in range(3, n):
        if spike[i - 3:i].any() and c[i] > o[i] and l[i] <= chan_low[i] + 0.2 * a[i]:
            dir[i] = 1
            stop[i] = chan_low[i] - 0.2 * a[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_wedge_reversal(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    for i in range(6, n):
        # three descending highs then close above last push bar high -> long
        if h[i - 3] > h[i - 2] > h[i - 1] and l[i - 3] > l[i - 2] > l[i - 1] \
                and c[i] > h[i - 1]:
            dir[i] = 1; stop[i] = l[i - 1] - 0.1 * a[i]
        elif h[i - 3] < h[i - 2] < h[i - 1] and l[i - 3] < l[i - 2] < l[i - 1] \
                and c[i] < l[i - 1]:
            dir[i] = -1; stop[i] = h[i - 1] + 0.1 * a[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_climax_fade(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    bn = int(P.get("bars_n", 4)); mult = P.get("atr_mult", 1.8); locus = P.get("close_locus", 0.25)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    r = rng_(h, l)
    up_run = np.ones(n, bool); dn_run = np.ones(n, bool)
    for k in range(1, bn + 1):
        up_run[k:] &= (c[k:] > o[k:]) & (c[k:] > np.roll(c, k)[k:])
        dn_run[k:] &= (c[k:] < o[k:]) & (c[k:] < np.roll(c, k)[k:])
    travel_up = c - np.roll(c, bn)
    travel_dn = np.roll(c, bn) - c
    clim_up = up_run & (travel_up >= mult * a) & ((h - c) <= locus * r)
    clim_dn = dn_run & (travel_dn >= mult * a) & ((c - l) <= locus * r)
    if P.get("gap"):
        clim_up &= o > np.roll(h, 1)
        clim_dn &= o < np.roll(l, 1)
    dir[clim_up] = -1; stop[clim_up] = h[clim_up] + 0.1 * a[clim_up]
    dir[clim_dn] = 1; stop[clim_dn] = l[clim_dn] - 0.1 * a[clim_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_range_fade(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    nr = int(P.get("range_n", 20)); edge = P.get("edge_atr", 0.5)
    hi = roll_max_fast(h, nr); lo = roll_min_fast(l, nr)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    rej_up = (h >= hi - edge * a) & (c < h - 0.5 * r_factor(h, l)) & (c > o)
    rej_dn = (l <= lo + edge * a) & (c > l + 0.5 * r_factor(h, l)) & (c < o)
    dir[rej_up] = -1; stop[rej_up] = hi[rej_up] + 0.1 * a[rej_up]; tp[rej_up] = lo[rej_up]
    dir[rej_dn] = 1; stop[rej_dn] = lo[rej_dn] - 0.1 * a[rej_dn]; tp[rej_dn] = hi[rej_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def r_factor(h, l):
    return rng_(h, l)


def p_failure_fade(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    nr = int(P.get("range_n", 20))
    hi = roll_max_fast(h, nr); lo = roll_min_fast(l, nr)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    broke_up = c > hi
    broke_dn = c < lo
    for i in range(2, n):
        if broke_up[i - 1] and c[i] < hi[i - 1] and c[i] < o[i]:
            dir[i] = -1; stop[i] = h[i - 1] + 0.1 * a[i]; tp[i] = 0
        elif broke_dn[i - 1] and c[i] > lo[i - 1] and c[i] > o[i]:
            dir[i] = 1; stop[i] = l[i - 1] - 0.1 * a[i]; tp[i] = 0
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_sweep_reclaim(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    ns = int(P.get("swing_n", 10)); buf = P.get("buffer_atr", 0.1)
    hi = roll_max_fast(h, ns); lo = roll_min_fast(l, ns)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    sweep_l = (l < lo - buf * a) & (c > lo)          # pierced prior low, closed back above
    sweep_s = (h > hi + buf * a) & (c < hi)
    dir[sweep_l] = 1; stop[sweep_l] = l[sweep_l] - 0.05 * a[sweep_l]
    dir[sweep_s] = -1; stop[sweep_s] = h[sweep_s] + 0.05 * a[sweep_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_double_extreme(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    tol = P.get("tol_atr", 0.5)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    lo = roll_min_fast(l, 20); hi = roll_max_fast(h, 20)
    near_lo = (np.abs(l - lo) <= tol * a) & (c > o)
    near_hi = (np.abs(h - hi) <= tol * a) & (c < o)
    # second touch: prior touch within last 30 bars
    for i in range(30, n):
        if near_lo[i] and near_lo[i - 30:i].any():
            dir[i] = 1; stop[i] = min(l[i], lo[i]) - 0.15 * a[i]
        elif near_hi[i] and near_hi[i - 30:i].any():
            dir[i] = -1; stop[i] = max(h[i], hi[i]) + 0.15 * a[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_inside_bar_break(o, h, l, c, v, ts, P, ind):
    n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    inside = (h < h.shift(1) if False else np.roll(h, 1) > h) & (np.roll(l, 1) < l)
    # mother bar = previous bar; signal on bar AFTER inside bar completes
    sig_l = np.roll(inside, 1) & (c > np.roll(h, 1))
    sig_s = np.roll(inside, 1) & (c < np.roll(l, 1))
    if P.get("squeeze_gate"):
        w = ind["bb_width_pct"] <= 50
        sig_l &= w; sig_s &= w
    dir[sig_l] = 1; dir[sig_s] = -1
    stop[sig_l] = np.roll(l, 1)[sig_l]
    stop[sig_s] = np.roll(h, 1)[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={"stop_entry": True})


def p_squeeze_break(o, h, l, c, v, ts, P, ind):
    mid, up, dn = bollinger(c, int(P.get("bb_n", 20)), P.get("bb_k", 2.0))
    width = (up - dn) / np.maximum(mid, EPS)
    wpct = ind["bb_width_pct"] if "bb_width_pct" in ind else pct_rank(width, 100)
    n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    sq = wpct <= P.get("pctile", 25)
    sig_l = np.roll(sq, 1) & (c > up)
    sig_s = np.roll(sq, 1) & (c < dn)
    dir[sig_l] = 1; dir[sig_s] = -1
    stop[sig_l] = mid[sig_l]; stop[sig_s] = mid[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def _day_keys(ts, session_start_hour):
    days = (ts // 86400).astype(np.int64)
    return days


def p_orb_session(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    # v10 fix (disclosed in Learned4BookAfterBackTest.md flaw loop v3->v4):
    # range_min is now MINUTES of the opening range (was silently treated as
    # 30 *hours* of bars -> rb exceeded the 14h session window -> ZERO trades
    # on every TF in 2B (22/22 cells n=0). Old behavior kept no semantics to
    # preserve (degenerate); standard ORB = 30-minute opening range.
    rmin = int(P.get("range_min", 30))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    tod = (ts % 86400)
    start_h = 0 if "crypto" in P.get("asset_class", "crypto") else 7 * 3600
    tf = str(P.get("_tf", "m15"))
    bar_min = {"1m": 1, "m1": 1, "5m": 5, "m5": 5, "15m": 15, "m15": 15,
               "m30": 30, "1h": 60, "h1": 60, "4h": 240, "h4": 240,
               "1d": 1440, "d1": 1440}.get(tf, 15)
    rb = max(1, int(round(rmin / bar_min)))
    days = _day_keys(ts, start_h)
    uniq_days = np.unique(days)
    open_i = {}
    for d in uniq_days:
        idx = np.where(days == d)[0]
        if len(idx) < rb + 3:
            continue
        s = idx[0]
        # session start: first bar with tod >= start_h
        if tod[s] < start_h:
            sidx = np.where(days == d)[0]
            s = sidx[np.searchsorted(tod[sidx], start_h)] if np.any(tod[sidx] >= start_h) else s
        hi_r = np.max(h[s:s + rb]); lo_r = np.min(l[s:s + rb])
        buf = P.get("buffer_atr", 0.2) * a[s]
        eod_tod = start_h + 14 * 3600
        for i in idx:
            if i <= s + rb or dir[i] != 0:
                continue
            if tod[i] > eod_tod:
                break
            if h[i] >= hi_r + buf and dir[i] == 0:
                dir[i] = 1; stop[i] = lo_r; tp[i] = 0
                break
            if l[i] <= lo_r - buf and dir[i] == 0:
                dir[i] = -1; stop[i] = hi_r; tp[i] = 0
                break
    return dict(dir=dir, stop=stop, tp=tp, flags={"stop_entry": True, "eod_exit": True, "_day": days})


def p_sr_test_hold(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    ns = int(P.get("swing_n", 10)); tol = P.get("tol_atr", 0.4)
    hi = roll_max_fast(h, ns); lo = roll_min_fast(l, ns)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    test_res = (h >= hi - tol * a) & (c < hi)          # resistance holds -> short
    test_sup = (l <= lo + tol * a) & (c > lo)          # support holds -> long
    dir[test_res] = -1; stop[test_res] = hi[test_res] + 0.15 * a[test_res]
    dir[test_sup] = 1; stop[test_sup] = lo[test_sup] - 0.15 * a[test_sup]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_shadow_tail(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    bp = P.get("body_pct", 0.35)
    hi = roll_max_fast(h, int(P.get("sr_swing_n", 10)))
    lo = roll_min_fast(l, int(P.get("sr_swing_n", 10)))
    r = rng_(h, l); b = body(o, c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    bull_tail = (b <= bp * r) & (c > o) & (l <= lo + 0.2 * a)   # tail down at support
    bear_tail = (b <= bp * r) & (c < o) & (h >= hi - 0.2 * a)
    dir[bull_tail] = 1; stop[bull_tail] = l[bull_tail] - 0.05 * a[bull_tail]
    dir[bear_tail] = -1; stop[bear_tail] = h[bear_tail] + 0.05 * a[bear_tail]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_belt_hold(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    bp = P.get("body_pct", 0.70)
    hi = roll_max_fast(h, 10); lo = roll_min_fast(l, 10)
    r = rng_(h, l); b = body(o, c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    bull = (b >= bp * r) & (c > o) & (l <= lo + 0.3 * a)
    bear = (b >= bp * r) & (c < o) & (h >= hi - 0.3 * a)
    dir[bull] = 1; stop[bull] = l[bull] - 0.1 * a[bull]
    dir[bear] = -1; stop[bear] = h[bear] + 0.1 * a[bear]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_ma_cross(o, h, l, c, v, ts, P, ind):
    n = len(c)
    f = int(P.get("fast", 10)); s = int(P.get("slow", 20))
    ef = ema(c, f); es = ema(c, s)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    a = ind["atr"]
    cross_up = (ef > es) & (np.roll(ef, 1) <= np.roll(es, 1))
    cross_dn = (ef < es) & (np.roll(ef, 1) >= np.roll(es, 1))
    if s >= 200:
        mult = 3.0
    else:
        mult = 2.0
    dir[cross_up] = 1; stop[cross_up] = c[cross_up] - mult * a[cross_up]
    dir[cross_dn] = -1; stop[cross_dn] = c[cross_dn] + mult * a[cross_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_ewmac_set(o, h, l, c, v, ts, P, ind):
    n = len(c)
    hs = P.get("horizons", [8, 16, 32, 64])
    fc = np.zeros(n)
    for hzn in hs:
        ef = ema(c, hzn); es = ema(c, hzn * 4)
        fc += np.sign(ef - es)
    vol = realized_vol(np.log(np.maximum(c, EPS)), int(P.get("vol_n", 32)))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    a = ind["atr"]
    dir[fc >= 2] = 1; dir[fc <= -2] = -1
    if P.get("triple_barrier"):
        pass
    return dict(dir=dir, stop=stop, tp=tp, flags={"trail": True, "trail_mult": 2.0})


def p_kama_er(o, h, l, c, v, ts, P, ind):
    kk = kama(c, int(P.get("n", 10)), int(P.get("fast", 2)), int(P.get("slow", 30)))
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    up = (kk > np.roll(kk, 1)) & (c > kk)
    dn = (kk < np.roll(kk, 1)) & (c < kk)
    dir[up] = 1; stop[up] = c[up] - 2 * a[up]
    dir[dn] = -1; stop[dn] = c[dn] + 2 * a[dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_supertrend(o, h, l, c, v, ts, P, ind):
    n = int(P.get("atr_n", 10)); m = P.get("mult", 3.0)
    a = atr(h, l, c, n)
    mid = (h + l) / 2.0
    n_ = len(c)
    st = np.empty(n_); st[0] = mid[0] - m * a[0]
    direction = np.ones(n_)
    for i in range(1, n_):
        prev = st[i - 1]
        ub = mid[i] + m * a[i]; lb = mid[i] - m * a[i]
        if direction[i - 1] == 1:
            st[i] = max(lb, prev) if c[i - 1] > prev else lb
            direction[i] = 1 if c[i] > st[i] else -1
        else:
            st[i] = min(ub, prev) if c[i - 1] < prev else ub
            direction[i] = -1 if c[i] < st[i] else 1
    dir = np.zeros(n_)
    flip_up = (direction == 1) & (np.roll(direction, 1) == -1)
    flip_dn = (direction == -1) & (np.roll(direction, 1) == 1)
    dir[flip_up] = 1; dir[flip_dn] = -1
    return dict(dir=dir, stop=np.zeros(n_), tp=np.zeros(n_),
                flags={"trail": True, "trail_level": st, "trail_dir": direction})


def p_donchian_adapt(o, h, l, c, v, ts, P, ind):
    nb = int(P.get("n_break", 55)); ne = int(P.get("exit_n", 20))
    hi = roll_max_fast(h, nb); lo = roll_min_fast(l, nb)
    hi_e = roll_max_fast(h, ne); lo_e = roll_min_fast(l, ne)
    n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    dir[c > hi] = 1
    dir[c < lo] = -1
    return dict(dir=dir, stop=np.zeros(n), tp=np.zeros(n),
                flags={"exit_opposite": (lo_e, hi_e)})


def p_rsi_extreme(o, h, l, c, v, ts, P, ind):
    rn = int(P.get("rsi_n", 2)); buy = P.get("buy", 10); sell = P.get("sell", 90)
    r = ind.get("rsi_%d" % rn)
    if r is None:
        r = rsi(c, rn)
    e200 = ind.get("ema200")
    if e200 is None:
        e200 = ema(c, 200)
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    sig_l = (r < buy) & (c > e200)
    sig_s = (r > sell) & (c < e200)
    dir[sig_l] = 1; stop[sig_l] = l[sig_l] - 2 * a[sig_l]; tp[sig_l] = c[sig_l] + 1.5 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = h[sig_s] + 2 * a[sig_s]; tp[sig_s] = c[sig_s] - 1.5 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_osc_fade(o, h, l, c, v, ts, P, ind):
    r = ind.get("rsi14")
    if r is None:
        r = rsi(c, int(P.get("rsi_n", 14)))
    ax = ind.get("adx14")
    if ax is None:
        ax = adx(h, l, c, 14)
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    rng_ok = ax < P.get("range_adx_max", 25)
    if P.get("regime_gate") or P.get("adx_gate"):
        pass
    sig_l = (r < P.get("buy", 30)) & rng_ok
    sig_s = (r > P.get("sell", 70)) & rng_ok
    dir[sig_l] = 1; stop[sig_l] = l[sig_l] - 2 * a[sig_l]; tp[sig_l] = c[sig_l] + 1.5 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = h[sig_s] + 2 * a[sig_s]; tp[sig_s] = c[sig_s] - 1.5 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_filter_rule(o, h, l, c, v, ts, P, ind):
    pct = P.get("pct", 0.05); lb = int(P.get("lookback", 20))
    hi = roll_max_fast(h, lb); lo = roll_min_fast(l, lb)
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    sig_l = c >= hi * (1 + pct)
    sig_s = c <= lo * (1 - pct)
    dir[sig_l] = 1; stop[sig_l] = c[sig_l] - 2 * a[sig_l]; tp[sig_l] = c[sig_l] + 3 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = c[sig_s] + 2 * a[sig_s]; tp[sig_s] = c[sig_s] - 3 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_tsmom_daily(o, h, l, c, v, ts, P, ind):
    n = len(c)
    lb = int(P.get("lookback_days", 252)); skip = int(P.get("skip_days", 21))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    a = ind["atr"]
    mom = np.zeros(n)
    if n > lb + skip:
        mom[lb + skip:] = c[lb + skip:] / c[lb:n - skip] - 1.0
    sig_l = mom > 0; sig_s = mom < 0
    dir[sig_l] = 1; dir[sig_s] = -1
    stop[sig_l] = c[sig_l] - 3 * a[sig_l]
    stop[sig_s] = c[sig_s] + 3 * a[sig_s]
    flags = {"trail": True, "trail_mult": 3.0}
    if P.get("horizon_cap"):
        flags["max_hold"] = int(P["horizon_cap"])
    return dict(dir=dir, stop=stop, tp=tp, flags=flags)


def p_vol_regime_hold(o, h, l, c, v, ts, P, ind):
    n = len(c)
    vn = int(P.get("vol_n", 20))
    vol = realized_vol(np.log(np.maximum(c, EPS)), vn)
    pr = pct_rank(np.nan_to_num(vol, nan=0.5), 250)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    a = ind["atr"]
    gate = P.get("vol_pctile", 50)
    risk_on = pr < gate / 100.0
    if P.get("short_vol") is True:
        risk_on = pr >= gate / 100.0
    # regime hold: long when risk-on flips on
    sig_l = risk_on & ~np.roll(risk_on, 1).astype(bool)
    dir[sig_l] = 1
    stop[sig_l] = c[sig_l] - 3 * a[sig_l]
    return dict(dir=dir, stop=stop, tp=tp, flags={"trail": True, "trail_mult": 3.0, "exit_when": "vol_flip"})


def p_zscore_mr(o, h, l, c, v, ts, P, ind):
    zn = int(P.get("z_n", 30))
    n = len(c)
    z = np.full(n, np.nan)
    if n > zn:
        w = sliding_window_view(c, zn)
        mu = w.mean(axis=1); sd = w.std(axis=1)
        z[zn - 1:] = (c[zn - 1:] - mu) / np.maximum(sd, EPS)
    ez = P.get("entry_z", 2.0); xz = P.get("exit_z", 0.5)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    a = ind["atr"]
    sig_l = z < -ez
    sig_s = z > ez
    dir[sig_l] = 1; stop[sig_l] = c[sig_l] - 1.5 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = c[sig_s] + 1.5 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={"exit_z": xz, "z": z})


def p_vpa_no_supply(o, h, l, c, v, ts, P, ind):
    e50 = ind.get("ema50")
    if e50 is None:
        e50 = ema(c, 50)
    a = ind["atr"]; n = len(c)
    vm = ind.get("vol_ma20")
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    if vm is None or np.all(v == 0):
        return dict(dir=dir, stop=stop, tp=tp, flags={"no_volume": True})
    narrow = (h - l) <= P.get("narrow_atr", 0.7) * a
    lowvol = v < 0.8 * vm
    up = c > e50
    downbar = c < o
    sig = np.zeros(n, bool)
    sig[1:] = up[1:] & downbar[:-1] & narrow[:-1] & lowvol[:-1] & (c[1:] > o[1:])
    dir[sig] = 1
    stop[sig] = l[sig] - 0.2 * a[sig]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_vpa_climax(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    vm = ind.get("vol_ma20")
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    if vm is None or np.all(v == 0):
        return dict(dir=dir, stop=stop, tp=tp, flags={"no_volume": True})
    mult = P.get("vol_mult", 2.0); wide = P.get("wide_atr", 1.8)
    r = rng_(h, l)
    clim_up = (v >= mult * vm) & (r >= wide * a) & (c > o) & ((h - c) <= 0.3 * r)
    clim_dn = (v >= mult * vm) & (r >= wide * a) & (c < o) & ((c - l) <= 0.3 * r)
    dir[clim_up] = -1; stop[clim_up] = h[clim_up] + 0.1 * a[clim_up]
    dir[clim_dn] = 1; stop[clim_dn] = l[clim_dn] - 0.1 * a[clim_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_session_momentum(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    fh = int(P.get("first_hours", 1))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    days = _day_keys(ts, 0)
    for d in np.unique(days):
        idx = np.where(days == d)[0]
        if len(idx) < fh + 2:
            continue
        s = idx[0]; e = idx[fh - 1]
        ret = c[e] - o[s]
        if abs(ret) >= P.get("min_ret_atr", 0.3) * a[s]:
            d_ = 1 if ret > 0 else -1
            if P.get("vol_filter"):
                vr = ind.get("vol_pct_rank")
                if vr is None or not (0.33 <= vr[e] <= 0.66):
                    continue
            if P.get("volume_filter") and not (v[e] > np.nanmean(v[max(0, e - 100):e + 1])):
                continue
            if P.get("monthend_skip"):
                dom = datetime.datetime.utcfromtimestamp(int(ts[s])).day
                if dom >= 28:
                    continue
            for i in idx[fh:]:
                dir[i] = d_
            break
    return dict(dir=dir, stop=stop, tp=tp, flags={"eod_exit": True, "_day": days, "entry_once": True})


def p_overnight_split(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    days = _day_keys(ts, 0)
    for d in np.unique(days):
        idx = np.where(days == d)[0]
        if len(idx) < 3:
            continue
        s = idx[0]
        prev_close = c[s - 1] if s > 0 else o[s]
        gap = o[s] - prev_close
        if abs(gap) >= P.get("gap_atr", 0.25) * a[s]:
            d_ = 1 if gap > 0 else -1
            for i in idx[: max(1, len(idx) // 2)]:
                dir[i] = d_
    return dict(dir=dir, stop=stop, tp=tp, flags={"eod_exit": True, "_day": days, "entry_once": True})


def p_seasonal_month(o, h, l, c, v, ts, P, ind):
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    months = np.array([datetime.datetime.utcfromtimestamp(int(t)).month for t in ts])
    # train: first 2/3 of series -> best months by mean return
    split = int(n * 2 / 3)
    rets = np.zeros(n)
    rets[1:] = c[1:] / c[:-1] - 1.0
    bm = []
    for mth in range(1, 13):
        mvals = rets[:split][months[:split] == mth]
        mret = mvals.mean() if len(mvals) else 0.0
        if mret > 0:
            bm.append(mth)
    sig = np.isin(months[split:], bm) if bm else np.zeros(max(n - split, 0), bool)
    dir[split:] = np.where(sig, 1, 0)
    stop[dir == 1] = c[dir == 1] - 3 * a[dir == 1]
    return dict(dir=dir, stop=stop, tp=tp, flags={"trail": True, "trail_mult": 3.0, "train_only_months": True})


def p_triple_screen(o, h, l, c, v, ts, P, ind):
    # weekly EMA trend from resampled closes; daily stoch pullback; trigger on bar break
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    bars_per_day = max(1, int(round(86400 / max(60, np.median(np.diff(ts))))))
    bars_per_week = bars_per_day * 7
    wk_close = c[::max(1, bars_per_week)]
    wk_ema = ema(wk_close, 30)
    wk_trend = np.sign(wk_ema - np.roll(wk_ema, 1))
    day_idx = np.arange(n) // bars_per_day
    uniq_days = np.unique(day_idx)
    stoch_k, stoch_d = stoch(h, l, c, 14)
    for di in range(1, len(uniq_days)):
        dstart = np.where(day_idx == uniq_days[di])[0][0]
        wprev = (di * bars_per_day) // bars_per_week
        wtrend = wk_trend[min(wprev, len(wk_trend) - 1)] if len(wk_trend) else 0
        if wtrend > 0 and stoch_k[dstart] < 30:
            # trigger: close above prior bar high
            for i in range(dstart, min(dstart + bars_per_day, n) - 1):
                if c[i] > h[i - 1] and c[i] > o[i]:
                    dir[i] = 1; stop[i] = l[i] - 1.5 * a[i]; tp[i] = c[i] + 2.5 * a[i]
                    break
        elif wtrend < 0 and stoch_k[dstart] > 70:
            for i in range(dstart, min(dstart + bars_per_day, n) - 1):
                if c[i] < l[i - 1] and c[i] < o[i]:
                    dir[i] = -1; stop[i] = h[i] + 1.5 * a[i]; tp[i] = c[i] - 2.5 * a[i]
                    break
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_round_number(o, h, l, c, v, ts, P, ind):
    grid = P.get("grid", 0.01)
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    lvl_up = np.ceil(c / grid) * grid
    lvl_dn = np.floor(c / grid) * grid
    brk_up = (h >= lvl_up) & (np.roll(h, 1) < np.roll(lvl_up, 1)) & (c > o)
    brk_dn = (l <= lvl_dn) & (np.roll(l, 1) > np.roll(lvl_dn, 1)) & (c < o)
    if P.get("mode") == "fade" or P.get("sweep_confirm"):
        fade_up = (h >= lvl_up) & (c < lvl_up) & (np.roll(h, 1) >= np.roll(lvl_up, 1))
        fade_dn = (l <= lvl_dn) & (c > lvl_dn) & (np.roll(l, 1) <= np.roll(lvl_dn, 1))
        dir[fade_up] = -1; stop[fade_up] = h[fade_up] + 0.2 * a[fade_up]
        dir[fade_dn] = 1; stop[fade_dn] = l[fade_dn] - 0.2 * a[fade_dn]
    else:
        dir[brk_up] = 1; stop[brk_up] = lvl_up[brk_up] - 0.3 * a[brk_up]; tp[brk_up] = lvl_up[brk_up] + 2 * a[brk_up]
        dir[brk_dn] = -1; stop[brk_dn] = lvl_dn[brk_dn] + 0.3 * a[brk_dn]; tp[brk_dn] = lvl_dn[brk_dn] - 2 * a[brk_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_divergence(o, h, l, c, v, ts, P, ind):
    r = ind.get("rsi14")
    if r is None:
        r = rsi(c, 14)
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    lo = roll_min_fast(l, int(P.get("lookback", 30)))
    hi = roll_max_fast(h, int(P.get("lookback", 30)))
    new_lo = l <= lo + 0.05 * a
    new_hi = h >= hi - 0.05 * a
    for i in range(30, n):
        if new_lo[i]:
            w = slice(i - 30, i)
            if new_lo[w].any():
                j = np.where(new_lo[w])[0][-1] + i - 30
                if l[i] < l[j] and r[i] > r[j]:
                    dir[i] = 1; stop[i] = l[i] - 1.5 * a[i]; tp[i] = c[i] + 2 * a[i]
        elif new_hi[i]:
            w = slice(i - 30, i)
            if new_hi[w].any():
                j = np.where(new_hi[w])[0][-1] + i - 30
                if h[i] > h[j] and r[i] < r[j]:
                    dir[i] = -1; stop[i] = h[i] + 1.5 * a[i]; tp[i] = c[i] - 2 * a[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_fvg_retrace(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    disp = P.get("displacement_atr", 1.5); mw = int(P.get("max_wait", 40))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    for i in range(3, n):
        if c[i] - o[i] >= disp * a[i] and l[i] > h[i - 2]:      # bull FVG
            mid = (h[i - 2] + l[i]) / 2.0
            for k in range(i + 1, min(i + mw, n - 1)):
                if l[k] <= mid:
                    dir[k] = 1; stop[k] = l[i] - 0.1 * a[k]; tp[k] = c[i] + 1.5 * a[i]
                    break
        elif o[i] - c[i] >= disp * a[i] and h[i] < l[i - 2]:    # bear FVG
            mid = (l[i - 2] + h[i]) / 2.0
            for k in range(i + 1, min(i + mw, n - 1)):
                if h[k] >= mid:
                    dir[k] = -1; stop[k] = h[i] + 0.1 * a[k]; tp[k] = c[i] - 1.5 * a[i]
                    break
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_ob_retest(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    disp = P.get("displacement_atr", 1.2); mw = int(P.get("max_wait", 48))
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    for i in range(1, n - 1):
        if (c[i] - o[i]) >= disp * a[i] and (c[i - 1] < o[i - 1]):   # bull disp after down OB
            zl, zh = min(o[i - 1], c[i - 1]), max(o[i - 1], c[i - 1])
            for k in range(i + 1, min(i + mw, n - 1)):
                if l[k] <= zh and c[k] > zh:
                    dir[k] = 1; stop[k] = zl - 0.1 * a[k]; tp[k] = c[i] + 1.5 * a[i]
                    break
                if c[k] < zl:
                    break
        elif (o[i] - c[i]) >= disp * a[i] and (c[i - 1] > o[i - 1]):
            zl, zh = min(o[i - 1], c[i - 1]), max(o[i - 1], c[i - 1])
            for k in range(i + 1, min(i + mw, n - 1)):
                if h[k] >= zl and c[k] < zl:
                    dir[k] = -1; stop[k] = zh + 0.1 * a[k]; tp[k] = c[i] - 1.5 * a[i]
                    break
                if c[k] > zh:
                    break
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_nr_breakout(o, h, l, c, v, ts, P, ind):
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    r = rng_(h, l)
    nr = r == roll_min_fast(r, 7)
    for i in range(1, n - 1):
        if nr[i]:
            if h[i + 1] > h[i]:
                dir[i + 1] = 1; stop[i + 1] = l[i] - 0.1 * a[i]; tp[i + 1] = h[i] + 2.5 * r[i]
            elif l[i + 1] < l[i]:
                dir[i + 1] = -1; stop[i + 1] = h[i] + 0.1 * a[i]; tp[i + 1] = l[i] - 2.5 * r[i]
    return dict(dir=dir, stop=stop, tp=tp, flags={"stop_entry": True})


def p_atr_trail_trend(o, h, l, c, v, ts, P, ind):
    e50 = ind.get("ema50")
    if e50 is None:
        e50 = ema(c, 50)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    cont = (c > e50) & (c > o)
    sgn = (c < e50) & (c < o)
    dir[cont] = 1; dir[sgn] = -1
    flags = {"trail": True, "trail_mult": P.get("mult", 2.5)}
    if P.get("safezone"):
        flags["safezone"] = True
    if P.get("stairstep"):
        flags["stairstep"] = True
    if P.get("breakeven_cuff"):
        flags["be_cuff"] = True
    if P.get("triple_barrier"):
        flags["triple_barrier"] = True
        flags["tp_r"] = 2.0; flags["sl_r"] = 1.0; flags["max_hold"] = int(P.get("vert_bars", 120))
    if P.get("pyramid"):
        flags["pyramid"] = True
    return dict(dir=dir, stop=stop, tp=tp, flags=flags)


def p_value_zone(o, h, l, c, v, ts, P, ind):
    e = ema(c, int(P.get("ema_n", 20)))
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    band = P.get("band_atr", 1.0)
    in_zone = (l <= e + band * a) & (h >= e - band * a)
    sig_l = in_zone & (c > o) & (c > e)
    sig_s = in_zone & (c < o) & (c < e)
    dir[sig_l] = 1; stop[sig_l] = e[sig_l] - (band + 0.3) * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = e[sig_s] + (band + 0.3) * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_nhnl_bounce(o, h, l, c, v, ts, P, ind):
    nn = int(P.get("nhnl_n", 20))
    hi = roll_max_fast(h, nn); lo = roll_min_fast(l, nn)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    bounce_l = (l <= lo + 0.3 * a) & (c > o) & (c > l)
    bounce_s = (h >= hi - 0.3 * a) & (c < o) & (c < h)
    dir[bounce_l] = 1; stop[bounce_l] = lo[bounce_l] - 0.2 * a[bounce_l]
    dir[bounce_s] = -1; stop[bounce_s] = hi[bounce_s] + 0.2 * a[bounce_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_double_bb(o, h, l, c, v, ts, P, ind):
    mid1, up1, dn1 = bollinger(c, int(P.get("bb_n", 20)), P.get("k1", 2.0))
    mid2, up2, dn2 = bollinger(c, int(P.get("bb_n", 20)), P.get("k2", 3.0))
    n = len(c); a = ind["atr"]
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    if P.get("mode") == "trend":
        sig_l = (c > up1) & (c < up2)
        sig_s = (c < dn1) & (c > dn2)
        stop_l = mid1; stop_s = mid1
    else:
        sig_l = c < dn2; sig_s = c > up2
        stop_l = dn2; stop_s = up2
    dir[sig_l] = 1; stop[sig_l] = stop_l[sig_l] - 0.3 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = stop_s[sig_s] + 0.3 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_perfect_order(o, h, l, c, v, ts, P, ind):
    mas = P.get("mas", [20, 50, 150])
    m1 = ema(c, mas[0]); m2 = ema(c, mas[1]); m3 = ema(c, mas[2])
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    order_up = (m1 > m2) & (m2 > m3)
    order_dn = (m1 < m2) & (m2 < m3)
    touch = np.abs(l - m1) <= P.get("band_atr", 0.5) * a
    sig_l = order_up & touch & (c > m1) & (c > o)
    sig_s = order_dn & (np.abs(h - m1) <= P.get("band_atr", 0.5) * a) & (c < m1) & (c < o)
    dir[sig_l] = 1; stop[sig_l] = m2[sig_l] - 0.3 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = m2[sig_s] + 0.3 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_trend_3rules(o, h, l, c, v, ts, P, ind):
    ma_n = int(P.get("ma_n", 50)); hh_n = int(P.get("hh_n", 20))
    m = ema(c, ma_n)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    slope = m > np.roll(m, hh_n)
    hh = h > roll_max_fast(h, hh_n)
    sig_l = slope & (c > m) & hh & (c > o)
    sig_s = (~slope) & (c < m) & (l < roll_min_fast(l, hh_n)) & (c < o)
    dir[sig_l] = 1; stop[sig_l] = m[sig_l] - 1.5 * a[sig_l]
    dir[sig_s] = -1; stop[sig_s] = m[sig_s] + 1.5 * a[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_profile_extreme_fade(o, h, l, c, v, ts, P, ind):
    nr = int(P.get("range_n", 20))
    hi = roll_max_fast(h, nr); lo = roll_min_fast(l, nr)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    # profile 90% band = 0.9 * (hi-lo) around mid
    mid = (hi + lo) / 2.0
    band = 0.45 * (hi - lo)
    rej_up = (h >= mid + band) & (c < o)
    rej_dn = (l <= mid - band) & (c > o)
    dir[rej_up] = -1; stop[rej_up] = hi[rej_up] + 0.1 * a[rej_up]; tp[rej_up] = mid[rej_up]
    dir[rej_dn] = 1; stop[rej_dn] = lo[rej_dn] - 0.1 * a[rej_dn]; tp[rej_dn] = mid[rej_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_profile_balance_break(o, h, l, c, v, ts, P, ind):
    nr = int(P.get("range_n", 20))
    hi = roll_max_fast(h, nr); lo = roll_min_fast(l, nr)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    width = (hi - lo) / np.maximum(a, EPS)
    balance = width < np.nanpercentile(width[width > 0], 40) if np.any(width > 0) else np.zeros(n, bool)
    closes_up = (c > hi) & (np.roll(c, 1) > np.roll(hi, 1))
    closes_dn = (c < lo) & (np.roll(c, 1) < np.roll(lo, 1))
    sig_l = np.roll(balance, 1) & closes_up
    sig_s = np.roll(balance, 1) & closes_dn
    dir[sig_l] = 1; stop[sig_l] = lo[sig_l]
    dir[sig_s] = -1; stop[sig_s] = hi[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_gap_go(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    pd_hi = roll_max_fast(h, 1); pd_lo = roll_min_fast(l, 1)
    days = _day_keys(ts, 0)
    for d in np.unique(days):
        idx = np.where(days == d)[0]
        if len(idx) < 2:
            continue
        s = idx[0]
        gap = o[s] - pd_hi[s] if s > 0 else 0
        if gap >= P.get("gap_atr", 0.5) * a[s]:
            for i in idx[: max(1, len(idx) // 2)]:
                dir[i] = 1
            break
        gap2 = o[s] - pd_lo[s]
        if gap2 <= -P.get("gap_atr", 0.5) * a[s]:
            for i in idx[: max(1, len(idx) // 2)]:
                dir[i] = -1
            break
    return dict(dir=dir, stop=stop, tp=tp, flags={"eod_exit": True, "_day": days, "entry_once": True,
                                                 "stop_price": "gap_fill"})


def p_open_drive(o, h, l, c, v, ts, P, ind):
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    days = _day_keys(ts, 0)
    for d in np.unique(days):
        idx = np.where(days == d)[0]
        if len(idx) < 2:
            continue
        s = idx[0]
        if (h[s] - l[s]) >= P.get("drive_atr", 0.8) * a[s]:
            r = rng_(h[s], l[s])
            if (c[s] - l[s]) <= 0.3 * r:
                for i in idx[1: max(2, len(idx) // 2)]:
                    dir[i] = 1
            elif (c[s] - l[s]) >= 0.7 * r:
                for i in idx[1: max(2, len(idx) // 2)]:
                    dir[i] = -1
    return dict(dir=dir, stop=stop, tp=tp, flags={"eod_exit": True, "_day": days, "entry_once": True})


def p_kalman_pairs(o, h, l, c, v, ts, P, ind):
    """Special-cased two-leg mean reversion; executed by battery on the pair."""
    n = len(c)
    return dict(dir=np.zeros(n), stop=np.zeros(n), tp=np.zeros(n),
                flags={"pair_leg": P.get("pair", "EURUSD/GBPUSD")})


def p_vol_breakout_lowvol(o, h, l, c, v, ts, P, ind):
    nr = int(P.get("range_n", 20))
    hi = roll_max_fast(h, nr); lo = roll_min_fast(l, nr)
    a = ind["atr"]; n = len(c)
    volp = ind.get("vol_pct_rank")
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    if volp is None:
        vol = realized_vol(np.log(np.maximum(c, EPS)), 20)
        volp = pct_rank(np.nan_to_num(vol, nan=1.0), 100)
    lowvol = volp <= P.get("vol_pctile", 30) / 100.0
    sig_l = lowvol & (c > hi)
    sig_s = lowvol & (c < lo)
    dir[sig_l] = 1; stop[sig_l] = lo[sig_l]
    dir[sig_s] = -1; stop[sig_s] = hi[sig_s]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


def p_stoch_cross_trend(o, h, l, c, v, ts, P, ind):
    k, d = stoch(h, l, c, int(P.get("stoch_n", 14)))
    e50 = ind.get("ema50")
    if e50 is None:
        e50 = ema(c, 50)
    a = ind["atr"]; n = len(c)
    dir = np.zeros(n); stop = np.zeros(n); tp = np.zeros(n)
    cross_up = (k > d) & (np.roll(k, 1) <= np.roll(d, 1)) & (np.roll(k, 1) < 20) & (c > e50)
    cross_dn = (k < d) & (np.roll(k, 1) >= np.roll(d, 1)) & (np.roll(k, 1) > 80) & (c < e50)
    dir[cross_up] = 1; stop[cross_up] = l[cross_up] - 1.5 * a[cross_up]; tp[cross_up] = c[cross_up] + 2 * a[cross_up]
    dir[cross_dn] = -1; stop[cross_dn] = h[cross_dn] + 1.5 * a[cross_dn]; tp[cross_dn] = c[cross_dn] - 2 * a[cross_dn]
    return dict(dir=dir, stop=stop, tp=tp, flags={})


PRIMITIVES = {
 "second_entry": p_second_entry, "pullback_ma": p_pullback_ma, "ma_gap_test": p_ma_gap_test,
 "breakout_pullback": p_breakout_pullback, "breakout_donchian": p_breakout_donchian,
 "impulse_pullback": p_impulse_pullback, "spike_channel": p_spike_channel,
 "wedge_reversal": p_wedge_reversal, "climax_fade": p_climax_fade, "range_fade": p_range_fade,
 "failure_fade": p_failure_fade, "sweep_reclaim": p_sweep_reclaim, "double_extreme": p_double_extreme,
 "inside_bar_break": p_inside_bar_break, "squeeze_break": p_squeeze_break, "orb_session": p_orb_session,
 "sr_test_hold": p_sr_test_hold, "shadow_tail": p_shadow_tail, "belt_hold": p_belt_hold,
 "ma_cross": p_ma_cross, "ma_cross_50_200": p_ma_cross, "ewmac_set": p_ewmac_set, "kama_er": p_kama_er,
 "supertrend": p_supertrend, "donchian_adapt": p_donchian_adapt, "rsi_extreme": p_rsi_extreme,
 "osc_fade": p_osc_fade, "filter_rule": p_filter_rule, "tsmom_daily": p_tsmom_daily,
 "vol_regime_hold": p_vol_regime_hold, "zscore_mr": p_zscore_mr, "vpa_no_supply": p_vpa_no_supply,
 "vpa_climax": p_vpa_climax, "session_momentum": p_session_momentum, "overnight_split": p_overnight_split,
 "seasonal_month": p_seasonal_month, "triple_screen": p_triple_screen, "round_number": p_round_number,
 "round_number_fade": p_round_number, "divergence": p_divergence, "fvg_retrace": p_fvg_retrace,
 "ob_retest": p_ob_retest, "nr_breakout": p_nr_breakout, "atr_trail_trend": p_atr_trail_trend,
 "value_zone": p_value_zone, "nhnl_bounce": p_nhnl_bounce, "double_bb": p_double_bb,
 "perfect_order": p_perfect_order, "trend_3rules": p_trend_3rules,
 "profile_extreme_fade": p_profile_extreme_fade, "profile_balance_break": p_profile_balance_break,
 "gap_go": p_gap_go, "open_drive": p_open_drive, "kalman_pairs": p_kalman_pairs,
 "vol_breakout_lowvol": p_vol_breakout_lowvol, "stoch_cross_trend": p_stoch_cross_trend,
}

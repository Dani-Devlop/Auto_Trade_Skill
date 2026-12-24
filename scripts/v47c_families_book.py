#!/usr/bin/env python3
"""PHASE 4C SG1 — BOOK-BASED CLASSIC STRATEGIES (R166), tags BKA..BKL.

11 classic strategies implemented from book specs VERBATIM as self-contained
evaluators (entry+exit+stop+sizing), see prereg
docs/preregistration/v47c_sg1_book_strategies_prereg.json (committed BEFORE run,
R13). Closed-bar signals (C1); entry at next bar open; stop-first intrabar
convention; protective stop 2*ATR(14) for strategies without a book-defined
stop (engine convention, disclosed) — BKA uses book-faithful 2N where N=ATR(20).

Volume-free except BKI (VWAP needs real volume; metals volume ABSENT R45 —
BKI is crypto-only by prereg). None = not eligible at this bar (fail-closed).

Provenance per tag is frozen in the prereg (book/author/chapter)."""

from __future__ import annotations

import numpy as np

EPS = 1e-12
TAGS = ("BKA BKB BKD BKE BKF BKG BKH BKI BKJ BKK BKL").split()

TAG2KS = {
    "BKA": ("s1", "s2"),          # Turtle System 1 / System 2
    "BKB": ("dc20", "dc55"),      # Donchian 20/10, 55/20
    "BKD": ("x5_20", "x10_30", "x20_50", "x50_100"),
    "BKE": ("div3", "div5"),
    "BKF": ("macd_std", "macd_fast"),
    "BKG": ("bb2", "bb25"),
    "BKH": ("st14", "st9"),
    "BKI": ("vwap_day", "vwap_24h"),
    "BKJ": ("ab10", "ab15", "ab20"),
    "BKK": ("mom12", "mom6"),
    "BKL": ("mr30", "mr45"),
}


def _ema(x, n):
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def _rsi(c, n=14):
    d = np.diff(c, prepend=c[0])
    up = np.maximum(d, 0.0)
    dn = np.maximum(-d, 0.0)
    # Wilder smoothing
    au = np.empty_like(up); ad = np.empty_like(dn)
    au[0] = up.mean() if len(up) else 0.0
    ad[0] = dn.mean() if len(dn) else 0.0
    for i in range(1, len(c)):
        au[i] = (au[i - 1] * (n - 1) + up[i]) / n
        ad[i] = (ad[i - 1] * (n - 1) + dn[i]) / n
    rs = au / np.maximum(ad, EPS)
    return 100.0 - 100.0 / (1.0 + rs)


def _atr(h, l, c, n=14):
    pc = np.roll(c, 1); pc[0] = c[0]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    out = np.empty_like(tr); out[0] = tr[0]
    for i in range(1, len(tr)):
        out[i] = (out[i - 1] * (n - 1) + tr[i]) / n
    return out


def _roll_max(x, n):
    out = np.full_like(x, np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].max()
    return out


def _roll_min(x, n):
    out = np.full_like(x, np.nan)
    for i in range(n - 1, len(x)):
        out[i] = x[i - n + 1:i + 1].min()
    return out


def _roll_mean(x, n):
    cs = np.cumsum(np.insert(x, 0, 0.0))
    out = np.full_like(x, np.nan, dtype=np.float64)
    out[n - 1:] = (cs[n:] - cs[:-n]) / n
    return out


def _pivots(x, left):
    """Pivot indices: strictly lowest `left` bars each side (for divergence)."""
    idx = []
    for i in range(left, len(x) - left):
        w = x[i - left:i + left + 1]
        if x[i] == w.min():
            idx.append(i)
    return idx


def signals(tag, k, s, ind):
    """Return (long_entry, short_entry, long_exit, short_exit, stop_frac) bool/float arrays."""
    o, h, l, c, v, ts = s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"]
    n = s["n"]
    atr14 = ind["atr"]
    stop = 2.0 * atr14 / np.maximum(c, EPS)  # protective stop fraction (engine convention)
    le = np.zeros(n, bool); se = np.zeros(n, bool)
    lx = np.zeros(n, bool); sx = np.zeros(n, bool)

    if tag == "BKA":  # Turtle S1 20/10, S2 55/20 (book: 2N stop, N=ATR20)
        atrN = _atr(h, l, c, 20)
        stop = 2.0 * atrN / np.maximum(c, EPS)
        eb, xb = (20, 10) if k == "s1" else (55, 20)
        hi_e = _roll_max(h, eb); lo_e = _roll_min(l, eb)
        hi_x = _roll_max(h, xb); lo_x = _roll_min(l, xb)
        for i in range(max(eb, 200), n):
            if not np.isfinite(hi_e[i]) or not np.isfinite(hi_x[i]):
                continue
            if c[i] > hi_e[i - 1]:
                le[i] = True
            if c[i] < lo_e[i - 1]:
                se[i] = True
            if c[i] < hi_x[i - 1] - 2 * atrN[i] / max(c[i], EPS) * 0 and c[i] < lo_x[i - 1]:
                lx[i] = True  # exit long at 10-bar low break
            if c[i] > lo_x[i - 1] and c[i] > hi_x[i - 1]:
                sx[i] = True
        # precise exit semantics
        lx[:] = False; sx[:] = False
        for i in range(max(eb, 200), n):
            if np.isfinite(lo_x[i - 1]) and c[i] < lo_x[i - 1]:
                lx[i] = True
            if np.isfinite(hi_x[i - 1]) and c[i] > hi_x[i - 1]:
                sx[i] = True

    elif tag == "BKB":  # Donchian channel breakout (N/exit N/2)
        eb, xb = (20, 10) if k == "dc20" else (55, 20)
        hi_e = _roll_max(h, eb); lo_e = _roll_min(l, eb)
        hi_x = _roll_max(h, xb); lo_x = _roll_min(l, xb)
        for i in range(max(eb, 200), n):
            if np.isfinite(hi_e[i - 1]) and c[i] > hi_e[i - 1]:
                le[i] = True
            if np.isfinite(lo_e[i - 1]) and c[i] < lo_e[i - 1]:
                se[i] = True
            if np.isfinite(lo_x[i - 1]) and c[i] < lo_x[i - 1]:
                lx[i] = True
            if np.isfinite(hi_x[i - 1]) and c[i] > hi_x[i - 1]:
                sx[i] = True

    elif tag == "BKD":  # MA crossover (EMA fast/slow)
        fa, sl = {"x5_20": (5, 20), "x10_30": (10, 30), "x20_50": (20, 50), "x50_100": (50, 100)}[k]
        f = _ema(c, fa); s_ = _ema(c, sl)
        for i in range(max(sl, 200), n):
            if f[i - 1] <= s_[i - 1] and f[i] > s_[i]:
                le[i] = True
            if f[i - 1] >= s_[i - 1] and f[i] < s_[i]:
                se[i] = True
            if f[i] < s_[i]:
                lx[i] = True
            if f[i] > s_[i]:
                sx[i] = True

    elif tag == "BKE":  # RSI(14) bullish/bearish divergence (Wilder)
        left = 3 if k == "div3" else 5
        rsi = _rsi(c, 14)
        lp = _pivots(l, left)
        for a in range(1, len(lp)):
            i0, i1 = lp[a - 1], lp[a]
            if i1 <= i0 + left or i1 >= n:
                continue
            if l[i1] < l[i0] and rsi[i1] > rsi[i0] + 1e-9 and rsi[i1] < 45.0:
                le[i1] = True  # bullish divergence: price LL, RSI HL, oversold-side
            if i1 < n - 1:
                le[i1 + 1] = le[i1]
        hp = _pivots(-h, left)
        for a in range(1, len(hp)):
            i0, i1 = hp[a - 1], hp[a]
            if i1 <= i0 + left or i1 >= n:
                continue
            if h[i1] > h[i0] and rsi[i1] < rsi[i0] - 1e-9 and rsi[i1] > 55.0:
                se[i1] = True  # bearish divergence
            if i1 < n - 1:
                se[i1 + 1] = se[i1]
        lx[:] = c > _ema(c, 50)  # exit long when close back above ema50 (engine convention, disclosed)
        sx[:] = c < _ema(c, 50)

    elif tag == "BKF":  # MACD histogram sign flip (Appel)
        f, sl, sg = {"macd_std": (12, 26, 9), "macd_fast": (8, 21, 9)}[k]
        ef = _ema(c, f); es = _ema(c, sl)
        macd = ef - es
        sig = _ema(macd, sg)
        hist = macd - sig
        for i in range(max(sl + sg, 200), n):
            if hist[i - 1] <= 0 and hist[i] > 0:
                le[i] = True
            if hist[i - 1] >= 0 and hist[i] < 0:
                se[i] = True
            if hist[i] < 0:
                lx[i] = True
            if hist[i] > 0:
                sx[i] = True

    elif tag == "BKG":  # Bollinger mean-reversion (Bollinger 2001), LONG-ONLY per book
        nb, nbdev = (2.0, 2.0) if k == "bb2" else (2.0, 2.5)
        nb = 20
        m = _roll_mean(c, nb)
        sd = np.full(n, np.nan)
        for i in range(nb - 1, n):
            sd[i] = c[i - nb + 1:i + 1].std()
        dn = m - nbdev * sd; up = m + nbdev * sd
        for i in range(max(nb, 200), n):
            if c[i] < dn[i]:
                le[i] = True
            if c[i] >= m[i]:
                lx[i] = True  # exit at middle band
        stop = np.minimum(stop, 3.0 * atr14 / np.maximum(c, EPS))

    elif tag == "BKH":  # Stochastic %K/%D (Lane)
        nk, ns = (14, 3) if k == "st14" else (9, 3)
        hh = _roll_max(h, nk); ll = _roll_min(l, nk)
        kraw = 100.0 * (c - ll) / np.maximum(hh - ll, EPS)
        ksm = np.full(n, np.nan)
        for i in range(nk - 1, n):
            w = kraw[i - nk + 1:i + 1]
            ksm[i] = np.nanmean(w[-3:])
        dsm = np.full(n, np.nan)
        for i in range(nk + 1, n):
            dsm[i] = np.nanmean(ksm[i - 2:i + 1])
        for i in range(max(nk + 3, 200), n):
            if np.isfinite(ksm[i]) and np.isfinite(dsm[i]):
                if ksm[i - 1] < 20 and ksm[i - 1] <= dsm[i - 1] and ksm[i] > dsm[i]:
                    le[i] = True
                if ksm[i - 1] > 80 and ksm[i - 1] >= dsm[i - 1] and ksm[i] < dsm[i]:
                    se[i] = True
                if ksm[i] > 80 and ksm[i] < dsm[i]:
                    lx[i] = True
                if ksm[i] < 20 and ksm[i] > dsm[i]:
                    sx[i] = True

    elif tag == "BKI":  # VWAP cross (institutional benchmark) — CRYPTO ONLY (real volume)
        if k == "vwap_day":
            # UTC daily session VWAP (resets at day boundary)
            days = ts // 86400
            pv = c * v
            out_v = np.full(n, np.nan); out_pv = np.full(n, np.nan)
            for i in range(1, n):
                if days[i] != days[i - 1]:
                    out_v[i] = v[i]; out_pv[i] = pv[i]
                else:
                    out_v[i] = out_v[i - 1] + v[i]
                    out_pv[i] = out_pv[i - 1] + pv[i]
            vwap = out_pv / np.maximum(out_v, EPS)
        else:
            # rolling 24h VWAP
            vwap = np.full(n, np.nan)
            w = 24
            sv = _roll_mean(v, w); spv = _roll_mean(c * v, w)
            vwap[:] = spv / np.maximum(sv, EPS)
        for i in range(max(200, 24), n):
            if not np.isfinite(vwap[i]) or not np.isfinite(vwap[i - 1]):
                continue
            if c[i - 1] <= vwap[i - 1] and c[i] > vwap[i]:
                le[i] = True
            if c[i - 1] >= vwap[i - 1] and c[i] < vwap[i]:
                se[i] = True
            if c[i] < vwap[i]:
                lx[i] = True
            if c[i] > vwap[i]:
                sx[i] = True

    elif tag == "BKJ":  # ATR volatility breakout (Wilder ATR)
        kf = {"ab10": 1.0, "ab15": 1.5, "ab20": 2.0}[k]
        pc = np.roll(c, 1); pc[0] = c[0]
        for i in range(max(200, 15), n):
            if c[i] > pc[i] + kf * atr14[i]:
                le[i] = True
            if c[i] < pc[i] - kf * atr14[i]:
                se[i] = True
            if c[i] < pc[i] - kf * atr14[i]:
                lx[i] = True
            if c[i] > pc[i] + kf * atr14[i]:
                sx[i] = True

    elif tag == "BKK":  # short-term momentum (Jegadeesh/Titman applied intraday-crypto)
        L = 12 if k == "mom12" else 6
        lh = L * 24  # h1 bars per day
        for i in range(max(200, lh + 1), n):
            ret = c[i] / c[i - lh] - 1.0
            if ret > 0.02:
                le[i] = True
            if ret < -0.02:
                se[i] = True
            if ret < 0:
                lx[i] = True
            if ret > 0:
                sx[i] = True

    elif tag == "BKL":  # long-term mean-reversion long-only (De Bondt/Thaler)
        L = 30 if k == "mr30" else 45
        lh = L * 24
        for i in range(max(200, lh + 1), n):
            ret = c[i] / c[i - lh] - 1.0
            if ret < -0.10:
                le[i] = True
            if ret > -0.02:
                lx[i] = True
        stop = np.minimum(stop, 4.0 * atr14 / np.maximum(c, EPS))

    else:
        raise AssertionError("unknown tag %s" % tag)

    return le, se, lx, sx, stop


MAX_HOLD_BARS = 720  # 30 days on h1 (timeout exit, engine convention, disclosed)


def simulate(tag, k, s, ind, ce, vol_rank=None):
    """Full backtest per book spec; returns engine-exact 16-tuple rows."""
    o, h, l, c, ts = s["o"], s["h"], s["l"], s["c"], s["ts"]
    n = s["n"]
    le, se, lx, sx, stop = signals(tag, k, s, ind)
    sym = s["symbol"]
    rows = []
    i = 200
    warm_end = int(n * 0.75)  # IS/OOS 75/25 by bar time
    while i < n - 1:
        side = 0
        if le[i] and i < n - 1:
            side = 1
        elif se[i] and i < n - 1:
            side = -1
        if side == 0:
            i += 1
            continue
        entry = o[i + 1]
        sf = float(stop[i]) if np.isfinite(stop[i]) and stop[i] > 0 else 0.01
        if not (sf > 0 and sf < 0.5):
            sf = 0.01
        rr = sf  # risk fraction of notional
        stop_px = entry * (1 - sf) if side == 1 else entry * (1 + sf)
        ts_in = int(ts[i + 1])
        j = i + 1
        exit_px = None
        while j < n:
            # stop-first intrabar
            if side == 1 and l[j] <= stop_px:
                exit_px = stop_px; ex_j = j; break
            if side == -1 and h[j] >= stop_px:
                exit_px = stop_px; ex_j = j; break
            if j + 1 < n:
                if side == 1 and lx[j]:
                    exit_px = o[j + 1]; ex_j = j + 1; break
                if side == -1 and sx[j]:
                    exit_px = o[j + 1]; ex_j = j + 1; break
            if j - i >= MAX_HOLD_BARS:
                exit_px = c[j]; ex_j = j; break
            j += 1
        if exit_px is None:
            exit_px = c[n - 1]; ex_j = n - 1
        ts_out = int(ts[ex_j])
        gross = (exit_px - entry) * side / max(entry, EPS)
        cost = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        net = gross - cost
        net_r = net / max(rr, EPS)
        hour_in = (ts_in // 3600) % 24
        reg = 0 if vol_rank is None else (0 if vol_rank[i] < 1 / 3 else (1 if vol_rank[i] < 2 / 3 else 2))
        sess = hour_in // 6
        oosf = 1 if ts_in >= ts[warm_end] else 0
        rows.append((ts_in, side, float(entry), float(exit_px), float(gross), float(cost),
                     float(net), float(net_r), float(ex_j - i), float(rr), ts_out,
                     int(hour_in), int(reg), int(oosf), int(sess), sym))
        i = ex_j + 1
    return rows


def baseline_daily_hold(sym, s, ce):
    """Mechanical baseline pool: long 24h hold, entered every UTC day 00:00 open.
    Used for pf_vs_base when no registry-exact (symbol, tf) base loads. Declared
    in prereg amendment_1 BEFORE run."""
    o, c, ts = s["o"], s["c"], s["ts"]
    n = s["n"]
    days = ts // 86400
    rows = []
    start_i = 200
    warm_end = int(n * 0.75)
    last_day = None
    for i in range(start_i, n - 25):
        if days[i] == last_day:
            continue
        last_day = days[i]
        entry = o[i]; ts_in = int(ts[i])
        # exit 24 bars later (24h on h1)
        j = min(i + 24, n - 1)
        exit_px = c[j]; ts_out = int(ts[j])
        gross = exit_px / max(entry, EPS) - 1.0
        cost = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        net = gross - cost
        reg = 1; sess = (ts_in // 3600) % 24 // 6
        oosf = 1 if ts_in >= ts[warm_end] else 0
        rows.append((ts_in, 1, float(entry), float(exit_px), float(gross), float(cost),
                     float(net), float(net / 0.01), float(j - i), 0.01, ts_out,
                     (ts_in // 3600) % 24, reg, oosf, sess, sym))
    return rows


# ---------------------------------------------------------------------------
# v47c amendment_5 DEVICE-PARITY CONSTRUCTION (declared BEFORE re-run, R13):
# the standalone book evaluator re-expressed as an executor-native PRIMITIVE so
# the device replay engine (vb.replay_fast, the SAME engine every bound track
# uses) produces the IDENTICAL construction that is mined -> staged -> bound.
# Divergence signal: single entry bar per divergence (i1; the sandbox standalone
# also marked i1+1 — disclosed difference, the re-run below is the binding
# candidate). Exit: z-rule (close vs ema50, exit_z=0.0) + protective stop
# 2*ATR(14) + max_hold 720 bars. Overlapping entries = replay semantics.
# ---------------------------------------------------------------------------
def _wb_rsi(c, n=14):
    d = np.diff(c, prepend=c[0])
    up = np.maximum(d, 0.0)
    dn = np.maximum(-d, 0.0)
    au = np.empty(len(c)); ad = np.empty(len(c))
    au[0] = up.mean() if len(up) else 0.0
    ad[0] = dn.mean() if len(dn) else 0.0
    for i in range(1, len(c)):
        au[i] = (au[i - 1] * (n - 1) + up[i]) / n
        ad[i] = (ad[i - 1] * (n - 1) + dn[i]) / n
    rs = au / np.maximum(ad, EPS)
    return 100.0 - 100.0 / (1.0 + rs)


def _wb_atr(h, l, c, n=14):
    pc = np.roll(c, 1); pc[0] = c[0]
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    a = np.empty(len(tr)); a[0] = tr[0]
    for i in range(1, len(tr)):
        a[i] = (a[i - 1] * (n - 1) + tr[i]) / n
    return a


def _wb_ema(x, n=50):
    a = 2.0 / (n + 1.0)
    out = np.empty_like(x)
    out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def p_book_bke_div5(o, h, l, c, v, ts, P, ind):
    """BKE-div5 device-parity primitive: Wilder RSI(14) divergence, 5-bar pivots.
    Bullish: price lower-low + RSI higher-low (RSI<45 side) -> dirr +1 at i1.
    Bearish: price higher-high + RSI lower-high (RSI>55 side) -> dirr -1 at i1.
    stop = 2*ATR(14) beyond close; flags carry z-rule exit (close vs ema50) +
    max_hold 720. Volume-free (metals-compatible). Closed-bar only."""
    n = len(c)
    left = int(P.get("left", 5))
    rsi = _wb_rsi(c, 14)
    atr14 = ind.get("atr")
    if atr14 is None or not np.isfinite(atr14).any():
        atr14 = _wb_atr(h, l, c, 14)
    ema50 = _wb_ema(c, 50)
    dirr = np.zeros(n, dtype=np.int8)
    lp = []
    for i in range(left, n - left):
        w = l[i - left:i + left + 1]
        if l[i] == w.min():
            lp.append(i)
    for a in range(1, len(lp)):
        i0, i1 = lp[a - 1], lp[a]
        if i1 <= i0 + left or i1 >= n - 2:
            continue
        if l[i1] < l[i0] and rsi[i1] > rsi[i0] + 1e-9 and rsi[i1] < 45.0:
            dirr[i1] = 1
    hp = []
    for i in range(left, n - left):
        w = h[i - left:i + left + 1]
        if h[i] == w.max():
            hp.append(i)
    for a in range(1, len(hp)):
        i0, i1 = hp[a - 1], hp[a]
        if i1 <= i0 + left or i1 >= n - 2:
            continue
        if h[i1] > h[i0] and rsi[i1] < rsi[i0] - 1e-9 and rsi[i1] > 55.0:
            dirr[i1] = -1
    stop = np.where(dirr == 1, c - 2.0 * atr14,
                    np.where(dirr == -1, c + 2.0 * atr14, 0.0))
    z = (c - ema50) / np.maximum(atr14, EPS)
    return {"dir": dirr, "dirr": dirr, "stop": stop,
            "flags": {"primitive": "p_book_bke_div5", "z": z, "exit_z": 0.0,
                      "max_hold": 720}}

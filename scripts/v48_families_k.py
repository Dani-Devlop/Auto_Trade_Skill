#!/usr/bin/env python3
"""v48 VE1 — 16 NEW mining families, K-series (KA..KP), zero tag overlap with
ALL 192 prior prereg tags (collision-proofed in v48_mine_k1.py).
Constructions chosen to be arithmetically DISTINCT from every prior family set
(J-series v471, T/U-series 3M, R/S v46, W/V/X/Y v45, P/Q v33, N-series micro):
  KA e100 ATR-distance        (no prior family used e100 span)
  KB e8/e21/e100 3-way stack  (prior alignments were pairwise booleans)
  KC adx-slope x trade-side   (prior adx families: level bands/slope/mean-cross;
                               slope x SIDE interaction is new)
  KD opening-range position   (first-4-h1-bars UTC day range; prior session
                               families used hour marks/bands, not OR position)
  KE %B mid-cross duration    (prior %B: level buckets/slope; bars-since-cross is new)
  KF rsi own-range position   (prior rsi: level bands/slope/persistence/sma-cross)
  KG macd LINE slope ATR-norm (prior macd: hist persistence/slope/accel, line
                               sign/cross; LINE slope normalized is new)
  KH cross-TF atr ratio h1/d1 (prior ratios: same-TF std or atr14/atr100)
  KI own-bar clv 3-bar slope  (JB was clv LEVEL; UD was 14-bar position slope)
  KJ 120-bar extreme distance (SS was <=0.25 ATR proximity 2-state; 4-state
                               semantic on 120-bar window is distinct)
  KK e100 5-bar ATR slope     (e100 span new; e50 slopes used by TB/JN)
  KL hour-band x 1h return    (session families used bands alone; interaction new)
  KM d1 range quartile rank   (RD was atr LEVEL pctile; range RANK quartiles new)
  KN channel-touch count      (band-touch booleans existed; touch COUNT over 6
                               bars on rolling 24-bar channel is new)
  KO gap-fill state via h1    (TT was d1 gap with/against; fill-STATE is new)
  KP rsi50 cross duration     (UC was rsi-vs-sma state; bars-since-50-cross new)
None = feature unavailable -> row dropped (fail-closed). Side-agnostic except
KC (side interaction BY DESIGN, disclosed in prereg). No volume, no funding,
no OBI/taker (metals volume ABSENT, R45 scope fact).
"""
from __future__ import annotations

import numpy as np

from v33_conventions import DUR, fidx_bisect  # frozen C1 helpers

EPS = 1e-12
TAGS = ("KA KB KC KD KE KF KG KH KI KJ KK KL KM KN KO KP").split()

TAG2KS = {
    "KA": ("e100_far_dn", "e100_dn", "e100_up", "e100_far_up"),
    "KB": ("stack_bull", "stack_bear", "mixed_up", "mixed_dn"),
    "KC": ("rising_up", "rising_dn", "falling_up", "falling_dn"),
    "KD": ("or_above", "or_below", "or_in_top", "or_in_bot"),
    "KE": ("pB_fresh_up", "pB_old_up", "pB_fresh_dn", "pB_old_dn"),
    "KF": ("rsip_lo", "rsip_mlo", "rsip_mhi", "rsip_hi"),
    "KG": ("macd_up_big", "macd_up", "macd_dn", "macd_dn_big"),
    "KH": ("atr_h_hot", "atr_h_warm", "atr_h_cool", "atr_h_dead"),
    "KI": ("clv_steep_up", "clv_up", "clv_dn", "clv_steep_dn"),
    "KJ": ("ext_at_hi", "ext_at_lo", "ext_mid", "ext_between"),
    "KK": ("e100_steep_up", "e100_up", "e100_dn", "e100_steep_dn"),
    "KL": ("asia_up", "asia_dn", "west_up", "west_dn"),
    "KM": ("rng_q1", "rng_q2", "rng_q3", "rng_q4"),
    "KN": ("touch_0", "touch_1", "touch_2", "touch_3p"),
    "KO": ("gap_up_fill", "gap_up_open", "gap_dn_fill", "gap_dn_open"),
    "KP": ("rsi50_fresh_up", "rsi50_old_up", "rsi50_fresh_dn", "rsi50_old_dn"),
}

_KCACHE: dict = {}


def _prep(s):
    """One-time derived indicator attach per series object (e100/e8/e21/macd
    inline; deterministic arithmetic, no learned weights)."""
    key = id(s)
    if key in _KCACHE:
        return
    c = s["c"]
    e8 = prim_ema(c, 8)
    e21 = prim_ema(c, 21)
    e100 = prim_ema(c, 100)
    m12 = prim_ema(c, 12)
    m26 = prim_ema(c, 26)
    macd = m12 - m26
    _KCACHE[key] = {"e8": e8, "e21": e21, "e100": e100, "macd": macd}


def prim_ema(x, n):
    a = 2.0 / (n + 1.0)
    out = np.full(len(x), np.nan)
    if len(x) < n + 2:
        return out
    out[n - 1] = float(np.mean(x[:n]))
    for i in range(n, len(x)):
        out[i] = a * x[i] + (1 - a) * out[i - 1]
    return out


def _fin(*vs):
    return all(v is not None and np.isfinite(v) for v in vs)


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
    e8, e21, e100, macd = kd["e8"], kd["e21"], kd["e100"], kd["macd"]

    if tag == "KA":  # e100 ATR-distance
        if not _fin(e100[j], atr[j]) or atr[j] <= EPS:
            return None
        d = (c[j] - e100[j]) / atr[j]
        return {"e100_far_dn": d <= -2.0, "e100_dn": -2.0 < d <= -0.5,
                "e100_up": 0.5 < d <= 2.0, "e100_far_up": d > 2.0}[k]

    if tag == "KB":  # 3-way ema stack
        if not _fin(e8[j], e21[j], e100[j]):
            return None
        a, b, cc_ = e8[j], e21[j], e100[j]
        if a > b > cc_:
            return k == "stack_bull"
        if a < b < cc_:
            return k == "stack_bear"
        if a > b and b <= cc_:
            return k == "mixed_up"
        return k == "mixed_dn"

    if tag == "KC":  # adx slope x side (side interaction BY DESIGN)
        if j < 40 or not _fin(ind["adx14"][j], ind["adx14"][j - 3]):
            return None
        slope = float(ind["adx14"][j] - ind["adx14"][j - 3])
        if slope >= 1.0:
            return {"rising_up": side == 1, "rising_dn": side == -1,
                    "falling_up": False, "falling_dn": False}[k]
        if slope <= -1.0:
            return {"rising_up": False, "rising_dn": False,
                    "falling_up": side == 1, "falling_dn": side == -1}[k]
        return False  # flat adx: no bucket (disclosed)

    if tag == "KD":  # opening-range position (first 4 completed h1 bars of UTC day)
        tsj = int(h1["ts"][j])
        day0 = tsj - (tsj % 86400)
        day_idx = np.searchsorted(h1["ts"], day0)
        if j - day_idx + 1 < 4:
            return None
        hi4 = float(np.max(h[day_idx:day_idx + 4]))
        lo4 = float(np.min(l[day_idx:day_idx + 4]))
        if hi4 <= lo4:
            return None
        mid = (hi4 + lo4) / 2.0
        cj = float(c[j])
        return {"or_above": cj > hi4, "or_below": cj < lo4,
                "or_in_top": lo4 <= cj <= hi4 and cj >= mid,
                "or_in_bot": lo4 <= cj <= hi4 and cj < mid}[k]

    if tag == "KE":  # %B mid-cross duration
        mid, up, dn = __import__("p2b_primitives").bollinger(c, 20, 2.0)
        if not _fin(up[j], dn[j]) or (up[j] - dn[j]) <= EPS:
            return None
        pB = (c - dn) / np.maximum(up - dn, EPS)
        dur = None
        for m in range(j, max(j - 60, 20), -1):
            if not (_fin(pB[m], pB[m - 1])):
                break
            if (pB[m - 1] - 0.5) * (pB[m] - 0.5) < 0:
                dur = j - m
                break
        if dur is None:
            return None
        above = pB[j] >= 0.5
        return {"pB_fresh_up": above and dur <= 3, "pB_old_up": above and dur > 3,
                "pB_fresh_dn": (not above) and dur <= 3,
                "pB_old_dn": (not above) and dur > 3}[k]

    if tag == "KF":  # rsi own-range position (trailing 200)
        if j < 210:
            return None
        r = ind["rsi14"]
        win = r[j - 199: j + 1]
        lo, hi = float(np.nanmin(win)), float(np.nanmax(win))
        if not _fin(lo, hi) or (hi - lo) <= EPS:
            return None
        p = (float(r[j]) - lo) / (hi - lo)
        return {"rsip_lo": p < 0.2, "rsip_mlo": 0.2 <= p < 0.4,
                "rsip_mhi": 0.6 <= p < 0.8, "rsip_hi": p >= 0.8}[k]

    if tag == "KG":  # macd LINE slope ATR-normalized
        if j < 40 or not _fin(macd[j], macd[j - 3], atr[j]) or atr[j] <= EPS:
            return None
        s = float((macd[j] - macd[j - 3]) / atr[j])
        return {"macd_up_big": s >= 0.15, "macd_up": 0.03 <= s < 0.15,
                "macd_dn": -0.15 < s <= -0.03, "macd_dn_big": s <= -0.15}[k]

    if tag == "KH":  # cross-TF atr ratio h1/d1 (C2: last completed d1 day)
        if d1 is None or d1["_ind"] is None:
            return None
        di = fidx_bisect(d1["ts"], ts, DUR["d1"]) - 1  # last COMPLETED d1 bar
        if di < 20 or not _fin(d1["_ind"]["atr"][di], atr[j]) or d1["_ind"]["atr"][di] <= EPS:
            return None
        ratio = float(atr[j] / d1["_ind"]["atr"][di])
        return {"atr_h_hot": ratio >= 0.35, "atr_h_warm": 0.20 <= ratio < 0.35,
                "atr_h_cool": 0.12 <= ratio < 0.20, "atr_h_dead": ratio < 0.12}[k]

    if tag == "KI":  # own-bar clv 3-bar slope
        rng = h - l
        if np.any(rng[j - 3: j + 1] <= EPS):
            return None
        clv = (c[j] - l[j]) / rng[j] - (c[j - 3] - l[j - 3]) / rng[j - 3]
        if not _fin(clv):
            return None
        return {"clv_steep_up": clv >= 0.5, "clv_up": 0.15 <= clv < 0.5,
                "clv_dn": -0.5 < clv <= -0.15, "clv_steep_dn": clv <= -0.5}[k]

    if tag == "KJ":  # 120-bar extreme distance (4-state)
        if j < 130:
            return None
        rh = float(np.max(h[j - 119: j + 1]))
        rl = float(np.min(l[j - 119: j + 1]))
        if not _fin(atr[j]) or atr[j] <= EPS:
            return None
        # v50.1 XD1 POISONING FIX (owner word POISONING FIX, R144): WE3-KJ-POISON-PASS
        # defect fixed fail-closed - NaN/inf window extremes (rh/rl) or close made
        # every comparison False, so ext_between evaluated True on poisoned bars.
        # Guard returns None (skip) on non-finite inputs. PARITY PRESERVED: on
        # finite inputs the guard never fires => clean-data semantics byte-identical
        # (frozen-gate semantics unchanged; pinned in tests/test_v50_xd_poison_fix.py).
        if not (np.isfinite(rh) and np.isfinite(rl) and np.isfinite(float(c[j]))):
            return None
        d_hi = (rh - float(c[j])) / atr[j]
        d_lo = (float(c[j]) - rl) / atr[j]
        return {"ext_at_hi": d_hi <= 0.5, "ext_at_lo": d_lo <= 0.5,
                "ext_mid": d_hi > 1.5 and d_lo > 1.5,
                "ext_between": not (d_hi <= 0.5 or d_lo <= 0.5 or (d_hi > 1.5 and d_lo > 1.5))}[k]

    if tag == "KK":  # e100 5-bar ATR slope
        if j < 130 or not _fin(e100[j], e100[j - 5], atr[j]) or atr[j] <= EPS:
            return None
        s = float((e100[j] - e100[j - 5]) / atr[j])
        return {"e100_steep_up": s >= 0.20, "e100_up": 0.05 <= s < 0.20,
                "e100_dn": -0.20 < s <= -0.05, "e100_steep_dn": s <= -0.20}[k]

    if tag == "KL":  # hour-band x 1h return interaction
        tsj = int(h1["ts"][j])
        hr = (tsj % 86400) // 3600
        ret = float(c[j] - c[j - 1])
        asia = hr < 8
        west = 12 <= hr < 22
        if not (asia or west) or ret == 0:
            return False  # outside defined bands: no bucket (disclosed)
        return {"asia_up": asia and ret > 0, "asia_dn": asia and ret < 0,
                "west_up": west and ret > 0, "west_dn": west and ret < 0}[k]

    if tag == "KM":  # d1 range quartile rank (trailing 20 completed d1 bars)
        if d1 is None or d1["_ind"] is None:
            return None
        di = fidx_bisect(d1["ts"], ts, DUR["d1"]) - 1
        if di < 25:
            return None
        rngs = d1["h"][di - 19: di + 1] - d1["l"][di - 19: di + 1]
        cur = float(d1["h"][di] - d1["l"][di])
        rk = float(np.mean(rngs < cur))
        return {"rng_q1": rk < 0.25, "rng_q2": 0.25 <= rk < 0.5,
                "rng_q3": 0.5 <= rk < 0.75, "rng_q4": rk >= 0.75}[k]

    if tag == "KN":  # channel-touch count (rolling 24-bar, last 6 bars)
        if j < 40:
            return None
        rh = np.array([float(np.max(h[m - 23: m])) for m in range(j - 5, j + 1)])
        rl = np.array([float(np.min(l[m - 23: m])) for m in range(j - 5, j + 1)])
        touches = 0
        for i, m in enumerate(range(j - 5, j + 1)):
            if float(h[m]) >= rh[i] or float(l[m]) <= rl[i]:
                touches += 1
        return {"touch_0": touches == 0, "touch_1": touches == 1,
                "touch_2": touches == 2, "touch_3p": touches >= 3}[k]

    if tag == "KO":  # gap-fill state via h1 price vs completed d1 gap
        if d1 is None:
            return None
        di = fidx_bisect(d1["ts"], ts, DUR["d1"]) - 1
        if di < 2:
            return None
        P = float(d1["c"][di - 1])
        O = float(d1["o"][di])
        cj = float(c[j])
        if O > P:  # gap-up day
            return {"gap_up_fill": cj <= P, "gap_up_open": cj > P,
                    "gap_dn_fill": False, "gap_dn_open": False}[k]
        if O < P:  # gap-down day
            return {"gap_up_fill": False, "gap_up_open": False,
                    "gap_dn_fill": cj >= P, "gap_dn_open": cj < P}[k]
        return False  # flat open: no gap state (disclosed)

    if tag == "KP":  # rsi50 cross duration
        r = ind["rsi14"]
        dur = None
        for m in range(j, max(j - 60, 30), -1):
            if not (_fin(r[m], r[m - 1])):
                break
            if (r[m - 1] - 50.0) * (r[m] - 50.0) < 0:
                dur = j - m
                break
        if dur is None:
            return None
        above = float(r[j]) >= 50.0
        return {"rsi50_fresh_up": above and dur <= 3, "rsi50_old_up": above and dur > 3,
                "rsi50_fresh_dn": (not above) and dur <= 3,
                "rsi50_old_dn": (not above) and dur > 3}[k]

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

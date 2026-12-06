"""Candidate rule implementations (R2 registry). Each rule: signal(s, i, params)
-> None | {side, sl_price, tp_r?/tp_price?, trail?, max_bars?}, plus param grid
for walk-forward and perturbation. No lookahead: signal sees bars <= i only.
"""
from __future__ import annotations

import math

from research_engine import get_adx, get_series_ind, supertrend_band


# ---------------------------------------------------------------- helpers ---
def _nan(v: float) -> bool:
    return v is None or (isinstance(v, float) and math.isnan(v))


def _body(i, s):
    return abs(s.c[i] - s.o[i]) if not s.close_only else 0.0


def _hammer(i, s) -> bool:
    rng = s.h[i] - s.l[i]
    if rng <= 0:
        return False
    body = abs(s.c[i] - s.o[i])
    lower = min(s.c[i], s.o[i]) - s.l[i]
    close_pos = (s.c[i] - s.l[i]) / rng
    return lower >= 2 * max(body, 1e-12) and close_pos >= 0.75


def _shooting_star(i, s) -> bool:
    rng = s.h[i] - s.l[i]
    if rng <= 0:
        return False
    body = abs(s.c[i] - s.o[i])
    upper = s.h[i] - max(s.c[i], s.o[i])
    close_pos = (s.c[i] - s.l[i]) / rng
    return upper >= 2 * max(body, 1e-12) and close_pos <= 0.25


def _bull_engulf(i, s) -> bool:
    return (not s.close_only and s.c[i] > s.o[i] and s.c[i - 1] < s.o[i - 1]
            and s.c[i] >= s.o[i - 1] and s.o[i] <= s.c[i - 1])


def _bear_engulf(i, s) -> bool:
    return (not s.close_only and s.c[i] < s.o[i] and s.c[i - 1] > s.o[i - 1]
            and s.c[i] <= s.o[i - 1] and s.o[i] >= s.c[i - 1])


# ------------------------------------------------------------ 1. RY-MA-CROSS
def ry_ma_cross(s, i, p):
    fast = get_series_ind(s, "sma", p["fast_ma"])
    slow = get_series_ind(s, "sma", p["slow_ma"])
    if i < p["slow_ma"] + 1 or _nan(fast[i - 1]) or _nan(slow[i - 1]):
        return None
    if fast[i - 1] <= slow[i - 1] and fast[i] > slow[i]:
        return {"side": "long", "trail": {"period": p["atr_period"], "mult": p["atr_mult"]}}
    if fast[i - 1] >= slow[i - 1] and fast[i] < slow[i]:
        return {"side": "short", "trail": {"period": p["atr_period"], "mult": p["atr_mult"]}}
    return None


RY_MA_CROSS_GRID = [{"fast_ma": 50, "slow_ma": 200, "atr_period": 20, "atr_mult": m}
                    for m in (2.5, 3.0, 3.5)]


# --------------------------------------------------------- 2. BP-MA-CROSS1020
def bp_ma_cross(s, i, p):
    fast = get_series_ind(s, "ema", p["fast_ma"])
    slow = get_series_ind(s, "ema", p["slow_ma"])
    if i < p["slow_ma"] + 1 or _nan(fast[i - 1]) or _nan(slow[i - 1]):
        return None
    atr = s.atr(i, 14)
    if atr <= 0:
        return None
    px = s.c[i]
    if fast[i - 1] <= slow[i - 1] and fast[i] > slow[i]:
        return {"side": "long", "sl_price": px - p["stop_frac_atr"] * atr, "tp_r": p["target_r"]}
    if fast[i - 1] >= slow[i - 1] and fast[i] < slow[i]:
        return {"side": "short", "sl_price": px + p["stop_frac_atr"] * atr, "tp_r": p["target_r"]}
    return None


BP_MA_CROSS_GRID = [{"fast_ma": 10, "slow_ma": 20, "stop_frac_atr": a, "target_r": 2.0}
                    for a in (1.0, 1.5)]


# ----------------------------------------------------------- 3. BP-MA-RIBBON
def bp_ribbon(s, i, p):
    m1 = get_series_ind(s, "sma", p["ma1"])
    m2 = get_series_ind(s, "sma", p["ma2"])
    m3 = get_series_ind(s, "sma", p["ma3"])
    if i < p["ma3"] + 2 or _nan(m3[i - 1]):
        return None
    atr = s.atr(i, 14)
    if atr <= 0:
        return None
    px = s.c[i]
    up = m1[i] > m2[i] > m3[i] and m3[i] > m3[i - 1]
    dn = m1[i] < m2[i] < m3[i] and m3[i] < m3[i - 1]
    touched_m2 = (s.l[i] <= m2[i] if not s.close_only else px <= m2[i] * 1.002)
    touched_m2s = (s.h[i] >= m2[i] if not s.close_only else px >= m2[i] * 0.998)
    if up and touched_m2 and px > m3[i]:
        return {"side": "long", "sl_price": px - p["atr_stop"] * atr, "tp_r": p["target_r"]}
    if dn and touched_m2s and px < m3[i]:
        return {"side": "short", "sl_price": px + p["atr_stop"] * atr, "tp_r": p["target_r"]}
    return None


BP_RIBBON_GRID = [{"ma1": 10, "ma2": 20, "ma3": 50, "atr_stop": a, "target_r": 2.0}
                  for a in (1.2, 1.5)]


# ------------------------------------------------------- 4. RY-MAE-20MA-CANDLE
def ry_mae(s, i, p):
    trend = get_series_ind(s, "ema", p["trend_ema"])
    value = get_series_ind(s, "ema", p["value_ma"])
    if i < p["trend_ema"] + 6 or _nan(trend[i - 5]):
        return None
    atr = s.atr(i, p["atr_period"])
    if atr <= 0:
        return None
    px = s.c[i]
    pulled = (s.l[i] <= value[i] * 1.002 if not s.close_only else px <= value[i] * 1.003)
    pulled_s = (s.h[i] >= value[i] * 0.998 if not s.close_only else px >= value[i] * 0.997)
    up_ctx = px > trend[i] and trend[i] > trend[i - 5]
    dn_ctx = px < trend[i] and trend[i] < trend[i - 5]
    if up_ctx and pulled:
        trig = _hammer(i, s) or _bull_engulf(i, s) or \
            (s.close_only and px > s.c[i - 1] > s.c[i - 2])
        if trig:
            stop = min(s.l[i], px - atr) if not s.close_only else px - atr
            return {"side": "long", "sl_price": stop, "tp_r": p["target_r"]}
    if dn_ctx and pulled_s:
        trig = _shooting_star(i, s) or _bear_engulf(i, s) or \
            (s.close_only and px < s.c[i - 1] < s.c[i - 2])
        if trig:
            stop = max(s.h[i], px + atr) if not s.close_only else px + atr
            return {"side": "short", "sl_price": stop, "tp_r": p["target_r"]}
    return None


RY_MAE_GRID = [{"trend_ema": 200, "value_ma": 20, "atr_period": 14, "target_r": r}
               for r in (2.0, 3.0)]


# ------------------------------------------------------ 5. RY-INSIDEBAR-BREAK
def ry_insidebar(s, i, p):
    if s.close_only or i < 3:
        return None
    ma = get_series_ind(s, "sma", p["trend_ma"])
    if _nan(ma[i - 1]):
        return None
    atr = s.atr(i, 14)
    # mother bar i-2, inside bar i-1, breakout bar i
    mother, inside = i - 2, i - 1
    is_inside = s.h[inside] < s.h[mother] and s.l[inside] > s.l[mother]
    if not is_inside:
        return None
    px = s.c[i]
    if px > ma[i] and s.h[i] > s.h[mother]:
        return {"side": "long", "sl_price": s.l[mother], "tp_r": p["target_r"]}
    if px < ma[i] and s.l[i] < s.l[mother]:
        return {"side": "short", "sl_price": s.h[mother], "tp_r": p["target_r"]}
    return None


RY_INSIDE_GRID = [{"trend_ma": 50, "target_r": 2.0}]


# ------------------------------------------------------- 6. TV-SUPERTREND-10-3
def tv_supertrend(s, i, p):
    if i < p["atr_period"] + 2:
        return None
    band, d = supertrend_band(s, p["atr_period"], p["atr_mult"])[i]
    prev_band, prev_d = supertrend_band(s, p["atr_period"], p["atr_mult"])[i - 1]
    if d == prev_d:
        return None
    if p.get("exit_mode") == "target2r":
        atr = s.atr(i, p["atr_period"])
        if d == 1:
            return {"side": "long", "sl_price": band, "tp_price": s.c[i] + 2 * (s.c[i] - band)}
        return {"side": "short", "sl_price": band, "tp_price": s.c[i] - 2 * (band - s.c[i])}
    return {"side": "long" if d == 1 else "short",
            "trail": {"period": p["atr_period"], "mult": p["atr_mult"]}}


TV_ST_GRID = [{"atr_period": p_, "atr_mult": m, "exit_mode": e}
              for p_ in (10, 14) for m in (3.0,) for e in ("trail", "target2r")]


# ------------------------------------------------------- 7. ICT-SWEEP-RECLAIM
def ict_sweep(s, i, p):
    if s.close_only or i < p["swing_len"] + 2:
        return None
    atr = s.atr(i, 14)
    if atr <= 0:
        return None
    lo = min(s.l[i - p["swing_len"]:i])
    hi = max(s.h[i - p["swing_len"]:i])
    # bearish sweep of prior swing low, reclaimed on close -> long
    if s.l[i] < lo - 0.05 * atr and s.c[i] > lo:
        return {"side": "long", "sl_price": s.l[i] - 0.1 * atr, "tp_r": p["target_r"]}
    # bullish sweep of prior swing high, reclaimed -> short
    if s.h[i] > hi + 0.05 * atr and s.c[i] < hi:
        return {"side": "short", "sl_price": s.h[i] + 0.1 * atr, "tp_r": p["target_r"]}
    return None


ICT_SWEEP_GRID = [{"swing_len": n, "target_r": r} for n in (20, 30) for r in (1.5, 2.0)]


# ------------------------------------------------------- 8. ICT-FVG-RETRACE
def ict_fvg(s, i, p):
    """Bullish: displacement candle d in (i-wait..i-2) created gap [h[d-2], l[d]];
    signal when price retraces to consequent encroachment (gap mid)."""
    if s.close_only or i < 6:
        return None
    atr = s.atr(i, p["atr_period"])
    if atr <= 0:
        return None
    lo_bound = max(4, i - p.get("max_wait_bars", 40))
    for d in range(i - 2, lo_bound, -1):
        body = abs(s.c[d] - s.o[d])
        if body < p["displacement_atr"] * s.atr(d, p["atr_period"]):
            continue
        if s.c[d] > s.o[d] and s.l[d] > s.h[d - 2]:
            gap_lo, gap_hi = s.h[d - 2], s.l[d]
            mid = (gap_lo + gap_hi) / 2
            # any touch of encroachment since the gap formed (incl. this bar)
            touched = s.l[i] <= mid
            if touched and s.c[i] > gap_lo and min(s.l[d + 1:i], default=1e18) > gap_lo:
                return {"side": "long", "sl_price": gap_lo - 0.1 * atr, "tp_r": p["target_r"]}
        elif s.c[d] < s.o[d] and s.h[d] < s.l[d - 2]:
            gap_lo, gap_hi = s.h[d], s.l[d - 2]
            mid = (gap_lo + gap_hi) / 2
            touched = s.h[i] >= mid
            if touched and s.c[i] < gap_hi and max(s.h[d + 1:i], default=0) < gap_hi:
                return {"side": "short", "sl_price": gap_hi + 0.1 * atr, "tp_r": p["target_r"]}
    return None


ICT_FVG_GRID = [{"displacement_atr": d, "atr_period": 14, "target_r": r,
                 "max_wait_bars": 40} for d in (1.5,) for r in (1.5, 2.0)]


# -------------------------------------------------------- 9. ICT-OB-RETEST
def ict_ob(s, i, p):
    if s.close_only or i < 6:
        return None
    atr = s.atr(i, p["atr_period"])
    if atr <= 0:
        return None
    # look back for a displacement bar and its preceding opposite candle (OB)
    for d in range(i - 2, max(i - 12, 3), -1):
        body = abs(s.c[d] - s.o[d])
        if body < p["displacement_atr"] * atr:
            continue
        if s.c[d] > s.o[d]:          # bullish displacement
            k = d - 1
            while k > 1 and s.c[k] > s.o[k]:
                k -= 1               # walk back to last bearish candle = OB
            zone_lo, zone_hi = s.l[k], s.h[k]
            if zone_lo <= s.l[i] <= zone_hi and s.c[i] > zone_lo:
                return {"side": "long", "sl_price": zone_lo - 0.1 * atr, "tp_r": p["target_r"]}
        elif s.c[d] < s.o[d]:        # bearish displacement
            k = d - 1
            while k > 1 and s.c[k] < s.o[k]:
                k -= 1               # last bullish candle = OB
            zone_lo, zone_hi = s.l[k], s.h[k]
            if zone_lo <= s.h[i] <= zone_hi and s.c[i] < zone_hi:
                return {"side": "short", "sl_price": zone_hi + 0.1 * atr, "tp_r": p["target_r"]}
    return None


ICT_OB_GRID = [{"displacement_atr": d, "atr_period": 14, "target_r": 2.0}
               for d in (1.5, 2.0)]


# ------------------------------------------------------- 10-13 session rules
def _day_range_bounds(s, i, p):
    """Range high/low from first p['range_hours'] 1h bars of the UTC day of bar i."""
    ts = s.ts[i]
    day0 = ts - (ts % 86400)
    start_bars = [k for k in range(max(0, i - 30), i)
                  if day0 <= s.ts[k] < day0 + p["range_hours"] * 3600]
    if len(start_bars) < p["range_hours"] or s.ts[i] < day0 + (p["range_hours"] + 1) * 3600:
        return None
    rh = max(s.h[k] for k in start_bars)
    rl = min(s.l[k] for k in start_bars)
    return rh, rl, day0


def smb_rangebreak(s, i, p):
    if s.close_only or s.interval != "1h":
        return None
    bounds = _day_range_bounds(s, i, p)
    if bounds is None:
        return None
    rh, rl, day0 = bounds
    px = s.c[i]
    bars_left = int((day0 + 86400 - s.ts[i]) / 3600)
    if s.c[i - 1] <= rh and px > rh:
        return {"side": "long", "sl_price": rl, "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    if s.c[i - 1] >= rl and px < rl:
        return {"side": "short", "sl_price": rh, "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    return None


SMB_RB_GRID = [{"range_hours": h, "target_r": r} for h in (4, 6) for r in (1.5, 2.0)]


def smb_retest(s, i, p):
    if s.close_only or s.interval != "1h":
        return None
    bounds = _day_range_bounds(s, i, p)
    if bounds is None:
        return None
    rh, rl, day0 = bounds
    px = s.c[i]
    bars_left = int((day0 + 86400 - s.ts[i]) / 3600)
    # upside break within last p['max_retest_bars'], retest of rh, TURN candle now
    for j in range(max(2, i - p["max_retest_bars"]), i):
        if s.c[j] > rh and s.c[j - 1] <= rh:                    # break bar
            if any(s.l[k] <= rh for k in range(j + 1, i + 1)):  # retest happened
                if px > rh and s.c[i] >= s.o[i]:                # turn candle
                    stop = min(s.l[k] for k in range(j + 1, i + 1))
                    return {"side": "long", "sl_price": stop - 0.05 * (rh - rl),
                            "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    for j in range(max(2, i - p["max_retest_bars"]), i):
        if s.c[j] < rl and s.c[j - 1] >= rl:
            if any(s.h[k] >= rl for k in range(j + 1, i + 1)):
                if px < rl and s.c[i] <= s.o[i]:
                    stop = max(s.h[k] for k in range(j + 1, i + 1))
                    return {"side": "short", "sl_price": stop + 0.05 * (rh - rl),
                            "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    return None


SMB_RT_GRID = [{"range_hours": 4, "max_retest_bars": m, "target_r": 2.0}
               for m in (4, 6)]


def smb_failed_break(s, i, p):
    if s.close_only or s.interval != "1h":
        return None
    bounds = _day_range_bounds(s, i, p)
    if bounds is None:
        return None
    rh, rl, day0 = bounds
    bars_left = int((day0 + 86400 - s.ts[i]) / 3600)
    # upside break then close back inside => short toward range low
    for j in range(max(2, i - p["max_wait_bars"]), i):
        if s.c[j] > rh and s.c[j - 1] <= rh:
            if s.c[i] < rh:
                stop = max(s.h[k] for k in range(j, i + 1)) + 0.05 * (rh - rl)
                return {"side": "short", "sl_price": stop, "tp_price": rl,
                        "max_bars": max(bars_left, 1)}
    for j in range(max(2, i - p["max_wait_bars"]), i):
        if s.c[j] < rl and s.c[j - 1] >= rl:
            if s.c[i] > rl:
                stop = min(s.l[k] for k in range(j, i + 1)) - 0.05 * (rh - rl)
                return {"side": "long", "sl_price": stop, "tp_price": rh,
                        "max_bars": max(bars_left, 1)}
    return None


SMB_FB_GRID = [{"range_hours": h, "max_wait_bars": m} for h in (4, 6) for m in (6,)]


def orb_30m(s, i, p):
    if s.close_only or s.interval != "1h":
        return None
    bounds = _day_range_bounds(s, i, p)
    if bounds is None:
        return None
    rh, rl, day0 = bounds
    px = s.c[i]
    bars_left = int((day0 + 86400 - s.ts[i]) / 3600)
    if p.get("volume_filter") and sum(s.v[max(0, i - p["range_bars"]):i]) <= 0:
        return None
    if s.c[i - 1] <= rh and px > rh:
        return {"side": "long", "sl_price": rl, "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    if s.c[i - 1] >= rl and px < rl:
        return {"side": "short", "sl_price": rh, "tp_r": p["target_r"], "max_bars": max(bars_left, 1)}
    return None


ORB_GRID = [{"range_bars": 4, "range_hours": 4, "target_r": 2.0, "volume_filter": True}]


# ----------------------------------------------------------- 14 MURPHY-MA-SLOPE
def murphy_ma_slope(s, i, p):
    ma = get_series_ind(s, "sma", p["sma"])
    if i < p["sma"] + p["slope_lookback"] + 3 or _nan(ma[i - p["slope_lookback"]]):
        return None
    atr = s.atr(i, p["atr_period"])
    if atr <= 0:
        return None
    px = s.c[i]
    slope_up = ma[i] > ma[i - p["slope_lookback"]]
    slope_dn = ma[i] < ma[i - p["slope_lookback"]]
    pull_dn = px < s.c[i - 1] < s.c[i - 2] < s.c[i - 3]
    pull_up = px > s.c[i - 1] > s.c[i - 2] > s.c[i - 3]
    if slope_up and px > ma[i] * 0.995 and pull_dn:
        return {"side": "long", "sl_price": px - p["stop_frac_atr"] * atr, "tp_r": p["target_r"]}
    if slope_dn and px < ma[i] * 1.005 and pull_up:
        return {"side": "short", "sl_price": px + p["stop_frac_atr"] * atr, "tp_r": p["target_r"]}
    return None


MURPHY_SLOPE_GRID = [{"sma": 50, "slope_lookback": 5, "atr_period": 22,
                      "stop_frac_atr": a, "target_r": 2.0} for a in (1.2, 1.5)]


# ------------------------------------------------------------- 15 MURPHY-ADX25
def _di_arrays(s, period):
    key = "di%d" % period
    if key in s.ind:
        return s.ind[key]
    n = s.n
    plus, minus, tr = [0.0] * n, [0.0] * n, [0.0] * n
    for k in range(1, n):
        up, dn = s.h[k] - s.h[k - 1], s.l[k - 1] - s.l[k]
        plus[k] = up if up > dn and up > 0 else 0.0
        minus[k] = dn if dn > up and dn > 0 else 0.0
        prev_c = s.c[k - 1]
        tr[k] = max(s.h[k] - s.l[k], abs(s.h[k] - prev_c), abs(s.l[k] - prev_c))
    dp = [float("nan")] * n
    dm = [float("nan")] * n
    for k in range(period, n):
        w = sum(tr[k - period + 1:k + 1])
        if w > 0:
            dp[k] = 100 * sum(plus[k - period + 1:k + 1]) / w
            dm[k] = 100 * sum(minus[k - period + 1:k + 1]) / w
    s.ind[key] = (dp, dm)
    return s.ind[key]


def murphy_adx(s, i, p):
    if s.close_only or i < p["adx_period"] * 2 + 2:
        return None
    adx = get_adx(s, p["adx_period"])
    dp, dm = _di_arrays(s, p["adx_period"])
    if _nan(adx[i]) or _nan(dp[i]):
        return None
    atr = s.atr(i, 14)
    if atr <= 0:
        return None
    px = s.c[i]
    if adx[i] >= p["adx_min"] and dp[i] > dm[i] and px > s.c[i - 1]:
        return {"side": "long", "sl_price": px - p["atr_stop"] * atr, "tp_r": p["target_r"]}
    if adx[i] >= p["adx_min"] and dm[i] > dp[i] and px < s.c[i - 1]:
        return {"side": "short", "sl_price": px + p["atr_stop"] * atr, "tp_r": p["target_r"]}
    return None


MURPHY_ADX_GRID = [{"adx_period": 14, "adx_min": m, "atr_stop": 1.5, "target_r": 2.0}
                   for m in (25.0,)]


# ------------------------------------------------------ 16 ELDER-TRIPLE-SCREEN
def _weekly_ema_state(s, period):
    key = "we%d" % period
    if key in s.ind:
        return s.ind[key]
    # bucket by ISO week (604800s), compute weekly close + EMA, map back per day
    weekly_c, idx = [], {}
    wk = None
    for k in range(s.n):
        w = s.ts[k] // 604800
        if w != wk:
            weekly_c.append(s.c[k])
            wk = w
        idx[k] = len(weekly_c) - 1
    e = ema_simple(weekly_c, period)
    state = [float("nan")] * s.n
    for k in range(s.n):
        wi = idx[k]
        # use last COMPLETED week's close vs its EMA
        if wi - 1 >= period:
            state[k] = 1 if weekly_c[wi - 1] > e[wi - 1] else -1
    s.ind[key] = state
    return state


def ema_simple(arr, period):
    k = 2.0 / (period + 1)
    out, e = [], arr[0]
    for x in arr:
        e = x * k + e * (1 - k)
        out.append(e)
    return out


def elder_triple(s, i, p):
    weekly = _weekly_ema_state(s, p["weekly_ema"])
    d_ema = get_series_ind(s, "ema", p["daily_ema"])
    if i < p["daily_ema"] + 2 or _nan(weekly[i]):
        return None
    atr = s.atr(i, p["atr_period"])
    if atr <= 0:
        return None
    px = s.c[i]
    if weekly[i] == 1 and d_ema[i - 1] >= s.c[i - 1] and px > d_ema[i]:
        return {"side": "long", "sl_price": px - atr, "tp_r": p["target_r"]}
    if weekly[i] == -1 and d_ema[i - 1] <= s.c[i - 1] and px < d_ema[i]:
        return {"side": "short", "sl_price": px + atr, "tp_r": p["target_r"]}
    return None


ELDER_GRID = [{"weekly_ema": 26, "daily_ema": 13, "atr_period": 22, "target_r": 2.0}]


# --------------------------------------------------------- 17 BROOKS-2ND-ENTRY
def brooks_2nd(s, i, p):
    e = get_series_ind(s, "ema", p["ema"])
    if i < p["ema"] + 2 or _nan(e[i - 1]):
        return None
    atr = s.atr(i, 14)
    if atr <= 0:
        return None
    px = s.c[i]
    slope_up = e[i] > e[i - 3]
    slope_dn = e[i] < e[i - 3]
    # count consecutive closes below EMA in an uptrend (pullback depth)
    below = 0
    k = i
    while k > 1 and s.c[k] < e[k] and below <= p["max_pullback_bars"]:
        below += 1
        k -= 1
    above = 0
    k = i
    while k > 1 and s.c[k] > e[k] and above <= p["max_pullback_bars"]:
        above += 1
        k -= 1
    # count closes below/above EMA strictly BEFORE bar i (current bar excluded)
    below, kb = 0, i - 1
    while kb > 1 and s.c[kb] < e[kb] and below <= p["max_pullback_bars"]:
        below += 1
        kb -= 1
    above, ka = 0, i - 1
    while ka > 1 and s.c[ka] > e[ka] and above <= p["max_pullback_bars"]:
        above += 1
        ka -= 1
    if slope_up and px > e[i] and px > s.c[i - 1] and 2 <= below <= p["max_pullback_bars"]:
        # reclaim close after >=2 closes below EMA = second-entry trigger
        pull_low = min(s.l[kb + 1:i]) if not s.close_only else min(s.c[kb + 1:i])
        return {"side": "long", "sl_price": pull_low, "tp_r": p["target_r"]}
    if slope_dn and px < e[i] and px < s.c[i - 1] and 2 <= above <= p["max_pullback_bars"]:
        pull_high = max(s.h[ka + 1:i]) if not s.close_only else max(s.c[ka + 1:i])
        return {"side": "short", "sl_price": pull_high, "tp_r": p["target_r"]}
    return None


BROOKS_GRID = [{"ema": 20, "max_pullback_bars": m, "target_r": 2.0} for m in (8,)]



# ------------------------------------------ RY-MA-CROSS-50-200-STAGE variant
# Rayner's own stage doctrine (price-action guide): trade trend systems only in
# advancing/declining stages — 200MA slope must confirm the cross direction.
# Pre-registered in curriculum_extractions.md as RY-STAGE-FILTER-200 usage.
def ry_ma_cross_stage(s, i, p):
    base = ry_ma_cross(s, i, p)
    if base is None:
        return None
    slow = get_series_ind(s, "sma", p["slow_ma"])
    slope_up = slow[i] > slow[i - p.get("slope_lookback", 10)]
    slope_dn = slow[i] < slow[i - p.get("slope_lookback", 10)]
    if base["side"] == "long" and slope_up:
        return base
    if base["side"] == "short" and slope_dn:
        return base
    return None


RY_MA_CROSS_STAGE_GRID = [{"fast_ma": 50, "slow_ma": 200, "atr_period": 20,
                           "atr_mult": m, "slope_lookback": sl}
                          for m in (2.5, 3.0, 3.5) for sl in (10,)]


# ------------------------------------------------------------- registry map --
RULES = {
    "RY-MA-CROSS-50-200": (ry_ma_cross, RY_MA_CROSS_GRID, ["1d"]),
    "RY-MA-CROSS-50-200-STAGE": (ry_ma_cross_stage, RY_MA_CROSS_STAGE_GRID, ["1d"]),
    "BP-MA-CROSS-10-20": (bp_ma_cross, BP_MA_CROSS_GRID, ["1d"]),
    "BP-MA-RIBBON-10-20-50": (bp_ribbon, BP_RIBBON_GRID, ["1d"]),
    "RY-MAE-20MA-CANDLE": (ry_mae, RY_MAE_GRID, ["1d"]),
    "RY-INSIDEBAR-BREAK": (ry_insidebar, RY_INSIDE_GRID, ["1d", "1h"]),  # Rayner daily; 1h adds occurrences
    "TV-SUPERTREND-10-3": (tv_supertrend, TV_ST_GRID, ["1d", "1h"]),
    "ICT-SWEEP-RECLAIM": (ict_sweep, ICT_SWEEP_GRID, ["1d", "1h"]),
    "ICT-FVG-RETRACE": (ict_fvg, ICT_FVG_GRID, ["1d", "1h"]),
    "ICT-OB-RETEST": (ict_ob, ICT_OB_GRID, ["1d", "1h"]),
    "SMB-RANGEBREAK": (smb_rangebreak, SMB_RB_GRID, ["1h"]),
    "SMB-RETEST-RECLAIM": (smb_retest, SMB_RT_GRID, ["1h"]),
    "SMB-FAILED-BREAK": (smb_failed_break, SMB_FB_GRID, ["1h"]),
    "ORB-S-30M": (orb_30m, ORB_GRID, ["1h"]),
    "MURPHY-MA-SLOPE": (murphy_ma_slope, MURPHY_SLOPE_GRID, ["1d"]),
    "MURPHY-ADX25": (murphy_adx, MURPHY_ADX_GRID, ["1d", "1h"]),
    "ELDER-TRIPLE-SCREEN": (elder_triple, ELDER_GRID, ["1d"]),
    "BROOKS-2ND-ENTRY": (brooks_2nd, BROOKS_GRID, ["1d"]),
}

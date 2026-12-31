#!/usr/bin/env python3
"""v75 MH0-MH4 — ENTRY-QUALITY SCORER REFINEMENT (confluence layer).
Base = entry_quality_v68.score_entry (carried weights, disclosed).
Refinement = prereg-pinned ICT/PA confluence bonus (heuristic, disclosed,
NOT validated-claim). Thresholds UNCHANGED: LIVE strict 0.65 / DEMO 0.45
(R246 carried; stricter-only policy — no bar movement).
No lookahead: all features computed on completed bars only (R220)."""
import numpy as np

W_ICT = 0.10   # prereg-pinned heuristic weight (v75_mh_prereg)
W_PA = 0.05    # prereg-pinned heuristic weight (v75_mh_prereg)

def swing_level(highs, lows, n=20):
    if len(highs) < n + 1:
        return None
    return float(np.max(highs[-n - 1:-1])), float(np.min(lows[-n - 1:-1]))

def fvg_flag(bars, side, lookback=20):
    """Fair-value-gap presence aligned with side in last `lookback` bars."""
    b = bars[-lookback:]
    for i in range(2, len(b)):
        if side > 0 and b[i - 2][2] < b[i][1]:      # bullish FVG: low[i] > high[i-2]
            return 1.0
        if side < 0 and b[i - 2][1] > b[i][2]:      # bearish FVG: high[i] < low[i-2]
            return 1.0
    return 0.0

def sweep_reclaim_flag(bars, side):
    """Liquidity-sweep-and-reclaim: prior bar pierced swing then closed back."""
    if len(bars) < 22:
        return 0.0
    win = bars[-22:-1]
    prev = bars[-2]
    hi = max(b[2] for b in win[:-1])
    lo = min(b[1] for b in win[:-1])
    if side > 0 and prev[1] < lo and prev[4] > lo:
        return 1.0
    if side < 0 and prev[2] > hi and prev[4] < hi:
        return 1.0
    return 0.0

def ict_confluence(bars, side, atr):
    if atr is None or not np.isfinite(atr) or atr <= 0 or len(bars) < 25:
        return 0.0
    highs = np.array([b[2] for b in bars], dtype=float)
    lows = np.array([b[1] for b in bars], dtype=float)
    sw = swing_level(highs, lows, 20)
    close = float(bars[-1][4])
    score = 0.0
    if sw is not None:
        ob_level = sw[0] if side > 0 else sw[1]
        dist = abs(close - ob_level) / atr
        if dist <= 0.5:
            score += 1.0
        elif dist <= 1.0:
            score += 0.5
    score += 0.5 * fvg_flag(bars, side)
    score += 0.5 * sweep_reclaim_flag(bars, side)
    return float(min(1.0, score / 1.5))

def pa_confluence(bars, side):
    """Inside-bar / narrow-range / tail-alignment flags on completed bars."""
    if len(bars) < 3:
        return 0.0
    score = 0.0
    last, prev = bars[-1], bars[-2]
    if prev[1] >= prev[0] and prev[2] <= prev[0]:  # inside-bar shape on prev
        score += 0.5
    rng_last = last[2] - last[1]
    rng_prev = prev[2] - prev[1]
    if rng_prev > 0 and rng_last < 0.5 * rng_prev:
        score += 0.25  # narrow-range contraction
    body = abs(last[4] - last[3])
    rng = max(rng_last, 1e-12)
    lower_tail = min(last[3], last[4]) - last[1]
    upper_tail = last[2] - max(last[3], last[4])
    if side > 0 and lower_tail / rng >= 0.5 and body / rng <= 0.4:
        score += 0.25
    if side < 0 and upper_tail / rng >= 0.5 and body / rng <= 0.4:
        score += 0.25
    return float(min(1.0, score))

def score_v75(eq_base: float, bars, side: int, atr) -> float:
    """Confluence-refined score in [0,1]: base carried + pinned ICT/PA bonus."""
    base = float(min(max(eq_base, 0.0), 1.0))
    ict = ict_confluence(bars, side, atr)
    pa = pa_confluence(bars, side)
    refined = base * (1.0 - W_ICT - W_PA) + W_ICT * ict + W_PA * pa
    return float(min(max(refined, 0.0), 1.0))

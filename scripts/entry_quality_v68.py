#!/usr/bin/env python3
"""v68 IE0/IE1 — ENTRY-QUALITY CONFLUENCE SCORER (R246): score entries, don't
kill the universe.

score_entry(...) -> float in [0,1] combining six confluence components, each
computed ONLY from data at or before the entry bar close (completed-bar R220,
no lookahead). Engine-aligned: uses vb.indicators keys (ema50/adx14/atr) and
p2b_primitives.pct_rank (rolling percentile over the PAST window only, engine
semantics) and v10_battery.SESSION_HOURS buckets.

Components (weights disclosed, deterministic):
  trend_align   0.25  EMA50 side + ADX strength
  entry_zone    0.20  proximity to the optimal pullback zone (0.5-1.5 ATR from
                      EMA50): peak inside zone, decaying outside
  regime_match  0.15  ADX regime consistent with the entry side (trend entries
                      score higher when ADX rising; fades when ADX<20)
  session_q     0.15  overlap 1.0; london or ny 0.8; asia 0.5; kill/other 0.2
                      (mirrors v10_battery.SESSION_HOURS buckets)
  d1_bias       0.15  D1 completed-bar bias (vb.d1_bias_map semantics) agrees
  vol_state     0.10  ATR pct_rank sane (not climax-extreme; pct_rank past-only)

Thresholds (IE1, disclosed): LIVE strict >= 0.65 ; DEMO relaxed >= 0.45.
Thresholds are RANKING gates, not universe-killers (R246): cells failing them
stay in the universe; only their entries get filtered at execution time.

Pins: tests/test_v68_entry_quality.py (bounds, determinism, weights sum,
thresholds constants, no-lookahead of pct_rank semantics).
"""
from __future__ import annotations

import numpy as np

WEIGHTS = {
    "trend_align": 0.25, "entry_zone": 0.20, "regime_match": 0.15,
    "session_q": 0.15, "d1_bias": 0.15, "vol_state": 0.10,
}
LIVE_STRICT = 0.65
DEMO_RELAXED = 0.45

# v10_battery.SESSION_HOURS mirror (verbatim buckets)
_SESSION_HOURS = {
    "london": (7, 16), "ny": (12, 21), "overlap": (12, 16),
    "kill_london": (7, 10), "kill_ny": (12, 15), "asia": (0, 9),
}
SESSION_Q = {"overlap": 1.0, "london": 0.8, "ny": 0.8, "asia": 0.5, "other": 0.2}


def session_quality_series(ts: np.ndarray) -> np.ndarray:
    """Per-bar session quality from UTC hour-of-day (SESSION_HOURS mirror).
    Priority: overlap > london > ny > asia > other. Vectorized, no lookahead."""
    hh = (np.asarray(ts) % 86400) // 3600
    q = np.full(len(hh), SESSION_Q["other"], dtype=np.float64)
    lo, hi = _SESSION_HOURS["asia"]
    q[(hh >= lo) & (hh < hi)] = SESSION_Q["asia"]
    lo, hi = _SESSION_HOURS["ny"]
    q[(hh >= lo) & (hh < hi)] = SESSION_Q["ny"]
    lo, hi = _SESSION_HOURS["london"]
    q[(hh >= lo) & (hh < hi)] = SESSION_Q["london"]
    lo, hi = _SESSION_HOURS["overlap"]
    q[(hh >= lo) & (hh < hi)] = SESSION_Q["overlap"]
    return q


def _trend_align(side: int, c: float, ema50: float, adx: float) -> float:
    if not np.isfinite(ema50):
        return 0.3
    dir_ok = 1.0 if (c - ema50) * side > 0 else 0.2
    strength = 1.0 if (np.isfinite(adx) and adx >= 25) else (
        0.6 if (np.isfinite(adx) and adx >= 20) else 0.3)
    return 0.6 * dir_ok + 0.4 * strength


def _entry_zone(c: float, ema50: float, atr: float) -> float:
    if not (np.isfinite(ema50) and np.isfinite(atr) and atr > 0):
        return 0.3
    dist = abs(c - ema50) / atr
    if 0.5 <= dist <= 1.5:
        return 1.0
    if dist < 0.5:
        return 0.5 + dist
    return max(0.0, 1.0 - 0.5 * (dist - 1.5))


def _regime_match(adx: float, adx_prev: float, is_fade: bool) -> float:
    a = np.nan_to_num(adx, nan=0.0)
    rising = bool(np.isfinite(adx_prev) and adx > adx_prev)
    if is_fade:
        return 1.0 if a < 20 else (0.4 if a < 25 else 0.1)
    if a >= 25:
        return 1.0 if rising else 0.8
    if a >= 20:
        return 0.6
    return 0.2


def _vol_state(atr_pctl: float) -> float:
    if not np.isfinite(atr_pctl):
        return 0.5
    if atr_pctl >= 0.99:
        return 0.1
    if atr_pctl <= 0.05:
        return 0.3
    return 0.8 + 0.2 * (1.0 - abs(atr_pctl - 0.5))


def score_entry(*, side: int, close: float, ema50: float, adx: float,
                adx_prev: float, atr: float, atr_pctl: float,
                session_q: float, d1_bias: int, is_fade: bool = False) -> float:
    """Confluence score in [0,1]. side: +1 long, -1 short; d1_bias: +1/-1/0."""
    comp = {
        "trend_align": _trend_align(side, close, ema50, adx),
        "entry_zone": _entry_zone(close, ema50, atr),
        "regime_match": _regime_match(adx, adx_prev, is_fade),
        "session_q": float(session_q),
        "d1_bias": 1.0 if d1_bias == side else (0.4 if d1_bias == 0 else 0.1),
        "vol_state": _vol_state(atr_pctl),
    }
    return float(sum(WEIGHTS[k] * v for k, v in comp.items()))


def gate(score: float, mode: str) -> bool:
    """IE1: LIVE strict / DEMO relaxed. mode not in {live, demo} -> fail-closed."""
    if mode == "live":
        return score >= LIVE_STRICT
    if mode == "demo":
        return score >= DEMO_RELAXED
    raise ValueError("gate mode must be live|demo (fail-closed)")


def series_scores(s: dict, ind: dict, d1_bias: np.ndarray | None,
                  fade_mask: np.ndarray | None = None) -> np.ndarray:
    """Vectorized scores for a whole series (IF grid confluence rung).
    Engine-exact inputs: ind from vb.indicators; ATR percentile via
    p2b_primitives.pct_rank(atr, 250) — PAST window only (no lookahead).
    Arrays are bar-aligned; bar i uses index i and earlier only."""
    import p2b_primitives as prim
    n = s["n"]
    c = s["c"]
    ema = np.asarray(ind.get("ema50", np.full(n, np.nan)), dtype=np.float64)
    adx = np.asarray(ind.get("adx14", np.full(n, np.nan)), dtype=np.float64)
    atr = np.asarray(ind.get("atr", np.full(n, np.nan)), dtype=np.float64)
    pctl = prim.pct_rank(np.nan_to_num(atr, nan=np.nan), 250)
    sessq = session_quality_series(s["ts"])
    db = np.asarray(d1_bias, dtype=np.int8) if d1_bias is not None else np.zeros(n, dtype=np.int8)
    fm = np.asarray(fade_mask, dtype=bool) if fade_mask is not None else np.zeros(n, dtype=bool)
    adx_prev = np.concatenate([[np.nan], adx[:-1]])
    out = np.zeros(n)
    # vectorized side hint: with-trend = sign(close-ema50); fade = opposite
    with np.errstate(invalid="ignore"):
        hint = np.sign(c - ema)
    hint = np.where(np.isnan(hint), 0, hint)
    side = np.where(fm, -hint, hint).astype(int)
    side = np.where(side == 0, 1, side)
    for i in range(n):
        out[i] = score_entry(
            side=int(side[i]), close=float(c[i]),
            ema50=float(ema[i]), adx=float(adx[i]), adx_prev=float(adx_prev[i]),
            atr=float(atr[i]), atr_pctl=float(pctl[i]) if np.isfinite(pctl[i]) else np.nan,
            session_q=float(sessq[i]), d1_bias=int(db[i]), is_fade=bool(fm[i]))
    return out

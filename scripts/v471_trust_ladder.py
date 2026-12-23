#!/usr/bin/env python3
"""v47.1 UD2 — TRUST LADDER (R111): pure gate logic, never auto-advances.

Rungs:
  0  shadow sustained (>=24h real-quote OR >=100 real-quote signals) + honest expectancy disclosed
  1  AUTONOMOUS DEMO — requires rung0 PASS + first-confirm (any counted cell CONFIRM) +
     pass_set>0 + explicit owner word
  2  TINY-SIZE LIVE — requires >=100 demo trades + positive aggregate expectancy +
     DD <= cap + slippage in bounds + owner TINY-SIZE-ACK
  3  SCALE — requires >=300 live trades positive + owner word
Never skips; every transition needs its OWN owner word (R111/R25).
"""
from __future__ import annotations

RUNG_NAMES = {0: "SHADOW", 1: "AUTONOMOUS_DEMO", 2: "TINY_SIZE_LIVE", 3: "SCALE"}
OWNER_WORDS = {
    1: {"AUTONOMOUS DEMO"},
    2: {"TINY-SIZE-ACK"},
    3: {"SCALE-ACK", "AUTONOMOUS LIVE"},
}


def rung0_pass(sustain_hours, real_signals, sustain_bar_h=24.0, sig_bar=100):
    """Rung 0: EITHER leg of the sustain bar (R96/R108)."""
    if sustain_hours is None or real_signals is None:
        return False
    return (sustain_hours >= sustain_bar_h) or (real_signals >= sig_bar)


def first_confirm_confirmed(confirm_events):
    """Any counted cell CONFIRM (n>=30 all-gates) — booleans/verdicts passed in."""
    return bool(confirm_events) and any(bool(v) for v in confirm_events)


def can_enter_rung1(current_rung, rung0, confirmed, pass_set, owner_word):
    if current_rung >= 1:
        return False  # already there; no re-entry logic here
    if not rung0:
        return False
    if not confirmed:
        return False
    if not pass_set:
        return False
    return owner_word in OWNER_WORDS[1]


def can_enter_rung2(current_rung, demo_trades, demo_expectancy, dd_pct,
                    dd_cap_pct, slippage_bps, slip_bound_bps, owner_word):
    if current_rung != 1:
        return False  # never skip rungs (R111)
    if demo_trades < 100:
        return False
    if demo_expectancy <= 0:
        return False
    if dd_pct > dd_cap_pct:
        return False
    if slippage_bps > slip_bound_bps:
        return False
    return owner_word in OWNER_WORDS[2]


def can_enter_rung3(current_rung, live_trades, live_expectancy, owner_word):
    if current_rung != 2:
        return False
    if live_trades < 300:
        return False
    if live_expectancy <= 0:
        return False
    return owner_word in OWNER_WORDS[3]

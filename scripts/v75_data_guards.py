#!/usr/bin/env python3
"""v75 MA9 — data integrity pins (R220/R274 carried): completed-bar guard,
no-lookahead guard, monotonic-UTC guard, gap report. Pure functions; synthetic
tests in tests/test_v75_data_guards.py; py3.8-compatible (no PEP-604)."""
from __future__ import annotations
import typing as _t

class DataGuardError(ValueError):
    pass

def assert_monotonic_utc(ts_list: _t.Sequence[int]) -> None:
    prev = None
    for ts in ts_list:
        if prev is not None and ts <= prev:
            raise DataGuardError("non-monotonic UTC timestamps: %s -> %s" % (prev, ts))
        prev = ts

def assert_completed_bar(bar_open_ts: int, tf_seconds: int, now_ts: int,
                         tol_seconds: int = 120) -> None:
    """R220: a bar open_ts is completed only when open+tf <= now (+tol)."""
    if tf_seconds <= 0:
        raise DataGuardError("tf_seconds must be positive")
    if bar_open_ts + tf_seconds > now_ts + tol_seconds:
        raise DataGuardError("FUTURE/INCOMPLETE bar: open=%d tf=%ds now=%d" % (
            bar_open_ts, tf_seconds, now_ts))

def no_lookahead_series(values: _t.Sequence[float], shift: int = 1) -> _t.List[float]:
    """Return feature series aligned so row i only knows data <= i-shift."""
    if shift < 1:
        raise DataGuardError("shift must be >=1 (R220 completed-bar semantics)")
    out = [0.0] * len(values)
    for i in range(len(values)):
        j = i - shift
        out[i] = values[j] if j >= 0 else 0.0
    return out

def assert_no_lookahead_pinned(pinned: _t.List[float], values: _t.Sequence[float],
                               shift: int = 1) -> None:
    expect = no_lookahead_series(values, shift)
    if list(pinned) != expect:
        raise DataGuardError("pinned feature series violates no-lookahead semantics")

def tz_gap_report(ts_list: _t.Sequence[int], tf_seconds: int,
                  max_report: int = 20) -> _t.List[_t.Tuple[int, int]]:
    """Return up to max_report (prev_ts, gap_seconds) pairs; UTC epoch in, no tz tricks."""
    gaps = []
    for a, b in zip(ts_list, ts_list[1:]):
        gap = b - a
        if gap != tf_seconds:
            gaps.append((a, gap))
        if len(gaps) >= max_report:
            break
    return gaps

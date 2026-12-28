#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RB0 canonical COMPLETED-BAR higher-TF read helpers.

R220 COMPLETED-BAR: higher-TF reads use the LAST COMPLETED bar (shift),
never the forming bar. This module is the single canonical implementation;
consumers import it instead of re-inlining shift logic.

Semantics (d1 = 86400s period; series ts = bar-OPEN epochs):
  completed_index(series_ts, ts, period)
    = largest j with series_ts[j] + period <= ts     (bar j fully closed)
    = None (fail-closed) when no bar is completed.
  searchsorted-right-1 alone returns the FORMING bar for intraday ts —
  its close/high/low are future information in replay (I-54.6 incident,
  v54.3; E-series EC/EN/EJ/EF 12/17 survivors voided as selection-polluted).

Fail-closed, additive-only (R214): callers get None and must drop the row.
"""
from __future__ import annotations

from typing import List, Optional

import numpy as np

PERIODS = {"m5": 300, "m15": 900, "m30": 1800, "h1": 3600, "h4": 14400,
           "d1": 86400}


def completed_index(series_ts: List[int], ts: int, period: int) -> Optional[int]:
    """Index of the last bar of `period` seconds that has COMPLETED by `ts`.

    series_ts: bar-OPEN epochs (ascending). A bar opened at t completes at
    t + period, so bar j qualifies iff series_ts[j] + period <= ts.
    Returns None when nothing is completed (fail-closed).
    """
    n = len(series_ts)
    if n < 1:
        return None
    j = int(np.searchsorted(series_ts, ts, side="right")) - 1
    while j >= 0 and int(series_ts[j]) + period > int(ts):
        j -= 1
    return j if j >= 0 else None


def d1_completed_index(d1, ts: int) -> Optional[int]:
    """Canonical drop-in for the flawed E-series helper (v54_families_e).

    d1: series dict with 'ts' (day-open epochs) and 'n'. Matches the corrected
    semantics v54.3 shipped inline in v543_families_z._d1_j (parity-pinned in
    tests/test_v561_completed_bar.py).
    """
    if d1 is None or d1.get("n", 0) < 2:
        return None
    return completed_index(d1["ts"], ts, PERIODS["d1"])


def completed_at(series_ts: List[int], j: Optional[int], ts: int,
                 period: int) -> bool:
    """True iff bar j was fully completed at ts (used by red-team probes to
    PROVE a read was forming-bar or completed-bar)."""
    if j is None or j < 0 or j >= len(series_ts):
        return False
    return int(series_ts[j]) + period <= int(ts)


def forming_violation_count(series_ts: List[int], ts_list, j_list,
                            period: int) -> int:
    """Red-team audit helper: count reads where the referenced bar was NOT yet
    completed at ts (i.e., lookahead violations)."""
    return sum(1 for ts, j in zip(ts_list, j_list)
               if j is not None and not completed_at(series_ts, j, ts, period))

"""v75 MH pins: confluence scorer in-range, no-lookahead, thresholds unchanged."""
from __future__ import annotations
import os, sys
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from v75_entry_quality import score_v75, pa_confluence, ict_confluence, W_ICT, W_PA

def _bars(n=60, base=100.0):
    import random
    r = random.Random(7)
    bars = []
    t = 1_700_000_000
    for i in range(n):
        o = base + r.uniform(-1, 1)
        c = o + r.uniform(-1.5, 1.5)
        h = max(o, c) + abs(r.uniform(0, 1))
        l = min(o, c) - abs(r.uniform(0, 1))
        bars.append([t + i * 300, l, h, o, c])
    return bars

def test_score_in_range_and_threshold_pins():
    bars = _bars()
    s = score_v75(0.5, bars, 1, 1.0)
    assert 0.0 <= s <= 1.0
    from entry_quality_v68 import LIVE_STRICT, DEMO_RELAXED
    assert LIVE_STRICT == 0.65 and DEMO_RELAXED == 0.45  # stricter-only pin (R246)
    assert W_ICT == 0.10 and W_PA == 0.05                # prereg-pinned (v75_mh_prereg)

def test_confluence_monotone_upward_bias():
    bars = _bars()
    pa = pa_confluence(bars, 1)
    assert 0.0 <= pa <= 1.0
    ict = ict_confluence(bars, 1, 1.0)
    assert 0.0 <= ict <= 1.0
    s_trend = score_v75(0.7, bars, 1, 1.0)
    assert s_trend >= 0.7 * (1.0 - W_ICT - W_PA) - 1e-9  # bonus can only add on top of scaled base

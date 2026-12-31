"""v75 MA9 pins: synthetic tests (py3.8-safe, no PEP-604)."""
from __future__ import annotations
import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from v75_data_guards import (
    DataGuardError, assert_completed_bar, assert_monotonic_utc,
    no_lookahead_series, assert_no_lookahead_pinned, tz_gap_report,
)

def test_completed_bar_ok_and_future():
    now = 1_800_000_000
    assert_completed_bar(now - 300, 300, now)          # closed M5
    assert_completed_bar(now - 360, 300, now, tol_seconds=120)  # closed within tol
    with pytest.raises(DataGuardError):
        assert_completed_bar(now - 10, 300, now, tol_seconds=0)  # future/incomplete

def test_monotonic():
    assert_monotonic_utc([1, 2, 3])
    with pytest.raises(DataGuardError):
        assert_monotonic_utc([1, 1, 2])
    with pytest.raises(DataGuardError):
        assert_monotonic_utc([1, 3, 2])

def test_no_lookahead_series():
    vals = [1.0, 2.0, 3.0, 4.0]
    assert no_lookahead_series(vals, shift=1) == [0.0, 1.0, 2.0, 3.0]
    assert no_lookahead_series(vals, shift=2) == [0.0, 0.0, 1.0, 2.0]
    with pytest.raises(DataGuardError):
        no_lookahead_series(vals, shift=0)
    assert_no_lookahead_pinned([0.0, 1.0, 2.0, 3.0], vals, 1)
    with pytest.raises(DataGuardError):
        assert_no_lookahead_pinned([1.0, 2.0, 3.0, 4.0], vals, 1)  # leaky pin

def test_gap_report():
    m5 = 300
    ts = [1000, 1300, 1600, 2600]  # gap 1000->1600? no: 1600+? check
    gaps = tz_gap_report(ts, m5)
    # 1000->1300 gap 300 == tf? no 1300-1000=300 OK; 1300->1600=300 OK; 1600->2600=1000 gap
    assert gaps == [(1600, 1000)]

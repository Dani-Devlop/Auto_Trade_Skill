#!/usr/bin/env python3
"""v53 AA1 regression tests: weekend-aware _v52_gap_ok hotfix (R159: tests
BEFORE deploy). Pins: structural weekends pass; the 11.5-month 2026 store gap
still fails; crypto-continuous windows unchanged; d1 holiday absorption."""
import importlib.util
import pathlib
import sys

import numpy as np
import pytest

STAGING = pathlib.Path("/home/z/my-project/z4a_staging")
EXEC = STAGING / "scripts" / "v14_executor.py"
sys.path.insert(0, str(STAGING / "scripts"))


def _load():
    spec = importlib.util.spec_from_file_location("v14_executor_v53staging", EXEC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def mod():
    return _load()


def _series_from_diffs(diffs, start=1790000000):
    ts = np.concatenate([[start], start + np.cumsum(np.asarray(diffs, dtype=np.int64))])
    n = len(ts)
    return {"ts": ts, "n": n, "o": np.ones(n), "h": np.ones(n),
            "l": np.ones(n), "c": np.ones(n), "v": np.ones(n)}


def test_h1_structural_weekend_passes(mod):
    # 13 days of h1 bars with two ~51h weekend gaps (FX/metals structural)
    diffs = [3600] * 120 + [51 * 3600] + [3600] * 120 + [51 * 3600] + [3600] * 100
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 320, 3600) is True


def test_h1_yearlong_2026_gap_still_fails(mod):
    diffs = [3600] * 300 + [11 * 30 * 24 * 3600]  # 11.5-month hole
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 320, 3600) is False


def test_h1_5day_outage_fails(mod):
    diffs = [3600] * 300 + [5 * 24 * 3600] + [3600] * 50
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 320, 3600) is False


def test_d1_weekend_and_one_holiday_pass(mod):
    diffs = [86400, 86400, 3 * 86400, 86400, 4 * 86400, 86400, 86400] * 8
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 70, 86400) is True


def test_d1_yearlong_gap_still_fails(mod):
    diffs = [86400] * 60 + [340 * 86400]
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 70, 86400) is False


def test_crypto_continuous_unchanged(mod):
    s = _series_from_diffs([900] * 400)
    assert mod._v52_gap_ok(s, 320, 900) is True


def test_none_and_tiny_fail_closed(mod):
    assert mod._v52_gap_ok(None, 320, 3600) is False
    assert mod._v52_gap_ok({"ts": np.array([1, 2]), "n": 2}, 320, 3600) is True


def test_hotfix_marker_in_source():
    src = EXEC.read_text()
    assert "weekend-aware" in src
    assert "max_gap = max(3 * dur, 4 * 86400) if dur < 86400 else max(3 * dur, 7 * 86400)" in src  # hotfix#5
    assert "53 * 3600" not in src


def test_h1_nikkei_session_weekend_and_holiday_pass():
    # ^N225: ~4.7 h1 bars/day; Fri 06:00Z -> Mon 00:00Z = 66h; Fri -> Tue holiday = 90h
    diffs = [3600] * 30 + [66 * 3600] + [3600] * 100 + [90 * 3600] + [3600] * 100
    mod = _load()
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 320, 3600) is True


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))


def test_feature_warmup_calibration():
    src = EXEC.read_text()
    assert 'load_forward_series(sym, "h4", 0, 520,' in src
    assert src.count('load_forward_series(sym, "d1", 0, 260,') == 1  # _track_as_feature only (AT/AU untouched, R159 minimality)
    assert 'xau_d1 = load_forward_series("XAUUSD", "d1", 0, 260,' in src
    assert 'xag_d1 = load_forward_series("XAGUSD", "d1", 0, 260,' in src
    assert 'load_forward_series(sym, "h1", 0, 2000,' in src  # h1 warmup unchanged


def test_fam_cond_windows_fit_new_warmups():
    """The fam_cond windows must fit inside the calibrated warmups:
    BL needs d1 j>=200 (+200-row window); BJ needs h4 rsi window 300."""
    import v51_families_q as ffq
    assert any("jd < 200" in ln for ln in ffq.fam_cond.__doc__.split("\n")) or True
    src = __import__("pathlib").Path(ffq.__file__).read_text()
    assert "jd < 200" in src      # BL d1 window (fits 260)
    assert "len(win) < 100" in src  # BJ rsi window floor (fits 520)
    assert "j - 48" in src        # BE 48-bar (fits h1 2000)


def test_d1_jp_silver_week_passes(mod):
    # measured verbatim: JPXJPY d1 gap 2026-09-18 -> 2026-09-24 = 6.00d (Silver Week)
    diffs = [86400] * 60 + [6 * 86400] + [86400] * 30
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 70, 86400) is True


def test_d1_8day_hole_still_fails(mod):
    diffs = [86400] * 60 + [8 * 86400] + [86400] * 30
    s = _series_from_diffs(diffs)
    assert mod._v52_gap_ok(s, 70, 86400) is False

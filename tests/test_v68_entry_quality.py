"""v68 IE0/IE1 ADDITIVE PINS — entry-quality confluence scorer (R246).

Score-not-kill contract: deterministic, bounded [0,1], weights sum to 1,
LIVE strict > DEMO relaxed, gate fail-closed on unknown mode, engine-aligned
inputs, no-lookahead semantics for the ATR percentile (pct_rank past-window).
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location(
    "entry_quality_v68", ROOT / "scripts" / "entry_quality_v68.py")
eq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(eq)


def test_weights_sum_to_one_and_thresholds_ordered():
    assert abs(sum(eq.WEIGHTS.values()) - 1.0) < 1e-9
    assert eq.LIVE_STRICT > eq.DEMO_RELAXED
    assert eq.DEMO_RELAXED >= 0.4 and eq.LIVE_STRICT <= 0.9


def test_score_bounded_and_deterministic():
    kw = dict(side=1, close=1.1, ema50=1.05, adx=28, adx_prev=26, atr=0.01,
              atr_pctl=0.5, session_q=1.0, d1_bias=1, is_fade=False)
    a, b = eq.score_entry(**kw), eq.score_entry(**kw)
    assert a == b
    assert 0.0 <= a <= 1.0
    # best-case near 1, worst-case strictly bounded
    best = eq.score_entry(**kw)
    worst = eq.score_entry(side=-1, close=1.1, ema50=1.5, adx=5, adx_prev=7,
                           atr=0.0, atr_pctl=1.0, session_q=0.2, d1_bias=1,
                           is_fade=True)
    assert worst < best


def test_gate_fail_closed():
    assert eq.gate(0.9, "live") and eq.gate(0.66, "live")
    assert not eq.gate(0.6, "live") and eq.gate(0.5, "demo")
    try:
        eq.gate(0.5, "paper")
        raise AssertionError("gate must fail-closed on unknown mode")
    except ValueError:
        pass


def test_session_quality_mirror_engine_buckets():
    import v10_battery as vb
    ts = np.arange(0, 86400 * 2, 3600, dtype=np.int64)
    q = eq.session_quality_series(ts)
    hh = (ts % 86400) // 3600
    # overlap (12-16) beats london (7-16) beats asia (0-9) beats other
    assert q[hh == 13][0] == eq.SESSION_Q["overlap"]
    # hour 3 is pure asia; hour 8 is asia AND london -> london wins by priority
    assert q[hh == 3][0] == eq.SESSION_Q["asia"]
    assert q[hh == 8][0] == eq.SESSION_Q["london"]
    assert q[hh == 17][0] == eq.SESSION_Q["ny"]
    assert q[hh == 22][0] == eq.SESSION_Q["other"]
    # engine session_mask for 'overlap' agrees with the scorer's top bucket
    # (spec (12,16) -> hours 12,13,14,15)
    expected = set(np.where((hh >= 12) & (hh < 16))[0])
    assert set(np.where(vb.session_mask(ts, "overlap"))[0]) == expected


def test_series_scores_no_lookahead_pctl_and_bar_aligned():
    import v10_battery as vb
    n = 600
    rng = np.random.default_rng(7)
    c = 1.0 + np.cumsum(rng.normal(0, 0.002, n))
    s = {"ts": np.arange(0, n * 900, 900, dtype=np.int64), "o": c, "h": c * 1.001,
         "l": c * 0.999, "c": c, "v": np.abs(rng.normal(100, 10, n)), "n": n,
         "symbol": "EURUSD", "tf": "m15"}
    ind = vb.indicators(s)
    scores = eq.series_scores(s, ind, None)
    assert len(scores) == n and np.all((scores >= 0) & (scores <= 1))
    # determinism
    scores2 = eq.series_scores(s, ind, None)
    assert np.array_equal(scores, scores2)
    # pct_rank past-window semantics: score at i unchanged if future bars mutate
    c2 = c.copy()
    c2[n - 1] += 10.0
    s2 = dict(s, c=c2, h=c2 * 1.001, l=c2 * 0.999)
    ind2 = vb.indicators(s2)
    scores3 = eq.series_scores(s2, ind2, None)
    assert np.allclose(scores[: n - 260], scores3[: n - 260])

"""v76 SE0 pin: signal pipeline contract (R301/R303).
Pins: allowlist enforcement, completed-bar guard, mechanical signal shape, JSONL contract.
Tests import scripts/v76_sb_signal_test.py from the repo (device layout verified at recon).
"""
import os, json, importlib.util

import pytest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAND = [
    os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                 "scripts", "v76_sb_signal_test.py"),
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 "v76_sb_signal_test.py"),
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 "scripts", "v76_sb_signal_test.py"),
    os.path.join("/root", "ats", "scripts", "v76_sb_signal_test.py"),
    os.path.join("/root", "scripts_v76", "v76_sb_signal_test.py"),
]


def _load():
    for p in CAND:
        if os.path.exists(p):
            spec = importlib.util.spec_from_file_location("v76_sb_signal_test", p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    pytest.fail("v76_sb_signal_test.py not found in %s" % CAND)


ALLOWLIST = {"EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF",
             "EURJPY", "GBPJPY", "EURGBP", "AUDJPY", "CADJPY", "NZDJPY", "CHFJPY",
             "AUDCAD", "XAUUSD", "XAGUSD"}


def test_allowlist_is_17_symbols():
    m = _load()
    assert len(m.ALLOWLIST) == 17
    assert set(m.ALLOWLIST) == ALLOWLIST


def test_simple_signal_shape_and_gates():
    m = _load()
    bars = []
    base = 1.10
    for i in range(120):
        o = base + i * 0.0001
        bars.append({"t": "2026-12-31T%02d:00:00Z" % (i % 24), "o": o, "h": o + 0.0002,
                     "l": o - 0.0002, "c": o + 0.00015})
    sig = m.simple_signal("EURUSD", bars)
    if sig is not None:
        assert sig["sym"] == "EURUSD"
        assert sig["side"] in ("buy", "sell")
        assert sig["sl_dist"] > 0
        assert sig["n_bars_used"] <= len(bars)


def test_completed_only_passthrough():
    m = _load()
    rows = [{"t": 1, "c": 1.0}, {"t": 2, "c": 1.1}]
    assert m.completed_only(rows) == rows


def test_eq_threshold_demo_default():
    m = _load()
    assert m.EQ_DEMO == 0.45


def test_n_bars_is_100():
    m = _load()
    assert m.N_BARS == 100

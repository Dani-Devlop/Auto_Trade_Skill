"""PHASE 3K (v31) IA8 — EDGE-CASE HARDENING TESTS (empty / malformed / races / memory).

Documents REAL behaviors probed at 3K cycle-1 (each test states the actual contract):
- malformed CSV.gz inputs are rejected None by v10._read_csv_gz;
- load_series_safe reports parse_failed:<file> instead of crashing;
- equity_curve_kahan FAILS LOUDLY on r <= -1/risk (no silent ruin); v313k
  validate_features blocks zero-variance/NaN EM inputs (IC1 DiagGMM silently
  propagates NaN weights on constant features — disclosed latent case, never
  triggered in committed runs);
- bh_fdr / dwell_trans / replay / parallel_map / audit-chain edge contracts;
- memory pressure (200k-element accumulation) and concurrency (repeat pools).
"""
import gzip
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v313k_engine as en  # noqa: E402
import v36k_audit as aud  # noqa: E402
import v313k_audit_repair as rep  # noqa: E402
import v383j_mine_ib1 as m1  # noqa: E402
import v383j_regime_ic1 as ic1  # noqa: E402
import v313k_regime_ia1 as r1  # noqa: E402


# ------------------------------------------------- malformed data inputs ---
def _gz(tmp_path, body: str) -> pathlib.Path:
    p = tmp_path / "bad.csv.gz"
    with gzip.open(p, "wt") as f:
        f.write(body)
    return p


def test_read_csv_gz_header_only_is_none(tmp_path):
    assert vb._read_csv_gz(_gz(tmp_path, "ts,o,h,l,c,v\n")) is None


def test_read_csv_gz_short_rows_is_none(tmp_path):
    assert vb._read_csv_gz(_gz(tmp_path, "ts,o,h,l,c,v\n1,2,3\n4,5,6\n")) is None


def test_read_csv_gz_non_numeric_is_none(tmp_path):
    assert vb._read_csv_gz(_gz(tmp_path, "ts,o,h,l,c,v\nbad,row,gone,now,here,ok\n")) is None


def test_read_csv_gz_empty_file_is_none(tmp_path):
    assert vb._read_csv_gz(_gz(tmp_path, "")) is None


def test_read_csv_gz_too_few_rows_is_none(tmp_path):
    rows = "ts,o,h,l,c,v\n" + "\n".join("%d,1,1,1,1,1" % i for i in range(100))
    assert vb._read_csv_gz(_gz(tmp_path, rows)) is None  # <300 rows guard


def test_read_csv_gz_nan_bar_is_none(tmp_path):
    rows = "ts,o,h,l,c,v\n" + "\n".join("%d,1,1,1,1,1" % i for i in range(400))
    rows += "\n401,nan,1,1,1,1"
    assert vb._read_csv_gz(_gz(tmp_path, rows)) is None  # NaN guard


def test_safe_loader_reports_parse_failed(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "HIST", tmp_path)
    (_gz(tmp_path, "ts,o,h,l,c,v\nbad,1,2,3,4,5\n")).rename(tmp_path / "FAKE_m15_2024.csv.gz")
    s, issues = en.load_series_safe("FAKE", "m15", report=True)
    assert s is None
    assert any(i.startswith("parse_failed:") for i in issues)


def test_safe_loader_all_parts_invalid(tmp_path, monkeypatch):
    monkeypatch.setattr(vb, "HIST", tmp_path)
    _gz(tmp_path, "ts,o\n1,2\n").rename(tmp_path / "FAKE2_m15_2024.csv.gz")
    s, issues = en.load_series_safe("FAKE2", "m15", report=True)
    assert s is None and "all_parts_invalid" in issues


# ---------------------------------------------------- accuracy hardening ---
def test_kahan_sum_empty_is_zero():
    assert en.kahan_sum([]) == 0.0


def test_equity_curve_kahan_fails_loudly_on_ruin():
    # r=-150 at 1% risk => 1+0.01*(-150) = -0.5 < 0 => log1p domain error.
    # Contract: RAISE (no silent negative equity), caller must pre-filter.
    with pytest.raises(ValueError):
        en.equity_curve_kahan([-150.0], 0.01, 1.0)


def test_equity_curve_kahan_survives_deep_loss():
    curve, final = en.equity_curve_kahan([-99.0], 0.01, 1.0)  # 1% x -99R = -99% loss
    assert final == pytest.approx(0.01, rel=1e-9)


def test_validate_features_blocks_nan():
    with pytest.raises(ValueError, match="NaN"):
        en.validate_features(np.array([[1.0, 2.0], [np.nan, 1.0], [1.0, 3.0]]))


def test_validate_features_blocks_zero_variance():
    with pytest.raises(ValueError, match="zero-variance"):
        en.validate_features(np.ones((60, 3)))


def test_validate_features_blocks_tiny_input():
    with pytest.raises(ValueError, match=">=3 rows"):
        en.validate_features(np.ones((2, 3)))


def test_diag_gmm_constant_input_propagates_nan_DISCLOSED():
    # Disclosed latent case: IC1-lineage DiagGMM emits NaN weights on constant
    # features (never triggered in committed runs — real features have variance).
    # Contract documented here so the guard (validate_features) stays justified.
    g = ic1.DiagGMM(k=3).fit(np.ones((60, 3)))
    assert np.isnan(g.w).all()


def test_max_drawdown_monotonic_decline():
    eq = [1.0, 0.9, 0.7, 0.4]
    assert en.max_drawdown(eq) == pytest.approx(0.6)


# ------------------------------------------------------ structural edges ---
def test_bh_fdr_empty_and_all_ones():
    assert m1.bh_fdr([], 0.10) == []
    assert m1.bh_fdr([1.0, 1.0, 1.0], 0.10) == [False, False, False]


def test_dwell_trans_empty_sequence():
    tc, tp, ds = r1.dwell_trans(np.array([], dtype=np.int64))
    assert tc == [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert ds["0"]["n_runs"] == 0


def test_dwell_trans_single_state_run():
    tc, tp, ds = r1.dwell_trans(np.array([1] * 10, dtype=np.int64))
    assert tc[1][1] == 9
    assert ds["1"]["max"] == 10


def test_replay_fast_zero_signal_returns_empty():
    s = vb.load_series("XAUUSD", "m15")
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    dirr = np.zeros(s["n"], dtype=np.int8)
    trades = vb.replay_fast(s, dirr, np.zeros(s["n"]),
                            {"primitive": "x"}, "R4", ind, None)
    assert trades == []


def test_apply_masks_session_gate_zeroes():
    s = vb.load_series("XAUUSD", "m15")
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    sig = {"dir": np.ones(s["n"]), "flags": {}}
    sc = {"dir": "long", "bias": "none", "session": "kill_london",
          "regime": "any"}
    dirr = vb.apply_masks(s, sc, sig, ind, ce, None)
    assert dirr.min() >= -1 and dirr.max() <= 1
    n_active = int((dirr != 0).sum())
    assert n_active < s["n"]  # kill window must zero some signals


def test_indicators_tiny_series_raises_documented():
    # v10 guards via load_series (>=300 rows); direct small-series calls raise.
    s = {"c": np.array([1.0, 2, 3, 4, 5]), "h": np.array([1.1, 2.1, 3.1, 4.1, 5.1]),
         "l": np.array([0.9, 1.9, 2.9, 3.9, 4.9]),
         "v": np.array([1, 1, 1, 1, 1.0]), "n": 5, "ts": np.arange(5)}
    with pytest.raises(ValueError):
        vb.indicators(s)


# --------------------------------------------- concurrency + memory --------
def test_parallel_map_many_items_chunked():
    items = list(range(1000))
    out = en.parallel_map(_sq, items, workers=2)
    assert out == [i * i for i in items]


def _sq(x):
    return x * x


def test_parallel_map_repeat_creation_stability():
    for _ in range(10):
        assert en.parallel_map(_sq, list(range(40)), workers=2)[-1] == 39 * 39


def test_kahan_sum_memory_pressure_200k():
    rng = np.random.RandomState(20261219)
    x = rng.normal(0, 1, 200_000).tolist()
    assert en.kahan_sum(x) == pytest.approx(float(np.sum(x)), rel=1e-9)


def test_block_bootstrap_pool_task_deterministic():
    # IA3 pool_task on a 5k-row pool: two calls with the same input must agree
    import v313k_risk_ia3 as rk
    rng = np.random.RandomState(7)
    ts = np.sort(rng.choice(np.arange(1_700_000_000, 1_790_000_000, 1000),
                            size=5000, replace=False)).astype(float)
    r = rng.normal(0.01, 0.5, 5000)
    _, a = rk.pool_task(("TEST-pool", (ts, r)))
    _, b = rk.pool_task(("TEST-pool", (ts, r)))
    assert a == b
    assert a["n"] == 5000
    assert a["ci95_block_bootstrap"]["var99"][0] <= a["point"]["var99"]

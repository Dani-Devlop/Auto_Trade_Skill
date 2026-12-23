"""v45 SA5 reconcile SCOPE CORRECTION pins (offline, tmp state root).

Background (disclosed in SA5_close_out.md): the pre-3S check compared
counters.forward_paper_trades (Track A+B POOLED PORTFOLIO-SIM accepted n per
v14_executor.py L17) against the sum of ALL non-research meta-track cell rows
and false-positived once K/F/G/H34/E accrued trades. The corrected check is
STRICTER: per-track counter==cells-sum coverage + pool-sim bookkeeping
self-consistency + unchanged research side.
"""
import importlib.util
import json
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[1]
SRC = REPO / "scripts" / "v45_reconcile.py"


def load_mod():
    spec = importlib.util.spec_from_file_location("v45_reconcile_sa5", SRC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_state(tmp_path, counters, cell_rows):
    fwd = tmp_path / "data" / "forward"
    fwd.mkdir(parents=True)
    (fwd / "counters.json").write_text(json.dumps(counters))
    with open(fwd / "cells_v14.jsonl", "w") as fh:
        for r in cell_rows:
            fh.write(json.dumps(r) + "\n")
    return fwd


BASE_CELLS = [
    {"scenario": "TRACKK-001-ML-SHORT-XAUUSD", "n": 68},
    {"scenario": "TRACKK-002-ML-XAUUSD", "n": 6},
    {"scenario": "TRACKH34-001-REGDIV-XAGUSD", "n": 8},
    {"scenario": "TRACKF-003-PEF-CHFJPY", "n": 2},
    {"scenario": "V10-017853", "n": 20},
    {"scenario": "V10-017850", "n": 3},
    {"scenario": "TRACKC-001", "n": 92},
]


def base_counters():
    return {
        "forward_paper_trades": 19,
        "forward_execution": {"n": 19, "mode": "PAPER (research, V8)"},
        "research_trades": 92,
        "track_k_trades_forward": 74,
        "track_h34_trades_forward": 8,
        "track_f_trades_forward": 2,
        "track_a_trades_forward": 23,
        "scenarios_meta": {
            "track_k": ["TRACKK-001-ML-SHORT-XAUUSD", "TRACKK-002-ML-XAUUSD"],
            "track_h34": ["TRACKH34-001-REGDIV-XAGUSD"],
            "track_f": ["TRACKF-003-PEF-CHFJPY"],
            "track_a": ["V10-017853", "V10-017850"],
            "track_c": ["TRACKC-001"],
        },
    }


def test_consistent_state_no_mismatch(tmp_path):
    mod = load_mod()
    fwd = make_state(tmp_path, base_counters(), BASE_CELLS)
    out = mod.check_counters_vs_cells(fwd)
    assert out["mismatch"] == [], out["mismatch"]
    assert out["cells_track_sums"]["track_k"] == 74
    assert out["cells_track_sums"]["track_a"] == 23
    assert out["counters_fwd"] == 19 and out["forward_execution_n"] == 19


def test_per_track_drift_fires_strictly(tmp_path):
    mod = load_mod()
    counters = base_counters()
    counters["track_k_trades_forward"] = 75  # drift
    fwd = make_state(tmp_path, counters, BASE_CELLS)
    out = mod.check_counters_vs_cells(fwd)
    assert any("track_k_trades_forward=75" in m and "sum=74" in m
               for m in out["mismatch"]), out["mismatch"]


def test_pool_bookkeeping_drift_fires(tmp_path):
    mod = load_mod()
    counters = base_counters()
    counters["forward_paper_trades"] = 20  # != forward_execution.n (19)
    fwd = make_state(tmp_path, counters, BASE_CELLS)
    out = mod.check_counters_vs_cells(fwd)
    assert any("forward_paper_trades=20" in m and "forward_execution.n=19" in m
               for m in out["mismatch"]), out["mismatch"]


def test_old_overbroad_comparison_is_gone(tmp_path):
    """The false-positive case: many non-A/B trades in cells with pool n small
    MUST NOT fire (pre-3S behavior compared them)."""
    mod = load_mod()
    fwd = make_state(tmp_path, base_counters(), BASE_CELLS)  # K 74 etc., pool 19
    out = mod.check_counters_vs_cells(fwd)
    assert not any("forward_paper_trades=19" in m and "last-row sum" in m
                   for m in out["mismatch"])


def test_research_side_still_enforced(tmp_path):
    mod = load_mod()
    counters = base_counters()
    counters["research_trades"] = 91  # drift vs track_c 92
    fwd = make_state(tmp_path, counters, BASE_CELLS)
    out = mod.check_counters_vs_cells(fwd)
    assert any("research_trades=91" in m and "sum=92" in m
               for m in out["mismatch"])


def test_missing_counter_field_skipped(tmp_path):
    mod = load_mod()
    counters = base_counters()
    del counters["track_f_trades_forward"]  # staged/unbound: skip, no crash
    fwd = make_state(tmp_path, counters, BASE_CELLS)
    out = mod.check_counters_vs_cells(fwd)
    assert out["mismatch"] == []


def test_scope_fix_disclosed_in_source():
    src = SRC.read_text()
    assert "SA5 SCOPE CORRECTION" in src
    assert "Track A+B POOLED PORTFOLIO-SIM" in src
    assert "STRICTER, not looser" in src

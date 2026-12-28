#!/usr/bin/env python3
"""v58 pins: comprehensive-backtest (VA) + massive-mining (VB) artifact integrity."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _sha16(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()[:16]


def test_v58_va_artifact_and_prereg():
    res = json.loads((ROOT / "data/battery/v58_va_results.json").read_text())
    assert res["schema"] == "v58-va-results"
    assert res["n_declared"] == 888 and len(res["results"]) == 888
    assert res["prereg_sha16"] == _sha16("docs/preregistration/v58_va_allpairs_prereg.json")
    c = res["counts"]
    assert c["cells"] == 888 and c["errors"] == 12
    assert res["bind_candidates"] == []  # honest zero binds


def test_v58_vb_artifact_and_prereg():
    res = json.loads((ROOT / "data/battery/v58_vb1_mine.json").read_text())
    assert res["schema"] == "v58-vb1-mining-runs"
    assert res["n_declared"] == 10000 and len(res["results"]) == 10000
    assert res["prereg_sha16"] == _sha16("docs/preregistration/v58_vb_mining_prereg.json")
    assert res["gate_passers"] == 23 and len(res["bh_survivors"]) == 5


def test_v58_vb_staging_spec_inert():
    spec = json.loads((ROOT / "data/preregistration/trackvb_cells_v58.json").read_text())
    assert spec["status"].startswith("STAGED INERT")
    assert len(spec["survivors"]) == 5
    assert all(s["filt_oos"]["n"] >= 50 for s in spec["survivors"])
    assert spec["mining_prereg_sha16"] == _sha16("docs/preregistration/v58_vb_mining_prereg.json")

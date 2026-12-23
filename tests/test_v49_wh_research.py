#!/usr/bin/env python3
"""v49.1 WH research honesty pins (spec sha16s + honest-zero disclosures)."""
import hashlib
import json
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def _spec(name):
    return json.loads((ROOT / "data" / "preregistration" / name).read_text())


def test_ao_spec_sha16_and_mechanical():
    p = ROOT / "data" / "preregistration" / "trackao_cells_v49.json"
    spec = json.loads(p.read_text())
    assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == "9a2171488842fd5b"
    ids = [c["id"] for c in spec["cells"]]
    assert ids == ["TRACKAO-%03d" % i for i in range(1, 20)], "AO ids mechanical 001..019"
    assert spec["n_survivors"] == len(ids) == 19 and spec["n_declared"] == 1024
    for c in spec["cells"]:
        f = c["filt_oos"]
        assert f["n"] >= 50 and f["pf"] >= 1.5 and f["dd_pct_at_rung"] <= 15 and c["p_t"] <= 0.05, c["id"]
    assert "v1 tag-collision abort" in spec["prereg"] or "collision" in spec["prereg"]


def test_ap_spec_ensemble_derivative_pins():
    spec = _spec("trackap_cells_v49.json")
    assert spec["n_survivors"] == 5
    assert "DERIVATIVE" in spec["caveats"][0], "base-edge inheritance must be disclosed"
    for c in spec["cells"]:
        assert c["filt_oos"]["n"] >= 50 and c["filt_oos"]["pf"] >= 1.5


def test_aq_spec_single_cell():
    spec = _spec("trackaq_cells_v49.json")
    assert spec["n_survivors"] == 1
    assert "exploratory-grade" in spec["caveats"][0]


def test_wh_honest_zeros_pinned():
    runs = json.loads((ROOT / "data" / "battery" / "v49_wh_research_runs.json").read_text())
    assert sum(1 for r in runs["wh1"]["results"] if r["verdict"].startswith("PASS")) == 0, "WH1 must remain an honest zero (v48 voided survivors did NOT reproduce)"
    assert sum(1 for r in runs["wh3"]["results"] if r["verdict"].startswith("PASS")) == 0, "WH3 honest zero"
    wh6 = runs["wh6"]
    assert wh6["auc"] is not None and wh6["auc"] < 0.55, "meta-label AUC ~0.5 disclosed (no discriminative power)"
    wh8 = runs["wh8"]
    assert wh8["perm_p_two_sided_10k_seed20261224"] is not None
    assert wh8["verdict"].startswith("REJECT") or wh8["verdict"].startswith("FAIL"), "single-test discipline (R113 no re-shopping)"


def test_wh2_mine_prereg_sha_and_bh():
    mine = json.loads((ROOT / "data" / "battery" / "v49_wh2_m1_mine.json").read_text())
    assert mine["n_declared"] == 1024 and len(mine["survivors"]) == 19
    pr = json.loads((ROOT / "docs" / "preregistration" / "v49_wh2_mining_prereg_m1.json").read_text())
    assert len(pr["families_fixed_order"]) == 16, "v3 prereg = full 16-tag mechanical list"
    assert "ABORTED pre-run by the mechanical tag-collision proof" in pr.get("v1_disclosure", "")
    assert "OM omitted" in pr.get("v2_disclosure", "")

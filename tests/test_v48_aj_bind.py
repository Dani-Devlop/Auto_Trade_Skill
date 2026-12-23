#!/usr/bin/env python3
"""v48 VG1: AJ bind pin + AK staging pin tests (real behavior, no inflation)."""
import hashlib
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_aj_spec_mechanical_order_and_sha():
    p = ROOT / "data" / "preregistration" / "trackaj_cells_v471.json"
    spec = json.loads(p.read_text())
    ids = [c["id"] for c in spec["cells"]]
    assert ids == ["TRACKAJ-%03d" % i for i in range(1, 10)], "AJ ids must be mechanical 001..009"
    assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == "25876d975839b407", "AJ spec sha16 pin"


def test_aj_spec_survivors_had_frozen_gates():
    spec = json.loads((ROOT / "data" / "preregistration" / "trackaj_cells_v471.json").read_text())
    for c in spec["cells"]:
        f = c["filt_oos"]
        assert f["n"] >= 50 and f["pf"] >= 1.5 and f["dd_pct_at_rung"] <= 15, c["id"]
        assert c["p_t"] <= 0.05, c["id"]


def test_aj_bind_pin_constant():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    line = [l for l in src.splitlines() if l.startswith("TRACK_AJ_FORWARD_START_UTC")][0]
    assert '"2026-12-23T15:05:37Z"' in line, "bind pin must be the verbatim first post-patch cycle"
    assert "None" not in line, "AJ must be BOUND (deploy B applied)"


def test_aj_builder_present_and_assembly():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "def _track_aj_scenarios()" in src
    assert 'meta["track_aj"].append' in src
    assert '"track_aj": []' in src
    assert 'out["track_aj_trades_forward"]' in src
    assert "AJ %d" in src and "aj_bound=%s" in src


def test_trackak_spec_inert_staging_pins():
    p = ROOT / "data" / "preregistration" / "trackak_cells_v48.json"
    spec = json.loads(p.read_text())
    assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == "b44ee00f9d619f2e", "AK spec sha16 pin"
    ids = [c["id"] for c in spec["cells"]]
    assert ids == ["TRACKAK-%03d" % i for i in range(1, len(ids) + 1)], "AK ids mechanical"
    assert spec["n_survivors"] == len(ids) == 29
    for c in spec["cells"]:
        f = c["filt_oos"]
        assert f["n"] >= 50 and f["pf"] >= 1.5 and f["dd_pct_at_rung"] <= 15, c["id"]
    # v49.1 WA0 BIND AK (owner word BIND AK 2026-12-23): supersedes INERT
    # staging (v48 VE1). Pin moved WITH owner-word evidence (v48 VG1 precedent):
    # the executor now loads the AK spec with a lesson-26 UNBOUND->BOUND pin.
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    assert "trackak_cells_v48" in src, "AK spec must be loaded after BIND AK owner word"
    assert "TRACK_AK_FORWARD_START_UTC" in src, "AK bind pin constant must exist"
    assert 'assert _hashlib.sha256(_TRACK_AK_SPEC_PATH.read_bytes()).hexdigest()[:16] == "b44ee00f9d619f2e"' in src, "AK spec sha16 fail-closed assert at executor load"


def test_k1_mining_honesty_pins():
    d = json.loads((ROOT / "data" / "battery" / "v48_k1_mine.json").read_text())
    assert d["prereg_sha16"] == "23f43a0aa70454d3"
    assert d["n_declared"] == 1024 and d["n_results"] == 1024
    surv = [r for r in d["results"] if r["verdict"] == "PASS_BH_FDR"]
    assert len(surv) == 29
    tags = {r["id"][1:3] for r in surv}
    import v48_families_k as ff  # noqa
    assert tags <= set(ff.TAGS), "survivor tags within frozen module"


def test_ve2_sequencing_violation_disclosed():
    doc = (ROOT / "docs" / "bridge" / "v48_checkpoints" / "VE_research_expansion.md").read_text()
    assert "SEQUENCING VIOLATION" in doc and "VOID for staging" in doc

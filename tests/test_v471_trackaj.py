"""v47.1 UG1 — Track AJ staging pins: spec integrity, UNBOUND semantics, parity."""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v471_families as ff  # noqa: E402


def _load_spec():
    p = ROOT / "data" / "preregistration" / "trackaj_cells_v471.json"
    return json.loads(p.read_text())


def test_spec_integrity_mechanical_order():
    spec = _load_spec()
    prereg = json.loads((ROOT / "docs" / "preregistration" / "v471_mining_prereg_j1.json").read_text())
    mine = json.loads((ROOT / "data" / "battery" / "v471_j1_mine.json").read_text())
    surv = set(mine["survivors"])
    # regenerate expected ids in enumeration order
    expected = []
    for sid in prereg["bases_registry"]:
        for fam in prereg["families_fixed_order"]:
            for k in fam["ks"]:
                vid = "F%s%s-V10-%s" % (fam["tag"], k, sid)
                if vid in surv:
                    expected.append(vid)
    assert [c["mine_id"] for c in spec["cells"]] == expected
    assert [c["id"] for c in spec["cells"]] == ["TRACKAJ-%03d" % i for i in range(1, len(expected) + 1)]
    assert spec["n_survivors"] == len(expected)


def test_spec_tags_within_frozen_family_module():
    spec = _load_spec()
    for c in spec["cells"]:
        assert c["tag"] in ff.TAGS
        assert c["k"] in ff.TAG2KS[c["tag"]]


def test_spec_sha16_matches_committed_bytes():
    spec = _load_spec()
    p = ROOT / "data" / "preregistration" / "trackaj_cells_v471.json"
    # the spec itself records provenance; the executor asserts sha16 at load —
    # here we pin the file hash so accidental edits fail loudly
    h = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    assert h == "25876d975839b407"


def test_survivors_had_all_frozen_gates():
    spec = _load_spec()
    mine = json.loads((ROOT / "data" / "battery" / "v471_j1_mine.json").read_text())
    res = {r["id"]: r for r in mine["results"]}
    gf = json.loads((ROOT / "docs" / "preregistration" / "v471_mining_prereg_j1.json").read_text())["gates"]
    for c in spec["cells"]:
        r = res[c["mine_id"]]
        assert r["verdict"] == "PASS_BH_FDR"
        assert not r["fails"]
        f = r["legs"]["filt_oos"]
        assert (f["n"] or 0) >= gf["filt_n_min"]
        assert (f["pf"] or 0) >= gf["filt_pf_min"]
        assert (f["dd_pct_at_rung"] or 99) <= gf["filt_dd_max"]
        assert r["legs"]["p_t"] <= gf["p_t_max"]


def test_mining_run_honesty_flags():
    mine = json.loads((ROOT / "data" / "battery" / "v471_j1_mine.json").read_text())
    assert mine["honesty"]["no_enqueue_in_script"] is True
    assert mine["honesty"]["counters_untouched"] is True
    assert mine["honesty"]["no_orders"] is True
    assert mine["n_results"] == 1024


def test_j_series_zero_collision_with_prior_families():
    import v33_conventions as cc33
    import v46_families as f46
    import v48_families as f48
    import v49_families as f49
    mine_tags = set(ff.TAGS)
    assert not (mine_tags & set(getattr(f46, "TAGS", [])))
    assert not (mine_tags & set(getattr(f48, "TAGS", [])))
    assert not (mine_tags & set(getattr(f49, "TAGS", [])))
    # v33 P/Q predicate dispatch tags (code-level, not prereg-listed)
    assert not (mine_tags & {"PA", "PB", "PC", "PD", "PE", "PF", "PG", "PJ", "PK",
                             "PL", "PM", "PR", "PS", "PT", "PU", "PV", "QA", "QB",
                             "QC", "QD", "QE", "QI"})


def test_executor_module_carries_aj_bound():
    src = (ROOT / "scripts" / "v14_executor.py").read_text()
    # v48 VA0 BIND (owner word AJ BIND): deploy B applied 2026-12-23
    assert 'TRACK_AJ_FORWARD_START_UTC = "2026-12-23T15:05:37Z"' in src
    assert "TRACK_AJ_FORWARD_START_UTC = None" not in src
    assert "_TRACK_AJ_IDS_SET" in src
    assert "v471_families as ff471" in src

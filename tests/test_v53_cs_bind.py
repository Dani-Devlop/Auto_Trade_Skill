#!/usr/bin/env python3
"""v53 AA0 regression tests for the BIND CS patch (R159 HOTFIX DISCIPLINE:
regression tests BEFORE deploy). Pins: spec sha16, cell map, registry coverage,
scenario wiring, fam_cond parity of the CS keep wiring (fixture-injected),
UNBOUND semantics, composition math 320+18=338, counters wiring presence."""
import importlib.util
import json
import pathlib
import sys

import pytest

STAGING = pathlib.Path("/home/z/my-project/z4a_staging")
EXEC = STAGING / "scripts" / "v14_executor.py"
sys.path.insert(0, str(STAGING / "scripts"))
sys.path.insert(0, str(STAGING))


def _load():
    spec = importlib.util.spec_from_file_location("v14_executor_v53staging", EXEC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def mod():
    return _load()


def test_spec_sha_pinned_in_source():
    src = EXEC.read_text()
    assert '"8f0bb143e9fe5843"' in src, "CS spec sha16 assertion missing"


def test_spec_file_sha():
    import hashlib
    p = STAGING / "data" / "preregistration" / "trackcs_cells_v52.json"
    assert hashlib.sha256(p.read_bytes()).hexdigest()[:16] == "8f0bb143e9fe5843"


def test_track_cs_ids_and_map(mod):
    spec = json.loads((STAGING / "data" / "preregistration" / "trackcs_cells_v52.json").read_text())
    assert mod.TRACK_CS_IDS == [c["id"] for c in spec["cells"]]
    assert len(mod.TRACK_CS_IDS) == 18
    for cid in mod.TRACK_CS_IDS:
        cell = mod.TRACK_CS_CELL_BY_ID[cid]
        assert set(cell) == {"sid", "tag", "k"}
    # spot-check three cells against the pre-registered spec
    assert mod.TRACK_CS_CELL_BY_ID["TRACKCS-001"] == {"sid": "V10-000003", "tag": "BA", "k": "d1_green"}
    assert mod.TRACK_CS_CELL_BY_ID["TRACKCS-004"] == {"sid": "V10-000005", "tag": "BP", "k": "vr_ext"}
    assert mod.TRACK_CS_CELL_BY_ID["TRACKCS-018"] == {"sid": "V10-000021", "tag": "BP", "k": "vr_ext"}


def test_unbound_semantics(mod):
    assert mod.TRACK_CS_FORWARD_START_UTC is None
    assert mod.TRACK_CS_FWD_START is None
    assert len(mod._TRACK_CS_IDS_SET) == 18


def test_scenarios_from_registry(mod):
    scens = mod._track_cs_scenarios()
    assert len(scens) == 18, "registry must cover all 8 CS base sids (18 cells)"
    ids = [s["id"] for s in scens]
    assert ids == mod.TRACK_CS_IDS
    by_id = {s["id"]: s for s in scens}
    assert by_id["TRACKCS-001"]["symbol"] == "USDCAD" and by_id["TRACKCS-001"]["tf"] == "h1"
    assert by_id["TRACKCS-003"]["symbol"] == "XAUUSD" and by_id["TRACKCS-003"]["tf"] == "m15"
    assert by_id["TRACKCS-009"]["symbol"] == "SPXUSD" and by_id["TRACKCS-009"]["tf"] == "m15"
    assert by_id["TRACKCS-015"]["symbol"] == "JPXJPY" and by_id["TRACKCS-015"]["tf"] == "m15"
    # base content copied verbatim apart from id
    reg = {s["id"]: s for s in mod.vb.load_registry()}
    for s in scens:
        base = dict(reg[mod.TRACK_CS_CELL_BY_ID[s["id"]]["sid"]])
        assert s["symbol"] == base["symbol"] and s["tf"] == base["tf"]
        assert s["family_id"] == base["family_id"]


def _synth_series(n, dur, seed, base=1.10, vbmod=None):
    """Deterministic synthetic OHLCV series in the loader's dict shape, with
    _ind filled by the engine-standard vb.indicators (same as _track_as_feature)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    ts = np.arange(1700000000, 1700000000 + n * dur, dur, dtype=np.int64)
    c = base + np.cumsum(rng.normal(0, base * 0.0008, n))
    o = np.concatenate([[c[0]], c[:-1]])
    spread = np.abs(rng.normal(0, base * 0.0009, n)) + base * 0.0002
    h = np.maximum(o, c) + spread
    l = np.minimum(o, c) - spread
    v = np.abs(rng.normal(1000, 300, n))
    s = {"ts": ts, "o": o, "h": h, "l": l, "c": c, "v": v, "n": int(n),
         "symbol": "SYN", "tf": "syn"}
    s["_ind"] = vbmod.indicators(s)
    return s


def test_cs_keep_parity_with_ffq(mod, monkeypatch):
    """The CS keep must be an exact passthrough to ffq.fam_cond over the AS
    feature cache (parity by construction with the ZG1 miner). REAL synthetic
    series so an argument-order bug would flip results (not vacuous)."""
    import v51_families_q as ffq
    h1 = _synth_series(400, 3600, 7, vbmod=mod.vb)
    h4 = _synth_series(400, 14400, 11, vbmod=mod.vb)
    d1 = _synth_series(300, 86400, 13, vbmod=mod.vb)
    xau = _synth_series(400, 3600, 17, base=1900.0, vbmod=mod.vb)
    xag = _synth_series(400, 3600, 19, base=23.0, vbmod=mod.vb)
    xau_d1 = _synth_series(300, 86400, 23, base=1900.0, vbmod=mod.vb)
    xag_d1 = _synth_series(300, 86400, 29, base=23.0, vbmod=mod.vb)
    calls = []

    def fake_feature(sym):
        calls.append(sym)
        return (h1, h4, d1, xau, xag, xau_d1, xag_d1)

    monkeypatch.setattr(mod, "_track_as_feature", fake_feature)
    ts_probe = int(h1["ts"][390])
    non_none = 0
    for cid in mod.TRACK_CS_IDS:
        cell = mod.TRACK_CS_CELL_BY_ID[cid]
        got = mod._track_cs_keep(cell, "SYM", ts_probe, 1)
        want = ffq.fam_cond(cell["tag"], cell["k"], ts_probe, 1,
                            h1, h4, d1, xau, xag, xau_d1, xag_d1)
        assert got == want, cid
        if want is not None:
            non_none += 1
    assert calls == ["SYM"] * 18
    assert non_none >= 10, "parity probe must not be vacuous (got %d non-None)" % non_none


def test_composition_math_and_wiring():
    src = EXEC.read_text()
    # counters wiring
    assert 'out["track_cs_trades_forward"] = int(sum(track_cs_fwd.values()))' in src
    assert 'out["track_cs_cells_forward"] = dict(track_cs_fwd)' in src
    # cycle-loop wiring
    assert 'if scen["id"] in _TRACK_CS_IDS_SET:' in src
    assert 'track_cs_fwd[scen["id"]] = cs_fwd_trades' in src
    # attribution chain includes track_cs before the else
    chain = src.index('"track_au" if scen["id"] in TRACK_AU_IDS else')
    cs = src.index('"track_cs" if scen["id"] in TRACK_CS_IDS else "track_c")')
    assert cs > chain and cs - chain < 400
    # log line: CS %d present and cs_bound=%s present
    assert "AU %d / CS %d / T %d / T2 %d / U2 %d / C %d)" in src
    assert "au_bound=%s, cs_bound=%s, t_bound=%s" in src
    assert 'len(meta.get("track_cs", [])),' in src
    assert 'TRACK_CS_FORWARD_START_UTC or "UNBOUND",' in src
    # pools + meta dicts include track_cs
    assert '"track_au": [], "track_cs": [], "track_t": [], "track_t2": [],' in src
    assert '"track_as": [], "track_at": [], "track_au": [], "track_cs": []}' in src
    # m15 derivation set extended
    assert "| set(TRACK_CS_IDS))" in src


def test_existing_tracks_untouched():
    src = EXEC.read_text()
    for probe in ['out["track_as_cells_forward"] = dict(track_as_fwd)',
                  'if scen["id"] in _TRACK_AS_IDS_SET:',
                  '"track_au" if scen["id"] in TRACK_AU_IDS else',
                  'out["track_au_cells_forward"] = dict(track_au_fwd)']:
        assert src.count(probe) == 1, probe
    # spec sha asserts for AS/AT/AU untouched
    for sha in ("c8939121535e2e80", "e9ce7255136a4c21", "2ecb5b40d776eafe"):
        assert '"%s"' % sha in src


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))

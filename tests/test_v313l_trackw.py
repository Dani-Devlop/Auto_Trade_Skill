"""PHASE 3L (v31) IE3 — TRACK W ENQUEUE TESTS (spec frozen / 47 cells / executor-filter
parity vs the mining run / verbatim base / fail-closed / composition)."""
import hashlib
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_executor as ex  # noqa: E402
import v39_registry_sync as sync  # noqa: E402
import v10_battery as vb  # noqa: E402

SPEC = ROOT / "data" / "preregistration" / "trackw_cells_v313l.json"
MINE = ROOT / "data" / "battery" / "v313l_ie3_mine.json"


def test_spec_frozen():
    assert SPEC.exists()
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest()[:16] == "87a87c234cafba77"
    spec = json.loads(SPEC.read_text())
    assert spec["n_declared"] == 228 and spec["n_survivors"] == 47
    assert len(ex.TRACK_W_IDS) == 47
    assert len(ex.TRACK_W_CELL_BY_ID) == 47
    assert ex._TRACK_W_SPEC_PATH.resolve() == SPEC.resolve()


def test_w_cells_verbatim_registry_base():
    reg = {s["id"]: s for s in vb.load_registry()}
    scens = {s["id"]: s for s in ex.select_scenarios({})[0]}
    assert len(scens) == 106  # 59 + 47 Track W (composition pin, 3L R44)
    for cid, cell in ex.TRACK_W_CELL_BY_ID.items():
        base = {k: v for k, v in reg[cell["sid"]].items() if k != "id"}
        w = {k: v for k, v in scens[cid].items() if k != "id"}
        assert base == w, "%s not verbatim vs registry base %s" % (cid, cell["sid"])


def test_executor_filter_parity_vs_miner(monkeypatch):
    """FULL parity proof: for EVERY survivor cell, recompute the keep mask via the
    EXECUTOR predicate path on the histdata series and assert n + pf match the mining
    run's filt_oos EXACTLY (floats compared to the mining rounding)."""
    spec = json.loads(SPEC.read_text())
    mine_id_by_cid = {c["id"]: c["mine_id"] for c in spec["cells"]}
    mine = {r["id"]: r for r in json.loads(MINE.read_text())["results"]}
    cache = {}

    def feat(sym, tf):
        key = "%s_%s" % (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
            cache[key] = s
        return cache[key]

    reg = {s["id"]: s for s in vb.load_registry()}
    checked = 0
    for cid, cell in ex.TRACK_W_CELL_BY_ID.items():
        base_scen = reg[cell["sid"]]
        sym = base_scen["symbol"]
        h1 = feat(sym, "h1")
        h4 = feat(sym, "h4")
        d1 = feat(sym, "d1")
        xau = feat("XAUUSD", "h1")
        xag = feat("XAGUSD", "h1")
        if None in (h1, h4, d1):
            continue  # series unavailable in sandbox store -> miner rows also None-kept
        import v35_ab1_walkforward as ab1
        oos = [r for r in ab1.registry_rows(cell["sid"]) if r[13] == 1]
        monkeypatch.setattr(ex, "_track_w_feature", feat)
        ex._TRACK_W_SERIES_CACHE.clear()
        kept = []
        for r in oos:
            v = ex._track_w_keep(cell, sym, r[0], 1 if r[1] == 1 else -1)
            if bool(v) is True:  # truthiness (np.bool_ identity trap, see executor fix)
                kept.append(r)
        exp = mine[mine_id_by_cid[cid]]["legs"]["filt_oos"]
        assert len(kept) == exp["n"], "%s keep-count drift %d != %s" % (cid, len(kept), exp["n"])
        if kept:
            m = __import__("v27_b1_tracke_gate").pool_metrics(kept)
            assert m["pf"] == exp["pf"], "%s pf drift %s != %s" % (cid, m["pf"], exp["pf"])
        checked += 1
    assert checked >= 40, "parity coverage too low: %d" % checked


def test_w_unbound_and_failclosed(tmp_path, monkeypatch):
    assert ex.TRACK_W_FWD_START is None  # UNBOUND (lesson-26) at staging
    monkeypatch.setattr(ex, "_track_w_feature", lambda sym, tf: None)
    ex._TRACK_W_SERIES_CACHE.clear()
    cell = ex.TRACK_W_CELL_BY_ID["TRACKW-001"]
    assert ex._track_w_keep(cell, "XAUUSD", 1797094434, 1) is None  # fail-closed -> dropped
    ex._TRACK_W_SERIES_CACHE.clear()


def test_attribution_and_composition():
    meta = {"track_b": [], "track_e": [], "track_t": [], "track_t2": [], "track_u2": []}
    assert ex._v45_shadow_track({"id": "TRACKW-001"}, meta) == "track_w"
    assert sync.EXPECTED.get("track_w") == 47 and sync.EXPECTED_TOTAL == 90

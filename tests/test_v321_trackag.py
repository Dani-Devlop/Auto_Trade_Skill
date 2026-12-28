"""PHASE 2W (v32.1) LB1 — TRACK AG ENQUEUE TESTS (spec frozen / 3 cells / executor
meta-label keep-rule parity vs the mining run / verbatim base / fail-closed /
UNBOUND / composition + registry pins)."""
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

SPEC = ROOT / "data" / "preregistration" / "trackag_cells_v321.json"
SPEC_SHA16 = "9b38e6680cbc206b"
MINE = ROOT / "data" / "battery" / "v321_lb1_metalabel.json"


def test_spec_frozen():
    assert SPEC.exists()
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest()[:16] == SPEC_SHA16
    spec = json.loads(SPEC.read_text())
    assert spec["n_declared"] == 18 and spec["n_survivors"] == 3
    assert len(ex.TRACK_AG_IDS) == 3
    assert len(ex.TRACK_AG_CELL_BY_ID) == 3
    assert ex._TRACK_AG_SPEC_PATH.resolve() == SPEC.resolve()
    assert ex.TRACK_AG_FWD_START is None  # UNBOUND (lesson-26) at staging
    for c in spec["cells"]:
        assert len(c["w"]) == 5 and len(c["mu"]) == 5 and len(c["sd"]) == 5
        assert c["feature_order"][0] == "f1_side"


def test_ag_cells_verbatim_registry_base():
    reg = {s["id"]: s for s in vb.load_registry()}
    scens = {s["id"]: s for s in ex.select_scenarios({})[0]}
    assert len(scens) == 398  # MOVED 394->398 owner word BIND PASSERS v57.3 WA5 (Track VWA 4 = 4 BH-FDR walk-forward survivors of prereg sha16 b7f1691b70023fe0 / run v573_wa_run.json 5460 combos bar_tests 14,380,660; NO-LOOKAHEAD regression R1/R2/R3 PASS; composition 398 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; R158 accrual-ONLY; forward gates R142/R145 UNCHANGED) # MOVED 358->378 owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS (R167 bind immediately; Track DB 20 round-5 survivors; pins 2026-12-24T18:44:19Z verbatim executor.log '378 scenarios' db_bound=UNBOUND then pinned db_bound=2026-12-24T18:44:19Z verified; R158 accrual-ONLY; R167 target 37/50 honest) # MOVED 338->358 owner word BIND ALL SURVIVORS v54.1 ZC2 (BE1 3 + DA 17; pins 2026-12-24T17:50:21Z verbatim executor.log '358 scenarios' be1/da_bound=UNBOUND then pinned be1/da_bound=2026-12-24T17:50:21Z verified 17:56:58Z; R158/R167 accrual-ONLY; R167 target >=50 survivors NOT MET: 17 honest disclosed) # MOVED 320->338 owner word BIND CS v53 AA0 (CS 18; first post-patch cycle 2026-12-24T14:01:14Z verbatim executor.log '338 scenarios' cs_bound=UNBOUND then pinned cs_bound=2026-12-24T14:01:14Z verified 14:03:23Z; audit seq 111; R162 accrual-ONLY; R159 21 staging tests 0 fail) MOVED 299->320 owner words BIND AS/AT/AU v52.1 (AS 18 + AT 2 + AU 1; pins 2026-12-24T11:05:24Z verbatim executor.log '320 scenarios'; audit seq 108/109; R158 accrual-ONLY; AP HELD)  # 147 + 59 Y + 10 AA (composition pin, 2W LB1 R44 + 3L IB1 R44 + 3M v38 MB1 R44) MOVED 279->299 owner words BIND AO + BIND AQ v50.1 XA0/XA1 (AO 19 bind 2026-12-23T22:11:25Z verbatim executor.log '298 scenarios'; AQ 1 bind 2026-12-23T22:15:06Z verbatim '299 scenarios'; audit seq 96/97; AP HELD) # MOVED 379->381 owner words RE-QUALIFY + BIND 10 (v56.1 RB1/RB3: Track DA 17->9 — 8 cells VOIDED by the I-54.6 completed-bar re-qualification, R221 retire/freeze verbatim; Track TZ 10 forward-only staged v54.3 TE1 mined completed-bar; composition 381 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation PENDING) # MOVED 381->394 owner word ALL BINDS v55 AB1 (Track TY 13 — the v56.1 RE1 Y-series BH-FDR survivors staged tracky_cells_v561.json sha16 27a1f82b7db491b0 forward-only, mined POST-I-54.6-fix completed-bar; composition 394 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation in progress v55 AA pipeline start)
    for cid, cell in ex.TRACK_AG_CELL_BY_ID.items():
        base = {k: v for k, v in reg[cell["base_sid"]].items() if k != "id"}
        v = {k: v for k, v in scens[cid].items() if k != "id"}
        assert base == v, "%s not verbatim vs registry base %s" % (cid, cell["base_sid"])


def test_executor_filter_parity_vs_miner(monkeypatch):
    """FULL parity proof: for EVERY survivor cell, recompute the keep mask via the
    EXECUTOR path (frozen w/mu/sd/theta features+model rule) on the histdata series
    and assert keep-count + pf match the mining run's filt_oos EXACTLY. The TB
    labels are TRAIN-ONLY - this test proves the FORWARD rule (features+model)
    reproduces the miner's filtered set on the same rows."""
    spec = json.loads(SPEC.read_text())
    mine_by_id = {r["id"]: r for r in json.loads(MINE.read_text())["results"]}
    import v35_ab1_walkforward as ab1
    import v33_conventions as cc
    reg = {s["id"]: s for s in vb.load_registry()}
    oos_cache = {}

    def oos_rows(sid):
        if sid not in oos_cache:
            rows, _ = cc.corrected_bias_rows(sid, ab1, vb,
                                             __import__("v27_b1_tracke_gate"))
            oos_cache[sid] = [r for r in rows if r[13] == 1]
        return oos_cache[sid]

    cache = {}

    def feat(sym, tf):
        key = "%s_%s" % (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            if s is not None:
                s["_ind"] = vb.indicators(s)
            cache[key] = s
        return cache[key]

    # the executor's feature path reads FORWARD stores; in the sandbox feed it the
    # identical histdata series (same dict shape + indicators)
    monkeypatch.setattr(ex, "_track_ag_feature", feat)
    ex._TRACK_AG_SERIES_CACHE.clear()
    checked = 0
    for cid, cell in ex.TRACK_AG_CELL_BY_ID.items():
        base_scen = reg[cell["base_sid"]]
        sym = base_scen["symbol"]
        oos = oos_rows(cell["base_sid"])
        kept = []
        for r in oos:
            v = ex._track_ag_keep(cell, sym, r[0], 1 if r[1] == 1 else -1)
            assert v is not None, "%s: feature unavailable on full histdata series" % cid
            if bool(v) is True:  # truthiness (np.bool_ identity trap lesson, carried)
                kept.append(r)
        exp = mine_by_id[cell["mine_id"]]["legs"]["filt_oos"]
        assert len(kept) == exp["n"], "%s keep-count drift %d != %s" % (cid, len(kept), exp["n"])
        if kept:
            m = __import__("v27_b1_tracke_gate").pool_metrics(kept)
            assert m["pf"] == exp["pf"], "%s pf drift %s != %s" % (cid, m["pf"], exp["pf"])
        checked += 1
    assert checked == 3, "parity coverage too low: %d" % checked
    ex._TRACK_AG_SERIES_CACHE.clear()


def test_ag_unbound_and_failclosed(monkeypatch):
    assert ex.TRACK_AG_FWD_START is None  # UNBOUND (lesson-26) at staging
    monkeypatch.setattr(ex, "_track_ag_feature", lambda sym, tf: None)
    cell = ex.TRACK_AG_CELL_BY_ID[ex.TRACK_AG_IDS[0]]
    assert ex._track_ag_keep(cell, "XAGUSD", 1797094434, 1) is None  # fail-closed -> dropped
    ex._TRACK_AG_SERIES_CACHE.clear()


def test_attribution_and_composition():
    meta = {"track_b": [], "track_e": [], "track_t": [], "track_t2": [], "track_u2": []}
    assert ex._v45_shadow_track({"id": ex.TRACK_AG_IDS[0]}, meta) == "track_ag"
    assert sync.EXPECTED.get("track_ag") == 3 and sync.EXPECTED_TOTAL == 228  # 190 + 10 AA (3M v38 MB1)

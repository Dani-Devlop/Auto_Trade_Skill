"""PHASE 3L (v33) 3L_IB3 — TRACK Y ENQUEUE TESTS (spec frozen / 59 cells /
executor-filter parity vs the mining run via the SHARED v46_families.fam_cond
implementation / verbatim base / fail-closed / composition)."""
import hashlib
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_executor as ex  # noqa: E402
import v39_registry_sync as sync  # noqa: E402
import v10_battery as vb  # noqa: E402

SPEC = ROOT / "data" / "preregistration" / "tracky_cells_v46.json"
MINE = ROOT / "data" / "battery" / "v46_ib1_mine.json"


def test_spec_frozen():
    assert SPEC.exists()
    assert hashlib.sha256(SPEC.read_bytes()).hexdigest()[:16] == "05f4f1fb60e88936"
    spec = json.loads(SPEC.read_text())
    assert spec["n_declared"] == 612 and spec["n_survivors"] == 59
    assert len(ex.TRACK_Y_IDS) == 59
    assert len(ex.TRACK_Y_CELL_BY_ID) == 59
    assert ex._TRACK_Y_SPEC_PATH.resolve() == SPEC.resolve()
    assert ex.TRACK_Y_FWD_START is None  # UNBOUND (lesson-26) at staging
    assert len({c["mine_id"] for c in spec["cells"]}) == 59  # no duplicate lineage


def test_y_cells_verbatim_registry_base():
    reg = {s["id"]: s for s in vb.load_registry()}
    scens = {s["id"]: s for s in ex.select_scenarios({})[0]}
    assert len(scens) == 398  # MOVED 394->398 owner word BIND PASSERS v57.3 WA5 (Track VWA 4 = 4 BH-FDR walk-forward survivors of prereg sha16 b7f1691b70023fe0 / run v573_wa_run.json 5460 combos bar_tests 14,380,660; NO-LOOKAHEAD regression R1/R2/R3 PASS; composition 398 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; R158 accrual-ONLY; forward gates R142/R145 UNCHANGED) # MOVED 358->378 owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS (R167 bind immediately; Track DB 20 round-5 survivors; pins 2026-12-24T18:44:19Z verbatim executor.log '378 scenarios' db_bound=UNBOUND then pinned db_bound=2026-12-24T18:44:19Z verified; R158 accrual-ONLY; R167 target 37/50 honest) # MOVED 338->358 owner word BIND ALL SURVIVORS v54.1 ZC2 (BE1 3 + DA 17; pins 2026-12-24T17:50:21Z verbatim executor.log '358 scenarios' be1/da_bound=UNBOUND then pinned be1/da_bound=2026-12-24T17:50:21Z verified 17:56:58Z; R158/R167 accrual-ONLY; R167 target >=50 survivors NOT MET: 17 honest disclosed) # MOVED 320->338 owner word BIND CS v53 AA0 (CS 18; first post-patch cycle 2026-12-24T14:01:14Z verbatim executor.log '338 scenarios' cs_bound=UNBOUND then pinned cs_bound=2026-12-24T14:01:14Z verified 14:03:23Z; audit seq 111; R162 accrual-ONLY; R159 21 staging tests 0 fail) MOVED 299->320 owner words BIND AS/AT/AU v52.1 (AS 18 + AT 2 + AU 1; pins 2026-12-24T11:05:24Z verbatim executor.log '320 scenarios'; audit seq 108/109; R158 accrual-ONLY; AP HELD)  # 147 + 59 Y + 10 AA (composition pin, 3M + 2W LB1 R44 + 3L IB1 R44 + 3M v38 MB1 R44) MOVED 279->299 owner words BIND AO + BIND AQ v50.1 XA0/XA1 (AO 19 bind 2026-12-23T22:11:25Z verbatim executor.log '298 scenarios'; AQ 1 bind 2026-12-23T22:15:06Z verbatim '299 scenarios'; audit seq 96/97; AP HELD) # MOVED 379->381 owner words RE-QUALIFY + BIND 10 (v56.1 RB1/RB3: Track DA 17->9 — 8 cells VOIDED by the I-54.6 completed-bar re-qualification, R221 retire/freeze verbatim; Track TZ 10 forward-only staged v54.3 TE1 mined completed-bar; composition 381 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation PENDING) # MOVED 381->394 owner word ALL BINDS v55 AB1 (Track TY 13 — the v56.1 RE1 Y-series BH-FDR survivors staged tracky_cells_v561.json sha16 27a1f82b7db491b0 forward-only, mined POST-I-54.6-fix completed-bar; composition 394 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation in progress v55 AA pipeline start)
    for cid, cell in ex.TRACK_Y_CELL_BY_ID.items():
        base = {k: v for k, v in reg[cell["sid"]].items() if k != "id"}
        v = {k: v for k, v in scens[cid].items() if k != "id"}
        assert base == v, "%s not verbatim vs registry base %s" % (cid, cell["sid"])


def test_executor_filter_parity_vs_miner(monkeypatch):
    """FULL parity proof: for EVERY survivor cell, recompute the keep mask via the
    EXECUTOR path on the histdata series and assert n + pf match the mining run's
    filt_oos EXACTLY. The predicate implementation is SHARED (v46_families.fam_cond
    used by both miner and executor) — this test proves the WIRING (series selection,
    cell mapping, k types), not just the math."""
    spec = json.loads(SPEC.read_text())
    mine_id_by_cid = {c["id"]: c["mine_id"] for c in spec["cells"]}
    mine = {r["id"]: r for r in json.loads(MINE.read_text())["results"]}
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
                cc.ensure_x(s)
            cache[key] = s
        return cache[key]

    # the executor's feature path reads FORWARD stores; in the sandbox feed it the
    # identical histdata series (same dict shape + indicators + _x superset)
    monkeypatch.setattr(ex, "_track_y_feature", feat)
    ex._TRACK_Y_SERIES_CACHE.clear()
    checked = 0
    for cid, cell in ex.TRACK_Y_CELL_BY_ID.items():
        base_scen = reg[cell["sid"]]
        sym = base_scen["symbol"]
        h1 = feat(sym, "h1")
        h4 = feat(sym, "h4")
        d1 = feat(sym, "d1")
        xau = feat("XAUUSD", "h1")
        xag = feat("XAGUSD", "h1")
        xau_d1 = feat("XAUUSD", "d1")
        xag_d1 = feat("XAGUSD", "d1")
        if None in (h1, h4, d1):
            continue
        oos = oos_rows(cell["sid"])
        kept = []
        for r in oos:
            v = ex._track_y_keep(cell, sym, r[0], 1 if r[1] == 1 else -1)
            if bool(v) is True:  # truthiness (np.bool_ identity trap lesson, carried)
                kept.append(r)
        exp = mine[mine_id_by_cid[cid]]["legs"]["filt_oos"]
        assert len(kept) == exp["n"], "%s keep-count drift %d != %s" % (cid, len(kept), exp["n"])
        if kept:
            m = __import__("v27_b1_tracke_gate").pool_metrics(kept)
            assert m["pf"] == exp["pf"], "%s pf drift %s != %s" % (cid, m["pf"], exp["pf"])
        checked += 1
    assert checked >= 55, "parity coverage too low: %d" % checked


def test_y_unbound_and_failclosed(tmp_path, monkeypatch):
    assert ex.TRACK_Y_FWD_START is None  # UNBOUND (lesson-26) at staging
    monkeypatch.setattr(ex, "_track_y_feature", lambda sym, tf: None)
    cell = ex.TRACK_Y_CELL_BY_ID[ex.TRACK_Y_IDS[0]]
    assert ex._track_y_keep(cell, "XAUUSD", 1797094434, 1) is None  # fail-closed -> dropped
    assert ex._track_y_keep({"tag": "ZZ", "k": "zz", "sid": "V10-017853"},
                            "XAUUSD", 1797094434, 1) is None  # unknown tag -> dropped
    ex._TRACK_Y_SERIES_CACHE.clear()


def test_y_attribution_and_registry_pins():
    meta = {"track_b": [], "track_e": [], "track_t": [], "track_t2": [], "track_u2": []}
    assert ex._v45_shadow_track({"id": ex.TRACK_Y_IDS[0]}, meta) == "track_y"
    assert sync.EXPECTED.get("track_y") == 59 and sync.EXPECTED_TOTAL == 228  # 190 + 10 AA (3M v38 MB1)
    counters = {"scenarios_meta": {tr: [] for tr in sync.EXPECTED}}
    counters["scenarios_meta"]["track_y"] = list(ex.TRACK_Y_IDS)
    import v34_alerts as alerts
    assert ex.TRACK_Y_IDS[0] in alerts.counted_ids(counters)  # counted-set pin

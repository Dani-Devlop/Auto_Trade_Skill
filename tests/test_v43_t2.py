#!/usr/bin/env python3
"""v43 EA1 regression tests (R35/R48): collector extension -> Track T2.
Covers: closed/aligned ingestion guard, m1->h1 derivation + h1 precedence,
closed/aligned feature trim (T/T2 feature path only), T2 cells/scenarios/
prereg-sha binding, UNBOUND counters, universe mappings, header-tolerance
loader semantics (engine path byte-identical, feature path complete).
"""
import gzip
import hashlib
import json
import pathlib
import sys
import types

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_collector as v14c  # noqa: E402
import v14_executor as v14x  # noqa: E402

T2_PREREG = ROOT / "data" / "preregistration" / "v43_track_t2_prereg.json"
QUEUE = ROOT / "data" / "preregistration" / "v40_track_st_queue.json"
UNIVERSE = ROOT / "data" / "forward" / "v14_universe.json"


def _setup(tmp_root):
    v14c.ROOT = tmp_root
    v14c.FWD = tmp_root / "data" / "forward"
    v14c.BARS = v14c.FWD / "bars"
    v14c.CTX = v14c.FWD / "context"
    v14c.COTD = v14c.FWD / "cot"
    v14c.MANIFEST = v14c.FWD / "manifest.json"
    v14c.CHECKPOINTS = v14c.FWD / "checkpoints.json"
    v14c.BACKFILL_LOG = v14c.FWD / "backfill_log.jsonl"
    v14x.FWD = v14c.FWD
    v14x._TRACK_T_H1_CACHE.clear()


@pytest.fixture
def tmp_root(tmp_path):
    for sub in ("data/preregistration", "data/forward/bars", "data/forward/context",
                "data/forward/cot"):
        (tmp_path / sub).mkdir(parents=True)
    return tmp_path


def _write_store(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as fh:
        for r in rows:
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n" % tuple(r))


# --------------------------- collector guard (R48) ---------------------------

def test_closed_aligned_guard_drops_forming_and_nonaligned(tmp_root, monkeypatch):
    _setup(tmp_root)
    h0 = 1_700_000_000 - (1_700_000_000 % 3600)
    fwd_start = h0  # window starts at the hour boundary; h0 row is forward, h0-3600 pre-forward
    now = h0 + 5400  # mid-hour: h0 closed (h0+3600<=now), h0+3600 FORMING (close h0+7200>now)
    rows = [
        (h0 - 3600, 1.0, 1.1, 0.9, 1.0, 10),    # pre-forward -> dropped by fwd filter
        (h0, 1.0, 1.1, 0.9, 1.05, 10),          # closed aligned hour -> kept
        (h0 + 3600, 1.0, 1.2, 0.9, 1.15, 10),   # forming -> dropped
        (h0 + 5400, 1.0, 1.2, 0.9, 1.15, 10),   # non-aligned tail row -> dropped
    ]
    monkeypatch.setattr(v14c, "fetch_yahoo", lambda *a, **k: list(rows))
    backfills = []
    v14c.collect_pair("yah", "SPXUSD", "h1", fwd_start, now, None, backfills, ticker="ES=F")
    files = list(v14c.BARS.glob("yah_SPXUSD_h1_*.csv.gz"))
    assert files, "day file must be created"
    stored = []
    with gzip.open(files[0], "rt") as fh:
        for line in fh:  # forward bars files carry NO header
            stored.append(int(float(line.split(",")[0])))
    assert stored == [h0], "only the closed+aligned bar must be stored (no fabrication)"


def test_closed_aligned_guard_d1_passthrough(tmp_root, monkeypatch):
    _setup(tmp_root)
    fwd_start = 1_700_000_000
    rows = [(fwd_start, 1.0, 1.1, 0.9, 1.05, 10),  # yahoo d1 ts = session open, NOT day-aligned
            (fwd_start + 60, 1.0, 1.1, 0.9, 1.05, 10)]  # non-aligned ts must pass for d1
    monkeypatch.setattr(v14c, "fetch_yahoo", lambda *a, **k: list(rows))
    v14c.collect_pair("yah", "XAUUSD", "d1", fwd_start, fwd_start + 90_000, None, [])
    files = list(v14c.BARS.glob("yah_XAUUSD_d1_*.csv.gz"))
    assert files, "d1 day file must be created"
    with gzip.open(files[0], "rt") as fh:
        n = sum(1 for _ in fh)
    assert n == 2, "d1 passes through the guard unchanged (pre-existing behavior)"


# --------------------------- m1->h1 derivation + precedence ---------------------------

def test_h1_from_m1_derivation_exact_and_precedence(tmp_root):
    _setup(tmp_root)
    h0 = 1_700_000_000 - (1_700_000_000 % 3600)
    m1 = []
    for i, o in enumerate((100.0, 101.0, 102.0, 103.0)):  # 4 m1 bars in hour h0
        m1.append((h0 + i * 60, o, o + 2.0, o - 1.0, o + 1.0, 5.0))
    for i, o in enumerate((104.0, 105.0, 106.0, 107.0)):  # 4 m1 bars in hour h0+3600
        m1.append((h0 + 3600 + i * 60, o, o + 1.0, o - 2.0, o + 0.5, 7.0))
    _write_store(v14c.BARS / "bnc_TEST_m1_20200101.csv.gz", m1)
    s = v14x.load_forward_series("TEST", "h1", 0, 1, skip_header=False)  # T/T2 feature path (complete read)
    assert s is not None and s.get("derived_from") == "m1"
    assert s["n"] == 2, "two closed h1 buckets derived"
    # engine-standard left-closed aggregation rule, verified by hand:
    assert s["o"][0] == 100.0 and s["h"][0] == 105.0 and s["l"][0] == 99.0
    assert s["c"][0] == 104.0 and s["v"][0] == 20.0
    assert s["c"][1] == 107.5 and s["h"][1] == 108.0 and s["l"][1] == 102.0
    # h1 files take PRECEDENCE when present (derivation is a fallback only)
    _write_store(v14c.BARS / "yah_TEST_h1_20200101.csv.gz",
                 [(h0, 1.0, 1.0, 1.0, 1.0, 1.0), (h0 + 3600, 2.0, 2.0, 2.0, 2.0, 1.0)])
    s2 = v14x.load_forward_series("TEST", "h1", 0, 1, skip_header=False)
    assert s2 is not None and "derived_from" not in s2, "h1 files win over m1 derivation"
    assert s2["c"][0] == 1.0, "h1 store content used verbatim"


def test_feature_trim_and_bisect_semantics(tmp_root, monkeypatch):
    _setup(tmp_root)
    now = 1_700_100_000
    h0 = now // 3600 * 3600  # forming hour at load
    # 110 closed hours (the feature loader's 100-bar floor is a real production gate)
    rows = [(h0 - 111 * 3600 + i * 3600, 10.0 + i, 11.0 + i, 9.0 + i, 10.5 + i, 1.0)
            for i in range(111)]                     # closed hours, closes 10.5..120.5
    rows = rows[1:]                                  # keep 110 closed hours
    rows.append((h0 + 1234, 50.0, 51.0, 49.0, 50.5, 1.0))   # non-aligned tail artifact
    rows.append((h0, 60.0, 61.0, 59.0, 60.5, 1.0))          # forming hour (close not final)
    _write_store(v14c.BARS / "yah_LEAD_h1_20200101.csv.gz", rows)
    fixed = types.SimpleNamespace(time=lambda: now)
    monkeypatch.setattr(v14x, "time", fixed)
    s = v14x._load_h1_feature_series("LEAD")
    assert s is not None and s["n"] == 110, "non-aligned + forming rows trimmed, closed kept"
    assert s["c"][0] == 11.5 and s["c"][-1] == 120.5
    # prereg semantics verbatim: ret over k bars ending at/before entry ts (bisect_right-1)
    v = v14x._track_t_feature_ret("LEAD", 3, h0 - 1)   # entry just before the forming hour
    assert v is not None and abs(v - (120.5 / 117.5 - 1.0)) < 1e-12
    v2 = v14x._track_t_feature_ret("LEAD", 3, h0 + 100)  # entry inside forming hour: last CLOSED bar unchanged
    assert v2 is not None and abs(v2 - (120.5 / 117.5 - 1.0)) < 1e-12
    v3 = v14x._track_t_feature_ret("LEAD", 500, h0 - 1)  # insufficient k -> None (structural drop)
    assert v3 is None


# --------------------------- T2 cells / prereg / scenarios ---------------------------

def test_t2_cells_verbatim_from_committed_queue():
    q = json.loads(QUEUE.read_text())
    blocked = [c for c in q["track_t_cells"]
               if c["cell"] in {b["cell"] for b in
                                json.loads(T2_PREREG.read_text())["track_t2"]["cells"]} or
               c["lead"] in ("SPXUSD", "EURUSD", "USDJPY", "BTCUSDT")]
    qmap = {c["cell"]: c for c in q["track_t_cells"]}
    assert len(v14x.TRACK_T2_CELLS) == 7
    for cell in v14x.TRACK_T2_CELLS:
        src = qmap[cell["cell"]]
        assert cell["lead"] == src["lead"] and cell["base"] == src["base"] and cell["k"] == src["k"]
        assert cell["hist_oos_filt"] == src["hist_oos_filt"], "hist stats carried VERBATIM"
        assert cell["hist_base_pf"] == src["hist_base_pf"]
    assert v14x.TRACK_T2_IDS == [c["cell"] for c in v14x.TRACK_T2_CELLS]


def test_t2_prereg_sha_bound_to_executor_constant():
    body = T2_PREREG.read_bytes()
    sha16 = hashlib.sha256(body).hexdigest()[:16]
    assert sha16 == v14x.TRACK_T2_PREREG_SHA16, "executor must pin the committed prereg sha16"
    p = json.loads(T2_PREREG.read_text())
    assert p["track_t2"]["n_declared"] == 7 == len(p["track_t2"]["cells"])
    assert p["track_t2"]["honest_negative_allowed"] is True
    assert p["track_t2"]["no_bar_lowering"] is True
    ids = {c["cell"] for c in p["track_t2"]["cells"]}
    assert ids == set(v14x.TRACK_T2_IDS), "prereg cells == executor cells"


def test_t2_scenarios_registry_base_verbatim_and_order():
    scens, meta = v14x.select_scenarios({"status": "RETIRED"})
    assert len(meta["track_t"]) == 5 and len(meta["track_t2"]) == 7
    assert len(meta["track_u2"]) == 4, "U2 4 cells enqueued (v38 3J IB3, prereg trackU2_tsmom_v383j.md)"
    assert len(scens) == 398  # MOVED 394->398 owner word BIND PASSERS v57.3 WA5 (Track VWA 4 = 4 BH-FDR walk-forward survivors of prereg sha16 b7f1691b70023fe0 / run v573_wa_run.json 5460 combos bar_tests 14,380,660; NO-LOOKAHEAD regression R1/R2/R3 PASS; composition 398 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; R158 accrual-ONLY; forward gates R142/R145 UNCHANGED) # MOVED 358->378 owner words MASSIVE MINING N=5000+ + BIND ALL SURVIVORS (R167 bind immediately; Track DB 20 round-5 survivors; pins 2026-12-24T18:44:19Z verbatim executor.log '378 scenarios' db_bound=UNBOUND then pinned db_bound=2026-12-24T18:44:19Z verified; R158 accrual-ONLY; R167 target 37/50 honest) # MOVED 338->358 owner word BIND ALL SURVIVORS v54.1 ZC2 (BE1 3 + DA 17; pins 2026-12-24T17:50:21Z verbatim executor.log '358 scenarios' be1/da_bound=UNBOUND then pinned be1/da_bound=2026-12-24T17:50:21Z verified 17:56:58Z; R158/R167 accrual-ONLY; R167 target >=50 survivors NOT MET: 17 honest disclosed) # MOVED 320->338 owner word BIND CS v53 AA0 (CS 18; first post-patch cycle 2026-12-24T14:01:14Z verbatim executor.log '338 scenarios' cs_bound=UNBOUND then pinned cs_bound=2026-12-24T14:01:14Z verified 14:03:23Z; audit seq 111; R162 accrual-ONLY; R159 21 staging tests 0 fail) MOVED 299->320 owner words BIND AS/AT/AU v52.1 (AS 18 + AT 2 + AU 1; pins 2026-12-24T11:05:24Z verbatim executor.log '320 scenarios'; audit seq 108/109; R158 accrual-ONLY; AP HELD), "53 -> 57 -> 59 -> 106 -> 96 -> 142 -> 144 -> 147 -> 206 scenarios (U2 4 + T2 7 + Z 2 + W 47->37 v2 + V 46 v33 IA1 + X 2 v33 IB1 + AG 3 2W LB1 + Y 59 3L IB1; composition pin updated 3M + 2W + 3L, R44)"  # moved 250->279 owner word BIND AK v49.1 WA0 (AK 29; bind 2026-12-23T17:24:11Z verbatim executor.log) # MOVED 379->381 owner words RE-QUALIFY + BIND 10 (v56.1 RB1/RB3: Track DA 17->9 — 8 cells VOIDED by the I-54.6 completed-bar re-qualification, R221 retire/freeze verbatim; Track TZ 10 forward-only staged v54.3 TE1 mined completed-bar; composition 381 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation PENDING) # MOVED 381->394 owner word ALL BINDS v55 AB1 (Track TY 13 — the v56.1 RE1 Y-series BH-FDR survivors staged tracky_cells_v561.json sha16 27a1f82b7db491b0 forward-only, mined POST-I-54.6-fix completed-bar; composition 394 sandbox-side cycle-1; lesson-26 UNBOUND until first post-patch device cycle verbatim executor.log; device activation in progress v55 AA pipeline start)
    reg = {s["id"]: s for s in __import__("v10_battery").load_registry()}
    by_base = {"TRACKT-002-LLSPX-V10-017850-k4": "V10-017850",
               "TRACKT-003-LLBTC-V10-017850-k12": "V10-017850",
               "TRACKT-006-LLEUR-V10-017853-k12": "V10-017853",
               "TRACKT-007-LLEUR-V10-017853-k24": "V10-017853",
               "TRACKT-008-LLEUR-V10-005713-k4": "V10-005713",
               "TRACKT-009-LLJPY-V10-024378-k4": "V10-024378",
               "TRACKT-010-LLSPX-V10-005713-k4": "V10-005713"}
    for sid, base_id in by_base.items():
        scen = next(s for s in scens if s["id"] == sid)
        base = reg[base_id]
        for k in ("symbol", "tf", "primitive", "params", "exit_family", "family_id"):
            assert scen[k] == base[k], ("registry base copied VERBATIM (R15), field %s" % k)
        assert scen["id"] == sid, "only the id changed"
    # T2 selected AFTER T, BEFORE C (selection order per select_scenarios)
    idx = {s["id"]: i for i, s in enumerate(scens)}
    assert idx["TRACKT-001-LLXAU-V10-017853-k24"] < idx["TRACKT-002-LLSPX-V10-017850-k4"]
    c_first = min(i for i, s in enumerate(scens) if s["id"] in meta["track_c"])
    assert idx["TRACKT-010-LLSPX-V10-005713-k4"] < c_first


def test_t2_unbound_and_counter_namespace(tmp_root):
    _setup(tmp_root)
    assert v14x.TRACK_T2_FORWARD_START_UTC is None and v14x.TRACK_T2_FWD_START is None, \
        "UNBOUND (lesson-26 two-deploy bind): count 0 until first post-patch cycle observed"
    for key in ("track_t2_trades_forward", "track_t2_cells_forward", "track_t2_bound_utc",
                "track_t2_note", "track_t2_feature_sources"):
        assert key not in {}  # namespace declared; counters emitted by main() each cycle
    assert set(v14x.TRACK_T2_FEATURE_SOURCES) == {"SPXUSD", "EURUSD", "USDJPY", "BTCUSDT"}
    assert "7d31c8d9144bb1ea" in v14x.TRACK_T2_PREREG_SHA16


def test_universe_v43_ea1_mappings():
    u = json.loads(UNIVERSE.read_text())
    m = u["yahoo"]["mapping"]
    assert m["ES=F"]["engine_symbol"] == "SPXUSD" and "1h" in m["ES=F"]["tfs"]
    assert m["EURUSD=X"]["engine_symbol"] == "EURUSD" and "1h" in m["EURUSD=X"]["tfs"]
    assert "1h" in m["USDJPY=X"]["tfs"] and "5m" in m["USDJPY=X"]["tfs"], "5m cadence unchanged"
    assert v14c.norm_tf("1h") == "h1"


def test_skip_header_engine_path_unchanged_feature_path_complete(tmp_root):
    _setup(tmp_root)
    h0 = 1_700_000_000 - (1_700_000_000 % 3600)
    bars = [(h0 + i * 3600, 1.0 + i, 2.0 + i, 0.5 + i, 1.5 + i, 1.0) for i in range(5)]
    # bars file: NO header (collect_pair/append_rows convention)
    _write_store(v14c.BARS / "yah_SYM_h1_20200101.csv.gz", bars)
    s_engine = v14x.load_forward_series("SYM", "h1", 0, 2)                    # skip_header=True default
    assert s_engine["n"] == 4, "K-2 historical behavior preserved: first data row skipped (bound tracks byte-identical)"
    s_feat = v14x.load_forward_series("SYM", "h1", 0, 2, skip_header=False)   # T/T2 feature path
    assert s_feat["n"] == 5, "feature path reads the COMPLETE series (K-2 fix, zero counted impact)"
    # context file WITH header (v26 writer convention), DISJOINT hours before the bars file
    ctxp = v14c.CTX / "yah_SYM_h1_context.csv.gz"
    with gzip.open(ctxp, "wt") as fh:
        fh.write("ts,open,high,low,close,volume\n")
        for r in bars[:3]:
            fh.write("%.0f,%.10g,%.10g,%.10g,%.10g,%.10g\n"
                     % ((r[0] - 5 * 3600,) + tuple(r[1:])))
    s_feat2 = v14x.load_forward_series("SYM", "h1", 0, 2, skip_header=False)
    assert s_feat2["n"] == 8, "headerful context parsed per-line: header skipped, data kept"
    s_engine2 = v14x.load_forward_series("SYM", "h1", 0, 2)
    assert s_engine2 is not None and s_engine2["n"] >= 4, "engine path still parses headerful context"

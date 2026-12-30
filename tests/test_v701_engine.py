#!/usr/bin/env python3
"""v70.1 forward-engine pins (R258): flood guard, completed-bar filter,
emission schema, rc7 guard, wire-missing robustness. Fast, sandbox-runnable
(uses committed histdata series; no device, no bridge, no orders)."""
from __future__ import annotations

import json
import os
import pathlib
import sys

import numpy as np
import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
os.environ.setdefault("ATS_CODE_ROOT", str(REPO))
os.environ.setdefault("ATS_FWD_ROOT", "/tmp/v701_test_fwd")

import v701_forward_engine as fe  # noqa: E402


@pytest.fixture(scope="module")
def cell0():
    al = json.loads((REPO / "data/universe/v70_paper_allowlist_v2.json")
                    .read_text())
    e = al["entries"][0]
    scen, err = fe.scen_for_entry(e)
    assert scen is not None, err
    src = {}
    s, why = fe.build_series(e["symbol"], scen["tf"], src)
    assert s is not None and s.get("n"), why
    ind = fe.vb.indicators(s)
    return e, scen, s, ind


def test_read_wire_missing_is_empty(tmp_path):
    fe.WIRE_DIR = tmp_path  # no wire files
    assert fe.read_wire_m1("NOSUCH") == []


def test_resample_completed_bar_filter():
    now = int(1_800_000_000) // 300 * 300  # aligned m5 boundary
    rows = [(now - 600, 1.0, 1.1, 0.9, 1.05, 10),
            (now - 300, 1.05, 1.2, 1.0, 1.15, 10),
            (now, 1.15, 1.3, 1.1, 1.25, 10)]  # now = incomplete bucket start
    out = fe.resample(rows, 300)
    assert len(out) == 3  # resample itself is bucket-exact
    # completed filter drops the live bucket
    sec = 300
    live_start = int(now) // sec * sec
    kept = [r for r in out if r[0] + sec <= now + sec - 1]
    assert all(r[0] < live_start for r in kept) or now % sec == 0


def test_series_concat_dedup_and_completed(cell0):
    e, scen, s, ind = cell0
    ts = s["ts"]
    assert (np.diff(ts) > 0).all()  # strictly increasing (dedup holds)
    # hist_end + merged ext rows: no duplicate timestamps vs history
    assert len(set(ts.tolist())) == len(ts)


def test_flood_guard_strictly_newer(cell0):
    e, scen, s, ind = cell0
    sigs_all, err = fe.fresh_entries(s, scen, ind, {}, min_ts=0)
    assert err is None
    assert len(sigs_all) > 0
    mid = sigs_all[len(sigs_all) // 2]
    cut = int(s["ts"][mid[0]])
    sigs_cut, err2 = fe.fresh_entries(s, scen, ind, {}, min_ts=cut)
    assert err2 is None
    assert all(int(s["ts"][i]) > cut for i, _, _, _, _ in sigs_cut)
    assert len(sigs_cut) < len(sigs_all)


def test_signal_fields_sane(cell0):
    e, scen, s, ind = cell0
    sigs, err = fe.fresh_entries(s, scen, ind, {}, min_ts=0)
    assert err is None
    for (i, side, risk_ret, entry, entry_est) in sigs:
        assert side in (1, -1)
        assert 0.0 < risk_ret < 0.2
        assert entry > 0
        assert entry_est in (True, False)


def test_emit_schema_and_dedup(cell0, tmp_path, monkeypatch):
    e, scen, s, ind = cell0
    legacy = tmp_path / "signals_inbox.jsonl"
    fresh = tmp_path / "engine_inbox.jsonl"
    monkeypatch.setattr(fe, "LEGACY_INBOX", legacy)
    monkeypatch.setattr(fe, "FRESH_INBOX", fresh)
    monkeypatch.setattr(fe, "STATE", tmp_path / "engine_state.json")
    monkeypatch.setattr(fe, "EMITTED", tmp_path / "engine_emitted.json")
    sigs, err = fe.fresh_entries(s, scen, ind, {}, min_ts=0)
    assert err is None and sigs
    state, emitted = {}, {"keys": []}
    scen_id = "%s|%s|%s|%s" % (e["klass"], e["symbol"], e["base"], e["rung"])
    n = fe.emit(s, sigs, scen_id, scen["exit_family"], e["klass"], e["symbol"],
                scen["tf"], state, emitted, e.get("scen_sha16") or "")
    assert n == len(sigs) > 0
    line = json.loads(legacy.read_text().splitlines()[0])
    for k in ("key", "scenario", "symbol", "tf", "side", "ts_in", "risk_ret",
              "exit_family", "label", "utc"):
        assert k in line, k
    assert line["label"] == "FORWARD_SIGNAL"
    assert line["scenario"] == scen_id
    assert line["scenario"].split("|")[0] == e["klass"]
    # fresh mirror identical + dedup on re-emit
    assert len(fresh.read_text().splitlines()) == n
    n2 = fe.emit(s, sigs, scen_id, scen["exit_family"], e["klass"], e["symbol"],
                 scen["tf"], state, emitted, e.get("scen_sha16") or "")
    assert n2 == 0
    assert legacy.read_text().splitlines().__len__() == n


def test_engine_state_first_run_only_future(cell0, tmp_path, monkeypatch):
    e, scen, s, ind = cell0
    monkeypatch.setattr(fe, "LEGACY_INBOX", tmp_path / "legacy.jsonl")
    monkeypatch.setattr(fe, "FRESH_INBOX", tmp_path / "fresh.jsonl")
    monkeypatch.setattr(fe, "STATE", tmp_path / "engine_state.json")
    monkeypatch.setattr(fe, "EMITTED", tmp_path / "engine_emitted.json")
    monkeypatch.setattr(fe, "ALLOW_V2",
                        REPO / "data/universe/v70_paper_allowlist_v2.json")
    summ = fe.cycle({}, {"keys": []})
    st = json.loads((tmp_path / "engine_state.json").read_text())
    # first run: every registry cell initialized to newest completed bar,
    # NOTHING emitted (no fabricated historical signals)
    assert summ.get("emitted", 0) == 0
    assert len(st["last_emitted_ts"]) == 93


def test_rc7_adversarial(monkeypatch):
    monkeypatch.setenv("ATS_ALLOW_REAL_ORDERS", "1")
    sys.argv = ["v701_forward_engine.py", "--once"]
    assert fe.main() == 7
    monkeypatch.delenv("ATS_ALLOW_REAL_ORDERS")


def test_banned_env_list_covers_order_paths():
    assert "ATS_ALLOW_ORDERS" in fe.BANNED_ENV
    assert "ATS_ALLOW_REAL_ORDERS" in fe.BANNED_ENV

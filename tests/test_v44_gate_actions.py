#!/usr/bin/env python3
"""v44 FA3+FA4 regression tests: PRE-STAGED GATE ACTIONS (R50).

Covers the R50 core property — actions are pre-DECLARED but never pre-APPLIED:
  - A auto-REJECT predicate does NOT cross below n>=30 (n=11 dd=28.25% live
    cell from the last-known state must NOT fire — R24/R50 intact);
  - predicate crosses ONLY at n>=30 AND DD@rung > 15%;
  - fire writes the state-side retirements.json switch (verbatim pre-declared
    v39.1 wording) + append-only ledger, idempotent on re-run;
  - executor select_scenarios excludes retired A cells and fails OPEN on an
    unreadable switch (no silent retirement);
  - H34 CONFIRM engine is an honest no-op below n=30 and on gate failure;
    fires ONLY on the full pre-registered bundle pass (PROPOSAL ONLY, R25).
"""
import importlib.util
import json
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

import v14_executor as v14x  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / ("%s.py" % name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ga = _load("v44_gate_actions")       # engine under test
af = ga._af                          # autofire constants module (single source)


@pytest.fixture
def tmp_root(tmp_path):
    (tmp_path / "data" / "forward" / "reports").mkdir(parents=True)
    return tmp_path


def _patch_paths(root):
    ga.ROOT = root
    ga.FWD = root / "data" / "forward"
    ga.REPORTS = ga.FWD / "reports"
    ga.LEDGER = ga.REPORTS / "v44_gate_actions.jsonl"
    ga.RETIRE = ga.FWD / "retirements.json"
    ga.DOSSIER_DIR = root / "dossiers_autofire"


# ------------------------- FA3 A auto-REJECT (R50) --------------------------

def test_a_reject_never_preapplies_below_bar():
    """The live last-known state (n=11, dd=28.25%) must NOT fire — v39.1
    declaration explicitly keeps default KEEP ACCRUING until n=30 (R50)."""
    last = {"V10-017853": {"n": 11, "max_dd_pct": 28.25}}
    meta = {"track_a": ["V10-017853"]}
    assert ga.a_reject_crossings_meta(last, meta) == []


def test_a_reject_crosses_only_at_n30_with_dd_breach():
    last = {"V10-017853": {"n": 31, "max_dd_pct": 20.0}}
    meta = {"track_a": ["V10-017853"]}
    xs = ga.a_reject_crossings_meta(last, meta)
    assert len(xs) == 1 and xs[0]["n"] == 31 and xs[0]["dd_pct"] == 20.0


def test_a_reject_no_fire_at_n30_without_dd_breach():
    last = {"V10-017853": {"n": 31, "max_dd_pct": 10.0}}
    meta = {"track_a": ["V10-017853"]}
    assert ga.a_reject_crossings_meta(last, meta) == []


def test_fire_a_reject_writes_verbatim_switch_and_is_idempotent(tmp_root, capsys):
    _patch_paths(tmp_root)
    x = {"scenario": "V10-017853", "n": 31, "dd_pct": 28.9, "track": "track_a"}
    rc = ga.fire_a_reject(x)
    assert rc == 4
    cfg = json.loads(ga.RETIRE.read_text())
    assert cfg["track_a"] == ["V10-017853"]
    # verbatim v39.1 pre-declaration carried in the switch itself
    assert "at the first n>=30 checkpoint" in cfg["pre_declaration"]
    assert "DD@rung" in cfg["pre_declaration"]
    assert cfg["fire_evidence"]["bar_pct"] == 15.0
    entries = [json.loads(l) for l in ga.LEDGER.read_text().splitlines() if l]
    assert len(entries) == 1 and entries[0]["action"] == "A_REJECT"
    # idempotency: the ledger marker prevents a second fire for the same cell
    assert ga.ledger_has("A_REJECT", "V10-017853")


def test_main_honest_noop_below_bar(tmp_root, monkeypatch, capsys):
    _patch_paths(tmp_root)
    last = {"V10-017853": {"n": 11, "max_dd_pct": 28.25},
            "TRACKH34-001-REGDIV-XAGUSD": {"n": 2, "max_dd_pct": 3.0}}
    monkeypatch.setattr(ga._af, "latest_cells", lambda: last)
    counters_p = ga.FWD / "counters.json"
    counters_p.write_text(json.dumps({"scenarios_meta": {
        "track_a": ["V10-017853"], "track_h34": ["TRACKH34-001-REGDIV-XAGUSD"]}}))
    (ga.FWD / "cells_v14.jsonl").write_text("{}\n")
    rc = ga.main()
    assert rc == 0                      # honest no-op, never pre-apply (R50)
    assert not ga.RETIRE.exists()       # retirement switch NOT pre-created
    assert not ga.LEDGER.exists()       # no ledger entries
    out = capsys.readouterr().out
    assert "no gate crossed" in out


def test_main_fires_a_reject_on_live_crossing(tmp_root, monkeypatch):
    _patch_paths(tmp_root)
    last = {"V10-017853": {"n": 30, "max_dd_pct": 15.5}}
    monkeypatch.setattr(ga._af, "latest_cells", lambda: last)
    (ga.FWD / "counters.json").write_text(json.dumps({"scenarios_meta": {
        "track_a": ["V10-017853"]}}))
    (ga.FWD / "cells_v14.jsonl").write_text("{}\n")
    rc = ga.main()
    assert rc == 4
    cfg = json.loads(ga.RETIRE.read_text())
    assert cfg["track_a"] == ["V10-017853"]
    assert cfg["fire_evidence"]["n"] == 30


# ------------------- executor retirement switch (FA3) -----------------------

def _mini_reg():
    return [{"id": sid, "symbol": "XAUUSD", "tf": "m15",
             "family_id": "fam-%s" % sid, "primitive": "pullback_ma",
             "params": {}, "exit_family": "be1r", "dir": "long",
             "bias": "d1", "klass": "klass", "asset_class": "metal"}
            for sid in ("V10-017850", "V10-017900", "V10-017853")]


def test_executor_excludes_retired_a_cells(tmp_root, monkeypatch, capsys):
    _patch_paths(tmp_root)
    v14x.FWD = tmp_root / "data" / "forward"
    (v14x.FWD / "retirements.json").write_text(json.dumps(
        {"track_a": ["V10-017853"], "frozen_utc": "2026-12-19T00:00:00Z"}))
    monkeypatch.setattr(v14x.vb, "load_registry", _mini_reg)
    for name in ("_track_f_scenarios", "_track_g_scenarios", "_track_k_scenarios",
                 "_track_h34_scenarios", "_track_l2_scenarios", "_track_m_scenarios",
                 "_track_n_scenarios", "_track_p_r_scenarios",
                 "_track_t_scenarios", "_track_t2_scenarios"):
        monkeypatch.setattr(v14x, name, lambda: [])
    scens, meta = v14x.select_scenarios({"status": "RETIRED"})
    assert meta["track_a"] == ["V10-017850", "V10-017900"]  # 017853 retired
    assert all(s["id"] != "V10-017853" for s in scens)
    out = capsys.readouterr().out
    assert "RETIRED per pre-declared gate action" in out


def test_executor_fails_open_on_unreadable_retirement_switch(tmp_root,
                                                             monkeypatch, capsys):
    _patch_paths(tmp_root)
    v14x.FWD = tmp_root / "data" / "forward"
    (v14x.FWD / "retirements.json").write_text("{not json")
    monkeypatch.setattr(v14x.vb, "load_registry", _mini_reg)
    for name in ("_track_f_scenarios", "_track_g_scenarios", "_track_k_scenarios",
                 "_track_h34_scenarios", "_track_l2_scenarios", "_track_m_scenarios",
                 "_track_n_scenarios", "_track_p_r_scenarios",
                 "_track_t_scenarios", "_track_t2_scenarios"):
        monkeypatch.setattr(v14x, name, lambda: [])
    scens, meta = v14x.select_scenarios({"status": "RETIRED"})
    assert meta["track_a"] == ["V10-017850", "V10-017900", "V10-017853"]  # fail-open
    out = capsys.readouterr().out
    assert "fail-open" in out


# ------------------------- FA4 H34 CONFIRM (R50/R25) ------------------------

def _benign_rs(sid):
    return np.full(40, 0.5)  # +0.5R every trade -> median DD 0, P(DD>=15)=0


def _h34_last(n=30, wr=0.65, pf=1.6, dd=6.0, exp_r=0.35):
    return {"TRACKH34-001-REGDIV-XAGUSD": {"n": n, "win_rate": wr, "profit_factor": pf,
                             "expectancy_R": exp_r, "max_dd_pct": dd}}


def test_h34_noop_below_n30(tmp_root, monkeypatch):
    _patch_paths(tmp_root)
    monkeypatch.setattr(ga._af, "latest_cells", lambda: _h34_last(n=29))
    (ga.FWD / "counters.json").write_text(json.dumps({"scenarios_meta": {
        "track_h34": ["TRACKH34-001-REGDIV-XAGUSD"]}}))
    (ga.FWD / "cells_v14.jsonl").write_text("{}\n")
    assert ga.main() == 0
    assert not ga.DOSSIER_DIR.exists() or not list(ga.DOSSIER_DIR.glob("*"))


def test_h34_fires_only_on_full_bundle(tmp_root, monkeypatch):
    _patch_paths(tmp_root)
    monkeypatch.setattr(ga._af, "latest_cells", lambda: _h34_last())
    monkeypatch.setattr(ga._af, "r_series", _benign_rs)
    (ga.FWD / "counters.json").write_text(json.dumps({"scenarios_meta": {
        "track_h34": ["TRACKH34-001-REGDIV-XAGUSD"]}}))
    (ga.FWD / "cells_v14.jsonl").write_text("{}\n")
    rc = ga.main()
    assert rc == 4
    dossiers = list(ga.DOSSIER_DIR.glob("TRACKH34-001*_confirm_*.md"))
    assert len(dossiers) == 1
    txt = dossiers[0].read_text()
    assert "PROPOSAL ONLY" in txt and "R25" in txt
    assert "NO order has been placed" in txt   # orders impossible (R1)
    entries = [json.loads(l) for l in ga.LEDGER.read_text().splitlines() if l]
    assert entries[0]["action"] == "H34_CONFIRM"


def test_h34_no_fire_when_any_gate_fails(tmp_root, monkeypatch):
    _patch_paths(tmp_root)
    # DD gate fails at 20% (> 15 bar): bundle must NOT pass even with n=30
    monkeypatch.setattr(ga._af, "latest_cells", lambda: _h34_last(dd=20.0))
    monkeypatch.setattr(ga._af, "r_series", _benign_rs)
    (ga.FWD / "counters.json").write_text(json.dumps({"scenarios_meta": {
        "track_h34": ["TRACKH34-001-REGDIV-XAGUSD"]}}))
    (ga.FWD / "cells_v14.jsonl").write_text("{}\n")
    assert ga.main() == 0
    assert not ga.LEDGER.exists()


def test_ruin_bar_constants_not_redefined():
    """v44 engine must import bars from the autofire module (single source of
    truth) — a redefinition here would be a silent bar change (R10)."""
    assert ga.DD_BAR == af.DD_BAR == 15.0
    assert ga.PF_BAR == af.PF_BAR == 1.2
    assert ga.MIN_N == af.MIN_N == 30

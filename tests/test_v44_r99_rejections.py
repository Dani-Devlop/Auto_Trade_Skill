#!/usr/bin/env python3
"""v44 R99 regression tests: owner-word DD-breach rejections + runbook clear.

Covers:
  - select_scenarios excludes owner-retired track_c cells (counters frozen,
    never rewritten) while track_a retirement behavior is unchanged;
  - v45_kill_switch FWD_DD skips retired cells so the RB-4 clear STICKS, and
    STILL fires on any non-retired breach cell (15% bar unchanged);
  - v44_gate_actions fire_a_reject preserves non-track_a keys in
    retirements.json (never clobbers the R99 track_c rejections);
  - v44_r99_apply_rejections writes the switch with owner words verbatim,
    appends the ledger once (idempotent), and clears via the runbook reason.
"""
import importlib.util
import json
import pathlib
import sys
import types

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


ga = _load("v44_gate_actions")
ks = _load("v45_kill_switch")
r99 = _load("v44_r99_apply_rejections")

R99_WORDS = ("KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections "
             "verbatim; KEEP BAR)")


@pytest.fixture
def tmp_root(tmp_path):
    (tmp_path / "data" / "forward" / "reports").mkdir(parents=True)
    return tmp_path


def _patch_ga_paths(root):
    ga.ROOT = root
    ga.FWD = root / "data" / "forward"
    ga.REPORTS = ga.FWD / "reports"
    ga.LEDGER = ga.REPORTS / "v44_gate_actions.jsonl"
    ga.RETIRE = ga.FWD / "retirements.json"
    ga.DOSSIER_DIR = root / "dossiers_autofire"


# ------------------- executor: retired C cells excluded ----------------------

def _c_reg():
    fam = "sr_test_hold__p1__be1r_t__long"
    return [{"id": sid, "symbol": "XAUUSD", "tf": "m15", "family_id": fam,
             "primitive": "sr_test_hold", "params": {}, "exit_family": "be1r",
             "dir": "long", "bias": "d1", "klass": "klass",
             "asset_class": "metal"}
            for sid in ("V10-019296", "V10-022762", "V10-017311")]


def _noop_tracks(monkeypatch):
    for name in ("_track_f_scenarios", "_track_g_scenarios", "_track_k_scenarios",
                 "_track_h34_scenarios", "_track_l2_scenarios", "_track_m_scenarios",
                 "_track_n_scenarios", "_track_p_r_scenarios",
                 "_track_t_scenarios", "_track_t2_scenarios"):
        monkeypatch.setattr(v14x, name, lambda: [])


def test_select_scenarios_excludes_retired_c_cells(tmp_root, monkeypatch, capsys):
    v14x.FWD = tmp_root / "data" / "forward"
    (v14x.FWD).mkdir(parents=True, exist_ok=True)
    (v14x.FWD / "retirements.json").write_text(json.dumps(
        {"track_c": ["V10-019296", "V10-022762"],
         "r99_owner_words": R99_WORDS}))
    monkeypatch.setattr(v14x.vb, "load_registry", _c_reg)
    _noop_tracks(monkeypatch)
    scens, meta = v14x.select_scenarios({"status": "RETIRED"})
    assert meta["track_c"] == ["V10-017311"]          # the 2 rejected are out
    assert all(s["id"] not in ("V10-019296", "V10-022762") for s in scens)
    out = capsys.readouterr().out
    assert "RETIRED per owner-worded DD-breach" in out
    assert out.count("RETIRED per owner-worded DD-breach") == 2


def test_executor_fail_open_unchanged_for_track_a(tmp_root, monkeypatch):
    # regression: the R99 generalization keeps the FA3 fail-open contract
    v14x.FWD = tmp_root / "data" / "forward"
    (v14x.FWD).mkdir(parents=True, exist_ok=True)
    (v14x.FWD / "retirements.json").write_text("{not json")
    monkeypatch.setattr(v14x.vb, "load_registry",
                        lambda: [{"id": "V10-017853", "symbol": "XAUUSD",
                                  "tf": "m15", "family_id": "sr_test_hold__p1__be1r_t__long",
                                  "primitive": "pullback_ma", "params": {},
                                  "exit_family": "be1r", "dir": "long",
                                  "bias": "d1", "klass": "k",
                                  "asset_class": "metal"}])
    _noop_tracks(monkeypatch)
    scens, meta = v14x.select_scenarios({"status": "RETIRED"})
    assert meta["track_a"] == ["V10-017853"]           # fail-open: NOT retired


# ------------------- kill-switch: clear sticks, bar unchanged ----------------

def test_kill_switch_skips_retired_and_fires_non_retired(tmp_root):
    fwd = tmp_root / "data" / "forward"
    fwd.mkdir(parents=True, exist_ok=True)
    rows = [
        {"scenario": "V10-019296", "n": 35, "max_dd_pct": 34.22},
        {"scenario": "V10-022762", "n": 31, "max_dd_pct": 72.38},
        {"scenario": "V10-OTHER", "n": 31, "max_dd_pct": 20.0},
        {"scenario": "V10-LOWN", "n": 11, "max_dd_pct": 90.0},  # below n>=30
    ]
    (fwd / "cells_v14.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in rows))
    (fwd / "retirements.json").write_text(json.dumps(
        {"track_c": ["V10-019296", "V10-022762"]}))
    fired, _last = ks.evaluate_auto_triggers(tmp_root)
    fdd = [f for f in fired if f["trigger"] == "FWD_DD"]
    assert len(fdd) == 1
    assert fdd[0]["reason"].startswith("V10-OTHER")   # bar UNCHANGED, still live
    assert not any("V10-019296" in f["reason"] for f in fired)
    assert not any("V10-022762" in f["reason"] for f in fired)


def test_kill_switch_no_retirements_file_still_fires(tmp_root):
    fwd = tmp_root / "data" / "forward"
    fwd.mkdir(parents=True, exist_ok=True)
    (fwd / "cells_v14.jsonl").write_text(
        json.dumps({"scenario": "V10-019296", "n": 35, "max_dd_pct": 34.22}) + "\n")
    fired, _last = ks.evaluate_auto_triggers(tmp_root)
    assert any("V10-019296" in f["reason"] for f in fired)


# ------------------- gate actions: never clobbers R99 keys -------------------

def test_fire_a_reject_preserves_track_c_key(tmp_root, capsys):
    _patch_ga_paths(tmp_root)
    ga.RETIRE.write_text(json.dumps(
        {"track_c": ["V10-019296", "V10-022762"],
         "r99_owner_words": R99_WORDS}))
    rc = ga.fire_a_reject({"scenario": "V10-017853", "n": 30,
                           "dd_pct": 16.0, "track": "track_a"})
    assert rc == 4
    cfg = json.loads(ga.RETIRE.read_text())
    assert cfg["track_a"] == ["V10-017853"]
    assert cfg["track_c"] == ["V10-019296", "V10-022762"]   # preserved
    assert cfg["r99_owner_words"] == R99_WORDS              # preserved


# ------------------- R99 writer: verbatim switch + runbook clear -------------

def test_r99_writer_writes_ledger_and_clears(tmp_root, monkeypatch):
    fwd = tmp_root / "data" / "forward"
    (fwd / "reports").mkdir(parents=True, exist_ok=True)
    (fwd / "cells_v14.jsonl").write_text(
        json.dumps({"scenario": "V10-019296", "n": 35, "max_dd_pct": 34.22}) + "\n")
    seen_cmds = []
    monkeypatch.setattr(r99.subprocess, "run",
                        lambda cmd, *a, **kw: seen_cmds.append(cmd) or
                        types.SimpleNamespace(returncode=0))
    rc = r99.main(["--root", str(tmp_root)])
    assert rc == 0
    cfg = json.loads((fwd / "retirements.json").read_text())
    assert cfg["track_c"] == ["V10-019296", "V10-022762"]
    assert cfg["r99_owner_words"] == R99_WORDS
    assert "PHASE 3R (v44)" in cfg["r99_provenance"]
    assert cfg["r99_fire_evidence"]["V10-019296"]["n"] == 35
    assert cfg["r99_fire_evidence"]["V10-019296"]["dd_pct"] == 34.22
    # RB-4 step 2: clear called with owner words VERBATIM as the reason
    assert len(seen_cmds) == 1
    assert seen_cmds[0][-1] == R99_WORDS
    ledger_lines = [l for l in
                    (fwd / "reports" / "v44_r99_rejections.jsonl")
                    .read_text().splitlines() if l]
    assert len(ledger_lines) == 1
    entry = json.loads(ledger_lines[0])
    assert entry["owner_words"] == R99_WORDS
    assert entry["bar_unchanged_pct"] == 15.0


def test_r99_writer_idempotent(tmp_root, monkeypatch):
    fwd = tmp_root / "data" / "forward"
    (fwd / "reports").mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(r99.subprocess, "run",
                        lambda cmd, *a, **kw: types.SimpleNamespace(returncode=0))
    assert r99.main(["--root", str(tmp_root)]) == 0
    ledger = fwd / "reports" / "v44_r99_rejections.jsonl"
    assert len([l for l in ledger.read_text().splitlines() if l]) == 1
    assert r99.main(["--root", str(tmp_root)]) == 0
    assert len([l for l in ledger.read_text().splitlines() if l]) == 1  # still 1
    cfg = json.loads((fwd / "retirements.json").read_text())
    assert cfg["track_c"] == ["V10-019296", "V10-022762"]  # no duplication


def test_r99_constants_no_bar_movement():
    assert ks.FWD_DD_TRIGGER == 15.0
    assert ks.FWD_DD_MIN_N == 30
    assert r99.OWNER_WORDS_VERBATIM == R99_WORDS
    assert r99.REJECTED_CELLS == ["V10-019296", "V10-022762"]

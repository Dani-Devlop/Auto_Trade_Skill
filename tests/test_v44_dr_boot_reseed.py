#!/usr/bin/env python3
"""v44 RA7 regression tests: DR-boot reseed (R100).

Covers:
  - mirror invariants are asserted BEFORE any write (never_summed true,
    historical 8,125,655, forward_start present);
  - refuse-overwrite-newer: local state NEWER than mirror => REFUSE, exit 0,
    local bytes untouched;
  - missing state => restored byte-identical from the mirror (counters +
    data/forward tree + top-level files);
  - identical state => no-op skip (idempotent boot).
"""
import importlib.util
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

dr = importlib.util.module_from_spec(
    importlib.util.spec_from_file_location("dr_boot_reseed",
                                           SCRIPTS / "dr_boot_reseed.py"))
dr.__spec__.loader.exec_module(dr)


def _mirror(tmp_path, generated_utc="2026-12-18T10:29:30Z"):
    m = tmp_path / "mirror" / "data" / "forward"
    m.mkdir(parents=True)
    counters = {
        "generated_utc": generated_utc,
        "forward_start_utc": "2026-12-12T16:53:54Z",
        "forward_demo_trades": 0,
        "historical_replays_total_all_phases": 8125655,
        "forward_and_historical_never_summed": True,
    }
    (m / "counters.json").write_text(json.dumps(counters) + "\n")
    rep = m / "reports"
    rep.mkdir()
    (rep / "x.json").write_text('{"k": 1}\n')
    # top-level counterparts that the boot hook also restores
    (m / "cells_v14.jsonl").write_text('{"scenario": "V10-019296"}\n')
    return m


def test_invariants_violation_refuses(tmp_path):
    m = _mirror(tmp_path)
    c = json.loads((m / "counters.json").read_text())
    c["forward_and_historical_never_summed"] = False
    (m / "counters.json").write_text(json.dumps(c))
    with pytest.raises(RuntimeError):
        dr.assert_invariants(m)


def test_invariants_ok(tmp_path):
    m = _mirror(tmp_path)
    c = dr.assert_invariants(m)
    assert c["forward_start_utc"] == "2026-12-12T16:53:54Z"


def test_refuse_overwrite_newer(tmp_path, monkeypatch, capsys):
    mirror = _mirror(tmp_path, generated_utc="2026-12-18T10:29:30Z")
    monkeypatch.setattr(dr, "resolve_mirror", lambda t, a: mirror)
    root = tmp_path / "root"
    (root / "data" / "forward").mkdir(parents=True)
    local = root / "counters.json"
    marker = '{"generated_utc": "2026-12-23T00:00:00Z", "owner": "local-newer"}'
    local.write_text(marker)
    rc = dr.main(["--root", str(root), "--ats", str(tmp_path / "ats")])
    assert rc == 0
    assert local.read_text() == marker          # untouched byte-for-byte
    assert "REFUSE" in capsys.readouterr().out


def test_restore_missing_state(tmp_path, monkeypatch, capsys):
    mirror = _mirror(tmp_path)
    monkeypatch.setattr(dr, "resolve_mirror", lambda t, a: mirror)
    root = tmp_path / "root"
    rc = dr.main(["--root", str(root), "--ats", str(tmp_path / "ats")])
    assert rc == 0
    out = capsys.readouterr().out
    assert "invariants OK" in out and "reseed done" in out
    c = json.loads((root / "counters.json").read_text())
    assert c["historical_replays_total_all_phases"] == 8125655
    assert c["forward_and_historical_never_summed"] is True
    assert (root / "data" / "forward" / "reports" / "x.json").read_text() == \
        '{"k": 1}\n'
    assert (root / "cells_v14.jsonl").read_text() == \
        '{"scenario": "V10-019296"}\n'


def test_restore_idempotent_second_run(tmp_path, monkeypatch, capsys):
    mirror = _mirror(tmp_path)
    monkeypatch.setattr(dr, "resolve_mirror", lambda t, a: mirror)
    root = tmp_path / "root"
    assert dr.main(["--root", str(root), "--ats", str(tmp_path / "ats")]) == 0
    out1 = capsys.readouterr().out
    assert dr.main(["--root", str(root), "--ats", str(tmp_path / "ats")]) == 0
    out2 = capsys.readouterr().out
    # second run skips everything (sha-identical)
    assert "restored=0" in out2
    assert "restored=" in out1 and "restored=0" not in out1.split("reseed done")[0]


def test_equal_generation_differs_skipped(tmp_path, monkeypatch, capsys):
    """v44 canary lesson: equal generation + differing content = UNPUSHED tail
    risk -> never clobber (R100 scope is missing/OLDER only)."""
    mirror = _mirror(tmp_path, generated_utc="2026-12-18T10:29:30Z")
    monkeypatch.setattr(dr, "resolve_mirror", lambda t, a: mirror)
    root = tmp_path / "root"
    (root / "data" / "forward" / "reports").mkdir(parents=True)
    local_tail = '{"local": "unpushed-tail-row"}\n'
    (root / "data" / "forward" / "reports" / "x.json").write_text(local_tail)
    (root / "counters.json").write_text(json.dumps({
        "generated_utc": "2026-12-18T10:29:30Z",
        "forward_start_utc": "2026-12-12T16:53:54Z",
        "forward_demo_trades": 0,
        "historical_replays_total_all_phases": 8125655,
        "forward_and_historical_never_summed": True}) + "\n")
    rc = dr.main(["--root", str(root), "--ats", str(tmp_path / "ats")])
    assert rc == 0
    out = capsys.readouterr().out
    assert "skip existing-differs" in out
    assert (root / "data" / "forward" / "reports" / "x.json").read_text() == local_tail

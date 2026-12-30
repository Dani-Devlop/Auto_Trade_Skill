"""v68 IB0/IB1 ADDITIVE PINS — universe ledger contract (R243 BROAD-UNIVERSE).

The ledger must never shrink below the full enumerated registry; statuses must
use the R243 taxonomy; LIVE-PASS stays honest (0 until forward confirmation).
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SUM = ROOT / "data" / "universe" / "universe_ledger_v68_summary.json"
LED = ROOT / "data" / "universe" / "universe_ledger_v68.jsonl"
VALID = {"LIVE-PASS", "REPAIRED", "REPAIRABLE", "IRREPARABLE", "NEW"}


def _summary():
    return json.loads(SUM.read_text())


def test_ledger_exists_and_broad_v68():
    assert SUM.exists() and LED.exists()
    s = _summary()
    assert s["total_entries"] >= 300, "R243: universe must stay 300+"


def test_status_taxonomy_v68():
    s = _summary()
    assert set(s["counts_by_status"]) <= VALID
    for st in s["counts_by_status"]:
        assert st in VALID, st


def test_live_pass_honest_zero():
    s = _summary()
    assert s["counts_by_status"].get("LIVE-PASS", 0) == 0
    assert s["live_pass"] == 0  # R124 FIRST-CONFIRM: nothing forward-confirmed yet


def test_repaired_is_wa_bh_survivors_plus_ladder_promotions():
    s = _summary()
    # v68 honest composition: 3 WA BH non-thin survivors + 50 repair-ladder
    # promotions (IC0/IC2, carried bar + both-halves stability) = 53 REPAIRED;
    # thin AK-005 WA pass stays REPAIRABLE at ledger level (v65 SB0 precedent)
    assert s["counts_by_status"].get("REPAIRED") == 53
    assert s["wa"]["bh_survivors"] == 4 and s["wa"]["pass_thin_repairable"] == 1
    assert s["ic_fold"]["promoted_repaired"] == 50
    assert s["ic_fold"]["irreparable_marked"] == 36
    ids = set()
    for ln in LED.read_text().splitlines():
        e = json.loads(ln)
        if e["status"] == "REPAIRED" and "repaired_by_ladder" not in e["flags"]:
            ids.add(e["klass"] + "|" + (e["symbol"] or ""))
    assert ids == {"TRACKAS-013|USDJPY", "TRACKAK-015|XAUUSD", "TRACKAS-007|XAGUSD"}


def test_no_deletion_of_repairable_v68():
    s = _summary()
    # no premature shrink: every source contributes entries; nothing dropped
    assert s["sources"]["v573_wa"] == 5460
    assert s["battery"]["distinct_cells"] >= 7000
    assert s["forward"]["distinct_cells"] == 398
    assert s["stage3_candidates"] == 38 and s["curriculum_rules"] == 20


def test_malformed_lines_disclosed_not_hidden():
    s = _summary()
    assert "skipped_malformed_lines" in s  # truncated cells_v14 first line counted

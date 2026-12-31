"""PHASE 3K (v31) IA9 — AUDIT AUTOMATOR v2 TESTS (taxonomy / scrub / auto-sha / chain)."""
import json
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as aud  # noqa: E402
import v313k_audit_automator as auto  # noqa: E402


@pytest.fixture()
def tmp_ledger(tmp_path, monkeypatch):
    ledger = tmp_path / "led.jsonl"
    ledger.write_text("")
    monkeypatch.setattr(aud, "LEDGER", ledger)
    monkeypatch.setattr(auto, "head_sha", lambda: "deadbee")
    return ledger


def test_record_enforces_rationale(tmp_ledger):
    with pytest.raises(SystemExit, match="rationale mandatory"):
        auto.record("3K_IA_test", "", [])


def test_record_enforces_min_rationale_length(tmp_ledger):
    with pytest.raises(SystemExit, match="rationale mandatory"):
        auto.record("3K_IA_test", "too short", [])


def test_record_enforces_taxonomy(tmp_ledger):
    with pytest.raises(SystemExit, match="outside taxonomy"):
        auto.record("random_action_name", "a rationale long enough to pass length", [])


def test_record_scrub_guard_github_token(tmp_ledger):
    with pytest.raises(SystemExit, match="secret pattern"):
        auto.record("3K_IA_test",
                    "note contains " + "ghp_" + "A" * 24 + " inside", [])


def test_record_scrub_guard_password(tmp_ledger):
    with pytest.raises(SystemExit, match="secret pattern"):
        auto.record("3K_IA_test", "the config has password=hunter2stuffhere now", [])


def test_record_auto_pins_head_sha_and_verifies(tmp_ledger):
    out = auto.record("3K_IA_test", "a rationale long enough to pass the guard", ["r1"])
    assert out["commit"] == "deadbee"
    assert out["chain"]["ok"] is True
    entries = [json.loads(l) for l in tmp_ledger.read_text().splitlines() if l.strip()]
    assert entries[0]["commit"] == "deadbee"
    assert entries[0]["note"] == "a rationale long enough to pass the guard"


def test_record_chain_grows_and_verifies(tmp_ledger):
    auto.record("3K_IA_test", "first rationale long enough to pass", [])
    auto.record("3K_IA_test", "second rationale long enough to pass", [])
    entries = [json.loads(l) for l in tmp_ledger.read_text().splitlines() if l.strip()]
    assert [e["seq"] for e in entries] == [0, 1]
    assert entries[1]["prev"] == entries[0]["sha"]


def test_head_sha_reads_git():
    # integration: real repo HEAD (short sha; git auto-scales core.abbrev with
    # repo size - 7 chars historically, 8+ now - contract is hex, >=7, <=40)
    sha = auto.head_sha()
    assert 7 <= len(sha) <= 40 and all(c in "0123456789abcdef" for c in sha)


def test_scrub_check_clean_text_passes():
    auto.scrub_check("a completely clean rationale mentioning only public facts")

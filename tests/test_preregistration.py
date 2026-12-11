"""2H-v13 pre-registration contract tests (offline).

Enforces (AD-017):
- prereg_v13.json structure: Track A K=1 with valid cells, rung <= user cap,
  N_confirm=1, retirement conditions pre-written;
- Track B slots AWAITING-OWNER-NAMES (no self-selection into a live-reachable
  track), separate registry file;
- Track C never enters pass-set;
- decisions.md contains AD-017 (no retroactive pre-registration);
- forward counters are 0 while no demo connection exists (M7);
- StrategyAfterPassedBackTest.md stays empty of strategies (pass-set 0);
- replay-paper artifacts are labeled REPLAY-PAPER and forward/replay counters
  are never summed.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
PR = ROOT / "data" / "preregistration" / "prereg_v13.json"
TB = ROOT / "data" / "preregistration" / "trackb_registry.json"


def _load(p):
    return json.loads(p.read_text())


def test_prereg_exists_and_sha():
    d = _load(PR)
    assert d["committed_before_any_forward_trade"] is True
    assert len(d["content_sha256_12"]) == 12


def test_track_a_contract():
    d = _load(PR)
    ta = d["track_a"]
    assert ta["K"] == 1
    assert ta["family_id"] == "pullback_ma__p1__be1r_t__long"
    assert len(ta["cells"]) == 3
    assert ta["rung_frac"] == 0.0010
    assert ta["rung_frac"] <= d["track_a"]["user_cap_frac"] == 0.01
    assert ta["N_confirm"] == 1
    assert "FORWARD" in ta["dsr_rule"]
    assert len(ta["retirement_conditions"]) >= 5
    ids = {c["id"] for c in ta["cells"]}
    assert ids == {"V10-017850", "V10-017900", "V10-017853"}
    # cells must exist in the registry
    reg = _load(ROOT / "data" / "scenarios" / "registry_v10.json")
    reg_ids = {s["id"] for s in reg["scenarios"]}
    assert ids <= reg_ids


def test_track_b_awaiting_owner_names():
    d = _load(PR)
    assert d["track_b"]["candidate_slots"] == "AWAITING-OWNER-NAMES"
    tb = _load(TB)
    assert tb["status"] == "AWAITING-OWNER-NAMES"
    assert len(tb["candidates"]) == 0
    assert tb["slots_total"] == 2
    assert "PROMOTE RELAXED" in tb["live_gate"]


def test_track_c_never_enters_pass_set():
    d = _load(PR)
    assert d["track_c"]["never_enters_pass_set"] is True


def test_ad017_present():
    txt = (ROOT / "docs" / "decisions.md").read_text()
    assert "AD-017" in txt
    assert "NO retroactive pre-registration" in txt
    assert "Historical DSR at N=1 is FORBIDDEN" in txt


def test_forward_counters_zero_while_disconnected():
    d = _load(PR)
    assert d["counters"]["forward_demo_trades"] == 0
    assert d["counters"]["forward_and_replay_never_summed"] is True


def test_pass_set_stays_empty():
    strat = (ROOT / "StrategyAfterPassedBackTest.md").read_text()
    # no strategy rows may exist while pass-set is 0
    assert re.search(r"PASS SET[^\n]*0", strat) or "pass-set" in strat.lower()
    assert not re.search(r"^\|\s*STR-[0-9]", strat, re.M)


def test_replay_paper_labeling():
    rep = ROOT / "data" / "battery" / "v13_replay_paper_report.json"
    if rep.exists():
        r = json.loads(rep.read_text())
        assert r["mode"] == "REPLAY-PAPER"
        assert r["forward_demo_trades"] == 0
        assert all("never" in rule for rule in r["label_rules"])
        assert r["track_a"]["semantics_match"] is True


def test_runner_keeps_evidence_faithful_trade_set():
    src = (ROOT / "scripts" / "p2h_replay_paper.py").read_text()
    assert "TRADE-SET FIDELITY" in src
    # the rung must appear ONLY in the equity walk, never as vb.RISK override
    assert "vb.RISK = RUNG_FRAC" not in src
    assert "RUNG_FRAC * pnl" in src

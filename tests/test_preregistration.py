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


def test_track_b_active_on_owner_word_defaults():
    # v13 prereg keeps its HISTORICAL awaiting state verbatim (never edited)
    d = _load(PR)
    assert d["track_b"]["candidate_slots"] == "AWAITING-OWNER-NAMES"
    # registry ACTIVATED only by the owner word 'USE DEFAULTS' (v15 §0.2,
    # effective 2026-12-13); selection mechanical from the committed table.
    # v41.1 CA1 TEST-DEBT FIX: status now RETIRED (owner word 'RETIRE B', v38 AD1,
    # effective 2026-12-18T08:30:00Z) — the v15-era ACTIVE assertion was stale test
    # debt failing identically at HEAD 1a45033 before any v41.1 change (verified by
    # stash-rerun). Pre-registered fields below preserved verbatim (AD-017).
    tb = _load(TB)
    assert tb["version"] == "trackb-2I-v14-defaults"
    assert tb["status"] == "RETIRED"  # owner word RETIRE B (v38 AD1, 2026-12-18)
    assert tb["retired_utc"] == "2026-12-18T08:30:00Z"
    assert tb["slots_total"] == 2
    assert tb["slots_filled"] == 2
    assert tb["candidates"] == ["squeeze_break__p1__mm__long",
                                "vol_breakout_lowvol__p0__R3__long"]
    assert tb["forward_demo_trades"] == 0
    assert "PROMOTE RELAXED" in tb["live_gate"]
    act = _load(ROOT / "data" / "preregistration" / "prereg_v14_trackb_defaults.json")
    assert "USE DEFAULTS" in act["owner_words_verbatim"]["effective_now"]["words"]
    assert "top-2 families by PF" in act["owner_words_verbatim"]["effective_now"]["words"]
    assert act["forward_start_unchanged"]["epoch_s"] == 1797094434
    assert act["registry"]["slots_filled"] == 2
    assert act["counters_at_activation"]["forward_demo_trades"] == 0
    assert act["counters_at_activation"]["historical_replays_total_all_phases"] == 8125655
    assert "Strictest-governs" in act["bar_resolution"]["resolution"]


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


def test_2h_referenced_artifacts_exist():
    """2H.X (2026-12-12): every artifact referenced by the committed 2H
    records must exist in the repo. At remote HEAD d757a9f four referenced
    files were missing (prereg .md, mt5 evidence doc, track_c log, AD-017)
    because the prior session ended mid-bookkeeping; this test pins the
    repair so the claim-vs-repo gap cannot recur silently."""
    d = _load(PR)
    # paths referenced by committed records
    referenced = [
        ROOT / "docs" / "preregistration_2H_v13.md",
        ROOT / d["mt5_route"]["verbatim_log"],          # docs/reports/phase2h_mt5_install.md
        ROOT / d["track_c"]["log_file"],                # docs/research/track_c_log.md
        ROOT / "docs" / "decisions.md",
    ]
    for p in referenced:
        assert p.exists(), f"referenced artifact missing: {p}"
    # the M-track doc must be an honest evidence-status reconstruction,
    # carrying the BLOCKED-M7 verdict and the downgraded lost-tracers claim
    mt5 = (ROOT / d["mt5_route"]["verbatim_log"]).read_text()
    assert "BLOCKED-M7" in mt5
    assert "EVIDENCE-STATUS RECONSTRUCTION" in mt5
    assert "syseetrace" in mt5 and "wineguard" in mt5
    assert "UNAVAILABLE-LOST" in mt5
    # track_c log must carry the research-only contract and committed metrics
    tc = (ROOT / d["track_c"]["log_file"]).read_text()
    assert "never" in tc.lower() and "REPLAY-PAPER" in tc
    for fam in d["track_c"]["universe"]:
        assert fam in tc
    # prereg doc must match the JSON of record (sha + tracks)
    pr_md = (ROOT / "docs" / "preregistration_2H_v13.md").read_text()
    assert d["content_sha256_12"] in pr_md
    assert d["track_a"]["family_id"] in pr_md
    assert "AWAITING-OWNER-NAMES" in pr_md
    assert "never_enters_pass_set" in pr_md or "NEVER live-reachable" in pr_md

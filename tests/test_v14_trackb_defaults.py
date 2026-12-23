"""2I Track B DEFAULTS activation + EA contract tests (offline, no network).

Pins (owner word 'USE DEFAULTS', v15 §0.2, effective 2026-12-13):
  - the committed mechanical selector recomputes EXACTLY the committed
    top-2 (squeeze_break__p1__mm__long PF 2.4536 / vol_breakout_lowvol__p0
    __R3__long PF 2.2706) from the COMMITTED artifacts — no judgment;
  - the executor attributes each scenario to exactly ONE track with
    precedence A > B > C (no double-count when Track B overlaps Track C);
  - AgentBridge.mq5 contains NO trade-call code (comments stripped before
    scanning) and implements the committed file-IPC contract;
  - v14_mt5_bridge.py IPC contract string is unchanged.
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

TOP2 = ["squeeze_break__p1__mm__long", "vol_breakout_lowvol__p0__R3__long"]
FORBIDDEN_MQL5 = ("OrderSend(", "OrderClose(", "OrderCloseBy(",
                  "PositionOpen(", "PositionClose(", "PositionModify(",
                  "Buy(", "Sell(", "CTrade")


def _strip_mql_comments(src: str) -> str:
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    src = re.sub(r"//[^\n]*", " ", src)
    return src


def _selector_json() -> dict:
    out = subprocess.run([sys.executable,
                          str(ROOT / "scripts" / "v14_trackb_defaults_select.py")],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)


# ------------------------- mechanical selection ------------------------------

def test_selector_recomputes_committed_top2():
    s = _selector_json()
    got = [t["family_id"] for t in s["top2_row_ranking"]]
    assert got == TOP2
    t0, t1 = s["top2_row_ranking"]
    assert t0["pf"] == 2.4536 and t0["n"] == 292 and t0["wr"] == 0.5445
    assert t0["scen_ids"] == ["V10-022226"] and t0["pass_bar"] is False
    assert t1["pf"] == 2.2706 and t1["n"] == 388 and t1["wr"] == 0.4742
    assert t1["scen_ids"] == ["V10-026133"] and t1["pass_bar"] is False
    assert s["tie_note"] == "all 38 PF values distinct — cut is unambiguous"
    assert s["next3_disclosed"][0]["family_id"] == "sr_test_hold__p1__be1r_t__long"


def test_selector_sources_are_committed_artifacts():
    s = _selector_json()
    assert s["sources"]["stage3_json"]["path"] == "data/battery/v10_stage3.json"
    assert s["sources"]["sizing_md"]["path"] == "docs/reports/phase2f_sizing.md"
    assert s["sources"]["sizing_md"]["proposal_table_rows"] == 38
    assert "13 pooled-n<200 families are NOT candidates" in \
        s["sources"]["sizing_md"]["leftover_table_excluded"]


def test_registry_matches_selector_and_counters_stay_zero():
    reg = json.loads((ROOT / "data" / "preregistration" / "trackb_registry.json").read_text())
    s = _selector_json()
    assert reg["candidates"] == [t["family_id"] for t in s["top2_row_ranking"]]
    # v41.1 CA1 TEST-DEBT FIX (pre-existing failure at HEAD 1a45033, stash-verified):
    # status RETIRED since owner word 'RETIRE B' (v38 AD1, 2026-12-18T08:30:00Z);
    # the ACTIVE assertion predates the retirement. slots_filled still 2 (the
    # historical selection record); pre-registered fields preserved verbatim.
    assert reg["status"] == "RETIRED" and reg["slots_filled"] == 2
    assert reg["retired_utc"] == "2026-12-18T08:30:00Z"
    assert reg["forward_demo_trades"] == 0
    assert "PROMOTE RELAXED" in reg["live_gate"]
    # strictest-governs: full B6 bar + N_confirm=3 for evaluation
    sg = reg["evaluation_bar_strictest_governs"]
    assert "N_confirm=3" in sg["effective"] and "FORWARD" in sg["effective"]


# --------------------- activation record integrity ---------------------------

def test_activation_record_binds_forward_start_and_empty_stores():
    act = json.loads((ROOT / "data" / "preregistration" / "prereg_v14_trackb_defaults.json").read_text())
    pre = json.loads((ROOT / "data" / "preregistration" / "prereg_v14.json").read_text())
    assert act["forward_start_unchanged"]["epoch_s"] == pre["forward_start_epoch_s"] == 1797094434
    assert act["forward_start_unchanged"]["utc"] == pre["forward_start_utc"]
    scan = act["forward_start_unchanged"]["store_scan_at_activation"]
    for k in ("bars", "context", "trades", "cot", "broker"):
        assert scan[k] in (None, 0), "forward store %s must be empty at activation" % k
    c = act["counters_at_activation"]
    assert c["forward_demo_trades"] == 0 and c["forward_paper_trades"] == 0
    assert c["research_trades"] == 0
    assert c["historical_replays_total_all_phases"] == 8125655
    assert c["forward_and_historical_never_summed"] is True
    assert c["vps_bootstrapped"] is False


def test_activation_record_quotes_owner_words_and_strictest_governs():
    act = json.loads((ROOT / "data" / "preregistration" / "prereg_v14_trackb_defaults.json").read_text())
    w = act["owner_words_verbatim"]["effective_now"]["words"]
    assert "USE DEFAULTS" in w and "top-2 families by PF" in w
    assert "zero judgment" in w
    br = act["bar_resolution"]
    assert "RELAX WR40" in br["prereg_v14_trackb_bar_verbatim"]
    assert "N_confirm=3" in br["owner_current_v15_61_verbatim"]
    assert "Strictest-governs" in br["resolution"]
    assert "nothing edited retroactively in prereg_v14.json" in br["resolution"]


# ------------------------- executor attribution ------------------------------

def test_executor_one_attribution_b_precedence():
    import v14_executor as ex
    reg = json.loads((ROOT / "data" / "preregistration" / "trackb_registry.json").read_text())
    scens, meta = ex.select_scenarios(reg)
    ids = [s["id"] for s in scens]
    assert len(ids) == len(set(ids)), "a scenario entered scens twice"
    assert not (set(meta["track_b"]) & set(meta["track_c"]))
    # v41.1 CA1 TEST-DEBT FIX (pre-existing failure at HEAD 1a45033, stash-verified):
    # v38 AD1 RETIRE B removed B selection (track_b == 0); v41.1 CA1 added Track T
    # (5 R45-feature-computable cells, own counters) — 41 -> 46 scenarios.
    assert (len(meta["track_a"]), len(meta["track_b"]), len(meta["track_c"])) == (3, 0, 16)  # v48: C composition 16 verbatim (executor.log 2026-12-23T15:xxZ "C 16"; W shrank 47->37 era; pins move WITH owner-worded composition changes only)
    assert meta["track_b"] == []  # RETIRE B (owner word v38 AD1): no B cell is selected
    assert len(meta["track_t"]) == 5  # v41.1 CA1 ENQUEUE TRACK T (R45-computable subset)
    assert "V10-022226" not in ids and "V10-026133" not in ids  # retired B cells absent
    # legacy AWAITING state: behavior byte-identical to pre-activation
    old = dict(reg); old["status"] = "AWAITING-OWNER-WORDS"; old["candidates"] = []
    scens2, meta2 = ex.select_scenarios(old)
    assert (len(meta2["track_a"]), len(meta2["track_b"]), len(meta2["track_c"])) == (3, 0, 16)  # v48: second call same C composition 16
    ids2 = [s["id"] for s in scens2]
    assert len(ids2) == len(set(ids2))


# ----------------------------- EA contract -----------------------------------

def test_agentbridge_mq5_exists_with_contract_markers():
    ea = ROOT / "mt5" / "AgentBridge.mq5"
    assert ea.exists(), "owner v15 §5.1: EA must be authored and committed"
    src = ea.read_text()
    assert "ts,o,h,l,c,v" in src                       # committed M1 header
    assert "bridge_alive.json" in src
    assert "commands" in src and "results" in src      # commands -> results
    assert "CryptEncode" in src and "FILE_COMMON" in src
    assert "EventSetTimer" in src and "CopyRates" in src
    assert "server_gmt_offset_s" in src                # server-time disclosure


def test_agentbridge_mq5_contains_no_trade_code():
    ea = ROOT / "mt5" / "AgentBridge.mq5"
    code = _strip_mql_comments(ea.read_text())
    for tok in FORBIDDEN_MQL5:
        assert tok not in code, "trade-capable token %r found in EA code" % tok
    readme = (ROOT / "mt5" / "README.md").read_text()
    assert "UNTESTED" in readme and "WAITING_FOR_EA" in readme
    assert "No order code (V8" in readme


def test_bridge_ipc_contract_string_unchanged():
    import v14_mt5_bridge as br
    assert "ts,o,h,l,c,v" in br.IPC_CONTRACT
    assert "append-only" in br.IPC_CONTRACT
    assert br.IDENTITY_SYMS == ("XAUUSD", "XAGUSD", "CHFJPY")
    assert "ATS_CONNECT_MT5" in br.BANNED_ENV and "ATS_ALLOW_ORDERS" in br.BANNED_ENV

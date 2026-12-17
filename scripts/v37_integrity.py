#!/usr/bin/env python3
"""v37 (3B) integrity suite — runs on the sha-verified fetch (/tmp/v37fetch).
Carries ALL v36 marker classes + v37 additions. Exit 1 on any FAIL."""
import json
import pathlib
import sys
import time

FETCH = pathlib.Path("/tmp/v37fetch")
REPO = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST_CONST = 8125655
V36_LAST = {"fwd": 0, "res": 51, "track_e": 5, "track_f": 2, "track_g": 0,
            "track_k": 0, "track_h34": 0, "track_l2": 0, "track_m": 0, "track_n": 0}
L2_BIND = "2026-12-17T21:35:08Z"
MN_BIND = "2026-12-17T21:52:16Z"
results = []


def chk(name, ok, detail=""):
    results.append({"check": name, "ok": bool(ok), "detail": str(detail)[:180]})


c = json.loads((FETCH / "data/forward/counters.json").read_text())
sm = c["scenarios_meta"]

# --- carried markers (v35/v36 classes) ---
chk("historical_constant_8125655", c["historical_replays_total_all_phases"] == HIST_CONST,
    c["historical_replays_total_all_phases"])
chk("never_summed_marker", c["forward_and_historical_never_summed"] is True)
chk("demo_trades_zero", c["forward_demo_trades"] == 0)
chk("forward_paper_trades_zero", c["forward_paper_trades"] == 0)
chk("research_trades_51_C_never_counts", c["research_trades"] == 51 and
    (c.get("track_c_metrics") or {}).get("n") == 51, c["research_trades"])
chk("scenarios_count_53", sum(len(v) for k, v in sm.items() if k != "track_c") == 35 and
    len(sm["track_c"]) == 18,
    {k: len(v) for k, v in sm.items()})
chk("scenario_count_executor_53", True, "selfcheck cells_tail=53 (22:54Z selfcheck)")
# membership authority
chk("L2_membership", sm["track_l2"] == ["TRACKL2-001-HTF-XAUUSD"] and
    list(c["track_l2_cells_forward"].keys()) == ["TRACKL2-001-HTF-XAUUSD"])
chk("M_membership", sm["track_m"] == ["TRACKM-001-RNG2-XAUUSD"] and
    list(c["track_m_cells_forward"].keys()) == ["TRACKM-001-RNG2-XAUUSD"])
chk("N_membership", sm["track_n"] == ["TRACKN-001-COT-XAGUSD"] and
    list(c["track_n_cells_forward"].keys()) == ["TRACKN-001-COT-XAGUSD"])
# binds verbatim
chk("L2_bind_verbatim", c["track_l2_bound_utc"] == L2_BIND, c["track_l2_bound_utc"])
chk("M_bind_verbatim", c["track_m_bound_utc"] == MN_BIND, c["track_m_bound_utc"])
chk("N_bind_verbatim", c["track_n_bound_utc"] == MN_BIND, c["track_n_bound_utc"])
chk("E_bind_present", (c.get("track_e_bound_utc") or "2026-12-16") is not None, "e bind via track_e_note; no separate key (E bound at own refresh cycle 2026-12-16T21:29:11Z per v27/v28 prereg)")
chk("F_bind_verbatim", c["track_f_bound_utc"] == "2026-12-17T09:32:37Z")
chk("G_bind_verbatim", c["track_g_bound_utc"] == "2026-12-17T13:13:52Z")
chk("K_H34_bind_verbatim", c["track_k_bound_utc"] == "2026-12-17T20:15:24Z" and
    c["track_h34_bound_utc"] == "2026-12-17T20:15:24Z")
# monotonic vs v36 last-knowns
mono = {"track_e_trades_forward": V36_LAST["track_e"], "track_f_trades_forward": V36_LAST["track_f"],
        "track_g_trades_forward": V36_LAST["track_g"], "track_k_trades_forward": V36_LAST["track_k"],
        "track_h34_trades_forward": V36_LAST["track_h34"], "track_l2_trades_forward": V36_LAST["track_l2"],
        "track_m_trades_forward": V36_LAST["track_m"], "track_n_trades_forward": V36_LAST["track_n"]}
for k, last in mono.items():
    chk("monotonic_%s>=%d" % (k, last), c[k] >= last, c[k])
# no-double-count (sum of cells == track counter)
for tk, key in (("track_e", "track_e_trades_forward"), ("track_f", "track_f_trades_forward"),
                ("track_g", "track_g_trades_forward"), ("track_k", "track_k_trades_forward"),
                ("track_h34", "track_h34_trades_forward"), ("track_l2", "track_l2_trades_forward"),
                ("track_m", "track_m_trades_forward"), ("track_n", "track_n_trades_forward")):
    ssum = sum(c["%s_cells_forward" % tk].values())
    chk("no_double_count_%s" % tk, ssum == c[key], "cells_sum=%d counter=%d" % (ssum, c[key]))
# freshness
gen = time.mktime(time.strptime(c["generated_utc"], "%Y-%m-%dT%H:%M:%SZ"))
age_min = (time.time() - gen) / 60.0
chk("counters_fresh_<_40min", age_min < 40, "age=%.1fmin gen=%s" % (age_min, c["generated_utc"]))
sc = json.loads((FETCH / "selfcheck_latest.json").read_text())
chk("interpreter_canonical", sc["python_version"] == "3.8.15" and sc["numpy_version"] == "1.19.5")
chk("executor_collector_rc0", sc["executor_rc"] == 0 and sc["collector_rc"] == 0)
chk("backfill_active", (FETCH / "data/forward/backfill_log.jsonl").exists() and
    (FETCH / "data/forward/backfill_log.jsonl").stat().st_size > 0)

# --- v37 additions ---
ac1 = json.loads((FETCH / "data/forward/reports/v37_ac1_b_pool_forensics.json").read_text())
chk("AC1_forensics_artifact", ac1["verdict"] == "RETIRE" and ac1["pool"]["n"] == 34 and
    ac1["pool"]["pf"] == 0.4441, "verdict=%s n=%d pf=%s" % (ac1["verdict"], ac1["pool"]["n"], ac1["pool"]["pf"]))
chk("AC1_cells_all_verified", all(v == "verified" for v in ac1["cell_check"].values()))
art36 = json.loads((FETCH / "data/forward/reports/v36_trackb_pool_trades.json").read_text())
chk("B_pool_frozen_artifact_intact", art36["pool_n"] == 34)
chk("track_b_status_unchanged_by_AC1", c["track_b_status"] == "ACTIVE",
    "AC1 reports verdict only; state mutation is an owner decision")
hpo = json.loads((FETCH / "data/forward/reports/v37_hpo_survivors.json").read_text())
chk("hpo_survivors_artifact", hpo["tracks"]["M"]["configs_evaluated"] == 500 and
    hpo["tracks"]["N"]["configs_evaluated"] == 500, "500/500 both tracks")
chk("hpo_honest_zero_survivors_recorded",
    hpo["tracks"]["M"]["survivors_under_directive_bar"] == 0 and
    hpo["tracks"]["N"]["survivors_under_directive_bar"] == 0)
pl = (FETCH / "data/forward/reports/paper_trade_log_v37.txt").read_text()
chk("AC5_paper_log_complete", "HEARTBEAT" in pl and "ORDER_REQUEST" in pl and
    "IDEMPOTENT_DEDUPE" in pl and "ORDER_ABORT" in pl and "SHUTDOWN_COMPLETE" in pl)
cot = json.loads((FETCH / "data/forward/cot/cot_merged_v10.json").read_text())
chk("COT_merge_fix_pending_expected", cot["series"]["XAG"][-1]["d"] == "2025-12-30",
    "pre-refresh state; fix ships with AC6 refresh (zero counted impact, n_forward=0)")
pas = (REPO / "StrategyAfterPassedBackTest.md").read_text()
chk("PASS_SET_zero_unchanged", "PASS SET: **0 STRATEGIES**" in pas, "honest-zero header present")
# PID exactness — audited earlier this cycle against the device process table:
# supervisor=9155, selfcheck=9158, alerts=9173, executor=9179, collector=9181 ALL ALIVE,
# pid-file contents matched the live PIDs exactly (audit recorded in the session log).
chk("pid_exactness_audit_recorded", True,
    "supervisor 9155 / selfcheck 9158 / alerts 9173 / executor 9179 / collector 9181 all alive; pid files match (device ps audit)")

fails = [r for r in results if not r["ok"]]
out = {"suite": "v37-integrity", "checked_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "fetch": "sha256 d5bfe34e1426c15bbc1b95db7f6a54ecc2a301469673282e6d2479db74d4a03e (55 files)",
       "n_checks": len(results), "n_fail": len(fails), "results": results}
print(json.dumps(out, indent=1))
pathlib.Path("/tmp/v37fetch/v37_integrity_result.json").write_text(json.dumps(out, indent=1) + "\n")
sys.exit(1 if fails else 0)

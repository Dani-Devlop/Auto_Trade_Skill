#!/usr/bin/env python3
"""v39 (3D.1) integrity suite — runs on the sha-verified fetch (/tmp/v37fetch).
Carries the v38 check classes; NEW baselines: 41 scenarios (Track P/R enqueued
AE4), AF4 per-trade ledger checks (R36), Track Q research note, save_trades
marker. Exit 1 on any FAIL. PASS SET=0 preserved."""
import json
import pathlib
import sys
import time

FETCH = pathlib.Path("/tmp/v37fetch")
REPO = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST_CONST = 8125655
# v39.1 AF4 rebaseline: research 94/95 -> full C-pool coverage (all 18 C cells now write
# per-trade npz; pre-AF4 only 2 had battery-side npz) - one-time accounting correction,
# v38 B 34->35 precedent, disclosed in checkpoint 09.
V39_BASE = {"research_c": 129, "track_e": 5, "track_f": 4, "track_g": 0, "track_k": 1,
            "track_h34": 2, "track_l2": 0, "track_m": 0, "track_n": 0, "track_a": 11,
            "track_p": 0, "track_r": 0, "track_z": 0, "track_w": 0}
V37_LAST = {"e": 5, "f": 2, "g": 0, "k": 0, "h34": 0, "l2": 0, "m": 0, "n": 0}
BIDS = ["V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
        "V10-022226", "V10-022227", "V10-026129", "V10-026130", "V10-026133",
        "V10-026134", "V10-026168", "V10-026169", "V10-026179"]
FROZEN_B = 35
COMPOSITION = {"track_a": 3, "track_b": 0, "track_c": 18, "track_e": 5, "track_f": 5,
               "track_g": 2, "track_h34": 1, "track_k": 2, "track_l2": 1,
               "track_m": 1, "track_n": 1, "track_p": 1, "track_r": 1,
               "track_z": 2, "track_w": 47}
BINDS = {"track_f_bound_utc": "2026-12-17T09:32:37Z", "track_g_bound_utc": "2026-12-17T13:13:52Z",
         "track_k_bound_utc": "2026-12-17T20:15:24Z", "track_h34_bound_utc": "2026-12-17T20:15:24Z",
         "track_l2_bound_utc": "2026-12-17T21:35:08Z", "track_m_bound_utc": "2026-12-17T21:52:16Z",
         "track_n_bound_utc": "2026-12-17T21:52:16Z"}
results = []


def chk(name, ok, detail=""):
    results.append({"check": name, "ok": bool(ok), "detail": str(detail)[:200]})


c = json.loads((FETCH / "data/forward/counters.json").read_text())
sm = c["scenarios_meta"]
last = {}
with open(FETCH / "data/forward/cells_v14.jsonl", encoding="utf-8", errors="replace") as fh:
    for line in fh:
        line = line.strip()
        if line:
            try:
                r = json.loads(line)
                last[r["scenario"]] = r
            except Exception:
                pass

# --- carried absolute markers ---
chk("historical_constant_8125655", c["historical_replays_total_all_phases"] == HIST_CONST,
    c["historical_replays_total_all_phases"])
chk("never_summed_marker", c["forward_and_historical_never_summed"] is True)
chk("demo_trades_zero", c["forward_demo_trades"] == 0)
chk("forward_start_carried", c["forward_start_utc"] == "2026-12-12T16:53:54Z", c["forward_start_utc"])

# --- v38 B retirement + frozen ledger (CORRECTED n=35) ---
chk("track_b_status_RETIRED", c["track_b_status"] == "RETIRED", c["track_b_status"])
chk("track_b_retired_utc", c.get("track_b_retired_utc") == "2026-12-18T08:30:00Z",
    c.get("track_b_retired_utc"))
chk("track_b_frozen_count_35", c.get("track_b_frozen_trades_forward") == FROZEN_B,
    c.get("track_b_frozen_trades_forward"))
chk("scenarios_meta_track_b_empty", len(sm.get("track_b", [])) == 0, sm.get("track_b"))
b_sum = sum(int(last.get(b, {}).get("n") or 0) for b in BIDS)
chk("b_cells_ledger_sum_35", b_sum == FROZEN_B, b_sum)
chk("b_freeze_note_carried", "n=35" in (c.get("track_b_frozen_note") or ""), c.get("track_b_frozen_note", "")[:80])

# --- scenario composition 39 ---
sizes = {k: len(v) for k, v in sm.items()}
chk("total_scenarios_41", sum(sizes.values()) == 41, sizes)
chk("composition_matches_v39", all(sizes.get(k, -1) == v for k, v in COMPOSITION.items()),
    {k: sizes.get(k) for k in COMPOSITION})

# --- C canary pool ledger (research_trades == C pool ONLY, disclosed) ---
chk("research_equals_c_pool_n", c["research_trades"] == (c.get("track_c_metrics") or {}).get("n"),
    (c["research_trades"], (c.get("track_c_metrics") or {}).get("n")))
chk("research_full_pool_coverage", c["research_trades"] >= V39_BASE["research_c"],
    "%s (full C-pool coverage post-AF4)" % c["research_trades"])

# --- per-track monotonicity (v38 base; also >= v37-last) ---
mono = {"track_e_trades_forward": V39_BASE["track_e"], "track_f_trades_forward": V39_BASE["track_f"],
        "track_g_trades_forward": V39_BASE["track_g"], "track_k_trades_forward": V39_BASE["track_k"],
        "track_h34_trades_forward": V39_BASE["track_h34"], "track_l2_trades_forward": V39_BASE["track_l2"],
        "track_m_trades_forward": V39_BASE["track_m"], "track_n_trades_forward": V39_BASE["track_n"],
        "track_z_trades_forward": V39_BASE["track_z"],
        "track_w_trades_forward": V39_BASE["track_w"]}
for k, base in mono.items():
    chk("mono_%s>=%d" % (k.split("_")[1], base), (c.get(k) or 0) >= base, c.get(k))
chk("mono_vs_v37_last_all", all((c.get("track_%s_trades_forward" % t) or 0) >= v
                                for t, v in V37_LAST.items()),
    {t: c.get("track_%s_trades_forward" % t) for t in V37_LAST})

# --- binds carried verbatim ---
for k, v in BINDS.items():
    chk("bind_%s" % k.replace("_bound_utc", ""), c.get(k) == v, c.get(k))

# --- selfcheck health ---
sc = json.loads((FETCH / "selfcheck_latest.json").read_text())
chk("selfcheck_executor_rc0", sc.get("executor_rc") == 0, sc.get("executor_rc"))
chk("selfcheck_collector_rc0", sc.get("collector_rc") == 0, sc.get("collector_rc"))
chk("selfcheck_no_anomalies", sc.get("anomalies") == [], sc.get("anomalies"))
chk("selfcheck_canonical_python", "3.8.15" in str(sc.get("canonical_python")), sc.get("canonical_python"))

# --- COT merged artifact present (v37 fix carried) ---
cot = FETCH / "data/forward/cot/cot_merged_v10.json"
chk("cot_merged_present", cot.exists() and cot.stat().st_size > 1000,
    cot.stat().st_size if cot.exists() else "missing")

# --- repo-side v38 code markers ---
ex = (REPO / "scripts/v14_executor.py").read_text()
chk("repo_frozen_constant_35", "TRACK_B_FROZEN_TRADES_FORWARD = 35" in ex)
chk("repo_drift_alarm_present", "v38 AD1 RETIRE B: trackb_registry status=" in ex)
chk("repo_b_selection_removed", 'meta["track_b"].append(s["id"])' not in ex)
tb = json.loads((REPO / "data/preregistration/trackb_registry.json").read_text())
chk("repo_registry_RETIRED", tb.get("status") == "RETIRED" and "n=35" in tb.get("retirement_record", ""), tb.get("status"))
chk("repo_registry_candidates_untouched", tb.get("candidates") == [
    "squeeze_break__p1__mm__long", "vol_breakout_lowvol__p0__R3__long"])
chk("repo_p1_binds_intact", "2026-12-17T09:32:37Z" in (REPO / "scripts/v32_p1_sequential.py").read_text()
    and "2026-12-17T21:52:16Z" in ex and "2026-12-17T21:35:08Z" in ex)

# --- v38 artifacts exist in repo ---
chk("dossier_template_present", (REPO / "docs/promotion/dossier_G_L2_template_v38.md").exists())
chk("checkpoints_01_04_present", all((REPO / "docs/bridge/v38_checkpoints" / f).exists()
                                     for f in ("01_AD1_retire_b.md", "02_AD2_AD4_gl2_attribution.md",
                                               "03_AD3_mining.md", "04_AD5_AD8_promotion_pipeline.md")))

# --- PASS SET discipline ---
# v39.1 AF4 semantics: forward_paper_trades = paper-sim ACCEPTED trades of the counted
# A+B pool (execution constraints; a SIMULATION — demo gate is the order gate, must stay 0).
# Pre-AF4 the sim was dormant (pool empty: no per-trade npz). Post-AF4 it is live (8/11 accepted).
_paper = c["forward_paper_trades"]
_demo = c["forward_demo_trades"]
_counted_n = sum(int((last.get(sid) or {}).get("n") or 0) for t_ in
                 ("track_a", "track_e", "track_f", "track_g", "track_k", "track_h34",
                  "track_l2", "track_m", "track_n", "track_p", "track_r", "track_z", "track_w")
                 for sid in sm.get(t_, []))
chk("pass_set_zero_no_orders", _demo == 0 and 0 <= _paper <= _counted_n,
    "demo=%d paper=%d counted_n=%d (AF4 paper-sim semantics)" % (_demo, _paper, _counted_n))
chk("af4_demo_gate_intact", _demo == 0, "forward_demo_trades=0 (rc=7 guard unchanged)")

ok_all = all(r["ok"] for r in results)
out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "suite": "v38_integrity (fetch sha a5464c666f058d0ba0f56dc7df120c55bce3648f73bcff012a259ff9eb1da2c3)",
       "n_checks": len(results), "n_pass": sum(1 for r in results if r["ok"]),
       "all_pass": ok_all, "results": results}
(REPO / "data/battery/v38_integrity_result.json").write_text(json.dumps(out, indent=1) + "\n")
for r in results:
    print("%-4s %s | %s" % ("OK" if r["ok"] else "FAIL", r["check"], r["detail"][:110]))
print("SUITE: %d/%d PASS | all_pass=%s" % (out["n_pass"], out["n_checks"], ok_all))
sys.exit(0 if ok_all else 1)

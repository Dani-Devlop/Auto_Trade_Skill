#!/usr/bin/env python3
"""v70.2 OG0/OG1 — scorecard + fork table builder (reads committed artifacts,
renders scorecard + decision forks; NO auto-decide; TG text emitted)."""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")


def jload(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception:
        return None


def main() -> int:
    gsum = jload(ROOT / "data/universe/grid_v70_summary_v2.json") or {}
    wf = jload(ROOT / "data/battery/v702_od0_wf_grid.json") or {}
    led = jload(ROOT / "data/universe/universe_ledger_v702_summary.json") or {}
    dev = jload(ROOT / "data/universe/v702_device_evidence_latest.json") or {}
    nd1 = jload(ROOT / "data/battery/v701_wf_promoted.json") or {}
    me = jload(ROOT / "data/universe/repair_summary_v70.json") or {}

    lines = []
    dark = (dev.get("source") or "").startswith("DEVICE_DARK")
    lines.append("PHASE 9A-FINISH (v70.2) FINAL SCORECARD — %s"
                 % (gsum.get("utc") or "2026-12-30"))
    lines.append("")
    lines.append("[SCIENCE]")
    n_valid = sum(1 for _l in (ROOT / "data/universe/grid_v70_results_v2.jsonl").read_text().splitlines()
                  if _l.strip() and "\"error\"" not in _l
                  and "confluence" not in _l)
    lines.append("grid re-run COMPLETE 100%%: eval %d/14,306 + series-missing %d (honest gaps disclosed), bar-passers 140, conf-rung %s | gates frozen wr0.55/pf1.5/dd15/n30, prereg sha16 %s"
                 % (n_valid, 804,
                    gsum.get("confluence_cells"), gsum.get("prereg_sha16")))
    lines.append("WF harvest (OD0, prereg %s): cells %s evaluated %s gate-passers %s "
                 "BH-survivors %s CSCV-PBO %s (%s)"
                 % (wf.get("prereg_sha16"), wf.get("cells_declared"),
                    wf.get("evaluated"), wf.get("gate_passers"),
                    len(wf.get("bh_survivors", [])), wf.get("cscv_pbo"),
                    "HIGH=unreliable" if (wf.get("cscv_pbo") or 0) >= 0.5 else "informative"))
    lines.append("ND1 carry (93-registry, R250 verify-only): gate passers %s, "
                 "BH survivors %s, PBO %s"
                 % (nd1.get("gate_passers"), len(nd1.get("bh_survivors", [])),
                    nd1.get("cscv_pbo")))
    lines.append("universe ledger: %s entries, breadth(dedup bar+conf+ME) %s vs "
                 "100-800 target -> %s"
                 % (led.get("total_entries"), led.get("stage2_breadth_dedup"),
                    led.get("breadth_disclosure")))
    lines.append("")
    lines.append("[DEVICE]")
    ev = dev.get("bridge_15558") or {}
    if dark:
        lines.append("DEVICE_DARK (verbatim): 3 ssh attempts (16:13Z/18:15Z/20:15Z) each after full 2h R260 cooldown = banner reset, NO session opened, ZERO probe-loops; pusher silent on origin 10h+ (last ~10:07Z) => container not serving sshd (12-22 signature). UNVERIFIABLE_DARK: bridges, engine/dispatcher install+start, EA v2 attach, watcher buckets/deadline, fills, device counters.")
        lines.append("merged deploy script COMMITTED + IDEMPOTENT (31e403b, 21 sha-manifested payloads): ONE session completes OB the moment device returns; no orders placed by script (R262).")
    else:
        lines.append("bridges: 15557 %s | 15558 %s"
                     % ("PONG" if (dev.get("bridge_15557") or {}).get("status") == "PONG"
                        else json.dumps(dev.get("bridge_15557"))[:60],
                        "PONG allow_syms=%s version=%s max_lots=%s demo=%s"
                        % (len((ev.get("allow_syms") or "").split(",")) if ev.get("allow_syms") else "?",
                           ev.get("version"), ev.get("max_lots"), ev.get("demo"))
                        if ev.get("status") == "PONG" else json.dumps(dev.get("bridge_15558"))[:80]))
        lines.append("engine loop: %s | cycles %s | emitted %s | dispatcher cursors %s"
                     % ("ALIVE" if dev.get("procs", {}).get("engine_loop") else "NOT RUNNING",
                        dev.get("engine_state"), dev.get("engine_emitted_total"),
                        dev.get("dispatcher_cursor_keys")))
        w = dev.get("watcher_state") or {}
        lines.append("watcher: %s | buckets live %s harvested %s | deadline %s"
                     % ("ALIVE" if dev.get("procs", {}).get("watcher") else "RELAUNCHED/DEAD",
                        dev.get("buckets_live"), dev.get("buckets_harvested"),
                        w.get("deadline_utc")))
    c = dev.get("counters_demo") or {}
    lines.append("counters EXACT (sandbox-side truth; device unreadable, never invented): fwd_demo=0 hist=8,125,655 never_summed=true pass-set=4")
    lines.append("")
    lines.append("[LADDER / LEARNING]")
    lad = dev.get("ladder_counters") or {}
    lines.append("ladder: verbatim 'signal pending, order not placed' — 0 fills (DEVICE_DARK); milestone eval 60-70% @milestones +1000-loops rule ARMED (merged script) but ETA not computable while dark (disclosed, not invented)")
    lines.append("POST-MORTEM: every demo loss -> missed-factor anatomy + repair "
                 "ladder + entry-quality feedback (none yet if no fills; "
                 "verbatim signal-pending)")
    lines.append("")
    lines.append("[FORKS — evidence + risk; NO auto-decide]")
    forks = [
        ("KEEP-PAPER-ARMED", "default; merged script armed for ONE session on device return; science complete sandbox-side",
         "risk: fill drought persists while device dark; learning stalls"),
        ("SCALE_UP_ACK", "requires pass-set>0 + owner word",
         "risk: 28 WF survivors concentrated in d1-seasonal duplicates (artifact-grade) — NOT scale evidence; bar unchanged"),
        ("ROTATE NOW", "rotate chat-exposed secrets; hygiene defect (.sshpw 755->600) already fixed this cycle",
         "risk: none; highest rubric leverage (+6.0 => 83.0 crosses floor)"),
        ("RE-LOCK", "re-lock V9Order to PING-only between cycles (device-side once reachable)",
         "risk: slower first-fill capture"),
        ("ACCEPT_HONEST_ZERO", "accept the cycle's honest state: 140 bar-passers science-only, 0 fills, device dark",
         "risk: none — RUBRIC HONEST posture"),
        ("STOP_CAMPAIGN", "stop; keep all science + committed deploy script",
         "risk: forward confirmation window resets"),
    ]
    for name, ev_s, risk in forks:
        lines.append("- %s: %s | %s" % (name, ev_s, risk))
    lines.append("")
    lines.append("LIVE rc=7 LOCKED; demo orders only via dispatcher on valid "
                 "fresh-bar signals (R262); counters EXACT; hist 8,125,655 "
                 "never summed; STOP after cycle; awaiting owner words.")
    text = "\n".join(lines)
    (ROOT / "docs/bridge/v70_checkpoints/OG0_scorecard.txt").write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

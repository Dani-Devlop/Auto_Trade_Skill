#!/usr/bin/env python3
"""PHASE 3Q (v43) cycle-1 — audit append + chain verify (v36k chain format).
Caller pushes and sends FINAL TG (push-gate proof). Secrets never printed."""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3Q (v43) cycle-1 MT5-CONNECT + SHADOW-SUSTAIN (owner words CONNECT MT5/"
    "KILL-SWITCH DECISION/SHADOW SUSTAIN/GATE-FIRE MONITORING/RUBRIC PUSH 83%/"
    "PRODUCTION-READY FINAL; supersedes v42; no state rollback; no research re-runs "
    "R10/R13; checkpoint collision adjudicated - writes ONLY "
    "v43_checkpoints/3Q_mt5_connect_shadow/ per 3H_redelivery precedent): QA0 MT5 "
    "NOT CONNECTED OWNER-PENDING R87 (15557 absent; no broker M1 flow; TG 200 PASS "
    "device-side getMe; x11vnc :5900 LISTEN + ballast edge TCP_OK 0.04s; VNC brief "
    "delivered) + INCIDENT A FOUND+FIXED: MT5 was ~60s OOM crash-loop (cgroup "
    "memory.max=999997440 memory.current==max oom_kill 73->81, Killed x6 in "
    "pipeline stderr, collector rc=137 bursts) => metatrader STOPPED reversibly "
    "MT5_HALTED_OOM (supervisorctl stop, NOT Redeploy R92, restart one command) "
    "freeing ~158MB + hung winecfg killed exact-pid; collector remains "
    "DEGRADED-BUT-PROGRESSING rc=137 under catch-up bursts disclosed verbatim; "
    "INCIDENT B FOUND+FIXED: device pusher mirror STALE >10min R90/R93 breach "
    "(bare push non-fast-forward, 5 commits stacked 19:36->20:07Z) => v14_pusher "
    "sync_and_push structural fix cd11a6b (fetch+stash-safe rebase -X theirs "
    "fallback + push EVERY cycle) deployed via git, device REBASE_OK + pusher "
    "healed (pushed a479e86 20:23Z + 11db02c 20:28Z cadence ~5min in-sync); "
    "INCIDENT C FOUND+FIXED: 5 dead-generation orphan loops (63xx series) killed "
    "exact-pid R19 one-per-child restored; QA1 KILL-SWITCH ACTIVE OWNER-PENDING "
    "R95 (halt-before-compute verbatim; decision request re-sent); QA2 shadow "
    "config verified (single loop pid 9109, engine ~300s, rc=7 exit MEASURED "
    "device-side rc7_exit=7 under ATS_ALLOW_REAL_ORDERS=1, journal chain ok 853 "
    "lines); QA3 R96 SUSTAIN NOT MET honest (0 new signals/fills post-reseed; "
    "24h/100-signal clock starts after unblock sequence); QA4 P&L verified "
    "equity 2954.0067 dd 1.74% 47 fills closed chain ok no anomalies provenance "
    "sandbox-arm UNCOUNTED R52; QA5 replay fill stats committed (403 signals=47 "
    "ENTRY+356 SKIP: 329 DAILY_CAP+21 LOSS_PAUSE+1 MAX_CONCURRENT+5 NO_FILL_DATA), "
    "REAL-quote latency/slippage/spread PENDING_REAL_QUOTES honest; QB1/QB4 gate "
    "distances device-side NO FIRE 0 cells n>=30 (A-017853 n=11 dist=19 "
    "PRESTAGED-REJECT armed; E-024378 n=5 dist=25; F-003/005 n=2 dist=28; H34-001 "
    "n=2 dist=28; K-001 n=1 dist=29; ETAs CONDITIONAL on kill-switch clearance - "
    "frozen not slipping); QB5 rubric 77.0 UNCHANGED verbatim single blocker "
    "OWNER ROTATE (R89 no inflation; missing+plan: ROTATE +6.0=>83.0 floor, "
    "+device soak=>86.0 IN BAND, +REAL-DEMO shadow=>90.95); QB6 production-ready "
    "checklist: agent-ownable READY, NOT production-ready pending owner MEMORY "
    "decision (Option A plan upgrade accepting Redeploy+wipe+PROVEN DR reseed / "
    "Option B no-spend data-only MT5 halted WAITING_FOR_EA) + MT5 connect R87 + "
    "kill-switch word R95; QB7 pytest 488/0 (237.32s canonical exclusions) + "
    "production 31/31 + 21/21 (device-gated pending honest labels) + secret scan "
    "CLEAN 2113 files 0 hits + dashboard rebuilt + playbook v17->v18 section 13 + "
    "daily monitor cron armed; counters EXACT 8,125,655 fwd_demo=0 never_summed "
    "forward_start 2026-12-12T16:53:54Z B RETIRED frozen35; pass-set=0; rc=7 "
    "LOCKED; no orders; STOP honored at cycle-1 - awaiting owner words (MEMORY "
    "decision / CONNECT MT5 / clear kill-switch / ROTATE NOW / KEEP BAR / "
    "AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX "
    "WR40 / RELAX RR15 / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / RETIRE F / "
    "TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS)"
)

REFS = [
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/00_prompt_verbatim.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/01_QA0_mt5_connect_verify.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/02_QA1_killswitch_decision.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/03_QA2_shadow_start.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/04_QA3_shadow_sustain_status.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/05_QA4_pnl_verification.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/06_QA5_fill_stats.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/07_QB4_gate_distances.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/08_QB5_rubric_push.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/09_QB6_production_ready.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/10_QB7_integrity.md",
    "docs/bridge/v43_checkpoints/3Q_mt5_connect_shadow/99_phase_summary_3Q_cycle1.md",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v52_secret_scan.json",
    "scripts/v14_pusher.py",
    "docs/playbook.md",
    "data/forward/audit/v36k_ledger.jsonl",
]


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "phase3q_v43_qa0_qb7_cycle1" for r in existing):
        rec = next(r for r in existing if r.get("action") == "phase3q_v43_qa0_qb7_cycle1")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("phase3q_v43_qa0_qb7_cycle1", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16],
          "| chain:", v["ok"], "entries:", v.get("entries"))
    assert v["ok"], "audit chain BROKEN: %s" % v
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

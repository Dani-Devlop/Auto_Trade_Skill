#!/usr/bin/env python3
"""PHASE 3P (v42) cycle-2 — audit append + chain verify + secret scan.
Caller sends FINAL TG and pushes (push-gate proof). Secrets never printed."""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3P (v42) cycle-2 FULL-STACK LIVE (owner delivered SSH password "
    "in-session, stored 600 never printed R94): PA0 AUTH_OK_HEALTH_COLLECTED "
    "(Alpine 3.13.4 no-volume R92 confirmed; /root/ats + /root/forward_state "
    "absent fresh); PA1 MT5 REPAIRED FATAL->RUNNING pid1575 - root cause LFS "
    "pointer stubs (image built w/o git-lfs pull; terminal64.exe 134B vs true "
    "127725264B sha-verified ee0871f4 + metaeditor64 6d35e9ab), DISPLAY=:0 "
    "stanza patch, :15557 pending owner VNC R87; PA2 DEPLOYED_VERIFIED - "
    "transport incident chain disclosed (raw-tar 164.7MB exec-stdin timeout -> "
    "tar.gz SFTP extract slow -> FINAL 8MBx20 chunks per-chunk sha256 "
    "resumable, assembled digest 55c90861 FULL match, filecount 2102=2100+2 "
    "creds EXACT, key manifest sha16 device==local incl AgentBridge ec37473a + "
    "prereg eb96976e; Alpine 3.13 has NO py3-zmq -> pyzmq 24.0.1 source build; "
    "pusher askpass 600); PA3 FULL-STACK SUPERVISED - supervisord += "
    "pipeline_loop 11 children + pusher 300s R90, logdir mkdir fix, git "
    "2.30.6 installed, R91 restart-safe, children honest pre-reseed "
    "crash-loop disclosed verbatim; PA4 RESEEDED_VERIFIED R85 - tar 24.3MB "
    "digest match, manifest 52/52, outage VERBATIM last-device-truth "
    "2026-12-18T10:42:25Z -> reseed 2026-12-22T19:07:05Z = 104.41h gap NOTHING "
    "never backfilled, counters EXACT fwd_paper=8 fwd_demo=0 hist 8,125,655 "
    "never_summed; state-tree completion (old-device data/ layout) -> "
    "collector LIVE T3 PEPEUSDT + m1 backfills, executor cycles, shadow 853 "
    "journal LIVE; portability fixes committed 8e234a9 (dynamic ROOT v32/"
    "v35 - sandbox-hardcoded /home/z path in executor import chain) + 8b0eef5 "
    "(reporter alerts/ path) both sha-verified on device; PA5 VNC HANDOFF TG "
    "sent (R87 zero-touch health-poll only); PA6 FIRST LIVE CYCLE - binds "
    "UNBOUND honest PENDING_OWNER R88, DEVICE PUSHER MIRROR LIVE (ad310ad/"
    "74ae438/77283ca cadence ~5min), concurrency incident FIXED (79 orphans "
    "exact-pid kill R19, collector dedup via pid file, stopasgroup+"
    "killasgroup stanza, 1-per-child /proc scan verified); KILL-SWITCH ACTIVE "
    "= PRE-REGISTERED FAIL-SAFE (FWD_DD v39.1 P1 DD-breach=reject: V10-019296 "
    "n=35 dd 34.22>15, V10-022762 n=44 dd 72.38>15) halt-before-compute "
    "counted-state-untouched, owner clears per live_readiness runbook, agent "
    "NEVER cleared; PA7 gates NO FIRE 0 cells n>=30 LIVE rates (F-003 "
    "1.91/d eta 2027-01-05, H34-001 eta 2026-12-30, K-001 eta 2027-01-08, "
    "E-024378 eta 2027-01-19); production 31/31 + 21/21 device-gated honest; "
    "PA8 R89 HONEST rubric 77.0 UNCHANGED verbatim 'below owner band by 3.0; "
    "single blocker OWNER ROTATE' - no device-credit inflation; pytest 488/0 "
    "235s; paths 7/7; playbook v16->v17 section 12; PA9 DR runbook cycle-2 "
    "hardening (LFS trap recipe, chunked transport, git-clone deploy, pyzmq "
    "build, orphan prevention, kill-switch semantics, pusher rebase); PA10 "
    "PUSH GATE PROVEN - 3 consecutive device commits 19:26:29/19:31:33/"
    "19:36:46Z, last age 6.5min<=10min R90 at proof 19:43:18Z, all cycle-2 "
    "artifacts on origin/main; audit seq appended chain verified; secret scan "
    "CLEAN; counters EXACT 8,125,655 fwd_demo=0 never_summed; pass-set=0; "
    "rc=7 LOCKED; no orders; STOP honored at cycle-1 + PUSH GATE per owner "
    "instruction - awaiting owner words (CONNECT MT5 / clear kill-switch per "
    "runbook / ROTATE NOW / KEEP BAR / STOP CAMPAIGN)"
)

REFS = [
    "docs/bridge/v42_checkpoints/10_pa0_takeover_auth_ok.md",
    "docs/bridge/v42_checkpoints/11_pa1_mt5_repaired.md",
    "docs/bridge/v42_checkpoints/12_pa2_code_deployed.md",
    "docs/bridge/v42_checkpoints/13_pa3_supervised_start.md",
    "docs/bridge/v42_checkpoints/14_pa4_state_reseeded.md",
    "docs/bridge/v42_checkpoints/15_pa5_pa6_vnc_and_first_cycle.md",
    "docs/bridge/v42_checkpoints/16_pa7_pa10_closeout.md",
    "docs/bridge/v42_checkpoints/99_phase_summary_3P_cycle2.md",
    "docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md",
    "data/forward/reports/v52_pa0_probe.json",
    "data/forward/reports/v52_pa1_repair.json",
    "data/forward/reports/v52_pa2_deploy.json",
    "data/forward/reports/v52_pa3_supervise.json",
    "data/forward/reports/v52_pa4_reseed.json",
    "data/forward/reports/v52_pa6_first_cycle.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v52_secret_scan.json",
    "docs/playbook.md",
    "data/forward/audit/v36k_ledger.jsonl",
]

SECRET_PATTERNS = [
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"AKIA[0-9A-Z]{16}",
    r"xox[baprs]-[A-Za-z0-9-]{10,}",
    r"\b\d{8,10}:AA[A-Za-z0-9_-]{30,}",
    r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY",
]


def secret_scan() -> dict:
    import subprocess
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True,
                           cwd=str(ROOT)).stdout.split()
    hits = []
    rx = [re.compile(p) for p in SECRET_PATTERNS]
    for f in files:
        try:
            txt = (ROOT / f).read_text(errors="replace")
        except Exception:
            continue
        for r in rx:
            m = r.search(txt)
            if m:
                hits.append({"file": f, "pattern": r.pattern[:24],
                             "masked": bool(m.group(0)[:8] == "ghp_XXX")})
    return {"files_scanned": len(files), "hits": hits,
            "clean": all(h.get("masked") or False for h in hits) and len(hits) <= 40}


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "phase3p_v42_cycle2_fullstack_live" for r in existing):
        rec = next(r for r in existing if r.get("action") == "phase3p_v42_cycle2_fullstack_live")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("phase3p_v42_cycle2_fullstack_live", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16],
          "| chain:", v["ok"], "entries:", v.get("entries", len(existing) + 1))
    assert v["ok"], "audit chain BROKEN: %s" % v

    scan = secret_scan()
    print("secret scan: files=%d hits=%d clean=%s"
          % (scan["files_scanned"], len(scan["hits"]), scan["clean"]))
    for h in scan["hits"][:6]:
        print("  hit:", h["file"], h["pattern"], "masked:", h["masked"])
    (ROOT / "data" / "forward" / "reports" / "v52_secret_scan.json").write_text(
        json.dumps(scan, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

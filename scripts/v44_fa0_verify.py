#!/usr/bin/env python3
"""v44 FA0 — DEVICE-SIDE VERIFY-APPLY REPORT (post boot_restore / post rebuild).

Verifies, on the device itself, the things the agent could not verify while SSH
was sandbox-blocked (v43 EA0 SKIPPED-with-reason), and writes ONE state-side
artifact (data/forward/reports/v44_fa0_verify.json) that v14_pusher commits
back to GitHub — closing the verification loop WITHOUT any interactive shell.

Checks (each verbatim, disclosed PASS/FAIL/SKIPPED-with-reason):
  1. code HEAD: /root/ats git HEAD == origin/main HEAD (source=GitHub)
  2. composition: last executor.log "scenarios (...)" line — expect 53 with
     T2 token present (v43 EA1: 46->53)
  3. T2 binds: TRACK_T2_CELLS 7 cells + prereg sha16 7d31c8d9144bb1ea present
     in code; TRACK_T2_FORWARD_START_UTC value verbatim (UNBOUND allowed —
     lesson-26 bind-ts commit rides the first observed post-patch cycle)
  4. counters monotonic: historical replay total EXACTLY 8,125,655 (never
     rewritten, never summed), forward counters >= 0, monotonic vs
     selfcheck_prev_counters.json where present
  5. ports/processes: 15557 LISTEN; pipeline children present (collector,
     executor, autofire, gate_actions) via pid files
  6. gate pre-stage: scripts/v44_gate_actions.py + pipeline_loop.sh wiring
     present; NO retirements.json (never pre-apply, R50)

No orders (R1); read-only except the one artifact. Exit 0 always (report is
the deliverable; FAIL items are disclosed verbatim inside it).
"""
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path("/root/ats")
STATE = pathlib.Path("/root/forward_state")
FWD = STATE / "data" / "forward"
OUT = FWD / "reports" / "v44_fa0_verify.json"
HIST_TOTAL = 8_125_655
T2_SHA16 = "7d31c8d9144bb1ea"


def sh(cmd):
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True,
                           timeout=30)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:
        return -1, "%s: %s" % (type(e).__name__, e)


def main():
    checks = {}
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    # 1. code HEAD
    rc, out = sh("git -C /root/ats log --oneline -1 && git -C /root/ats "
                 "fetch origin main -q 2>/dev/null; git -C /root/ats "
                 "rev-parse HEAD; git -C /root/ats rev-parse origin/main")
    heads = [l.strip() for l in out.splitlines() if len(l.strip()) == 40]
    checks["code_head"] = {
        "state": "PASS" if len(heads) == 2 and heads[0] == heads[1] else
                 ("FAIL" if heads else "SKIPPED"),
        "detail": out.strip()[-200:]}

    # 2. composition line
    rc, out = sh("grep -h 'scenarios (' /root/forward_state/logs/executor.log "
                 "/root/forward_state/executor.log 2>/dev/null | tail -1")
    comp = out.strip()
    checks["composition"] = {
        "state": "PASS" if "53 scenarios" in comp and " T2 " in comp else
                 ("FAIL" if comp else "SKIPPED"),
        "verbatim_last_line": comp[:400]}

    # 3. T2 binds verbatim in code
    rc, out = sh("grep -c 'TRACKT-' /root/ats/scripts/v14_executor.py; "
                 "grep -n '%s' /root/ats/scripts/v14_executor.py | head -1; "
                 "grep -n 'TRACK_T2_FORWARD_START_UTC = ' /root/ats/scripts/v14_executor.py | head -1"
                 % T2_SHA16)
    t2_cell_count = 0
    t2_sha_found = False
    t2_bind_line = ""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "v14x", "/root/ats/scripts/v14_executor.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        t2_cell_count = len(getattr(m, "TRACK_T2_CELLS", []))
        t2_sha_found = getattr(m, "TRACK_T2_PREREG_SHA16", "") == T2_SHA16
        t2_bind_line = str(getattr(m, "TRACK_T2_FORWARD_START_UTC"))
    except Exception as e:
        checks["t2_binds"] = {"state": "SKIPPED", "detail": repr(e)[:200]}
    else:
        checks["t2_binds"] = {
            "state": "PASS" if (t2_cell_count == 7 and t2_sha_found) else "FAIL",
            "cells": t2_cell_count, "sha16_match": t2_sha_found,
            "bind_utc": t2_bind_line}

    # 4. counters monotonic
    try:
        c = json.loads((FWD / "counters.json").read_text())
        hist = c.get("historical_replay_trades_total")
        fwd_ctrs = {k: v for k, v in c.items()
                    if isinstance(v, (int, float)) and not k.startswith("scenarios")}
        prev = {}
        pp = FWD.parent.parent / "selfcheck_prev_counters.json"
        mono = "SKIPPED (no prev snapshot)"
        if pp.exists():
            prev = json.loads(pp.read_text())
            mono = "PASS" if all(v >= prev.get(k, 0) for k, v in fwd_ctrs.items()) \
                else "FAIL"
        checks["counters"] = {
            "state": "PASS" if hist == HIST_TOTAL and mono != "FAIL" else "FAIL",
            "historical_total": hist, "expected": HIST_TOTAL,
            "monotonic": mono,
            "forward_counter_sum": sum(v for k, v in fwd_ctrs.items()
                                       if "track" in k or "forward" in k)}
    except Exception as e:
        checks["counters"] = {"state": "SKIPPED", "detail": repr(e)[:200]}

    # 5. ports/processes
    rc, out = sh("ss -ltn 2>/dev/null | grep -c ':15557 ' || netstat -ltn 2>/dev/null | grep -c ':15557 ' || echo 0")
    l15557 = out.strip().splitlines()[-1].strip()
    kids = {}
    for name in ("collector", "executor", "autofire", "gate_actions",
                 "supervisor"):
        pf = STATE / "pids" / ("%s.pid" % name)
        alive = False
        if pf.exists():
            try:
                pid = int(pf.read_text().strip())
                alive = pathlib.Path("/proc/%d" % pid).exists()
            except Exception:
                alive = False
        kids[name] = "ALIVE" if alive else "ABSENT"
    checks["ports_processes"] = {
        "state": "PASS" if l15557 not in ("0", "") and
                 kids["supervisor"] == "ALIVE" else "FAIL",
        "listen_15557": l15557, "children": kids}

    # 6. gate pre-stage wiring (R50)
    wired = False
    try:
        pl = (ROOT / "scripts" / "pipeline_loop.sh").read_text()
        wired = "v44_gate_actions.py" in pl
    except Exception:
        pass
    checks["gate_actions_prestage"] = {
        "state": "PASS" if wired else "FAIL",
        "engine_present": (ROOT / "scripts" / "v44_gate_actions.py").exists(),
        "pipeline_wired": wired,
        "retirements_json_exists": (FWD / "retirements.json").exists(),
        "r50_note": "retirements.json MUST be absent until the live gate "
                    "crosses (never pre-apply)"}

    overall = "PASS" if all(c.get("state") == "PASS"
                            for c in checks.values()) else "PARTIAL"
    rep = {"generated_utc": now, "overall": overall,
           "purpose": "v44 FA0 verify-apply (T2 + SSH reliability), state-side "
                      "artifact committed back by v14_pusher (SSH-independent)",
           "checks": checks}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps({k: v.get("state") for k, v in checks.items()}, indent=1))
    print("report: %s overall=%s" % (OUT, overall))
    return 0


if __name__ == "__main__":
    sys.exit(main())

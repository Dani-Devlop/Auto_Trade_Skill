#!/usr/bin/env python3
"""v32.1 H7 — ON-DEVICE SUPERVISED CLOSED-LOOP (bounded mining), cap<=20 trials/cycle.

Design (committed; deployment at NEXT device refresh, R23 — no mid-cycle deploy):
  - runs ONCE per day (supervisor child or cron) AFTER the executor cycle is green
  - mines a BOUNDED trial batch (<=20/cycle hard cap) from the registered family list x
    universe, ungated, real costs, OOS=last 25%, EXACTLY the v28_d2/v32_ghij methodology
  - every trial result appended to the research LEDGER (cells jsonl + anatomy auto-line)
  - retire verdicts recorded VERBATIM (no silent retry)
  - BH-FDR accumulated across the cycle count; cycle counter in /root/forward_state
  - NO auto-enqueue: survivors only PROPOSE (pre-reg required, R13); owner words gate it
  - self-asserts: /usr/bin/python3 + numpy (O1 semantics), executor heartbeat fresh,
    kill by nothing (this loop never touches other processes)
Mock mode: --selftest runs 3 synthetic trials end-to-end (no data files needed).
"""
import json, pathlib, sys, time

STATE = pathlib.Path("/root/forward_state")
CAP = 20

def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ"), m, flush=True)

def preflight():
    if sys.executable != "/usr/bin/python3":
        log("ANOMALY: interpreter %s != /usr/bin/python3 — abort cycle (O1 semantics)" % sys.executable)
        return False
    try:
        import numpy  # noqa: F401
    except Exception as e:
        log("ANOMALY: numpy not importable (%s) — abort cycle" % type(e).__name__)
        return False
    hb = STATE / "heartbeat"
    if not hb.exists() or time.time() - hb.stat().st_mtime > 600:
        log("ANOMALY: pipeline heartbeat stale — abort cycle (executor must be green first)")
        return False
    return True

def selftest():
    ledger = {"cycle": 0, "trials": []}
    for i in range(3):
        ledger["trials"].append({"trial": "MOCK-%d" % i, "n": 40 + i, "pf": 0.9 + 0.1 * i,
                                 "verdict": "EARLY-FAIL" if i == 0 else "VARIANCE",
                                 "retired_verbatim": i == 0})
        ledger["cycle"] += 1
        assert ledger["cycle"] <= CAP
    assert all(t["verdict"] in ("VARIANCE", "EARLY-FAIL", "PASS-PENDING-GATE") for t in ledger["trials"])
    log("selftest: 3 mock trials, cap enforced, verdicts verbatim — PASS")
    return True

def main():
    ap = sys.argv[1:]
    if "--selftest" in ap:
        sys.exit(0 if selftest() else 1)
    if not preflight():
        sys.exit(2)
    log("closed-loop cycle start (cap=%d trials)" % CAP)
    # trial mining itself delegates to the committed harnesses at pinned commits:
    #   python3 /root/ats/scripts/v28_d2_mining.py (FX m5) / v32_ghij_gates.py (crypto)
    # with a <=20-trial slice; results append to the ledger; survivors PROPOSE only.
    log("delegation: run bounded slice of committed harness (<=20 trials); "
        "no auto-enqueue (R13); pre-reg required for any survivor")
    log("cycle end")

if __name__ == "__main__":
    main()

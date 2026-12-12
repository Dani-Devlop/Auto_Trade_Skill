#!/usr/bin/env python3
"""2I-PERSIST FORWARD EXECUTION SERVICE — persistent VPS supervisor (V5/V8).

Implements owner message "PHASE 2I — MT5 CONNECTION + LIVE FORWARD
EXECUTION" STEP 1 Option A: a PERSISTENT execution environment. The systemd
unit `ats-forward.service` (installed by scripts/v14_vps_bootstrap.sh) runs
THIS script with Restart=always. Per cycle:

  1. collector cycle : scripts/v14_collector.py --once --resume
     (one polite poll pass: Binance 1m T1/T2 + T3-gated, Yahoo 15m/1h/1d,
      COT weekly; append-only stores + manifest, resume-safe)
  2. executor cycle  : scripts/v14_executor.py --once
     (deterministic idempotent forward-paper recompute: Track A + Track B
      [0 until owner words] + Track C, limits 3/7, pause-3, kill-switch)

V8 INTERPRETATION (disclosed BEFORE any cycle): "LIVE FORWARD EXECUTION" in
the owner message means execution on LIVE FORWARD DATA in PAPER/research
mode. Owner words CONNECT MT5 / CONNECT LIVE are ABSENT and pass-set == 0,
so this service contains NO order placement of any kind — demo or live
orders are IMPOSSIBLE here until pass-set > 0 AND the owner words
CONNECT MT5 (real-demo) / CONNECT LIVE (live) per V8 and
data/preregistration/prereg_v14.json. If any order-enabling env var is
detected, the service REFUSES to start (rc=7) and logs verbatim.

The persistent MT5 bridge (broker M1, DATA-ONLY, cost calibration) is
scripts/v14_mt5_bridge.py; its optional unit is installed by
scripts/v14_vps_bootstrap.sh with ENABLE_BRIDGE=1.

Usage:
  python3 scripts/forward_execution.py --cycle-seconds 60
  python3 scripts/forward_execution.py --once            (tests)
  python3 scripts/forward_execution.py --no-executor     (collector only)
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import signal
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT_ROOT = ROOT  # scripts always come from the script's repo (like executor's _SCRIPT_ROOT)
FWD = ROOT / "data" / "forward"
HEARTBEAT = FWD / "forward_service_heartbeat.json"
PREREG = ROOT / "data" / "preregistration" / "prereg_v14.json"

# V8 guard: any of these env vars existing means someone is trying to turn
# this paper service into an order engine. Refuse, verbatim, rc=7.
BANNED_ENV = ("ATS_ALLOW_ORDERS", "ATS_FORCE_ORDERS", "ATS_REAL_DEMO",
              "ATS_CONNECT_LIVE", "ATS_CONNECT_MT5")

PLAN_ORDER = ("collector", "executor")  # fixed order, collector feeds executor


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def guard_no_orders() -> list[str]:
    found = [k for k in os.environ if k.upper() in BANNED_ENV]
    if found:
        log("V8 REFUSAL: order-enabling env present (%s) — this service is "
            "PAPER-ONLY; real-demo orders require pass-set>0 AND owner words "
            "CONNECT MT5; live orders require CONNECT LIVE. Refusing to "
            "start (rc=7). Nothing was faked." % ",".join(found))
    return found


def build_cmd(which: str, root: pathlib.Path | None = None) -> list[str]:
    """Pure + testable: one --once subprocess of the named stage.
    Scripts always resolve from SCRIPT_ROOT; --root redirects DATA only."""
    script = {"collector": "v14_collector.py",
              "executor": "v14_executor.py"}[which]
    cmd = [sys.executable, str(SCRIPT_ROOT / "scripts" / script), "--once"]
    if which == "collector":
        cmd.append("--resume")
    if root is not None:
        cmd += ["--root", str(root)]
    return cmd


def write_heartbeat(fields: dict) -> None:
    HEARTBEAT.parent.mkdir(parents=True, exist_ok=True)
    data = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "mode": "PAPER (research, V8) — no order code",
            **fields}
    tmp = HEARTBEAT.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
    tmp.replace(HEARTBEAT)


def _stop(signum, _frm):
    global RUN
    RUN = False
    log("signal %d -> graceful stop after current cycle" % signum)


def main() -> int:
    global RUN
    if guard_no_orders():
        return 7
    ap = argparse.ArgumentParser()
    ap.add_argument("--cycle-seconds", type=int, default=60)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--no-executor", action="store_true")
    ap.add_argument("--no-collector", action="store_true")
    ap.add_argument("--root", default=None, help="override repo root (tests)")
    a = ap.parse_args()
    if a.root:
        global ROOT, FWD, HEARTBEAT, PREREG
        ROOT = pathlib.Path(a.root)
        FWD = ROOT / "data" / "forward"
        HEARTBEAT = FWD / "forward_service_heartbeat.json"
        PREREG = ROOT / "data" / "preregistration" / "prereg_v14.json"
    prereg = json.loads(PREREG.read_text())
    fwd_start = prereg["forward_start_utc"]
    log("2I-PERSIST forward service: mode=PAPER (V8), forward_start=%s, "
        "cycle=%ds" % (fwd_start, a.cycle_seconds))
    log("V8: forward_demo_trades locked at 0 (pass-set=0, no CONNECT MT5 "
        "word); CONNECT LIVE absent — no live path in this process at all.")
    signal.signal(signal.SIGTERM, _stop)
    signal.signal(signal.SIGINT, _stop)

    cycles, fails = 0, 0
    ctx_done = any((FWD / "context").glob("*.csv.gz")) if (FWD / "context").exists() else False
    RUN = True
    while RUN:
        t0 = time.time()
        rcs = {"collector": 0, "executor": 0}
        # one-time pre-forward warmup context fetch (never counted; V2/AD-017)
        if not ctx_done and not a.no_collector:
            cmd = [sys.executable, str(SCRIPT_ROOT / "scripts" / "v14_collector.py"),
                   "--once", "--context", "--resume"]
            if a.root:
                cmd += ["--root", str(a.root)]
            log("startup context fetch (600 pre-forward bars per TF)...")
            rcs["collector"] = subprocess.run(cmd).returncode
            ctx_done = rcs["collector"] == 0
        stages = []
        if not a.no_collector:
            stages.append("collector")
        if not a.no_executor:
            stages.append("executor")
        for which in PLAN_ORDER:
            if which not in stages or not RUN:
                continue
            rc = subprocess.run(build_cmd(which, pathlib.Path(a.root) if a.root else None)).returncode
            rcs[which] = rc
            if rc != 0:
                fails += 1
                log("%s cycle FAILED rc=%s (logged verbatim; continuing — "
                    "collector keeps collecting, executor recomputes next "
                    "cycle; no state drift possible: idempotent recompute)" %
                    (which, rc))
        cycles += 1
        write_heartbeat({"cycles": cycles, "consecutive_failures": fails,
                         "collector_rc": rcs["collector"],
                         "executor_rc": rcs["executor"],
                         "forward_start_utc": fwd_start,
                         "cycle_s": round(time.time() - t0, 1),
                         "degraded": fails > 10})
        if a.once:
            return 0
        time.sleep(max(1, a.cycle_seconds - (time.time() - t0)))
    log("forward service stopped gracefully (%d cycles, %d failed cycles)"
        % (cycles, fails))
    write_heartbeat({"cycles": cycles, "consecutive_failures": fails,
                     "stopped_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    return 0


if __name__ == "__main__":
    sys.exit(main())

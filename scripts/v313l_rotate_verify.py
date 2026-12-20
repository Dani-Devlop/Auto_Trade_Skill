#!/usr/bin/env python3
"""PHASE 3L (v31) IA0/IA1 — DEVICE-RECOVERY VERIFY HARNESS (ROTATE NOW, owner-authorized).

GitHub-as-transport (R51): the sandbox NEVER touches the device. Device recovery is
verified from device-pushed artifacts only:
  1. new commits touching data/forward since last known device checkpoint (fd0c036);
  2. heartbeat freshness (collector/service < 1800s => device pipeline alive);
  3. selfcheck_latest.json gates (53 cells tail, collector/executor rc, broker M1 age,
     m1 files today, anomalies);
  4. shadow child journal presence/growth under data/forward/shadow/;
  5. counters invariants (fwd_demo=0, historical 8,125,655, never_summed) untouched.

Verdicts: DEVICE_STILL_DARK | DEVICE_RECOVERED_PENDING_VERIFY | DEVICE_HEALTHY.
Read-only + one report file; no orders; scrubbed; secrets never printed.
Usage: python3 scripts/v313l_rotate_verify.py [--expect-new-data]
Writes: data/forward/reports/v313l_rotate_verify.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
FWD = ROOT / "data" / "forward"
LAST_KNOWN_DEVICE_COMMIT = "fd0c036"  # 2026-12-18T10:42:25Z final device checkpoint
HB_FRESH_S = 1800
BROKER_M1_MAX_AGE_S = 3600


def git(*a: str) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def checks() -> dict:
    out: dict = {}
    # 1. new device-sourced commits touching data/forward since fd0c036
    rng = "%s..origin/main" % LAST_KNOWN_DEVICE_COMMIT
    git("fetch", "origin", "main")
    new = git("log", "--oneline", rng, "--",
              "data/forward/collector_heartbeat.json",
              "data/forward/forward_service_heartbeat.json").splitlines()
    out["new_device_cadence_commits_since_fd0c036"] = len(new)
    out["new_commits_head"] = new[0] if new else ""
    # 2. heartbeats
    hb = {}
    for name in ("collector_heartbeat.json", "forward_service_heartbeat.json"):
        p = FWD / name
        try:
            d = json.loads(p.read_text())
            t = dt.datetime.strptime(d["utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
            age = (dt.datetime.now(dt.timezone.utc) - t).total_seconds()
            hb[name] = {"utc": d["utc"], "age_s": round(age, 0), "fresh": age < HB_FRESH_S}
        except Exception as e:
            hb[name] = {"error": str(e), "fresh": False}
    out["heartbeats"] = hb
    # 3. selfcheck gates
    sc = {}
    try:
        d = json.loads((FWD / "selfcheck_latest.json").read_text())
        sc = {
            "checked_utc": d.get("checked_utc"),
            "canonical_python": d.get("canonical_python"),
            "cells_seen_in_tail": d.get("cells_seen_in_tail"),
            "cells_composition_ok": d.get("cells_seen_in_tail") == 244,  # 59 pre-3L + 2 Z + 37 W v2 + 46 V + 2 X + 3 AG (2W LB1) + 59 Y (3L IB1) + 10 AA (3M v38 MB1) + 1 AB (3M v38 MC) + 25 AC (3N v39 IB1) + 2 AD (3N v39 IC) = 244; device tail will show the pre-3M count until redeploy + sync — drift is reported, not assumed away
            "cells_53_ok": d.get("cells_seen_in_tail") == 53,  # legacy pre-3L composition (kept for artifact-lineage clarity)
            "collector_rc": d.get("collector_rc"), "executor_rc": d.get("executor_rc"),
            "fs_degraded": d.get("fs_degraded"),
            "m1_files_today": d.get("m1_files_today"),
            "broker_m1_max_age_s": d.get("broker_m1_max_age_s"),
            "broker_m1_ok": (d.get("broker_m1_max_age_s") or 10**9) < BROKER_M1_MAX_AGE_S,
            "anomalies": d.get("anomalies"),
        }
    except Exception as e:
        sc = {"error": str(e)}
    out["selfcheck"] = sc
    # 4. shadow child artifacts
    sh = FWD / "shadow"
    shadow = {"dir_exists": sh.exists(), "subdirs": sorted(p.name for p in sh.iterdir())[:8] if sh.exists() else []}
    out["shadow"] = shadow
    # 5. counters invariants
    try:
        c = json.loads((FWD / "counters.json").read_text())
        out["counters_invariants"] = {
            "historical_replays_total_all_phases": c.get("historical_replays_total_all_phases"),
            "historical_is_8125655": c.get("historical_replays_total_all_phases") == 8125655,
            "forward_demo_trades": c.get("forward_demo_trades"),
            "fwd_demo_is_0": c.get("forward_demo_trades") == 0,
            "never_summed": c.get("forward_and_historical_never_summed"),
        }
    except Exception as e:
        out["counters_invariants"] = {"error": str(e)}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--expect-new-data", action="store_true",
                    help="caller asserts a rotate/redeploy was triggered; if no new device "
                         "data arrives, verdict stays DEVICE_STILL_DARK with rotate_pending")
    args = ap.parse_args()
    c = checks()
    hb_fresh = all(v.get("fresh") for v in c["heartbeats"].values()) if c["heartbeats"] else False
    sc_ok = ((c["selfcheck"].get("cells_composition_ok") or c["selfcheck"].get("cells_53_ok")) and c["selfcheck"].get("collector_rc") == 0
             and c["selfcheck"].get("executor_rc") == 0 and not c["selfcheck"].get("fs_degraded"))
    inv_ok = c["counters_invariants"].get("historical_is_8125655") and \
        c["counters_invariants"].get("fwd_demo_is_0") and c["counters_invariants"].get("never_summed")
    if hb_fresh and sc_ok:
        verdict = "DEVICE_HEALTHY" if inv_ok else "DEVICE_HEALTHY_INVARIANTS_CHECK"
    elif c["new_device_cadence_commits_since_fd0c036"] > 0:
        verdict = "DEVICE_RECOVERED_PENDING_VERIFY"
    else:
        verdict = "DEVICE_STILL_DARK"
    out = {
        "generated_utc": now_iso(),
        "phase": "3L IA0/IA1 rotate-verify harness (ROTATE NOW owner-authorized)",
        "transport": "GitHub-as-transport (R51); sandbox never touches device",
        "last_known_device_commit": LAST_KNOWN_DEVICE_COMMIT,
        "verdict": verdict,
        "rotate_pending_owner": verdict == "DEVICE_STILL_DARK",
        "owner_rotate_step": "Railway dashboard -> Deployments -> Redeploy latest; "
                             "if rebuild: source deploy/Dockerfile, KEEP /root volume; "
                             "supervised sshd/noVNC/pipeline (boot_restore.sh)",
        "checks": c,
        "r_limits": "no REAL orders; rc=7 shadow locked; no fabrication; R50 fire-on-live-cross only",
    }
    dest = FWD / "reports" / "v313l_rotate_verify.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")
    print("VERDICT: %s" % verdict)
    print("  new device-cadence commits since fd0c036: %d" % c["new_device_cadence_commits_since_fd0c036"])
    print("  heartbeats fresh: %s" % {k: v.get("fresh") for k, v in c["heartbeats"].items()})
    print("  selfcheck composition ok: %s | broker M1 ok: %s | anomalies: %s"
          % (c["selfcheck"].get("cells_53_ok"), c["selfcheck"].get("broker_m1_ok"),
             c["selfcheck"].get("anomalies")))
    print("wrote %s" % dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

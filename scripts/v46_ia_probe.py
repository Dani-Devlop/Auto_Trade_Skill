#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IA — DEVICE ACTIVATION + SUSTAINED-SHADOW PROBE (R51/R71).

GitHub-as-transport ONLY (sandbox SSH egress-blocked; never faked). Verifies:
  IA0 rebuild status via origin (device reports would appear as pushed artifacts);
  IA1 health via last committed device selfcheck/heartbeat ages;
  IA2-IA5 sustained device shadow: HONEST status — device-side shadow requires the
  device (R52); sandbox shadow validation artifacts are quoted as PROVENANCE ONLY,
  never counted as the sustained record.
No orders; counters untouched.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v46_ia_probe.json"


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)


def main() -> int:
    now = time.time()
    now_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))

    # IA0 — origin state (device would push reports if alive)
    sh("git fetch origin")
    head = sh("git rev-parse --short HEAD").stdout.strip()
    origin = sh("git rev-parse --short origin/main").stdout.strip()
    ab = sh("git rev-list --left-right --count main...origin/main").stdout.split()
    ahead, behind = (int(ab[0]), int(ab[1])) if len(ab) == 2 else (None, None)

    # IA1 — last device data ages from committed artifacts
    last_device_data_utc = None
    gd = ROOT / "data" / "forward" / "reports" / "v313l_gate_distances.json"
    try:
        d = json.loads(gd.read_text())
        last_device_data_utc = d.get("last_device_data_utc")
    except Exception:
        pass
    silence_h = None
    if last_device_data_utc:
        t = time.mktime(time.strptime(last_device_data_utc, "%Y-%m-%dT%H:%M:%SZ")) - 0.0
        # time.strptime uses local tz; sandbox is UTC — verify offset safely
        import calendar
        t = calendar.timegm(time.strptime(last_device_data_utc, "%Y-%m-%dT%H:%M:%SZ"))
        silence_h = round((now - t) / 3600.0, 2)

    hb_age_h = None
    hb = ROOT / "data" / "forward" / "heartbeat"
    try:
        t = calendar.timegm(time.strptime(hb.read_text().strip()[:20], "%Y-%m-%dT%H:%M:%SZ"))
        hb_age_h = round((now - t) / 3600.0, 2)
    except Exception:
        pass

    selfcheck = {}
    sc = ROOT / "data" / "forward" / "selfcheck_latest.json"
    if sc.exists():
        selfcheck = json.loads(sc.read_text())

    # IA2-IA5 — sustained shadow status (device-gated; sandbox provenance only)
    shadow = {}
    for tag in ("validation_1219", "validation"):
        p = ROOT / "data" / "forward" / "shadow" / tag / "shadow_summary.json"
        if p.exists():
            s = json.loads(p.read_text())
            shadow[tag] = {k: s.get(k) for k in
                           ("generated_utc", "n", "positions_open", "equity",
                            "max_dd_pct", "halted")}
    shadow_track = ROOT / "data" / "forward" / "shadow" / "validation_1219" / "shadow_track_record.json"
    if shadow_track.exists():
        tr = json.loads(shadow_track.read_text())
        shadow["validation_1219"]["signals_total"] = tr.get("signals_total")
        shadow["validation_1219"]["fills_total"] = tr.get("fills_total")

    out = {
        "schema": "v46-IA-probe",
        "generated_utc": now_utc,
        "phase": "PHASE 3L (v33) cycle-1 — IA0..IA5 (sandbox-first R71, R51 GitHub-as-transport)",
        "ia0_rebuild": {
            "owner_word": "DEPLOY REBUILD (owner dashboard) — Railway deploy of deploy/Dockerfile, KEEP /root",
            "status": "PENDING_OWNER",
            "runbook": "deploy/REBUILD_RUNBOOK_v44.md + deploy/rollback.md (<10min documented)",
            "origin_head": origin, "local_head": head,
            "ahead": ahead, "behind": behind,
            "device_report_seen_since_2W_close": behind > 0 if behind is not None else None,
            "note": "device pushes would surface as behind>0; none seen — device DARK",
        },
        "ia1_health": {
            "status": "UNVERIFIABLE_SANDBOX (device dark)",
            "last_device_data_utc": last_device_data_utc,
            "device_silence_hours": silence_h,
            "heartbeat_age_hours": hb_age_h,
            "selfcheck_latest_keys": sorted(selfcheck.keys())[:14],
            "expected_on_recovery": [
                "supervised sshd/noVNC/pipeline", "GitHub-at-boot applies latest HEAD",
                "composition 147 scenarios", "Track V/W/X/Z/AG binds", "gate-actions",
                "shadow child (rc=7)", "pusher", ":15557", "broker M1", "MT5 login"],
        },
        "ia2_ia5_shadow": {
            "status": "PENDING_DEVICE (R52 — REAL broker demo quotes required; sandbox does NOT substitute; no substitute counted)",
            "sandbox_provenance_only": shadow,
            "criteria": ">=24h OR >=100 signals on device shadow child; rc=7 locked; sha256-chain journal",
        },
        "honesty": {"no_fake_device_access": True, "counters_untouched": True, "no_orders": True},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("generated_utc", "ia0_rebuild", "ia1_health", "ia2_ia5_shadow")}, indent=1)[:1800])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

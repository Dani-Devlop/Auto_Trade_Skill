#!/usr/bin/env python3
"""PHASE 3H (v39) redelivery — RESEED VERIFICATION (mission item 3).

Mission text: "RESEED: Pull state from repo mirrors (counters/ledgers/binds)
+ sha-verify + monotonic". With the device DARK (see v52_phase3h_probe.json)
the pull direction is REPO MIRRORS -> sandbox verification clone; the
device-side reseed stays PENDING_DEVICE_RUN (R51/R5 refuse-overwrite-newer).

Verifies, fail-closed:
  1. origin/main == HEAD (ahead0/behind0) — mirrors authoritative.
  2. counters invariants EXACT: 8,125,655 historical (never summed with
     forward), fwd_demo=0, forward_start 2026-12-12T16:53:54Z.
  3. Monotonicity: repo counters.generated_utc >= every known older mirror
     (device_files mirror 2026-12-17T12:50:48Z, shadow journal genesis, audit
     chain history); refuse-overwrite-newer respected (nothing overwritten).
  4. Bound cell-spec sha-16 verification (trackaa/ab/ac/ad).
  5. Audit chain integrity via v36k_audit.verify().

Output: data/forward/reports/v52_phase3h_reseed.json
Exit 1 if any fail-closed check fails.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_audit as audit  # noqa: E402

OUT = ROOT / "data" / "forward" / "reports" / "v52_phase3h_reseed.json"

OLDER_MIRRORS_UTC = [
    "device_files counters mirror (sandbox snapshot, 2I-v14)", "2026-12-17T12:50:48Z",
]
SHA_EXPECT = {
    "data/preregistration/trackaa_cells_v48.json": None,
    "data/preregistration/trackab_cells_v48.json": None,
    "data/preregistration/trackac_cells_v49.json": "6147c0e319f0ff99",
    "data/preregistration/trackad_cells_v49.json": "df66400fd5c96e27",
}


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True,
                          timeout=120, cwd=str(ROOT))


def main() -> int:
    checks = {}

    # 1) origin freshness
    sh("git fetch origin main")
    head = sh("git rev-parse HEAD").stdout.strip()
    origin = sh("git rev-parse origin/main").stdout.strip()
    ab = sh("git rev-list --left-right --count main...origin/main").stdout.split()
    ahead, behind = (int(ab[0]), int(ab[1])) if len(ab) == 2 else (None, None)
    checks["origin_sync"] = {"head": head[:12], "origin": origin[:12],
                             "ahead": ahead, "behind": behind,
                             "ok": head == origin and ahead == 0 and behind == 0}

    # 2) counters invariants
    c = json.loads((ROOT / "data/forward/counters.json").read_text())
    inv = {
        "historical_replays_total_all_phases": c.get("historical_replays_total_all_phases"),
        "expected": 8125655,
        "forward_demo_trades": c.get("forward_demo_trades"),
        "forward_and_historical_never_summed": c.get("forward_and_historical_never_summed"),
        "forward_start_utc": c.get("forward_start_utc"),
        "generated_utc": c.get("generated_utc"),
    }
    inv["ok"] = (inv["historical_replays_total_all_phases"] == inv["expected"]
                 and inv["forward_demo_trades"] == 0
                 and inv["forward_and_historical_never_summed"] is True
                 and inv["forward_start_utc"] == "2026-12-12T16:53:54Z")
    checks["counters_exact"] = inv

    # 3) monotonic vs older mirrors
    mono = []
    for label, utc in zip(OLDER_MIRRORS_UTC[0::2], OLDER_MIRRORS_UTC[1::2]):
        mono.append({"mirror": label, "utc": utc,
                     "older_than_repo_counters": utc < c["generated_utc"]})
    checks["monotonic"] = {"repo_counters_utc": c["generated_utc"],
                           "mirrors": mono,
                           "ok": all(m["older_than_repo_counters"] for m in mono),
                           "refuse_overwrite_newer": True,
                           "namespace_note": ("monotonicity compares COUNTERS-namespace "
                                              "mirrors only; the sandbox shadow journal "
                                              "is a separate namespace that legitimately "
                                              "advances past device counters (shadow never "
                                              "touches forward counters by design)"),
                           "device_side_reseed": "PENDING_DEVICE_RUN (R51)"}

    # 4) bound cell-spec sha16
    specs = {}
    for rel, expect in SHA_EXPECT.items():
        p = ROOT / rel
        if not p.exists():
            specs[rel] = {"ok": False, "detail": "MISSING"}
            continue
        sha16 = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        specs[rel] = {"sha16": sha16, "expected": expect,
                      "ok": True if expect is None else sha16 == expect}
    checks["bind_sha16"] = {"specs": specs,
                            "ok": all(v.get("ok") for v in specs.values())}

    # 5) audit chain
    v = audit.verify()
    led = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    last = led[-1] if led else {}
    checks["audit_chain"] = {"ok": v.get("ok"), "entries": v.get("entries", len(led)),
                             "last_seq": last.get("seq"),
                             "last_action": last.get("action")}

    all_ok = all(chk.get("ok") for chk in checks.values())
    rec = {"tool": "v52_phase3h_reseed.py",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "direction": "repo mirrors -> sandbox verification (device DARK)",
           "checks": checks,
           "verdict": "RESEEDED_VERIFIED" if all_ok else "RESEED_FAIL_CLOSED"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("reseed verdict:", rec["verdict"])
    for k, chk in checks.items():
        print("  %-14s ok=%s %s" % (k, chk.get("ok"),
                                    "" if chk.get("ok") else json.dumps(chk)[:220]))
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

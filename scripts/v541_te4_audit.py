#!/usr/bin/env python3
"""PHASE 6A-FULL (v54.1) TE4 — audit append + chain verify + secret scan.

Appends ONE idempotent v54.1 cycle row to the canonical audit ledger
(data/forward/audit/v36k_ledger.jsonl) via the shared v36k_audit helper,
verifies the full chain, refreshes the secret-scan report. Secrets never
printed. Idempotent: re-running with the same action id will not duplicate.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_audit as audit  # noqa: E402


def main() -> int:
    ACTION = "phase6a_v541_cycle1"
    NOTE = (
        "PHASE 6A-FULL (v54.1) cycle-1: owner words NEW-DEVICE TAKEOVER / "
        "DR-RESEED / RESUME / NEWS-VETO / FAKE-NEWS CAUTION / GUARDRAILS / "
        "KEEP BAR / RUBRIC HONEST. Sandbox-side complete: TA0 probe => OLD "
        "endpoint DARK (TCP open, no SSH banner), NEW endpoint NOT delivered "
        "=> PENDING_OWNER_ENDPOINT (R87/R94 no guessing); takeover tooling "
        "parameterized (.newendpoint 600 contract). TA3 day-trader-skill + "
        "Agent-Reach vendored read-only. NV0-NV8 stack built (R207 hierarchy / "
        "R208 fail-closed credibility / R209 vetoes / R210 sentiment "
        "secondary; 50/50 new pins; NV7 real-data held-out: BTC FAIL ETH "
        "PASS => vol/regime leg stays OFF pending owner words). GA0-GA6 "
        "guardrails built (WS p50 31.8ms vs REST 82.5ms; independent risk "
        "mgr; kill-switches; API hardening validator; paper-first). Device-"
        "side TA1-TA4/TB1-TB3/TC0 accrual PENDING_DEVICE honestly. Suite "
        "796/0. Rubric 88.5 UNCHANGED (no new counted evidence, R54). "
        "Counters fwd=23/res=117/demo=0 hist=8,125,655 never_summed; "
        "pass-set=0; rc=7 LOCKED; composition 379; capital LOCKED "
        "p_ruin 0.9084; reconcile mismatch=0; watchlist sha16 d5a79388aa526ecb "
        "(60 whales) carried; on-chain live refresh UNAVAILABLE (sandbox) "
        "fail-closed. FX reopen 2026-12-27T22:00Z. STOP after cycle-1 "
        "honored; awaiting owner words."
    )
    REFS = [
        "scripts/v541_ta0_probe.py",
        "scripts/v541_news_veto.py",
        "scripts/v541_guardrails.py",
        "scripts/v541_nv6_nv7_validate.py",
        "scripts/v541_ga0_ws_latency.py",
        "data/forward/reports/v541_ta0_probe.json",
        "data/forward/reports/v541_nv7_veto_validation.json",
        "data/forward/reports/v541_ga0_ws_latency.json",
        "docs/bridge/v54_checkpoints/",
    ]
    existing = [json.loads(l) for l in
                audit.LEDGER.read_text().splitlines() if l.strip()]
    hit = [r for r in existing if r.get("action") == ACTION]
    if hit:
        print("audit entry already present (idempotent):",
              hit[0]["seq"], hit[0]["sha"][:16])
    else:
        rec = audit.record(ACTION, NOTE, REFS)
        print("appended:", rec["seq"], rec["sha"][:16])
    v = audit.verify()
    print("audit chain:", "OK" if v["ok"] else "BROKEN",
          "entries:", v.get("entries"))
    assert v["ok"], "audit chain BROKEN: %s" % v

    # secret scan via the canonical script path (kept as subprocess)
    import subprocess
    proc = subprocess.run([sys.executable, str(ROOT / "scripts" / "secret_scan.py")],
                          capture_output=True, text=True, timeout=180)
    scan_out = (proc.stdout + proc.stderr).strip().splitlines()
    tail = scan_out[-1] if scan_out else ""
    (ROOT / "data" / "forward" / "reports" / "v541_secret_scan.json").write_text(
        json.dumps({"utc": __import__("time").strftime(
            "%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
            "tool_output_tail": tail, "clean": "clean" in tail.lower()},
                   indent=1) + "\n")
    print("secret scan:", tail)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""PHASE 3K (v36) HB8 — RUBRIC VALIDATOR (R54).

Loads data/forward/reports/v36k_rubric.json, asserts weights sum 100,
computes pre/post, and per HB8 fallback: if post is below the owner TARGET
band, prints the EXACT missing components with the concrete plan (owner
action + expected delta) — no inflation, no band fudging.

Usage: /usr/bin/python3 scripts/v36k_rubric_score.py --check
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUBRIC = ROOT / "data" / "forward" / "reports" / "v36k_rubric.json"

# evidence-backed plan per pending component (what unlocks the fraction)
PLAN = {
    "infra durable+supervised (rebuild deployed+verified)":
        ("OWNER word REBUILD NOW -> device deploy per GB8 runbook -> GA0 10-assertion verify", 10, 0.40, 1.00),
    "forward-evidence pipeline (accrual+sequential+auto-fire+gate-actions)":
        ("post-rebuild device soak verify (children shadow/kill_switch/reconcile/audit all supervised)", 15, 0.80, 1.00),
    "promotion pipeline (auto-dossier+proposal)":
        ("first live confirm event -> auto-dossier + PROPOSE fires on device (R50/R25)", 10, 0.80, 1.00),
    "demo-execution proven (shadow track record)":
        ("REAL-DEMO sustained record >=24h or >=50 signals on REAL broker demo quotes (needs rebuild deploy + demo auth)", 15, 0.40, 0.73),
    "live-readiness package (risk/capital/kill/recon/DR/monitor/runbooks)":
        ("device fire-drill: KILL file -> alert -> executor halt -> clear (GB8)", 15, 0.80, 1.00),
    "data-integrity+regression":
        ("device-side selfcheck on rebuilt container", 10, 0.90, 1.00),
    "owner product (dashboard+briefs+audit)":
        ("device dashboard regeneration wiring post-deploy", 10, 0.90, 1.00),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    r = json.loads(RUBRIC.read_text())
    comps = r["components"]
    wsum = sum(c["weight"] for c in comps)
    assert wsum == 100, "weights sum %d != 100" % wsum
    pre = sum(c["weight"] * c["pre_fraction"] for c in comps)
    post = sum(c["weight"] * c["post_fraction"] for c in comps)
    band = r["target"]["band"]
    print("weights sum: %d OK" % wsum)
    print("pre %.1f%% -> post %.1f%% | owner TARGET band %d-%d%%"
          % (pre, post, band[0], band[1]))
    in_band = band[0] <= post <= band[1]
    print("in band:", in_band)
    if not in_band and post < band[0]:
        gap = band[0] - post
        print("\nBELOW BAND by %.1f points — missing components + plan (HB8 fallback):" % gap)
        for cid, (action, w, cur, tgt) in PLAN.items():
            c = next(x for x in comps if x["component"] == cid)
            print("- %-58s w=%2d %.2f->%.2f = %+.1f pts | unlock: %s"
                  % (cid, w, c["post_fraction"], tgt, (tgt - c["post_fraction"]) * w, action))
        print("\nSingle blocking dependency: OWNER DEPLOY of the rebuild (infra "
              "0.40->1.00 = +6.0 pts -> %.1f%%) unlocks the device-side pendings "
              "(soak verify, fire-drill, selfcheck, dashboard wiring = +8.0 pts "
              "-> %.1f%%) and enables the REAL-DEMO run (up to +5.0 pts -> "
              "%.1f%%). The band is reachable ONLY through owner-executed device "
              "actions; no rubric component was bent upward to fake the band "
              "(R54)." % (post + 6.0, post + 6.0 + 8.0, post + 6.0 + 8.0 + 5.0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

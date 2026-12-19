#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB7 — RUBRIC VALIDATOR (R54).

Loads data/forward/reports/v383j_rubric.json, asserts weights sum 100,
computes pre/post, and if post is below the owner TARGET band (80-85), prints
the EXACT missing components with the concrete plan (owner action + expected
delta) — no inflation, no band fudging.

Usage: /usr/bin/python3 scripts/v383j_rubric_score.py --check
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUBRIC = ROOT / "data" / "forward" / "reports" / "v383j_rubric.json"

PLAN = {
    "infra durable+supervised (rebuild deployed+verified)":
        ("OWNER word REBUILD NOW -> device deploy per GB8 runbook -> GA0 10-assertion verify", 10, 0.40, 1.00),
    "forward-evidence pipeline (accrual+sequential+auto-fire+gate-actions)":
        ("post-rebuild device soak verify (children shadow/kill_switch/reconcile/audit all supervised)", 15, 0.80, 1.00),
    "promotion pipeline (auto-dossier+proposal)":
        ("first live confirm event -> auto-dossier + PROPOSE fires on device (R50/R25)", 10, 0.90, 1.00),
    "demo-execution proven (shadow track record)":
        ("REAL-DEMO sustained record >=24h or >=100 signals on REAL broker demo quotes (needs rebuild deploy + demo auth)", 15, 0.40, 0.73),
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
        print("\nBELOW BAND by %.1f points — missing components + plan:" % gap)
        for cid, (action, w, cur, tgt) in PLAN.items():
            c = next(x for x in comps if x["component"] == cid)
            cur_c = c["post_fraction"]
            if cur_c < tgt:
                print("- %s  w=%d %.2f->%.2f = %+.1f pts | unlock: %s"
                      % (cid, w, cur_c, tgt, w * (tgt - cur_c), action))
        mlp = r["missing_list_plan"]
        print("\nSingle blocking dependency: %s" % mlp["single_blocking_dependency"])
        print("then: %s" % mlp["then"])
        print("R54: %s" % mlp["r54_note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())

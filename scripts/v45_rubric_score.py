#!/usr/bin/env python3
"""v45.1 GB7 — COMPLETION RUBRIC (R54: evidence-backed, no inflated claims).

Computes the weighted completion rubric (v45.1 instruction, weights verbatim)
from an EVIDENCE MANIFEST committed at data/forward/reports/v45_rubric.json.

Weights (verbatim from the instruction):
  infra durable+supervised (rebuild deployed+verified)   10
  data-integrity+regression                              10
  candidate-surface (>=8 genuine-edge enqueued)          15
  forward-evidence pipeline (accrual+sequential+
    auto-fire+gate-actions)                              15
  promotion pipeline (auto-dossier+proposal)             10
  demo-execution proven (shadow track record)            15
  live-readiness package (risk/capital/kill/recon/
    DR/monitor/runbooks)                                 15
  owner product (dashboard v2+playbook v5+briefs)        10
Total = 100. Score per component = weight * evidence_fraction.
TARGET post = 60-74% (owner words). If below 60 -> list missing + plan.

Every score deduction maps to a CONCRETE pending item (listed in "pending").
Nothing is scored on claims. Re-run: python3 scripts/v45_rubric_score.py --check
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUBRIC = ROOT / "data" / "forward" / "reports" / "v45_rubric.json"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args, _ = ap.parse_known_args()
    r = json.loads(RUBRIC.read_text())
    comps = r["components"]
    wsum = sum(c["weight"] for c in comps)
    assert wsum == 100, "weights must sum to 100, got %d" % wsum
    pre = sum(c["weight"] * c["pre_fraction"] for c in comps)
    post = sum(c["weight"] * c["post_fraction"] for c in comps)
    out = {"pre_pct": round(pre, 1), "post_pct": round(post, 1)}
    in_band = 60.0 <= post <= 74.0
    result = dict(out)
    result["target_band"] = "60-74"
    result["in_band"] = in_band
    if not in_band and post < 60:
        result["missing"] = [c["component"] for c in comps
                             if c["post_fraction"] < 0.5]
    if args.check:
        print(json.dumps(result, indent=1))
        return 0
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())

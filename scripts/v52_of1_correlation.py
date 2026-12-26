#!/usr/bin/env python3
"""PHASE 5A (v52) OF1 — LEDGERS + CORRELATION + CLUSTER DIAGNOSTICS (honest-defer).

Precedent (v53.2 3M IC5 + v54 ZF1): with structurally thin ledgers any
correlation matrix would be FABRICATED; unlock requires >=20 OVERLAP DAYS of
FULL ledgers. This diagnostic measures the overlap-days counter mechanically
and DEFERS the matrix if the bar is not met (honest-defer, no fabrication).

Universe: data/forward/trades/*.npz (col0 entry-ts UTC epoch, col7 net R).
Daily-R aggregation: R summed per UTC calendar day per cell (sparse by design).
Output: data/battery/v52_of1_correlation.json
"""
import glob
import json
import pathlib
import time
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "battery" / "v52_of1_correlation.json"
UNLOCK_OVERLAP_DAYS = 20


def main():
    files = sorted(glob.glob(str(ROOT / "data" / "forward" / "trades" / "*.npz")))
    daily = {}
    rows_total = 0
    for f in files:
        z = np.load(f)
        t = z["trades"]
        name = pathlib.Path(f).stem
        d = defaultdict(float)
        for row in t:
            day = int(row[0] // 86400)
            d[day] += float(row[7])
        daily[name] = dict(d)
        rows_total += int(len(t))
    names = sorted(daily)
    # pairwise overlap days (both cells have a trade that UTC day)
    max_overlap = 0
    best_pair = None
    overlaps = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = daily[names[i]], daily[names[j]]
            ov = len(set(a) & set(b))
            overlaps.append((names[i], names[j], ov))
            if ov > max_overlap:
                max_overlap, best_pair = ov, (names[i], names[j])
    defer = max_overlap < UNLOCK_OVERLAP_DAYS
    out = {
        "schema": "v52-of1-correlation",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "universe": {"cells": len(names), "rows_total": rows_total},
        "overlap_days": {"max_pair": max_overlap, "best_pair": best_pair,
                         "unlock_bar": UNLOCK_OVERLAP_DAYS,
                         "pairs_meeting_bar": len([o for o in overlaps if o[2] >= UNLOCK_OVERLAP_DAYS])},
        "verdict": "DEFER (honest): correlation/HRP/BL matrix would be fabricated "
                   "on thin overlap; matrix computed ONLY when >=20 overlap days "
                   "of FULL ledgers exist" if defer else
                   "BAR MET — matrix computable next cycle",
        "matrix_computed": False,
        "hrp_bl": "DEFERRED (same bar; unlock diagnostics continue accruing)",
        "per_cell_active_days": {n: len(v) for n, v in sorted(daily.items())},
        "precedent": "v53.2 3M IC5 (15 ledgers rho 0.0 zero-overlap fabrication guard)",
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("universe", "overlap_days", "verdict")}, indent=1))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA1 — TRACK V SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackv_cells_v33.json from the 3M IA1 mining run
(data/battery/v33_ia1_mine.json): cells = prereg enumeration order filtered to
BH-FDR survivors, ids TRACKV-001..N. Deterministic; exits non-zero on drift.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v33_ia1_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v33_mining_prereg_ia1.json"
OUT = ROOT / "data" / "preregistration" / "trackv_cells_v33.json"

mine = json.loads(MINE.read_text())
pr = json.loads(PREREG.read_text())
surv = set(mine["survivors"])
res_by_id = {r["id"]: r for r in mine["results"]}

cells, i = [], 0
for sid in pr["bases_registry"]:
    for fam in pr["families_fixed_order"]:
        for k in fam["ks"]:
            vid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
            if vid not in surv:
                continue
            i += 1
            r = res_by_id[vid]
            cells.append({
                "id": "TRACKV-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert len(cells) == len(surv), "survivor/cell count mismatch"

spec = {
    "schema": "trackv_cells_v1",
    "phase": "3M (v33) 3M_IA1",
    "generated_utc": "2026-12-19T18:10:00Z",
    "source_results": "data/battery/v33_ia1_mine.json",
    "prereg": "docs/preregistration/v33_mining_prereg_ia1.json (commits 0dfb34f + 2c0e080, N=606)",
    "n_declared": 606,
    "n_survivors": len(cells),
    "ord_rule": "mining enumeration order (bases prereg order x 38 families fixed order x ks), filtered to BH-FDR survivors - fully mechanical, no selection",
    "conventions": "C1 completed-bar filters via v33_conventions.fam_cond (single source of truth shared miner/executor); C2 bias-at-entry rows for bias-d1 base V10-005713",
    "caveats": [
        "2024-25 historical metals-bull regime concentration disclosed (carried)",
        "filters inherit base edge (shuffle leg weak at high keep rates - disclosed, carried)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all 46 computable on device (own h1/h4/d1 + XAU/XAG h1 completed-bar stores only)",
        "corrected conventions match device forward reality (live stores hold completed bars)",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

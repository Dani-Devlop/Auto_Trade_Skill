#!/usr/bin/env python3
"""PHASE 3M (v33) 3M_IA0 — TRACK W SPEC v2 GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackw_cells_v313l_v2.json from the remediation run
(data/battery/v33_ia0_remediation_mine.json): cells = prereg enumeration order
(bases x families x ks) filtered to BH-FDR survivors v2. Cell ids re-numbered
TRACKW-001..N in that order (same rule as v1). Removed/added lists carried
verbatim for the audit trail. Deterministic; exits non-zero on any inconsistency.
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v33_ia0_remediation_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v33_remediation_prereg_ia0.json"
PREREG_3L = ROOT / "data" / "preregistration" / "v313l_mining_prereg_ie3.json"
V1 = ROOT / "data" / "preregistration" / "trackw_cells_v313l.json"
OUT = ROOT / "data" / "preregistration" / "trackw_cells_v313l_v2.json"

mine = json.loads(MINE.read_text())
pr3l = json.loads(PREREG_3L.read_text())
v1 = json.loads(V1.read_text())
surv = set(mine["survivors_v2"])
res_by_id = {r["id"]: r for r in mine["results"]}

cells, i = [], 0
for sid in pr3l["bases_registry"]:
    for fam in pr3l["families_fixed_order"]:
        for k in fam["ks"]:
            vid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
            if vid not in surv:
                continue
            i += 1
            r = res_by_id[vid]
            cells.append({
                "id": "TRACKW-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert len(cells) == len(surv), "survivor/cell count mismatch"
# every v1 cell removed/added accounted for mechanically
v1_mine_ids = {c["mine_id"] for c in v1["cells"]}
v2_mine_ids = {c["mine_id"] for c in cells}
assert v1_mine_ids - v2_mine_ids == set(mine["removed_v1_to_v2"])
assert v2_mine_ids - v1_mine_ids == set(mine["added_v1_to_v2"])

spec = {
    "schema": "trackw_cells_v2",
    "phase": "3M (v33) 3M_IA0 remediation",
    "generated_utc": "2026-12-19T17:40:00Z",
    "source_results": "data/battery/v33_ia0_remediation_mine.json",
    "prereg": "docs/preregistration/v33_remediation_prereg_ia0.json (commit 1a448c0, BEFORE run)",
    "supersedes": "data/preregistration/trackw_cells_v313l.json (sha16 87a87c234cafba77, 3L 4d65ba5)",
    "n_declared": 228,
    "n_survivors": len(cells),
    "ord_rule": "mining enumeration order (bases prereg order x families fixed order x ks), filtered to BH-FDR survivors v2 under the corrected completed-bar conventions - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index (prereg 1a448c0); C2 bias-at-entry base rows for bias-d1 base V10-005713; GP/SE/DW verbatim-safe unchanged",
    "removed_v1_to_v2": sorted(v1_mine_ids - v2_mine_ids),
    "added_v1_to_v2": sorted(v2_mine_ids - v1_mine_ids),
    "caveats": [
        "2024-25 historical metals-bull regime concentration disclosed (carried)",
        "filters inherit base edge (shuffle leg weak at high keep rates - disclosed, carried)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells computable on device (own h1/h4/d1 + XAU/XAG h1 features only)",
        "corrected conventions match device forward reality (live stores hold completed bars)",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

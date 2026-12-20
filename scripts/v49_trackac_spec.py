#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IB3 TRACK AC SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackac_cells_v49.json from the 3N v39 IB1 mining run
(data/battery/v49_nib1_mine.json): cells = prereg enumeration order (bases x families
x ks) filtered to BH-FDR survivors. Cell ids re-numbered TRACKAC-001..N in that
order (same rule as Track V/W/X/AG/Y/AA). Deterministic; exits non-zero on any
inconsistency.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v49_nib1_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v49_mining_prereg_nib1.json"
OUT = ROOT / "data" / "preregistration" / "trackac_cells_v49.json"

mine = json.loads(MINE.read_text())
prereg = json.loads(PREREG.read_text())
surv = set(mine["survivors"])
res_by_id = {r["id"]: r for r in mine["results"]}

cells, i = [], 0
for sid in prereg["bases_registry"]:
    for fam in prereg["families_fixed_order"]:
        for k in fam["ks"]:
            vid = "F%s%s-V10-%s" % (fam["tag"], k if k != "" else "x", sid)
            if vid not in surv:
                continue
            i += 1
            r = res_by_id[vid]
            cells.append({
                "id": "TRACKAC-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert len(cells) == len(surv) == 25, "survivor/cell count mismatch: %d/%d" % (len(cells), len(surv))
assert len({c["mine_id"] for c in cells}) == 25

spec = {
    "schema": "trackac_cells_v49",
    "phase": "PHASE 3N (v39) cycle-1 — 3N_IB3 ENQUEUE (owner word MASSIVE MINING 500+ candidates; target >=10 => 25 enqueued, EXCEEDED)",
    "generated_utc": "2026-12-20T12:20:00Z",
    "source_results": "data/battery/v49_nib1_mine.json",
    "prereg": "docs/preregistration/v49_mining_prereg_nib1.json (commit e596c71, BEFORE run)",
    "n_declared": 576,
    "n_survivors": len(cells),
    "ord_rule": "mining enumeration order (bases prereg order x families fixed order x ks), filtered to BH-FDR survivors under the corrected completed-bar conventions - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index (v33_conventions.fidx/fidx_bisect frozen helpers); C2 bias-at-entry base rows for bias-d1 base V10-005713 (self-parity asserted in miner); predicates = v49_families.fam_cond SHARED with executor",
    "computability": "all 13 survivor families (UG ribbon / UH close-count / UO d1-e21-level / UA stoch / UB CCI / UE h4-adx-slope / UK return-percentile / UD position-slope / UP h4-momentum / UQ adx-vs-mean / UN color-streak / UU h4-efficiency / UW h4-ribbon) use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/ema/adx/rsi/stoch/cci subsets — ALL device-computable from bridge M1 aggregates (R45); metals volume absent => no volume predicate in the grid",
    "caveats": [
        "2024-25 historical metals-regime concentration disclosed (carried from Track V/W/Y/AA caveats)",
        "filters inherit base edge (base PFs 1.45/5.00/4.46/2.36/7.43; base concentration V10-017850 9/25 mirrors base PF 5.0 - disclosed)",
        "high-keep-rate families disclosed: UH close-count and UO d1-e21-level are persistence/level filters (keep rates disclosed per cell in mine artifact)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells UNBOUND (lesson-26): FWD_START None => trades=[] until first post-patch cycle observed verbatim",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

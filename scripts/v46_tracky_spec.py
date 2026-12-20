#!/usr/bin/env python3
"""PHASE 3L (v33) 3L_IB3 — TRACK Y SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/tracky_cells_v46.json from the 3L IB1 mining run
(data/battery/v46_ib1_mine.json): cells = prereg enumeration order (bases x families
x ks) filtered to BH-FDR survivors. Cell ids re-numbered TRACKY-001..N in that order
(same rule as Track V/W/X/AG). Deterministic; exits non-zero on any inconsistency.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v46_ib1_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v46_mining_prereg_ib1.json"
OUT = ROOT / "data" / "preregistration" / "tracky_cells_v46.json"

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
                "id": "TRACKY-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert len(cells) == len(surv) == 59, "survivor/cell count mismatch: %d/%d" % (len(cells), len(surv))
assert len({c["mine_id"] for c in cells}) == 59

spec = {
    "schema": "tracky_cells_v46",
    "phase": "PHASE 3L (v33) cycle-1 — 3L_IB3 ENQUEUE (owner word MASSIVE MINING 500+)",
    "generated_utc": "2026-12-20T09:26:00Z",
    "source_results": "data/battery/v46_ib1_mine.json",
    "prereg": "docs/preregistration/v46_mining_prereg_ib1.json (commit a77aa9b, BEFORE run)",
    "n_declared": 612,
    "n_survivors": len(cells),
    "ord_rule": "mining enumeration order (bases prereg order x families fixed order x ks), filtered to BH-FDR survivors under the corrected completed-bar conventions - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index (v33_conventions.fidx/fidx_bisect frozen helpers); C2 bias-at-entry base rows for bias-d1 base V10-005713 (self-parity asserted in miner); predicates = v46_families.fam_cond SHARED with executor",
    "computability": "all 35 survivor families use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/rsi14/adx14/ema/bollinger/macd subsets — ALL device-computable from bridge M1 aggregates (R45); metals volume absent => no volume predicate in the grid",
    "caveats": [
        "2024-25 historical metals-regime concentration disclosed (carried from Track V/W caveats)",
        "filters inherit base edge (shuffle leg weak at high keep rates - disclosed, carried)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells UNBOUND (lesson-26): FWD_START None => trades=[] until first post-patch cycle observed verbatim",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

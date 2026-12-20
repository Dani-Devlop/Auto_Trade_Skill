#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MB3 TRACK AA SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackaa_cells_v48.json from the 3M v38 MB1 mining run
(data/battery/v48_mb1_mine.json): cells = prereg enumeration order (bases x families
x ks) filtered to BH-FDR survivors. Cell ids re-numbered TRACKAA-001..N in that
order (same rule as Track V/W/X/AG/Y). Deterministic; exits non-zero on any
inconsistency.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v48_mb1_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v48_mining_prereg_mb1.json"
OUT = ROOT / "data" / "preregistration" / "trackaa_cells_v48.json"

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
                "id": "TRACKAA-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert len(cells) == len(surv) == 10, "survivor/cell count mismatch: %d/%d" % (len(cells), len(surv))
assert len({c["mine_id"] for c in cells}) == 10

spec = {
    "schema": "trackaa_cells_v48",
    "phase": "PHASE 3M (v38) cycle-1 — 3M_MB3 ENQUEUE (owner word MASSIVE MINING 500+ candidates)",
    "generated_utc": "2026-12-20T11:10:00Z",
    "source_results": "data/battery/v48_mb1_mine.json",
    "prereg": "docs/preregistration/v48_mining_prereg_mb1.json (commit ed155ff, BEFORE run)",
    "n_declared": 576,
    "n_survivors": len(cells),
    "ord_rule": "mining enumeration order (bases prereg order x families fixed order x ks), filtered to BH-FDR survivors under the corrected completed-bar conventions - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index (v33_conventions.fidx/fidx_bisect frozen helpers); C2 bias-at-entry base rows for bias-d1 base V10-005713 (self-parity asserted in miner); predicates = v48_families.fam_cond SHARED with executor",
    "computability": "all 6 survivor families (TB e50-slope / TE bollinger %B / TH d1 atr-slope / TK 5-bar wick asymmetry / TU h1 14-bar range position / TO d1 3-day momentum) use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/ema subsets — ALL device-computable from bridge M1 aggregates (R45); metals volume absent => no volume predicate in the grid",
    "caveats": [
        "2024-25 historical metals-regime concentration disclosed (carried from Track V/W/Y caveats)",
        "filters inherit base edge (base PFs 1.45/5.00/4.46; shuffle leg weak at high keep rates - disclosed, carried)",
        "high-keep-rate cells disclosed: TOup 218/301=72pct, TEin_up 85/121=70pct, TUhi 66/121=55pct",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells UNBOUND (lesson-26): FWD_START None => trades=[] until first post-patch cycle observed verbatim",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

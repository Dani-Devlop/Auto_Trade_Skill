#!/usr/bin/env python3
"""v47.1 UG1 — TRACK AJ SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackaj_cells_v471.json from the v47.1 J-series mining
run (data/battery/v471_j1_mine.json): cells = prereg enumeration order (bases x
families x ks) filtered to BH-FDR survivors. Cell ids re-numbered TRACKAJ-001..N
in that order (same rule as Track V/W/X/AG/Y/AA/AC). Deterministic; exits
non-zero on any inconsistency. UNBOUND (lesson-26): cells are staged, never
retroactive; per-cell n>=30 verdict gate + FULL B6 + C3 PBO-aware + R14 rider
UNCHANGED at live cross; staging != promotion (R25).
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINE = ROOT / "data" / "battery" / "v471_j1_mine.json"
PREREG = ROOT / "docs" / "preregistration" / "v471_mining_prereg_j1.json"
OUT = ROOT / "data" / "preregistration" / "trackaj_cells_v471.json"

mine = json.loads(MINE.read_text())
prereg = json.loads(PREREG.read_text())
assert mine["n_declared"] == prereg["n_declared"] == 1024, "N drift"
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
                "id": "TRACKAJ-%03d" % i,
                "mine_id": vid,
                "base_sid": sid,
                "tag": fam["tag"],
                "k": k if k != "" else "",
                "filt_oos": r["legs"]["filt_oos"],
                "p_t": r["legs"]["p_t"],
            })
assert i == len(surv) == 9, "survivor count drift: %d" % i

out = {
    "schema": "trackaj_cells_v471",
    "phase": "PHASE 3U-FULL (v47.1) UG1 ENQUEUE (owner word RESEARCH EXPANSION N=1000+; target >=10 => 9 enqueued, BELOW target 10 — disclosed verbatim)",
    "generated_utc": mine["generated_utc"],
    "source_results": "data/battery/v471_j1_mine.json",
    "prereg": "docs/preregistration/v471_mining_prereg_j1.json (commit e70649a, BEFORE run, sha16 ca2a6bff4eb5a59b)",
    "n_declared": 1024,
    "n_survivors": 9,
    "ord_rule": "mining enumeration order (bases prereg order x families fixed order x ks), filtered to BH-FDR survivors under the corrected completed-bar conventions - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index (v33_conventions.fidx/fidx_bisect frozen helpers); C2 bias-at-entry base rows for bias-d1 bases; predicates = v471_families.fam_cond SHARED with executor",
    "computability": "all 9 survivor families (JA body dominance / JB close-location / JC return z-score / JD realized-vol ratio / JE e200 ATR-distance / JJ RSI persistence) use own h1/h4/d1 OHLC + XAU/XAG h1/d1 OHLC + atr/ema/rsi/bollinger/macd subsets - ALL device-computable from bridge M1 aggregates (R45); no volume predicate anywhere in the J grid",
    "caveats": [
        "2024-25 historical regime concentration disclosed (carried from v49 nib1 precedent); XAUUSD/XAGUSD/CHFJPY only (historical corpus scope)",
        "base rows are OOS rows of the base cells (is_oos flag), NOT fresh out-of-sample - filter mining on base OOS rows, disclosed",
        "metals/FX volume absent => no volume families in the grid (honest scope)",
        "UNBOUND (lesson-26): no forward_start bind this cycle; bind is a SEPARATE later commit after device deploy verification",
    ],
    "spec_sha16_asserted_at_executor_load": True,
    "cells": cells,
}
OUT.write_text(json.dumps(out, indent=1) + "\n")
print("WROTE", OUT)
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
print("cells:", [c["id"] for c in cells])

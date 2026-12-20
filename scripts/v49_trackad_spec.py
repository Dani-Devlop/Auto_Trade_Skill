#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — 3N_IC2 TRACK AD SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackad_cells_v49.json from the 3N v39 IC regime run
(data/battery/v49_nc_regime.json): cells = prereg enumeration order (bases x states
x modes x F) filtered to BH-FDR survivors. Cell ids re-numbered TRACKAD-001..N in
that order (same rule as Track V/W/X/AG/Y/AA/AB/AC). Deterministic; exits non-zero
on any inconsistency.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUN = ROOT / "data" / "battery" / "v49_nc_regime.json"
PREREG = ROOT / "docs" / "preregistration" / "v49_regime_prereg_nc.json"
OUT = ROOT / "data" / "preregistration" / "trackad_cells_v49.json"

run = json.loads(RUN.read_text())
prereg = json.loads(PREREG.read_text())
surv = set(run["survivors"])
res_by_id = {r["id"]: r for r in run["results"]}

cells, i = [], 0
for v in prereg["variants_fixed_order"]:
    vid = "RD1%s_%s_F%d-V10-%s" % (v["state"], v["mode"], v["F"], v["sid"])
    if vid not in surv:
        continue
    i += 1
    r = res_by_id[vid]
    cells.append({
        "id": "TRACKAD-%03d" % i,
        "mine_id": vid,
        "base_sid": v["sid"],
        "state": v["state"],
        "mode": v["mode"],
        "F": v["F"],
        "filt_oos": r["legs"]["filt_oos"],
        "p_t": r["legs"]["p_t"],
    })
assert len(cells) == len(surv) == 2, "survivor/cell count mismatch: %d/%d" % (len(cells), len(surv))
assert len({c["mine_id"] for c in cells}) == 2

spec = {
    "schema": "trackad_cells_v49",
    "phase": "PHASE 3N (v39) cycle-1 — 3N_IC2 ENQUEUE (owner word DEEP REGIME RESEARCH; target 2-3 => 2 enqueued, TARGET MET)",
    "generated_utc": "2026-12-20T12:30:00Z",
    "source_results": "data/battery/v49_nc_regime.json",
    "prereg": "docs/preregistration/v49_regime_prereg_nc.json (commit 6567a11, BEFORE run)",
    "n_declared": 48,
    "n_survivors": len(cells),
    "ord_rule": "regime-run enumeration order (bases x states x modes x F), filtered to BH-FDR survivors - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index; deterministic rolling ADX14 pctile(300) states (state/age cached per series, identical values every call); predicates = v49_regime_nc.state_age_cache + keep SHARED with executor",
    "computability": "deterministic states from own h1 adx14 ONLY - ALL device-computable from bridge M1 aggregates (R45); UNLIKE 3M IA2/3L IC2 frozen GMM/HMM classes (their survivors were RESEARCH-ONLY because model params were not committed - this class has NO model params); DIFFERENT state variable vs 3M MC ATR-pctile (trend-strength vs volatility, disclosed)",
    "caveats": [
        "2024-25 historical metals-regime concentration disclosed (carried from Track V/W/Y/AA/AC caveats)",
        "filters inherit base edge (disclosed per-cell in the run artifact)",
        "IC2 target 2-3 regime-aware enqueued: 2 enqueued = TARGET MET (no shortfall this cycle)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells UNBOUND (lesson-26): FWD_START None => trades=[] until first post-patch cycle observed verbatim",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

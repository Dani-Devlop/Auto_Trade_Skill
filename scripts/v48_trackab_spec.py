#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — 3M_MC2 TRACK AB SPEC GENERATOR (mechanical, NO selection).

Builds data/preregistration/trackab_cells_v48.json from the 3M v38 MC regime run
(data/battery/v48_mc_regime.json): cells = prereg enumeration order (bases x states
x modes x F) filtered to BH-FDR survivors. Cell ids re-numbered TRACKAB-001..N in
that order (same rule as Track V/W/X/AG/Y/AA). Deterministic; exits non-zero on any
inconsistency.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
RUN = ROOT / "data" / "battery" / "v48_mc_regime.json"
PREREG = ROOT / "docs" / "preregistration" / "v48_regime_prereg_mc.json"
OUT = ROOT / "data" / "preregistration" / "trackab_cells_v48.json"

run = json.loads(RUN.read_text())
prereg = json.loads(PREREG.read_text())
surv = set(run["survivors"])
res_by_id = {r["id"]: r for r in run["results"]}

cells, i = [], 0
for v in prereg["variants_fixed_order"]:
    vid = "RV3%s_%s_F%d-V10-%s" % (v["state"], v["mode"], v["F"], v["sid"])
    if vid not in surv:
        continue
    i += 1
    r = res_by_id[vid]
    cells.append({
        "id": "TRACKAB-%03d" % i,
        "mine_id": vid,
        "base_sid": v["sid"],
        "state": v["state"],
        "mode": v["mode"],
        "F": v["F"],
        "filt_oos": r["legs"]["filt_oos"],
        "p_t": r["legs"]["p_t"],
    })
assert len(cells) == len(surv) == 1, "survivor/cell count mismatch: %d/%d" % (len(cells), len(surv))
assert len({c["mine_id"] for c in cells}) == 1

spec = {
    "schema": "trackab_cells_v48",
    "phase": "PHASE 3M (v38) cycle-1 — 3M_MC2 ENQUEUE (owner word DEEP REGIME RESEARCH; target 2-3 => 1 enqueued, honest shortfall disclosed)",
    "generated_utc": "2026-12-20T11:48:00Z",
    "source_results": "data/battery/v48_mc_regime.json",
    "prereg": "docs/preregistration/v48_regime_prereg_mc.json (commit bcc63dd, BEFORE run)",
    "n_declared": 48,
    "n_survivors": len(cells),
    "ord_rule": "regime-run enumeration order (bases x states x modes x F), filtered to BH-FDR survivors - fully mechanical, no selection either direction",
    "conventions": "C1 completed-bar index; deterministic rolling ATR14 pctile(300) states (state/age cached per series, identical values every call); predicates = v48_regime_mc.state_age_cache + keep SHARED with executor",
    "computability": "deterministic states from own h1 atr14 ONLY - ALL device-computable from bridge M1 aggregates (R45); UNLIKE 3M IA2/3L IC2 frozen GMM/HMM classes (their survivors were RESEARCH-ONLY because model params were not committed - this class has NO model params)",
    "caveats": [
        "2024-25 historical metals-regime concentration disclosed (carried from Track V/W/Y/AA caveats)",
        "filters inherit base edge (base PF 4.459; shuffle leg 4.04 vs filt 13.18 - gap partly base inheritance, disclosed)",
        "MC2 target 2-3 regime-aware enqueued: 1 enqueued = honest shortfall (target NOT met, documented verbatim, no near-miss inflation)",
        "staging != promotion (R25); per-cell n>=30 forward verdict gates unchanged",
        "all cells UNBOUND (lesson-26): FWD_START None => trades=[] until first post-patch cycle observed verbatim",
    ],
    "cells": cells,
}
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("cells:", len(cells))
print("sha16:", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])

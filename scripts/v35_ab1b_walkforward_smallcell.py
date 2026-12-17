#!/usr/bin/env python3
"""v35.1 (2Z.1) AB1-b — SMALL-CELL WALK-FORWARD TIER (SECONDARY, NEW pre-declared tier).

CONTEXT (verbatim): primary AB1 (frozen W=400/0.6N, test=40%, max 12 folds) returned
'insufficient' (<3 folds) for 15 registry cells whose full-history row count N is too
small for those windows (A: 545/103/713, B: 384/497/67/48/304/292/34/388/41/37,
E: 776/586/531/222). Primary verdicts stand UNCHANGED (no laundering). This SECONDARY
tier re-declares windows sized for small cells and is committed BEFORE its own results.

FROZEN TIER-B SPEC (this file, committed before running):
  applies to       : registry cells with 200 <= N < 800 (11 cells: A 017850/017853,
                     B 022206/022208/022223/022226/026133, E 022785/017311/019306/022475).
                     Cells N<200 stay 'insufficient' (honest, 6 cells).
  window           : W = max(110, int(0.5*N)); test = 40% of W; roll by test; max 6 folds;
                     require >=3 valid folds (else 'insufficient' stands).
  grids/objective  : identical to primary AB1 (sibling presets, train expR n>=20, tie->id).
  verdicts         : IDENTICAL thresholds to primary (mode>=0.6 & edge>=0.6 robust;
                     mode<=0.4 or edge<=0.3 fragile; else mixed).
  disclosure       : 3-fold windows have lower statistical power than primary 8-12 fold
                     cells; labeled SECONDARY everywhere.
Output: data/battery/v35_ab1b_walkforward_smallcell.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402
import v32_ghij_gates as vg  # noqa: E402
import v35_ab1_walkforward as ab1  # noqa: E402

OUT = ROOT / "data" / "battery" / "v35_ab1b_walkforward_smallcell.json"
W_FRAC, W_FLOOR, TEST_FRAC, MAX_FOLDS, MIN_FOLDS = 0.5, 110, 0.40, 6, 3


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def wf_rule_cell_tierb(track, sid):
    rows = ab1.registry_rows(sid)
    sreg = ab1.SCENS[sid]
    grid = ab1.sibling_grid(sreg["family_id"])
    opts = {}
    for fid in grid:
        fam = ab1.FAMS[fid]
        s2 = dict(sreg); s2["family_id"] = fid
        s2.update({"primitive": fam["primitive"], "params": fam["params"],
                   "exit_family": fam["exit_family"], "dir": fam["dir"],
                   "bias": fam["bias"], "klass": fam["klass"]})
        s = vb.load_series_cached(s2["symbol"], s2["tf"], ab1._cache["series"])
        ind = vb.indicators(s)
        r2, _, _, _ = vg.run_rows(s, s2, vb.CostEngine(), ind)
        opts[fid] = sorted(r2, key=lambda r: r[0])
    N = len(rows)
    w = max(W_FLOOR, int(W_FRAC * N))
    test = max(10, int(w * TEST_FRAC))
    idx = []
    start = 0
    while start + w <= N and len(idx) < MAX_FOLDS:
        idx.append((start, start + w - test, start + w))
        start += test
    folds = []
    for (a, b, c) in idx:
        ts_a, ts_c = rows[a][0], rows[c - 1][0]
        scored = []
        for fid, orows in opts.items():
            tr = [r for r in orows if ts_a <= r[0] <= rows[b - 1][0]]
            if len(tr) < 20:
                continue
            scored.append((float(np.mean([r[7] for r in tr])), fid, len(tr)))
        if not scored:
            folds.append({"fold": len(folds), "error": "no grid option with train n>=20"})
            continue
        scored.sort(key=lambda t: (-t[0], t[1]))
        best_expR, best_fid, best_trn = scored[0]
        te = [r for r in opts[best_fid] if ts_a <= r[0] <= ts_c and r[0] > rows[b - 1][0]]
        mt = ab1.mrow(te)
        folds.append({"fold": len(folds), "chosen": best_fid, "train_n": best_trn,
                      "train_expR": round(best_expR, 4), "test_n": mt.get("n", 0),
                      "test_expR": mt.get("exp_R"), "test_pf": mt.get("pf"),
                      "test_wr": mt.get("wr")})
    return ab1.finish_cell(track, sid, "rule_tierb", {"grid": grid, "tier": "B"},
                           folds, N, w, test, len(idx))


def main():
    t0 = time.time()
    targets = ["V10-017850", "V10-017853",
               "V10-022206", "V10-022208", "V10-022223", "V10-022226", "V10-026133",
               "V10-022785", "V10-017311", "V10-019306", "V10-022475"]
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mission": "AB1-b small-cell walk-forward tier (SECONDARY, new pre-declared tier)",
           "frozen": {"W_frac": W_FRAC, "W_floor": W_FLOOR, "test_frac": TEST_FRAC,
                      "max_folds": MAX_FOLDS, "min_folds": MIN_FOLDS,
                      "verdicts": "identical thresholds to primary AB1"},
           "cells_declared": targets, "n_cells_declared": len(targets),
           "primary_result_stands": "data/battery/v35_ab1_walkforward.json (no laundering)",
           "counts_forward": False, "informational_only": True,
           "cells": [], "summary": {}}
    for sid in targets:
        track = sid.startswith("V10-0178") and "A" or (
            sid.startswith("V10-0222") and ("E" if sid in ab1.CELLS["E"] else "B") or
            ("E" if sid in ab1.CELLS["E"] else "B"))
        if sid in ab1.CELLS["A"]:
            track = "A"
        elif sid in ab1.CELLS["E"]:
            track = "E"
        else:
            track = "B"
        try:
            out["cells"].append(wf_rule_cell_tierb(track, sid))
        except Exception as e:  # noqa: BLE001
            out["cells"].append({"track": track, "cell": sid,
                                 "error": "%s: %s" % (type(e).__name__, str(e)[:120])})
            log("%s %s ERROR %s" % (track, sid, str(e)[:80]))
    vs = [c.get("verdict") for c in out["cells"] if "verdict" in c]
    out["summary"] = {"cells": len(vs), "robust": vs.count("robust"),
                      "mixed": vs.count("mixed"), "fragile": vs.count("fragile"),
                      "insufficient": vs.count("insufficient")}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("written %s (%.0fs) %s" % (OUT, time.time() - t0, out["summary"]))
    print(json.dumps(out["summary"], indent=1))


if __name__ == "__main__":
    main()

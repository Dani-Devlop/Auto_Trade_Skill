#!/usr/bin/env python3
"""v11 (PHASE 2F) — replay determinism verification.

Compares the v11 subset re-run cells against the v10 battery cells (v10_cells
.jsonl, artifact of the original 5,506,988-trade run) for ALL 471 stage-0 ids.
PASS requires EXACT equality of every disclosed metric field; any mismatch is
printed verbatim and the script exits non-zero (honesty gate: the sizing
ladder may only run on trades whose cell metrics reproduce v10 bit-for-bit).
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"

FIELDS = ["n", "win_rate", "profit_factor", "expectancy_R", "max_dd_pct",
          "mean_cost_frac", "n_is", "exp_R_is", "n_oos", "exp_R_oos", "pf_oos",
          "avg_hold_bars", "regime_counts", "quarters_is"]


def load(path: pathlib.Path) -> dict:
    out = {}
    for line in path.read_text().splitlines():
        try:
            r = json.loads(line)
            out[r["scenario"]] = r
        except Exception:
            pass
    return out


def main() -> int:
    ids = json.loads((BAT / "v10_stage0_ids.json").read_text())
    old = load(BAT / "v10_cells.jsonl")
    new = load(BAT / "v11_rerun_cells.jsonl")
    missing_old = [i for i in ids if i not in old]
    missing_new = [i for i in ids if i not in new]
    mism = {}
    n_cmp = 0
    for sid in ids:
        if sid not in old or sid not in new:
            continue
        a, b = old[sid], new[sid]
        # both must agree on data availability class first
        if (a.get("error") or a.get("missing_data")) != \
                (b.get("error") or b.get("missing_data")):
            mism.setdefault("availability_class", []).append(sid)
            continue
        if a.get("error") or a.get("missing_data"):
            continue
        n_cmp += 1
        for f in FIELDS:
            if json.dumps(a.get(f), sort_keys=True) != json.dumps(b.get(f), sort_keys=True):
                mism.setdefault(f, []).append(
                    {"id": sid, "v10": a.get(f), "v11": b.get(f)})
    rep = {"ids": len(ids), "missing_in_v10_cells": len(missing_old),
           "missing_in_v11_rerun": len(missing_new),
           "cells_compared": n_cmp,
           "field_mismatch_counts": {k: len(v) for k, v in mism.items()},
           "mismatch_detail_limit": {k: v[:3] for k, v in mism.items()},
           "verdict": "PASS" if not mism and not missing_old and not missing_new
                      else "FAIL"}
    (BAT / "v11_determinism.json").write_text(json.dumps(rep, indent=1, default=str))
    print(json.dumps({k: rep[k] for k in ("ids", "missing_in_v10_cells",
                                          "missing_in_v11_rerun", "cells_compared",
                                          "field_mismatch_counts", "verdict")}, indent=1))
    if rep["verdict"] == "FAIL":
        for k, v in mism.items():
            print("FIELD %s: %d mismatches, first: %s" % (k, len(v), json.dumps(v[0])[:300]))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

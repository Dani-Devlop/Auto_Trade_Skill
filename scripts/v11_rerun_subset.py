#!/usr/bin/env python3
"""v11 (PHASE 2F) — deterministic subset re-run of the v10 battery.

Replays EXACTLY the 471 v10 stage-0 passer scenario ids through the UNCHANGED
v10 engine (same registry, same cost model, same primitives, same masks), to
regenerate the per-trade series that H1's sizing ladder needs (the v10 trades
npz files were lost with the sandbox recycle; raw bars were re-downloaded and
are sha256-verified against the committed manifests).

Resume-safe: skips ids already present in v11_rerun_cells.jsonl.
Outputs:
  data/battery/v11_rerun_cells.jsonl
  data/battery/v10_trades/<SCEN>.npz   (per-trade arrays, v10 column layout)
"""
from __future__ import annotations

import json
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as B  # noqa: E402


def main() -> int:
    ids = json.loads((ROOT / "data" / "battery" / "v10_stage0_ids.json").read_text())
    reg_by_id = {s["id"]: s for s in B.load_registry()}
    missing = [i for i in ids if i not in reg_by_id]
    if missing:
        print("FATAL: %d stage-0 ids missing from registry" % len(missing))
        return 1
    scens = [reg_by_id[i] for i in ids]

    cost_eng = B.CostEngine()
    for sym, d in cost_eng.funding.items():
        rates = d[1]
        B.FUND_P90[sym] = float(np.percentile(np.abs(rates), 90)) if rates else 0.0

    out = ROOT / "data" / "battery" / "v11_rerun_cells.jsonl"
    done: set = set()
    if out.exists():
        for line in out.read_text().splitlines():
            try:
                done.add(json.loads(line)["scenario"])
            except Exception:
                pass
    todo = [s for s in scens if s["id"] not in done]
    print("v11 subset re-run: %d stage-0 ids, %d already done, %d to run"
          % (len(scens), len(done), len(todo)), flush=True)
    stats = {"done": 0, "errors": 0, "total": len(todo)}
    B.run_scenarios(todo, cost_eng, out, done, {}, stats, save_npz=True)
    print("DONE: %d newly done, %d errors" % (stats["done"], stats["errors"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

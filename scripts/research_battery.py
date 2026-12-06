#!/usr/bin/env python3
"""R5: the 1,000,000+ trade battery.

Real event-driven replays (from R4 trade evidence) + Monte Carlo bootstrap
paths (resampling each rule-cell's actual trade R-multiples) until total
simulated trades >= 1,000,000. Checkpointed batches: state in
data/battery_state.json, deterministic seeds per batch -> resume-safe.

Honesty note: MC paths resample REAL per-trade outcomes from the committed
trade evidence (docs/research/trades/<id>.json); they simulate equity-path
uncertainty, not new market data. battery.md reports the split explicitly.
"""
from __future__ import annotations

import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401
import research_engine as eng  # noqa: E402

TRADES = ROOT / "docs" / "research" / "trades"
STATE = ROOT / "data" / "battery_state.json"
TARGET = 1_000_000
BATCH_PATHS = 200          # MC paths per batch per active cell
BASE_SEED = 20261206
MC_START_BALANCE = 10000.0
MC_RISK_FRAC = 0.01


def load_cells():
    """One cell per rule: real trades from R4 evidence + per-symbol split."""
    cells = []
    for path in sorted(TRADES.glob("*.json")):
        blob = json.loads(path.read_text())
        tr = blob.get("trades") or []
        if not tr:
            continue
        by_symbol = {}
        for t in tr:
            by_symbol.setdefault(t["symbol"], []).append(t)
        cells.append({"rule_id": blob["rule_id"], "run_id": blob["run_id"],
                      "n": len(tr), "trades": tr, "by_symbol": by_symbol})
    return cells


def mc_batch(trades: list[dict], paths: int, seed: int, risk_frac: float = MC_RISK_FRAC):
    """Bootstrap-resample trade sequences; returns aggregate stats.
    Each path = len(trades) simulated trades (draws WITH replacement)."""
    rng = random.Random(seed)
    rs = [t["ret"] / t.get("risk_ret", 0.01) for t in trades]
    n = len(rs)
    finals, dds, ruin = [], [], 0
    for _ in range(paths):
        bal = MC_START_BALANCE
        peak, dd = bal, 0.0
        for _ in range(n):
            r = rs[rng.randrange(n)]
            bal += bal * risk_frac * r
            if bal <= 0:
                ruin += 1
                bal = 0.0
            peak = max(peak, bal)
            dd = max(dd, (peak - bal) / peak if peak > 0 else 0.0)
        finals.append(bal)
        dds.append(dd)
    finals.sort()
    dds.sort()
    pick = lambda a, q: a[int(q * (len(a) - 1))]
    return {"paths": paths, "trades_simulated": paths * n,
            "final_p5": round(pick(finals, 0.05), 2),
            "final_p50": round(pick(finals, 0.50), 2),
            "final_p95": round(pick(finals, 0.95), 2),
            "median_max_dd_pct": round(pick(dds, 0.50) * 100, 2),
            "ruin_count": ruin}


def main() -> int:
    cells = load_cells()
    real_total = sum(c["n"] for c in cells)
    state = {"batches_done": 0, "mc_trades": 0, "real_trades": real_total,
             "cells": {c["rule_id"]: {"real": c["n"], "mc": 0,
                                      "p50_final": None, "median_dd": None,
                                      "ruin": 0} for c in cells}}
    if STATE.exists():
        state = json.loads(STATE.read_text())
        real_total = state["real_trades"]
    print("real replay trades: %d across %d rule cells" % (real_total, len(cells)))

    batch = 0
    while state["real_trades"] + state["mc_trades"] < TARGET:
        batch = state["batches_done"]
        # cycle cells round-robin; one BATCH_PATHS per cell per batch
        for c in cells:
            res = mc_batch(c["trades"], BATCH_PATHS, BASE_SEED + 1000 * batch + hash(c["rule_id"]) % 1000)
            cell = state["cells"].setdefault(c["rule_id"], {"real": c["n"], "mc": 0,
                                                            "p50_final": None, "median_dd": None,
                                                            "ruin": 0})
            cell["mc"] += res["trades_simulated"]
            cell["p50_final"] = res["final_p50"]
            cell["median_dd"] = res["median_max_dd_pct"]
            cell["ruin"] += res["ruin_count"]
            state["mc_trades"] += res["trades_simulated"]
        state["batches_done"] = batch + 1
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state, indent=2))
        print("batch %d done: real %d + mc %d = %d / %d"
              % (batch, state["real_trades"], state["mc_trades"],
                 state["real_trades"] + state["mc_trades"], TARGET))

    total = state["real_trades"] + state["mc_trades"]
    print("TOTAL simulated trades: %d (real %d, Monte Carlo %d)" % (total, state["real_trades"], state["mc_trades"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

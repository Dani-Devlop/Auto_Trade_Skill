#!/usr/bin/env python3
"""v34.1 Z7 — N>=30 READINESS AUTOMATION (auditor-side, runs after each fetch).

Pre-computes, for EVERY counted cell, the evaluation pack it will need the moment it
crosses the n>=30 verdict floor, and flags cells that HAVE crossed (auto-trigger):
  - ruin-gate inputs (REAL tail: per-cell trades npz fetch required; MC 20k paths at
    rung ladder 0.10/0.16/0.25; ruin<1% = P(DD>=15%)<1% AND P(eq<=90%)<1%)
  - stress bars P1-P5 (D6 battery-stress criteria, unchanged)
  - PBO gate (C3; R14: B4 PBO 0.705>0.5 => promotion needs n>=300 forward + deflated SR)
  - promotion checklist block (FULL B6 bar WR>=55/PF>=1.5/DD<=15 + H2 ruin + R14 + R25)
Output: data/forward/reports/v34_z7_n30_readiness.json. Informational; verdicts remain
gated (R12/R25); NO auto-promotion (R25).
"""
import json, pathlib, time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
FWD = ROOT / "data" / "forward"
OUT = FWD / "reports" / "v34_z7_n30_readiness.json"
COUNTED_PREFIXES = ("V10-", "TRACKF-", "TRACKG-", "TRACKK-", "TRACKH34-", "TRACKL2-",
                    "TRACKM-", "TRACKN-")
N30 = 30

STRESS_BARS = {
    "P1_cost_2x": "PF at 2x cost >= 1.5 and expR > 0",
    "P2_shift1": "entries delayed 1 bar: expR > 0 (structure, not timestamp)",
    "P3_shuffle": "direction-shuffled replay: PF < base PF (attribution clean)",
    "P4_session_holdout": "positive expR in >= 3/4 session buckets (no single-session dependence)",
    "P5_tail": "p5 tail within 1.5x of battery family tail; DD<=15% under rung ladder",
}

def last_rows():
    last = {}
    p = FWD / "cells_v14.jsonl"
    with open(p) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            sc = r.get("scenario")
            if sc:
                last[sc] = r
    return last


def main():
    counters = json.loads((FWD / "counters.json").read_text())
    cells = last_rows()
    tracks = {"A": counters.get("track_a_cells_forward") or {},
              "B": {}, "E": counters.get("track_e_cells_forward") or {},
              "F": counters.get("track_f_cells_forward") or {},
              "G": counters.get("track_g_cells_forward") or {},
              "K": counters.get("track_k_cells_forward") or {},
              "H34": counters.get("track_h34_cells_forward") or {},
              "L2": counters.get("track_l2_cells_forward") or {},  # v36 AC1
              "M": counters.get("track_m_cells_forward") or {},  # v36 AC2
              "N": counters.get("track_n_cells_forward") or {}}  # v36 AC2
    # track B cells are registry ids in scenarios_meta track_b
    for sid in (counters.get("scenarios_meta") or {}).get("track_b", []):
        tracks["B"][sid] = counters.get("track_b_cells_forward", {}).get(sid, 0) if isinstance(counters.get("track_b_cells_forward"), dict) else 0
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "n30_floor": N30, "cells": {}, "ready_cells": [], "npz_missing_for_ready": [],
           "thresholds": {"rung_ladder_pct": [0.10, 0.16, 0.25],
                          "ruin_gate": "P(DD>=15%)<1% AND P(eq<=90%)<1% at chosen rung, 20k-path day-block bootstrap on REAL per-cell tail (npz)",
                          "stress_bars": STRESS_BARS,
                          "pbo": "C3 PBO gate; R14: B4 PBO 0.705>0.5 => forward n>=300 + deflated SR required for promotion",
                          "full_bar": "WR>=55% AND PF>=1.5 AND DD<=15% (never relaxed, R10/R24)",
                          "promotion": "R25: dossier + owner CONNECT MT5 only; no auto-promotion"},
           "unlocks_nothing": True}
    for tname, cellmap in tracks.items():
        for sc, trn in sorted(cellmap.items()):
            row = cells.get(sc, {})
            n = int(row.get("trades_forward") or row.get("n") or trn or 0)
            c = {"track": tname, "n": n,
                 "wr_last": row.get("win_rate"), "pf_last": row.get("profit_factor"),
                 "expR_last": row.get("expectancy_R"), "dd_last": row.get("max_dd_pct"),
                 "npz_saved": bool(row.get("trades_file")),
                 "ready": n >= N30}
            if c["ready"]:
                out["ready_cells"].append(sc)
                if not c["npz_saved"]:
                    out["npz_missing_for_ready"].append(sc)
            out["cells"][sc] = c
    # auto-trigger summary
    out["auto_trigger_fired"] = bool(out["ready_cells"])
    out["next_actions"] = []
    for sc in out["ready_cells"]:
        out["next_actions"].append(
            "cell %s crossed n>=%d: extend auditor fetch whitelist with its trades npz "
            "(bounded), then run H2 ruin MC + D6 stress + C3 PBO pack; verdict still needs "
            "FULL bar + R25 owner words" % (sc, N30))
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("written %s | ready cells: %s | npz missing: %s" % (
        OUT, out["ready_cells"] or "-", out["npz_missing_for_ready"] or "-"))


if __name__ == "__main__":
    main()

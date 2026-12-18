#!/usr/bin/env python3
"""v40 BA7 COST FRONTIER — break-even cost per candidate + slippage sensitivity surface.
Declared method (frozen inline): for each counted candidate with a per-trade ledger (R36),
engine-exact rerow at cost multipliers m in {1, 1.5, 2, 3, 5, 8} (rerow_cost, engine cost model);
report expR(m), PF(m); break-even multiplier m* = max m with expR>0 (interpolated on the grid);
cost-robustness rank = m* descending; historical battery-cost context from the engine measured
cost model (mean_cost_frac in cell metrics). Research only; no orders; no executor change.
Output: data/battery/v40_ba7_cost_frontier.json.
"""
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402 (rerow_cost)

OUT = ROOT / "data" / "battery" / "v40_ba7_cost_frontier.json"
MULTS = [1.0, 1.5, 2.0, 3.0, 5.0, 8.0]
TRACKS = [
    ("V10-017853", "A"), ("V10-024378", "E"),
    ("TRACKF-003-PEF-CHFJPY", "F"), ("TRACKF-005-PEF-USDJPY", "F"),
    ("TRACKK-001-ML-SHORT-XAUUSD", "K"), ("TRACKH34-001-REGDIV-XAGUSD", "H34"),
    ("V10-017311", "C-research"), ("V10-019296", "C-research"),
    ("V10-019311", "C-research"), ("V10-022762", "C-research"),
    ("V10-022775", "C-research"), ("V10-022771", "C-research"),
    ("V10-022785", "C-research"), ("V10-022790", "C-research"),
    ("V10-022791", "C-research"),
]


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def metrics(rows):
    if not rows:
        return {"n": 0}
    pnl = np.array([r[7] for r in rows])
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = gw / gl if gl > 0 else (999.0 if gw > 0 else 0.0)
    return {"n": len(pnl), "exp_R": round(float(pnl.mean()), 4), "pf": round(min(pf, 999), 4)}


def main():
    ce = vb.CostEngine()
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "mults": MULTS, "rows": []}
    for name, track in TRACKS:
        p = ROOT / "data" / "forward" / "trades" / ("%s.npz" % name)
        if not p.exists():
            continue
        d = np.load(p)["trades"]
        SYM = {"V10-017853": "XAUUSD", "V10-024378": "XAGUSD",
               "TRACKF-003-PEF-CHFJPY": "CHFJPY", "TRACKF-005-PEF-USDJPY": "USDJPY",
               "TRACKK-001-ML-SHORT-XAUUSD": "XAUUSD", "TRACKH34-001-REGDIV-XAGUSD": "XAGUSD",
               "V10-017311": "XAUUSD", "V10-019296": "XAUUSD", "V10-019311": "XAGUSD",
               "V10-022762": "XAGUSD", "V10-022775": "XAGUSD", "V10-022771": "XAGUSD",
               "V10-022785": "XAGUSD", "V10-022790": "XAGUSD", "V10-022791": "XAGUSD"}
        sym = SYM.get(name)
        if sym is None:
            continue
        rows = [(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9],
                 r[10], r[11], r[12], r[13], 0, sym) for r in d]
        rec = {"candidate": name, "track": track, "symbol": sym, "n": len(d), "sens": []}
        for m in MULTS:
            rr = [g1.rerow_cost(r, ce, m) for r in rows]
            rec["sens"].append({"mult": m, **metrics(rr)})
        exps = [s["exp_R"] for s in rec["sens"]]
        beak = None
        for i in range(1, len(MULTS)):
            if exps[i - 1] > 0 and exps[i] <= 0:
                beak = MULTS[i - 1] + (MULTS[i] - MULTS[i - 1]) * exps[i - 1] / (exps[i - 1] - exps[i])
                break
        if exps[0] <= 0:
            beak = 0.0
        elif all(e > 0 for e in exps):
            beak = 8.0
        rec["break_even_mult"] = round(float(beak), 2) if beak is not None else None
        rec["exp_at_1x"] = exps[0]
        rec["exp_at_2x"] = exps[2]
        out["rows"].append(rec)
        log("%-30s n=%-3d exp@1x=%+.3f exp@2x=%+.3f m*=%s" % (
            name, len(d), exps[0], exps[2], rec["break_even_mult"]))
    ranked = sorted([r for r in out["rows"] if r["break_even_mult"]],
                    key=lambda r: -r["break_even_mult"])
    out["rank_cost_robustness"] = [r["candidate"] for r in ranked]
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    log("wrote %s" % OUT)


if __name__ == "__main__":
    main()

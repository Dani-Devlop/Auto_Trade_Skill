#!/usr/bin/env python3
"""2W LB1 — Track AG spec builder: mechanical enumeration from the committed run
artifact (NO selection either direction). Survivors are already in grid order
(base-major, tag-minor) because the harness evaluates variants in prereg order.
Writes data/preregistration/trackag_cells_v321.json and prints its sha16."""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
ART = ROOT / "data" / "battery" / "v321_lb1_metalabel.json"
OUT = ROOT / "data" / "preregistration" / "trackag_cells_v321.json"

d = json.loads(ART.read_text())

# mechanical-order verification: survivors must appear in the results (grid) order
grid_order = [r["id"] for r in d["results"]]
surv = d["survivors"]
assert all(g in grid_order for g in surv)
assert [grid_order.index(g) for g in surv] == sorted(grid_order.index(g) for g in surv), \
    "survivors not in grid order - staging would violate mechanical enumeration"

spec = {
    "schema": "v321-trackag-cells",
    "phase": "2W (v32.1) LB1",
    "created_utc": "2026-12-20T08:35:00Z",
    "author": "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>",
    "prereg": "docs/preregistration/v321_lb1_metalabel_prereg.json",
    "prereg_commits": ["472a965", "a0236d2 (amendment 1 pre-run)"],
    "run_commit": "a35163e",
    "run_artifact": "data/battery/v321_lb1_metalabel.json",
    "n_declared": 18,
    "n_survivors": 3,
    "enqueue_rule": "mechanical prereg-enumeration order (survivors in grid order: "
                    "base-major, tag-minor; asserted above), NO selection either "
                    "direction; UNBOUND (lesson-26) at staging; own counters namespace",
    "forward_keep_rule": "features f1-f5 at the signal bar (C1 EXACT-stamp on own tf "
                         "series; ATR14/ATR100/RSI14 engine primitives) + d1 at ENTRY "
                         "instant (C2 last completed day; ema20 bias + 5-day slope x "
                         "side) -> p = sigmoid(((X-mu)/sd) @ w) >= theta; TB labels "
                         "TRAIN-ONLY never forward; any unavailable feature/model "
                         "input -> entry DROPPED (conservative fail-closed)",
    "feature_order": ["f1_side", "f2_atr14_100", "f3_rsi_side_aware",
                      "f4_d1_ema20_bias_at_entry", "f5_d1_slope5_x_side"],
    "interpretation_guard": "historical-replay evidence NOT forward proof; meta-label "
                            "filter params frozen NO refit on device",
    "cells": [],
}
n = 0
for mid in surv:
    m = d["models"][mid]
    rec = next(r for r in d["results"] if r["id"] == mid)
    n += 1
    spec["cells"].append({
        "id": "TRACKAG-%03d-%s" % (n, mid),
        "mine_id": mid,
        "base_sid": "V10-" + mid.split("V10-")[1],
        "tag": mid.split("-V10-")[0][3:],
        "pt_k": m["pt_k"], "sl_k": m["sl_k"], "theta": m["theta"],
        "symbol": m["symbol"], "tf": m["tf"], "H": m["H"],
        "w": m["w"], "mu": m["mu"], "sd": m["sd"],
        "feature_order": m["feature_order"],
        "filt_ref": {"n": rec["legs"]["filt_oos"]["n"], "pf": rec["legs"]["filt_oos"]["pf"]},
    })
OUT.write_text(json.dumps(spec, indent=1) + "\n")
print("spec written; sha16=", hashlib.sha256(OUT.read_bytes()).hexdigest()[:16])
for c in spec["cells"]:
    print(c["id"], "theta", c["theta"], "sym", c["symbol"], c["tf"], "filt_ref", c["filt_ref"])

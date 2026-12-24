#!/usr/bin/env python3
"""PHASE 4C SF1 prereg BUILDER — writes the round-6 mining prereg JSON with
MECHANICAL base selection (registry order continuing past round-5, exclude
EVERY sid referenced in any prior staging spec/prereg/battery, candidate MUST
PASS the walk-forward data test, first 80 passing). The prereg is committed
BEFORE the run (R13). Run after commit."""
import glob
import hashlib
import json
import pathlib
import re
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v47c_sf1_mining_round6_prereg.json"

# ---- used sids (mechanical regex scan, round-5 rule verbatim) ----
used = set()
files = (glob.glob(str(ROOT / "docs" / "preregistration" / "*.json"))
         + glob.glob(str(ROOT / "data" / "preregistration" / "*.json"))
         + glob.glob(str(ROOT / "data" / "battery" / "*.json")))
for f in files:
    try:
        txt = pathlib.Path(f).read_text()
        used.update(re.findall(r"V10-\d{6}", txt))
    except Exception:
        pass
print("used sids (regex scan of %d files): %d" % (len(files), len(used)))

# ---- candidates: registry order, FX/metals only (MB predicates cross-TF h4/d1
#      required; crypto h1-only bases excluded mechanically — crypto handled in
#      SG1/SG3 h1-native batteries; disclosed) ----
ok_syms = set()
for sym in ("AUDJPY AUDUSD BCOUSD CADJPY CHFJPY EURAUD EURCHF EURGBP EURJPY EURUSD "
            "GBPCHF GBPJPY GBPUSD JPXJPY NSXUSD NZDUSD SPXUSD USDCAD USDCHF USDJPY "
            "XAGUSD XAUUSD").split():
    ok_syms.add(sym)

selected = []
skipped_used = skipped_data = 0
for sid in sorted(ab1.SCENS):
    if len(selected) >= 80:
        break
    if sid in used:
        skipped_used += 1
        continue
    sc = ab1.SCENS[sid]
    if sc["symbol"] not in ok_syms:
        continue
    try:
        rows_all, _bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
    except Exception:
        skipped_data += 1
        continue
    oos = [r for r in rows_all if r[13] == 1]
    if len(oos) < 30:  # data-test: needs a usable OOS pool
        skipped_data += 1
        continue
    selected.append({"sid": sid, "symbol": sc["symbol"], "tf": sc["tf"], "oos_rows": len(oos)})
    if len(selected) % 10 == 0:
        print("selected %d/80 (skipped_used=%d skipped_data=%d)" % (len(selected), skipped_used, skipped_data))

assert len(selected) == 80, "mechanical selection fell short: %d" % len(selected)
N = 80 * 16 * 4
print("N =", N)

prereg = {
    "schema": "v47c_sf1_mining_round6_prereg",
    "phase": "PHASE 4C (v47.1) SF1 MASSIVE MINING round-6 N=%d = 80 NEW zero-overlap bases x 16 NEW MB-series predicates (MBA..MBP) x 4 ks (owner word RESEARCH EXPANSION MINING N=5000+ + MASSIVE MINING; prereg committed BEFORE run R13). Mechanical: registry order, exclude EVERY sid referenced in any prior staging/prereg/battery (%d used sids scanned from %d files), candidate MUST PASS the walk-forward data test at selection (corrected_bias_rows loads + >=30 OOS rows), first 80 passing. FX/metals bases ONLY (MB predicates are cross-TF h1+h4+d1; crypto h1-only bases excluded mechanically, disclosed; crypto handled in SG1/SG3 h1-native batteries). SF1 survivors => STAGING SPEC ONLY (trackgd_cells_v47c.json, ENQUEUE per SF1 wording 'enqueue passers'; binding requires owner word; lesson-26)."
             % (N, len(used), len(files)),
    "generated_utc": "2026-12-25T00:00:00Z",
    "predicates": "scripts/v47c_families_mb.py fam_cond (NEW frozen MB-series MBA..MBP; OHLC-only volume-free R45; cross-TF h1+h4+d1; nearest-neighbor distinctness documented in module docstring)",
    "predicates_module_sha16": hashlib.sha256((ROOT / "scripts" / "v47c_families_mb.py").read_bytes()).hexdigest()[:16],
    "n_declared": N,
    "gates_tuple": [50, 1.5, 1.2, 15, 1.5, 0.05, 0.05, 1234],
    "gates": "VERBATIM frozen gate tuple 50/1.5/1.2/15/1.5/0.05/0.05/1234 from docs/preregistration/v51_yf_research_prereg.json#gates; BH-FDR alpha 0.05 across ALL %d variants of THIS battery; shuffle seed 1234" % N,
    "seed": 20261225,
    "ks_grid": {t: list(v) for t, v in __import__("v47c_families_mb").TAG2KS.items()},
    "bucket_thresholds": __import__("v47c_families_mb").tag_thresholds,
    "bases_registry": {s["sid"]: {"symbol": s["symbol"], "tf": s["tf"], "oos_rows": s["oos_rows"]} for s in selected},
    "selection_stats": {"used_sids_scanned": len(used), "files_scanned": len(files),
                        "skipped_used_in_order": skipped_used, "skipped_data_fail": skipped_data},
    "honesty": {"no_gate_re_shop": True, "prereg_before_run": True, "sandbox_side_only": True,
                "no_counters_touched_in_runner": True, "device_compute_forbidden": "R101/R143",
                "survivor_protocol": "ENQUEUE staging spec ONLY (trackgd_cells_v47c.json); NO bind without owner word; never summed with historical 8,125,655"},
    "commit_before_run": True,
}
PREREG.write_text(json.dumps(prereg, indent=1))
print("prereg written:", PREREG.name, "sha16", hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16])

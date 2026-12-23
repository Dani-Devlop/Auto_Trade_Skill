#!/usr/bin/env python3
"""v46 TB2 DEVICE-SIDE VALIDATION: re-run the top-8 near-miss configs' FX/metals
legs on the DEVICE (same engine, same committed histdata store) and compare with
the sandbox mining numbers. Crypto legs sandbox-only (device lacks the
data/historical crypto store; disclosed). Parity within tolerance = engine
reproducibility evidence."""
import json
import pathlib
import sys

ROOT = pathlib.Path("/root/ats")
sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
sys.path.insert(0, "/tmp")
import importlib.util
spec = importlib.util.spec_from_file_location(
    "v46_tb_mine", str(ROOT / "scripts" / "v46_tb_mine.py"))
M = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(M)
except SystemExit:
    pass

SANDBOX = json.loads(json.dumps({
    "AM_pb_p1_l_XAGUSD_XAUUSD_k12": {"pooled_pf": 1.378, "pooled_wr": 0.554, "n": 4074},
    "AL_bp_p0_l_h1_1.5": {"pooled_pf": 1.342, "pooled_wr": 0.462, "n": 344},
    "AM_pb_p1_l_XAGUSD_XAUUSD_k24": {"pooled_pf": 1.332, "pooled_wr": 0.549, "n": 3876},
    "AM_pb_p1_l_XAUUSD_EURUSD_k24": {"pooled_pf": 1.267, "pooled_wr": 0.542, "n": 706},
    "AL_cf_p0_l_h1_1.5": {"pooled_pf": 1.263, "pooled_wr": 0.579, "n": 630},
    "AJ_bp_p0_l_kill_london": {"pooled_pf": None, "pooled_wr": None, "n": 970},
    "AL_bp_p0_l_h1_1.3": {"pooled_pf": 1.207, "pooled_wr": 0.464, "n": 844},
    "AH_pb_p1_l_m15_0.0015": {"pooled_pf": None, "pooled_wr": None, "n": None}
}))

TOP = [
    ("AM_pb_p1_l_XAGUSD_XAUUSD_k12", "pullback_ma__p1__be1r_t__long", "m15",
     {"kind": "lead", "lead": "XAGUSD", "k": 12}, ["XAUUSD"]),
    ("AM_pb_p1_l_XAGUSD_XAUUSD_k24", "pullback_ma__p1__be1r_t__long", "m15",
     {"kind": "lead", "lead": "XAGUSD", "k": 24}, ["XAUUSD"]),
    ("AM_pb_p1_l_XAUUSD_EURUSD_k24", "pullback_ma__p1__be1r_t__long", "m15",
     {"kind": "lead", "lead": "XAUUSD", "k": 24}, ["EURUSD"]),
    ("AL_bp_p0_l_h1_1.5", "breakout_pullback__p0__be1r_t__long", "h1",
     {"kind": "vol_expand", "mult": 1.5}, ["XAUUSD", "XAGUSD", "EURUSD"]),
    ("AJ_pb_p1_l_kill_london", "pullback_ma__p1__be1r_t__long", "m15",
     {"kind": "session", "sess": "kill_london"}, ["XAUUSD", "XAGUSD", "EURUSD"]),
]


def main() -> int:
    ce = vb.CostEngine()
    cache, ind_cache = {}, {}
    out = []
    for cid, fam, tf, filt, syms in TOP:
        scen = M.reg_of(fam)
        rows = []
        per = {}
        for sym in syms:
            r = M.run_one(scen, sym, tf, filt, cache, ind_cache, ce)
            if "rows" in r:
                m = M.metrics(r["rows"])
                per[sym] = m
                rows.extend(r["rows"])
            else:
                per[sym] = {"n": 0, "skip": r.get("skip")}
        pooled = M.metrics(rows)
        sb = SANDBOX.get(cid, {})
        out.append({"config": cid, "device_pooled": {k: pooled.get(k) for k in
                                                     ("n", "win_rate", "profit_factor")},
                    "sandbox_reference": sb,
                    "device_per_symbol": {s: {k: m.get(k) for k in ("n", "win_rate", "profit_factor")}
                                          for s, m in per.items()}})
        print("%-32s device n=%s PF=%s WR=%s | sandbox PF=%s" % (
            cid, pooled.get("n"), pooled.get("profit_factor"),
            pooled.get("win_rate"), sb.get("pooled_pf")))
    pathlib.Path("/root/forward_state/data/forward/reports/v46_tb2_device_validation.json")\
        .write_text(json.dumps({"schema": "v46-TB2-device-validation",
                                "disclosure": "crypto legs sandbox-only (device lacks "
                                              "data/historical crypto store); FX/metals legs "
                                              "re-run on device with same engine+store",
                                "configs": out}, indent=1))
    print("TB2_DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())

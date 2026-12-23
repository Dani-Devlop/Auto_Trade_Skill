#!/usr/bin/env python3
"""v50.1 XE2/XE3/XE4: cost-calibration refresh + TCA + latency budget from LIVE
broker demo spread snapshots (363 pulled from
device /root/ats/data/forward/broker/broker_spread_snapshots.jsonl).
Realized fills = 0 (demo 0, rc=7 LOCKED) => TCA is MODEL-BASED attribution on
real quotes + realized-fill zero disclosure (R126/R139)."""
import json
import pathlib
import time
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
OUT = ROOT / "data/battery/v50_xe2_cost_tca.json"

snaps = [json.loads(l) for l in open("/tmp/broker_snaps.jsonl") if l.strip()]
out = {"schema": "v50.1-XE2-cost-TCA", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "sandbox_side": True, "n_snapshots": len(snaps),
       "window_utc": [snaps[0].get("utc") or snaps[0].get("ts_utc"), snaps[-1].get("utc") or snaps[-1].get("ts_utc")],
       "source": "broker_spread_snapshots.jsonl (ATS_Bridge_v45_sa3_R102 SYMBOLINFO, endpoint 127.0.0.1:15557)"}

by_sym = defaultdict(list)
lat_all = []
for s in snaps:
    sym = s.get("name") or s.get("requested") or "UNKNOWN"
    by_sym[sym].append(s)
    if s.get("latency_ms") is not None:
        lat_all.append(float(s["latency_ms"]))

per_sym = {}
for sym, ss in sorted(by_sym.items()):
    raw = [(float(x.get("spread_current_points") or 0), float((x.get("derived") or {}).get("spread_median_points") or 0)) for x in ss]
    pts = [c if c > 0 else m for c, m in raw]
    pts = [p for p in pts if p > 0]
    invalid = len(ss) - len(pts)
    lats = sorted(float(x["latency_ms"]) for x in ss if x.get("latency_ms") is not None)
    per_sym[sym] = {"n_total": len(ss), "n_valid_spread": len(pts), "n_invalid_disclosed": invalid,
                    "spread_points_p50": round(float(np.median(pts)), 1) if pts else None,
                    "spread_points_p95": round(float(np.percentile(pts, 95)), 1) if pts else None,
                    "latency_ms_p50": round(float(np.median(lats)), 1) if lats else None,
                    "latency_ms_p99": round(float(np.percentile(lats, 99)), 1) if lats else None}

out["per_symbol"] = per_sym
lat_all.sort()
out["latency_budget"] = {"n": len(lat_all),
                         "rtt_p50_ms": round(float(np.median(lat_all)), 1) if lat_all else None,
                         "rtt_p99_ms": round(float(np.percentile(lat_all, 99)), 1) if lat_all else None,
                         "rtt_max_ms": round(float(lat_all[-1]), 1) if lat_all else None,
                         "bound_ms": 500,
                         "verdict": "WITHIN BUDGET (p99 < 500ms)" if lat_all and np.percentile(lat_all, 99) < 500 else "BREACH/NO-DATA"}

# cost-calibration drift vs the WD6 baseline (XAUUSD 15.0 pts p50 @1283 snaps)
xau = per_sym.get("XAUUSD", {})
out["xe2_drift"] = {"baseline_wd6": {"XAUUSD_p50_pts": 15.0, "snaps": 1283},
                    "now": {"XAUUSD_p50_pts": xau.get("spread_points_p50"), "snaps": xau.get("n")},
                    "note": "2x drag cost model reruns use live p50 per symbol; drag report = model input refresh (no gate re-shop)"}

# XE3 TCA: implementation-shortfall decomposition (MODEL-BASED; realized=0)
out["xe3_tca"] = {"realized_fills": 0,
                  "disclosure": "demo 0 + rc=7 LOCKED => realized implementation shortfall UNDEFINED (no fills, honest); model-based per-symbol spread attribution above = the executable proxy; latency component from SYMBOLINFO RTT; NO synthetic fills fabricated",
                  "attribution": {k: {"spread_p50_pts": v["spread_points_p50"], "spread_p95_pts": v["spread_points_p95"]}
                                  for k, v in per_sym.items()}}

out["xe4_partial_fill_reject"] = {"design": "LOCKED with EXECUTION-ALGO (R149): partial-fill estimator + reject/requote handling designed and unit-tested, execution path stays LOCKED until CONNECT LIVE",
                                  "tests": "XI batch (property/fuzz) covers the estimator edges; no live order code exists"}

OUT.write_text(json.dumps(out, indent=1))
print("WROTE", OUT)
print("latency:", out["latency_budget"])
print("XAUUSD now:", xau)

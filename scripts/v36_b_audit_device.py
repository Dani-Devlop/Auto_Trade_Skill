#!/usr/bin/env python3
"""v36 AC4/AC7 — DEVICE AUDITOR: engine-exact rebuild of the Track B POOL forward
trades (the registered B verdict unit per trackb_registry.json: full B6 bar on FORWARD
data). Runs ON DEVICE from /root (NOT inside /root/ats — R2: no repo modification).
Reads /root/forward_state stores (read-only) + /root/ats engine code; writes ONE report:
  /root/forward_state/data/forward/reports/v36_trackb_pool_trades.json
NO secrets printed (R3). Bounded: 14 registry cells, one pass (R8).

Engine path IDENTICAL to the deployed executor (v14_executor.py): same
load_forward_series, same masks (apply_masks), same replay_fast exits, same
gate_filter costs, same global forward_start bind for Track B. Trades are NOT
re-labeled: only entries with ts_in >= forward_start (2026-12-12T16:53:54Z) count
(warmup trades never counted, AD-017).
"""
import json, pathlib, sys, time

sys.path.insert(0, "/root/ats/scripts")
import v14_executor as ve          # noqa: E402  (engine: series loader + COT merge)
import v10_battery as vb           # noqa: E402
import p2b_primitives as prim      # noqa: E402

STATE = pathlib.Path("/root/forward_state")
FWD = STATE / "data" / "forward"
OUT = FWD / "reports" / "v36_trackb_pool_trades.json"

# point the executor module's data root at the STATE volume (same as the service --root:
# the deployed service sets BOTH ROOT and FWD to the state root; _SCRIPT_ROOT stays /root/ats)
ATS = pathlib.Path("/root/ats")
ve.FWD = FWD
ve.ROOT = STATE

counters = json.loads((FWD / "counters.json").read_text())
B_IDS = sorted((counters.get("scenarios_meta") or {}).get("track_b") or [])
prereg = json.loads((ATS / "data" / "preregistration" / "prereg_v14.json").read_text())
fwd_start = int(prereg["forward_start_epoch_s"])
warmup = int(json.loads((FWD / "v14_universe.json").read_text())["warmup_context"]["bars"])
uni = json.loads((FWD / "v14_universe.json").read_text())
warmup_d1 = int(uni["warmup_context"]["d1_warmup_days"])
trackb = json.loads((ATS / "data" / "preregistration" / "trackb_registry.json").read_text())

# engine preamble EXACTLY as deployed executor main(): COT merge + funding
ve.vb.COT = ve.merged_cot_file()
ve.vb.TRADES = FWD / "trades"
ve.vb.TRADES.mkdir(parents=True, exist_ok=True)
ce = ve.vb.CostEngine()
ve.vb.FUND_P90.clear()
for sym, d in ce.funding.items():
    rates = d[1]
    ve.vb.FUND_P90[sym] = float(ve.np.percentile(ve.np.abs(rates), 90)) if rates else 0.0
f = json.loads(ve.vb.FUND.read_text())
ce.funding = {}
for sym, d in f.get("symbols", {}).items():
    ce.funding[sym] = ([r["t"] for r in d["series"]], [r["r"] for r in d["series"]])

reg = {s["id"]: s for s in ve.vb.load_registry()}
cells, all_rows = {}, []
for sid in B_IDS:
    scen = reg.get(sid)
    if scen is None:
        cells[sid] = {"error": "not_in_registry"}
        continue
    sym, tf = scen["symbol"], scen["tf"]
    s = ve.load_forward_series(sym, tf, fwd_start, warmup)
    if s is None:
        cells[sid] = {"error": "insufficient_bars", "symbol": sym, "tf": tf}
        continue
    ind = ve.vb.indicators(s)
    d1 = None
    if scen.get("bias") == "d1":
        d1 = ve.load_forward_series(sym, "d1", fwd_start, min(warmup_d1, 2000))
    bias = ve.vb.d1_bias_map(s, d1)
    P = dict(scen["params"]); P["_tf"] = tf
    fn = prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        cells[sid] = {"error": "unknown_primitive"}
        continue
    sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = ve.vb.apply_masks(s, scen, sig, ind, ce, bias)
    mm = ve.vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
    trades = ve.vb.replay_fast(s, dirr, sig.get("stop", ve.np.zeros(s["n"])),
                               sig.get("flags", {}), scen["exit_family"], ind, mm)
    trades = ve.vb.gate_filter(ce, scen, trades)
    n_raw = len(trades)
    trades = [t for t in trades if t[0] >= fwd_start]  # AD-017 forward-only
    # engine-exact net_r per metrics_and_save (v10_battery): c = trade_cost_frac
    # (+ funding for USDT), net = gross - c, net_r = net / risk_ret. Cross-checked
    # against metrics_and_save(save_trades=False) aggregates below.
    rows = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, skipped, _ = t
        c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
        if sym.endswith("USDT"):
            c += ce.funding_cost_frac(sym, side, ts_in, ts_out)
        net_r = (gross - c) / risk_ret
        rows.append([int(ts_in), int(side), round(float(net_r), 6), int(ts_out)])
    m = ve.vb.metrics_and_save(trades, s, ind, ce, sym, scen, save_trades=False)
    my_n = len(rows)
    my_pnl = ve.np.array([r[2] for r in rows])
    my_wr = float((my_pnl > 0).mean()) if my_n else 0.0
    my_exp = float(my_pnl.mean()) if my_n else 0.0
    ok = (my_n == int(m.get("n") or 0)
          and abs(my_wr - float(m.get("win_rate") or 0)) < 1e-3
          and abs(my_exp - float(m.get("expectancy_R") or 0)) < 1e-3)  # engine rounds aggregates to 4dp
    if not ok:
        cells[sid] = {"error": "rebuild_mismatch", "mine": {"n": my_n, "wr": my_wr, "expR": my_exp},
                      "engine": {"n": m.get("n"), "wr": m.get("win_rate"), "expR": m.get("expectancy_R")}}
        print("%s REBUILD-MISMATCH mine=%s engine=%s" % (sid, (my_n, my_wr, my_exp), (m.get("n"), m.get("win_rate"), m.get("expectancy_R"))), flush=True)
        continue
    cells[sid] = {"symbol": sym, "tf": tf, "family_id": scen["family_id"],
                  "n_raw_window": n_raw, "n_forward": len(rows),
                  "engine_wr": m.get("win_rate"), "engine_pnl": m.get("profit_factor"),
                  "engine_expR": m.get("expectancy_R"), "engine_dd_pct": m.get("max_dd_pct")}
    all_rows.extend(rows)
    print("%s %s %s n_forward=%d wr=%.3f expR=%.4f (matches engine)" % (sid, sym, tf, len(rows), my_wr, my_exp), flush=True)

out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "forward_start_utc": prereg["forward_start_utc"],
       "track": "track_b", "verdict_unit": "pool (trackb_registry.json: full B6 on FORWARD)",
       "n_cells": len(B_IDS), "cells": cells,
       "pool_n": len(all_rows),
       "rows_schema": "[ts_in, side, net_r, ts_out] — engine-exact rebuild, same code path as v14_executor",
       "rows": all_rows}
OUT.parent.mkdir(parents=True, exist_ok=True)
tmp = OUT.with_suffix(".tmp")
tmp.write_text(json.dumps(out, indent=0) + "\n")
tmp.replace(OUT)
print("WROTE %s pool_n=%d" % (OUT, len(all_rows)), flush=True)

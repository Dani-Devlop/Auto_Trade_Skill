#!/usr/bin/env python3
"""v46 TB2 parity check: replicate the v45 GB3 variant V-m15-XAUUSD-long-0.0010
(pullback_ma__p1__be1r_t__long, m15, vol-floor 0.001, bias=None like v45's
run_variant) through the v46 driver and compare with v45's stored metrics.
Exact match => the v46 driver is a faithful harness over the UNCHANGED engine."""
import json
import pathlib
import sys

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402
import v46_tb_mine as M  # noqa: E402

V45 = json.loads((ROOT / "data/battery/v45_vwx_results.json").read_text())
target = [v for v in V45["variants"] if v["id"] == "V-m15-XAUUSD-long-0.0010"][0]
print("v45 stored:", {k: target[k] for k in ("n", "win_rate", "profit_factor")})

ce = vb.CostEngine()
cache, ind_cache = {}, {}
scen = M.reg_of("pullback_ma__p1__be1r_t__long")
sym = "XAUUSD"
tf = "m15"

s = M.load_any(sym, tf, cache)
ind = vb.indicators(s)
sc = dict(scen)
sc["symbol"] = sym
sc["bias"] = "none"   # v45 run_variant passed bias=None to apply_masks
P = dict(scen["params"])
P["_tf"] = tf
fn = vb.prim.PRIMITIVES.get(scen["primitive"])
sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
sig.setdefault("flags", {})["primitive"] = scen["primitive"]
dirr = vb.apply_masks(s, sc, sig, ind, ce, None)
ratio = M.np.nan_to_num(ind["atr"] / s["c"], nan=0.0)
dirr = M.np.where(ratio >= 0.001, dirr, 0)
trades = vb.replay_fast(s, dirr, sig.get("stop", M.np.zeros(s["n"])),
                        sig.get("flags", {}), sc["exit_family"], ind, None)
trades = vb.gate_filter(ce, sc, trades)
rows = []
adx = ind["adx14"]
for t in trades:
    ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, \
        skipped, _ = t
    c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
    net = gross - c
    rows.append(net / risk_ret if risk_ret > 0 else 0.0)
rs = M.np.array(rows)
gw = rs[rs > 0].sum()
gl = abs(rs[rs <= 0].sum())
mine = {"n": len(rs), "win_rate": round(float((rs > 0).mean()), 6),
        "profit_factor": round(float(gw / gl), 6)}
print("v46 parity run:", mine)
match = (mine["n"] == target["n"]
         and abs(mine["win_rate"] - target["win_rate"]) < 1e-6
         and abs(mine["profit_factor"] - target["profit_factor"]) < 1e-6)
print("PARITY:", "EXACT MATCH" if match else "MISMATCH (disclose verbatim)")

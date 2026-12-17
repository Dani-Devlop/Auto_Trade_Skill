#!/usr/bin/env python3
"""v37 AC4 — EXECUTION ENGINE STRESS & SLIPPAGE SIMULATION ("Black Swan" test).

Pre-declared rules (fixed before results, R10-style):
  - Universe: last 2y of h1 bars (Yahoo GC=F/SI=F; Yahoo 30m>60d is 422-blocked,
    disclosed). Strategies: frozen base + HPO IV-top3 per track (disclosed: the
    HPO top3 failed the AC2 strict degradation bar — they are stress-tested as
    STRATEGY CANDIDATES, not as validated configs).
  - Shock model per simulated run (seed s):
      * Slippage: per side, 1..5 pips, skewed by volatility:
        slip = 1 + 4 * u * min(1, atr_pct / atr_pct_median) pips
        (XAUUSD pip = 0.1, XAGUSD pip = 0.01 — consistent with engine cost-model
        RT scale). Applied adversely to entry AND exit prices.
      * Partial fills: 5% per trade -> only half the position fills -> net_r*0.5.
      * Broker disconnects: each UTC DAY has 2% chance of one event at a random
        bar; a disconnect = 3 consecutive bars. Entries inside a disconnect are
        skipped; exits that would fire inside one are delayed to the reconnect
        bar and executed at that bar's CLOSE (market exit on reconnect; stop/TP
        levels that touched during the blackout do NOT execute — the honest
        degraded-fill model).
  - Gates (pre-declared): survival run passes iff PF > 1.2 AND maxDD < 15%
    computed at the RISK 1% equity basis (engine Amendment A risk basis; the
    0.10% pre-registered rung walk is reported too — it cannot breach 15% below
    ~150R DD and is therefore NOT the gate basis).
  - MC: 25 seeds per config (seed 37 is the headline run).
  - DOWNGRADE rule: a strategy is downgraded to RESEARCH-ONLY if ANY seed
    breaches DD >= 15% OR the median PF across seeds <= 1.2. Ruin is ruin.

Writes /root/v37_data/ac4_stress_{M|N}.json + stress_simulator.py is THIS file.
Bounded <300MB, chunked per track (R19).
"""
import argparse
import json
import pathlib
import sys
import time

import numpy as np

sys.path.insert(0, "/root/ats/scripts")
sys.path.insert(0, "/root")
import v10_battery as vb           # noqa: E402
import v37_ac2_hpo as hp           # noqa: E402

DATA = pathlib.Path("/root/v37_data")
FWD = pathlib.Path("/root/forward_state/data/forward")
PIP = {"XAUUSD": 0.1, "XAGUSD": 0.01}
SEEDS = list(range(37, 37 + 25))


def stats(rs):
    a = np.array(rs, dtype=float)
    n = len(a)
    if n == 0:
        return {"n": 0, "wr": None, "pf": None, "expR": None, "sumR": 0.0}
    gp = float(a[a > 0].sum()); gl = float(-a[a < 0].sum())
    pf = (gp / gl) if gl > 1e-12 else (99.0 if gp > 0 else 0.0)
    return {"n": n, "wr": round(float((a > 0).mean()), 4), "pf": round(min(pf, 99.0), 4),
            "expR": round(float(a.mean()), 4), "sumR": round(float(a.sum()), 3)}


def equity_dd(rs, frac):
    eq = 1.0
    peak = 1.0
    mdd = 0.0
    for r in rs:
        eq *= (1.0 + frac * float(r))
        peak = max(peak, eq)
        mdd = max(mdd, (peak - eq) / peak)
    return round(mdd * 100.0, 4)


def shock_sets(s, atr_pct_med, seed):
    """Pre-generate the shock state for one MC path (deterministic)."""
    rng = np.random.default_rng(seed)
    n = s["n"]
    day_of = s["ts"] // 86400
    days = np.unique(day_of)
    dis_days = days[rng.random(len(days)) < 0.02]
    dis_bars = np.zeros(n, dtype=bool)
    for d in dis_days:
        idx = np.nonzero(day_of == d)[0]
        if len(idx) < 5:
            continue
        b0 = int(idx[rng.integers(0, len(idx))])
        dis_bars[b0:b0 + 3] = True
    slip = 1.0 + 4.0 * rng.random(n) * np.minimum(1.0, s["_atr_pct"] / max(atr_pct_med, 1e-12))
    partial = rng.random(n) < 0.05
    return dis_bars, slip, partial


def shocked_trades(s, trades, dis_bars, slip, partial, sym):
    """Apply the shock model to engine-exact trade tuples. Returns per-trade
    (ts_in, pnl_r_gross_shocked, risk_ret, entry_px, exit_ts) with slippage on
    both fills, blackout skips, reconnect-close delayed exits, partial fills.
    R basis = ORIGINAL stop distance (stop orders were placed pre-shock; the
    slipped entry inflates realized loss per R — conservative by design)."""
    o, c, ts = s["o"], s["c"], s["ts"]
    n = s["n"]
    out = []
    for t in trades:
        ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, sk, _ = t
        i_in = int(np.searchsorted(ts, ts_in)) + 1
        i_ex = int(np.searchsorted(ts, ts_out))
        if risk_ret <= 0 or i_in >= n or dis_bars[min(i_in, n - 1)]:
            continue
        delayed = False
        while i_ex < n and dis_bars[i_ex]:
            i_ex += 1
            delayed = True
        i_ex = min(i_ex, n - 1)
        p_in = o[i_in] + side * PIP[sym] * slip[min(i_in, n - 1)]
        p_ex = (c[i_ex] if delayed else ex) - side * PIP[sym] * slip[i_ex]
        gross_new = side * (p_ex - p_in) / entry
        pnl_r = gross_new / risk_ret
        if partial[min(i_in, n - 1)]:
            pnl_r *= 0.5
        out.append((int(ts[i_in]), float(pnl_r), float(risk_ret), float(p_in), int(ts[i_ex])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", required=True, choices=["M", "N"])
    a = ap.parse_args()
    cfg = hp.CFG[a.track]
    sym = cfg["symbol"]

    merged, added = hp.corrected_cot()
    vb.COT = DATA / ("cot_corrected_%s.json" % a.track)
    if not vb.COT.exists():
        vb.COT.write_text(json.dumps(merged, indent=1) + "\n")
    vb.TRADES = FWD / "trades"
    ce = vb.CostEngine()
    vb.HIST = DATA
    s = vb.load_series(sym, "h1")
    assert s is not None and s["n"] > 4000
    ind = vb.indicators(s)
    with np.errstate(all="ignore"):
        atr_pct = ind["atr"] / s["c"]
    s["_atr_pct"] = atr_pct
    atr_med = float(np.nanmedian(atr_pct))

    evals = [("base_frozen", cfg["base_params"])]
    hp_path = DATA / ("hpo_results_%s.json" % a.track)
    if hp_path.exists():
        hpres = json.loads(hp_path.read_text())
        for i, t3 in enumerate(hpres.get("top3_by_innerval", [])[:3]):
            evals.append(("hpo_top%d" % (i + 1), t3["params"]))

    results = []
    for name, params in evals:
        P = {k: v for k, v in params.items() if k not in ("adx_th", "exit_family", "cot_z_th")}
        sig = (hp.p_breakout_pullback_hpo if a.track == "M" else hp.p_trend_3rules_hpo)(
            s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
        dirr = hp.hpo_masks(s, sig, ind, cfg["regime_mode"], params["adx_th"])
        trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                                sig.get("flags", {}), params["exit_family"], ind, None)
        if a.track == "N":
            trades = hp.cgate_th(ce, sym, trades, params.get("cot_z_th", 0.0))
        base_rows = []
        for t in trades:
            ts_in, side, entry, ex, gross, pnl_r_raw, risk_ret, hold, hour_in, ts_out, sk, _ = t
            c = ce.trade_cost_frac(sym, entry, ts_in, ts_out, 1.0)
            base_rows.append((gross - c) / risk_ret)
        st_static = stats(base_rows)
        runs = []
        for sd in SEEDS:
            dis_bars, slip, partial = shock_sets(s, atr_med, sd)
            sh = shocked_trades(s, trades, dis_bars, slip, partial, sym)
            rows = []
            for (ts_in, pnl_gross, risk_ret, entry_px, ex_ts) in sh:
                c = ce.trade_cost_frac(sym, entry_px, ts_in, ex_ts, 1.0)
                rows.append(pnl_gross - c / risk_ret)
            dd1 = equity_dd(rows, 0.01)
            dd_rung = equity_dd(rows, 0.001)
            st = stats(rows)
            runs.append({"seed": sd, "stats": st, "dd_pct_at_1pct_risk": dd1,
                         "dd_pct_at_0.10pct_rung": dd_rung,
                         "pass": bool(st["pf"] is not None and st["pf"] > 1.2 and dd1 < 15.0)})
        pfs = [r["stats"]["pf"] for r in runs if r["stats"]["pf"] is not None]
        dds = [r["dd_pct_at_1pct_risk"] for r in runs]
        med_pf = float(np.median(pfs)) if pfs else None
        worst_dd = max(dds) if dds else None
        downgrade = bool((worst_dd is not None and worst_dd >= 15.0) or
                         (med_pf is not None and med_pf <= 1.2))
        results.append({
            "config_name": name, "params": params,
            "static_clean": {**st_static, "dd_pct_at_1pct_risk": equity_dd(base_rows, 0.01)},
            "mc_runs": runs,
            "median_pf": (round(med_pf, 4) if med_pf else None),
            "worst_seed_dd_pct_1pct": worst_dd,
            "pass_rate": round(float(np.mean([r["pass"] for r in runs])), 4) if runs else None,
            "downgraded_research_only": downgrade,
        })
        print("%s %s static PF=%s | MC median PF=%s worstDD%%=%.2f pass_rate=%.2f DOWNGRADED=%s" %
              (a.track, name, st_static["pf"], med_pf, worst_dd or 0.0,
               results[-1]["pass_rate"], downgrade), flush=True)

    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "track": a.track, "symbol": sym, "tf": "h1", "rows": int(s["n"]),
           "seeds": len(SEEDS),
           "predeclared_rules": [
               "slippage 1-5 pips/side vol-skewed; partial fill 5% -> net_r*0.5",
               "disconnect: 2%/day, 3 bars, entries skipped, exits delayed to reconnect close",
               "gate: PF>1.2 AND maxDD<15% at RISK 1% equity basis (0.10% rung reported, not gate basis)",
               "DOWNGRADE to RESEARCH-ONLY if any seed DD>=15% OR median PF<=1.2"],
           "cot_merge_fixed": {"forward_weeks_added": added},
           "results": results}
    (DATA / ("ac4_stress_%s.json" % a.track)).write_text(json.dumps(out, indent=1) + "\n")
    print("WROTE %s" % (DATA / ("ac4_stress_%s.json" % a.track)), flush=True)


if __name__ == "__main__":
    main()

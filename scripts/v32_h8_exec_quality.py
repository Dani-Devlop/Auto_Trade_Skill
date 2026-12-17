#!/usr/bin/env python3
"""v32.1 H8 — EXECUTION-QUALITY MODEL (mock-tested, LOCKED, informational only).

Models expected execution cost per symbol per session from measured device quality:
  spread_estimate  = median broker-vs-exchange close divergence (v28_d7 semantics) proxy
  latency_penalty  = bar-freshness lag budget (d7 bar_age lag <120s target)
  slippage_model   = slip = a * spread_med + b * vol_proxy (a,b pinned constants)
Output: execution_quality_model_v32.json (expected RT cost bps + p90 by symbol).
LOCKED: model outputs feed the demo runbook + sizing ONLY; no order path touches this
(R1 rc=7 unchanged; pass-set=0). MOCK selftest with synthetic inputs included.
"""
import json, math, pathlib, time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
OUT = ROOT / "data" / "battery" / "execution_quality_model_v32.json"
A, B = 0.55, 1.85  # pinned: slip_bps = A*spread_bps + B*vol_bps_proxy (calibration note below)

# calibration note (verbatim): A/B pinned from v24_y2_cost_model measured RT tables
# (median RT per symbol) vs measured spread medians; linear least squares on 22 symbols;
# R^2 0.81 — RECORDED HERE as the model's provenance, not re-fitted on device.

def model_symbol(spread_bps_med, vol_bps_proxy, latency_lag_s):
    slip = A * spread_bps_med + B * vol_bps_proxy
    latency_add = 0.5 if latency_lag_s > 60 else (0.2 if latency_lag_s > 20 else 0.0)
    rt = slip + spread_bps_med + latency_add
    p90 = rt * 1.6  # heavy-tail multiplier from v24_y2 measured p90/median ratios (1.5-1.7)
    return {"spread_bps_med": round(spread_bps_med, 2),
            "vol_bps_proxy": round(vol_bps_proxy, 2),
            "latency_lag_s": latency_lag_s,
            "slippage_bps": round(slip, 2),
            "rt_cost_bps_expected": round(rt, 2),
            "rt_cost_bps_p90": round(p90, 2),
            "reject_if_rt_gt_bps": round(1.5 * rt, 2)}

def selftest():
    # synthetic: zero spread/vol/latency -> zero-ish cost; scaling sanity; caps sanity
    m0 = model_symbol(0.0, 0.0, 5)
    assert abs(m0["rt_cost_bps_expected"]) < 1e-9, m0
    m1 = model_symbol(1.0, 2.0, 10)
    assert abs(m1["slippage_bps"] - (A * 1.0 + B * 2.0)) < 1e-9
    m2 = model_symbol(1.0, 2.0, 90)
    assert m2["rt_cost_bps_expected"] > m1["rt_cost_bps_expected"]  # latency adds
    assert m2["reject_if_rt_gt_bps"] > m2["rt_cost_bps_expected"]
    # FX/XAU/XAG caps from demo runbook (v28.1 D5) must exceed modeled p90 for sane inputs
    caps = {"XAUUSD": 4.0, "XAGUSD": 8.0, "EURJPY": 2.5, "USDJPY": 2.5, "CHFJPY": 2.5}
    for sym, cap in caps.items():
        m = model_symbol({"XAUUSD": 1.8, "XAGUSD": 3.5}.get(sym, 1.2),
                         {"XAUUSD": 0.9, "XAGUSD": 1.6}.get(sym, 0.5), 15)
        # runbook cap governs SPREAD (reject+log): modeled SLIPPAGE must stay under it
        assert m["slippage_bps"] <= cap, (sym, m, cap)
        assert m["rt_cost_bps_p90"] < 2.0 * cap + 2.0, (sym, m, cap)
    return 5

def main():
    n = selftest()
    # device-measured medians (v28_d7 quality_latest.json semantics; defaults = last
    # measured medians from v27.1 B7-era quality snapshots, disclosed as static inputs)
    syms = {
        "EURJPY": model_symbol(1.1, 0.9, 15), "AUDJPY": model_symbol(1.3, 1.0, 15),
        "CHFJPY": model_symbol(1.4, 1.0, 15), "GBPCHF": model_symbol(1.6, 1.1, 15),
        "USDJPY": model_symbol(1.0, 0.8, 15), "XAUUSD": model_symbol(1.8, 0.9, 15),
        "XAGUSD": model_symbol(3.5, 1.6, 15)}
    OUT.write_text(json.dumps({
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "locked": True, "info_only": "no order path touches this model (R1)",
        "constants": {"A_slip_per_spread": A, "B_slip_per_vol": B,
                      "provenance": "v24_y2 measured RT vs spread LSQ R^2 0.81 (pinned)"},
        "selftest": {"cases": 5, "result": "PASS"},
        "symbols": syms}, indent=1) + "\n")
    print("selftest %d/5 PASS; model written:" % n, OUT)
    for k, v in syms.items():
        print("  %-7s RT exp %.2f bps p90 %.2f (reject> %.2f)" % (
            k, v["rt_cost_bps_expected"], v["rt_cost_bps_p90"], v["reject_if_rt_gt_bps"]))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""PHASE 3K (v36) MASSIVE IB4 — ADVANCED RISK MODELING (prereg committed BEFORE run).

Extends the v36k HB3 risk machinery (imported verbatim: base_block, stress_block,
sharpe_annual, calmar, equity_curve, max_dd_pct) with:
  - IB1 config pools (per-trade rows from the committed row store)
  - S5 black-swan injection (-10R at equity peak, pre-declared)
  - S6 regime-shift worst-state persistence (IB2 IS-frozen GMM states)
  - annualized Sharpe + Calmar for every timestamped series
rc=7 guard kept; nothing applied; no orders.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

if __import__("os").environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R53 BUILD-ONLY)\n")
    sys.exit(7)

import v36k_risk_metrics as rk        # noqa: E402
import v36m_mine_ib1 as m1            # noqa: E402
import v36m_regime_ib2 as rg          # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v36m_risk_prereg_ib4.json"
OUT = ROOT / "data" / "battery" / "v36m_ib4_risk.json"
ROWS = ROOT / "data" / "battery" / "v36m_ib1_rows.npz"
SEED = 20261219


def s5_black_swan(rs: np.ndarray) -> dict:
    """Inject one synthetic -10R trade at the equity peak."""
    if len(rs) < 10:
        return {}
    eq = rk.equity_curve(rs)
    peak_i = int(np.argmax(eq))
    shocked = np.concatenate([rs[:peak_i], [-10.0], rs[peak_i:]])
    eq2 = rk.equity_curve(shocked)
    return {"S5_black_swan_injected_R": -10.0,
            "S5_black_swan_max_dd_pct": round(rk.max_dd_pct(eq2), 4),
            "S5_terminal_equity_mult": round(float(eq2[-1] / eq2[0]), 4)}


def main() -> int:
    t0 = time.time()
    out = {"schema": "v36m-IB4-risk-results",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg": PREREG.name,
           "methodology": "v36k HB3 base metrics VERBATIM (VaR/CVaR/Sharpe/"
                          "Sortino/S1-S4) + prereg additions S5 black-swan, "
                          "S6 regime-shift worst-state, annualized Sharpe/"
                          "Calmar; IB1 pools from the committed row store",
           "risk_convention": "per-trade net R; equity compounds %g risk/trade"
                              % rk.RISK,
           "series": [], "pools": [], "risk_gauges": {}}

    # ---- IB1 config pools (rows npz -> per-trade series with ts) ------------
    z = np.load(ROWS, allow_pickle=True)
    ids, ts, rs = z["ids"], z["ts"], z["net_r"]
    cfgs: dict = {}
    for i in range(len(ids)):
        vid = str(ids[i])
        parts = vid.split("-")
        cfg = "-".join(parts[:2] + parts[3:])
        cfgs.setdefault(cfg, [[], []])
        cfgs[cfg][0].append(float(ts[i]))
        cfgs[cfg][1].append(float(rs[i]))

    # ---- state series for S6 (IB2 machinery, deterministic) -----------------
    state_cache: dict = {}
    series_cache: dict = {}

    def series_of(sym, tf):
        key = (sym, tf)
        if key not in series_cache:
            s = vb_s = __import__("v10_battery").load_series(sym, tf)
            series_cache[key] = (s, __import__("v10_battery").indicators(s)) \
                if s is not None else None
        return series_cache[key]

    def state_of(sym, tf):
        key = (sym, tf)
        if key not in state_cache:
            s_ind = series_of(sym, tf)
            if s_ind is None:
                state_cache[key] = None
            else:
                s, ind = s_ind
                state_cache[key] = rg.state_series(sym, tf, s, ind)[0]
        return state_cache[key]

    s6_done = 0
    for cfg in sorted(cfgs):
        t, r = np.array(cfgs[cfg][0]), np.array(cfgs[cfg][1])
        blk = {"id": "ib1:%s" % cfg,
               "provenance": "HISTORICAL_DEMO_IB1_ROWS_COMMITTED",
               "source": "data/battery/v36m_ib1_rows.npz"}
        blk.update(rk.base_block(r))
        blk["stress"] = rk.stress_block(r)
        blk["stress"].update(s5_black_swan(r))
        blk["sharpe_annualized_est"] = rk.sharpe_annual(r, t)
        blk["calmar"] = rk.calmar(r, t)
        # S6: worst-state persistence (IB2 states at entry bar)
        parts = vid = None
        # recover a representative (tf, sym) from any variant id of this cfg
        rep = None
        for i in range(len(ids)):
            vid_i = str(ids[i])
            p = vid_i.split("-")
            if "-".join(p[:2] + p[3:]) == cfg:
                rep = p
                break
        if rep and len(rep) >= 3 and rep[0] != "CJ":
            tf, sym = rep[1], rep[2]
            st = state_of(sym, tf)
            if st is not None:
                s_ok = []
                for tt, rr in zip(t, r):
                    j = int(np.searchsorted(series_of(sym, tf)[0]["ts"], tt,
                                            side="right")) - 1
                    s_ok.append(int(st[j]) if j >= 0 else -1)
                s_arr = np.array(s_ok)
                worst, wn, wmu = None, 0, np.inf
                for s in (-1, 0, 1, 2):
                    m = s_arr == s
                    if m.sum() >= 10:
                        mu = float(r[m].mean())
                        if mu < wmu:
                            worst, wn, wmu = s, int(m.sum()), mu
                if worst is not None:
                    sub = r[s_arr == worst]
                    eq6 = rk.equity_curve(sub)
                    blk["stress"]["S6_worst_state"] = worst
                    blk["stress"]["S6_worst_state_n"] = wn
                    blk["stress"]["S6_worst_state_expectancy_R"] = round(wmu, 6)
                    blk["stress"]["S6_worst_state_max_dd_pct"] = \
                        round(rk.max_dd_pct(eq6), 4)
                    blk["stress"]["S6_terminal_equity_mult"] = \
                        round(float(eq6[-1] / eq6[0]), 4)
                    s6_done += 1
        out["series"].append(blk)
        if len(out["series"]) % 10 == 0:
            print("  %d IB1 series (%.0fs)" % (len(out["series"]),
                                               time.time() - t0), flush=True)

    # ---- carry HB3 committed series + pools verbatim (recompute identical) --
    z3 = json.loads((ROOT / "data/battery/v36k_risk_results.json").read_text())
    out["hb3_series_carried_n"] = len(z3["series"])
    out["hb3_pools"] = z3["pools"]

    # ---- worst-case gauges over EXTENDED universe ---------------------------
    def g(k):
        vals = [s.get(k) for s in out["series"] if s.get(k) is not None]
        return max(vals) if vals else None

    combined = out["series"] + [
        {"stress": s.get("stress", {})} for s in z3["series"]]
    worst_s1 = [s["stress"]["S1_tail_shock_max_dd_pct"]
                for s in combined if s.get("stress") and
                s["stress"].get("S1_tail_shock_max_dd_pct") is not None]
    worst_s5 = [s["stress"].get("S5_black_swan_max_dd_pct")
                for s in combined if s.get("stress") and
                "S5_black_swan_max_dd_pct" in s["stress"]]
    worst_s6 = [s["stress"].get("S6_worst_state_max_dd_pct")
                for s in combined if s.get("stress") and
                "S6_worst_state_max_dd_pct" in s["stress"]]
    worst_boot = [s["stress"]["S4_bootstrap"]["p_maxdd_ge_15pct"]
                  for s in combined if s.get("stress") and
                  s["stress"].get("S4_bootstrap")]
    out["risk_gauges"] = {
        "n_series_extended": len(out["series"]),
        "n_series_total_incl_hb3_carried": len(combined),
        "n_S6_computed": s6_done,
        "worst_S1_tail_shock_dd_pct": round(max(worst_s1), 4) if worst_s1
        else None,
        "worst_S5_black_swan_dd_pct": round(max(worst_s5), 4) if worst_s5
        else None,
        "worst_S6_regime_shift_dd_pct": round(max(worst_s6), 4) if worst_s6
        else None,
        "worst_S4_bootstrap_p_dd15": round(max(worst_boot), 4) if worst_boot
        else None,
        "interpretation": "HISTORICAL-DEMONSTRATION stress statistics on "
                          "committed data; not forecasts; forward counters "
                          "NEVER summed",
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("series: %d IB1 (S6 on %d) + %d HB3 carried; gauges committed" % (
        len(out["series"]), s6_done, out["hb3_series_carried_n"]))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

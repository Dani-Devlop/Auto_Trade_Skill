#!/usr/bin/env python3
"""PHASE 3K (v36) HB3 ADVANCED RISK MODELING — VaR/CVaR/stress/Sharpe/Sortino/Calmar.

Pre-declared methodology (committed here BEFORE the numbers it produces):
  Universe (committed artifacts only; provenance labels carried in output):
    A. trackd_v25_oos_pnl.npz      — HISTORICAL_OOS per-trade R arrays (TD-01..TD-20)
    B. tracke_v27_oos_pnl.npz      — HISTORICAL_OOS (4 scenarios)
    C. tracke_b2_oos_pnl.npz       — HISTORICAL_OOS (8 scenarios)
    D. shadow validation journal   — MOCK_SANDBOX_VALIDATION fills (R52; negative
                                     expectancy BY DESIGN — validates ENGINE not edge)
    E. HB1 grid (v36k prereg da87cbc) — HISTORICAL pooled per-config R-series,
                                     recomputed here from the committed store
                                     (deterministic, same engine/seed path)
  Conventions (v10 engine verbatim): per-trade net R; equity curve compounds
  1% risk per trade: eq *= (1 + RISK * r), RISK = v10_battery.RISK = 0.01.
  Metrics per series:
    n, win_rate, profit_factor, expectancy_R, max_dd_pct (equity-convention)
    VaR95/99  historical  = -quantile(R, 0.05/0.01)         (positive = loss)
    VaR95/99  parametric  = -(mu - z*sigma), z = 1.645 / 2.326 (normal approx,
                            disclosed as approximation; trade R is fat-tailed)
    CVaR95/99            = mean(R in worst 5%/1% tail) negated
    Sharpe               = per-trade mean/std; ANNUALIZED only where timestamps
                           exist (trades-per-year from observed span); npz
                           ledgers carry no timestamps -> per-trade Sharpe only
    Sortino              = mean / sqrt(mean(min(r,0)^2))
    Calmar               = annualized compounded return% / maxDD% (timestamps
                           required, else null)
  Stress (mechanical, pre-declared):
    S1 tail-shock: R below the series 1st percentile replaced by 2x itself
                   (gap-through-stop doubling) -> recomputed maxDD
    S2 no-persistence: best 5% of trades removed (right-censor luck) -> maxDD
    S3 cost-stress x3: ONLY where costs are recomputable (HB1 configs, via
                       v10 CostEngine with 3x cost multiplier) — scope disclosed;
                       npz/shadow series excluded (no per-trade cost inputs)
    S4 bootstrap ruin: 1000 resamples with replacement (seed 20261219);
                       P(maxDD >= 15%), P(terminal equity < start), 5th-pct
                       terminal equity multiple
  Rules: forward counters NEVER summed (R10/R16); every block carries its
  provenance label; no orders (R1/R52); results feed dashboard v2 (HB6) via
  the top-level "risk_gauges" block.
"""
from __future__ import annotations

import csv
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb          # noqa: E402
import v36k_mine_hb1 as m1        # noqa: E402

OUT = ROOT / "data" / "battery" / "v36k_risk_results.json"
SEED = 20261219
RISK = vb.RISK
Z = {95: 1.645, 99: 2.326}


def equity_curve(rs: np.ndarray) -> np.ndarray:
    eq = np.empty(len(rs) + 1)
    eq[0] = 10000.0
    for i, r in enumerate(rs):
        eq[i + 1] = eq[i] * (1 + RISK * float(r))
    return eq


def max_dd_pct(eq: np.ndarray) -> float:
    peak = np.maximum.accumulate(eq)
    return float(((peak - eq) / peak).max()) * 100


def base_block(rs: np.ndarray) -> dict:
    rs = np.asarray(rs, dtype=np.float64)
    n = len(rs)
    mu = float(rs.mean()) if n else 0.0
    sd = float(rs.std(ddof=1)) if n > 1 else 0.0
    gw = rs[rs > 0].sum()
    gl = abs(rs[rs <= 0].sum())
    out = {"n": n, "mean_R": round(mu, 6), "std_R": round(sd, 6),
           "win_rate": round(float((rs > 0).mean()), 6) if n else None,
           "profit_factor": round(float(gw / gl), 6) if gl > 0 else
                            (999.0 if gw > 0 else 0.0),
           "sum_R": round(float(rs.sum()), 4)}
    if n:
        eq = equity_curve(rs)
        out["max_dd_pct"] = round(max_dd_pct(eq), 4)
        for lvl in (95, 99):
            q = float(np.quantile(rs, (100 - lvl) / 100.0))
            tail = rs[rs <= np.quantile(rs, (100 - lvl) / 100.0)]
            out["var%d_hist_R" % lvl] = round(-q, 4)
            out["var%d_param_R" % lvl] = round(-(mu - Z[lvl] * sd), 4)
            out["cvar%d_R" % lvl] = round(-float(tail.mean()), 4) if len(tail) else None
        if sd > 0:
            out["sharpe_per_trade"] = round(mu / sd, 4)
        dstd = float(np.sqrt(np.mean(np.minimum(rs, 0.0) ** 2)))
        if dstd > 0:
            out["sortino_per_trade"] = round(mu / dstd, 4)
        out["worst_trade_R"] = round(float(rs.min()), 4)
        out["best_trade_R"] = round(float(rs.max()), 4)
    return out


def sharpe_annual(rs: np.ndarray, ts: np.ndarray) -> float | None:
    if len(rs) < 30 or len(ts) != len(rs):
        return None
    sd = float(rs.std(ddof=1))
    if sd <= 0:
        return None
    span_years = (ts[-1] - ts[0]) / (365.25 * 86400.0)
    if span_years <= 0:
        return None
    tpy = len(rs) / span_years
    return round(float(rs.mean()) / sd * np.sqrt(tpy), 3)


def calmar(rs: np.ndarray, ts: np.ndarray) -> float | None:
    if len(rs) < 30 or len(ts) != len(rs):
        return None
    span_years = (ts[-1] - ts[0]) / (365.25 * 86400.0)
    if span_years <= 0:
        return None
    eq = equity_curve(rs)
    ann = (eq[-1] / eq[0]) ** (1 / span_years) - 1
    mdd = max_dd_pct(eq)
    if mdd <= 0:
        return None
    return round(float(ann * 100 / mdd), 3)


def stress_block(rs: np.ndarray, ts: np.ndarray | None = None,
                 costs_x3: list | None = None) -> dict:
    rs = np.asarray(rs, dtype=np.float64)
    out = {}
    # S1 tail-shock: worst 1% doubled (gap-through-stop)
    if len(rs) >= 20:
        thr = np.quantile(rs, 0.01)
        shocked = np.where(rs < thr, rs * 2.0, rs)
        out["S1_tail_shock_max_dd_pct"] = round(max_dd_pct(equity_curve(shocked)), 4)
        out["S1_tail_shock_n_affected"] = int((rs < thr).sum())
    # S2 no-persistence: drop best 5%
    if len(rs) >= 20:
        k = max(1, int(round(len(rs) * 0.05)))
        cut = np.sort(rs)[:-k]
        out["S2_drop_best5pct_max_dd_pct"] = round(max_dd_pct(equity_curve(cut)), 4)
        eq2 = equity_curve(cut)
        out["S2_terminal_equity_mult"] = round(float(eq2[-1] / eq2[0]), 4)
    # S3 cost-stress x3 (only where caller supplied re-computed Rs)
    if costs_x3 is not None:
        cx = np.asarray(costs_x3, dtype=np.float64)
        out["S3_costs_x3_max_dd_pct"] = round(max_dd_pct(equity_curve(cx)), 4)
        out["S3_costs_x3_expectancy_R"] = round(float(cx.mean()), 6)
    # S4 bootstrap ruin (1000 resamples, seed 20261219)
    if len(rs) >= 20:
        rng = np.random.RandomState(SEED)
        n = len(rs)
        dds = np.empty(1000)
        terms = np.empty(1000)
        for b in range(1000):
            sample = rs[rng.randint(0, n, n)]
            eq = equity_curve(sample)
            dds[b] = max_dd_pct(eq)
            terms[b] = eq[-1] / eq[0]
        out["S4_bootstrap"] = {
            "n_resamples": 1000, "seed": SEED,
            "p_maxdd_ge_15pct": round(float((dds >= 15.0).mean()), 4),
            "p_terminal_below_start": round(float((terms < 1.0).mean()), 4),
            "terminal_mult_p05": round(float(np.quantile(terms, 0.05)), 4),
            "maxdd_p95_pct": round(float(np.quantile(dds, 0.95)), 4),
        }
    return out


def main() -> int:
    t0 = time.time()
    out = {"schema": "v36k-HB3-risk-results",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "methodology": "see scripts/v36k_risk_metrics.py header (pre-declared, committed)",
           "risk_convention": "per-trade net R; equity compounds %g risk/trade" % RISK,
           "series": [], "pools": [], "risk_gauges": {}}

    # ---------- A/B/C: committed npz OOS ledgers ----------
    npz_files = [("trackd_v25", ROOT / "data/battery/trackd_v25_oos_pnl.npz"),
                 ("tracke_v27", ROOT / "data/battery/tracke_v27_oos_pnl.npz"),
                 ("tracke_b2", ROOT / "data/battery/tracke_b2_oos_pnl.npz")]
    pool_buf = {}
    for tag, path in npz_files:
        z = np.load(path)
        for key in sorted(z.files):
            rs = z[key]
            blk = {"id": "%s:%s" % (tag, key), "provenance": "HISTORICAL_OOS_NPZ",
                   "source": str(path.relative_to(ROOT))}
            blk.update(base_block(rs))
            blk["stress"] = stress_block(rs)
            out["series"].append(blk)
            pool_buf.setdefault(tag, []).append(rs)

    # ---------- D: shadow MOCK validation fills ----------
    curve = ROOT / "data/forward/shadow/validation/shadow_pnl_curve.csv"
    rows = list(csv.DictReader(curve.open()))
    rs_sh = np.array([float(r["pnl_r"]) for r in rows])
    ts_sh = np.array([time.mktime(time.strptime(
        r["ts_utc"], "%Y-%m-%dT%H:%M:%SZ")) - time.timezone for r in rows])
    blk = {"id": "shadow_mock_validation", "provenance": "MOCK_SANDBOX_VALIDATION_R52",
           "source": "data/forward/shadow/validation/shadow_pnl_curve.csv"}
    blk.update(base_block(rs_sh))
    blk["sharpe_annualized_est"] = sharpe_annual(rs_sh, ts_sh)
    blk["calmar"] = calmar(rs_sh, ts_sh)
    blk["stress"] = stress_block(rs_sh)
    blk["note"] = "negative expectancy BY DESIGN (engine validation, not edge)"
    out["series"].append(blk)

    # ---------- E: HB1 config pooled R-series (recompute, deterministic) ----
    prereg = json.loads((ROOT / "docs/preregistration/v36k_mining_prereg_hb1.json").read_text())
    ce = vb.CostEngine()
    import v36k_parallel_mine as par
    variants, cache = par.build_grid(prereg, ce)
    z = prereg["hypotheses"]["Z_mtf_h1_trend_confirmed_pullback"]
    need = sorted({(v["sym"], v["tf"]) for v in variants} |
                  {(v["lead_pair"]["lead"], "h1") for v in variants if v.get("lead_pair")} |
                  {(s, "h1") for s in z["symbols"]})
    for sym, tf in need:
        if (sym, tf) not in cache:
            s = vb.load_series(sym, tf)
            cache[(sym, tf)] = (s, vb.indicators(s)) if s is not None else None
    z_trend = {}
    for sym in z["symbols"]:
        h1s = cache[(sym, "h1")][0]
        for tl in z["h1_trend_lens"]:
            z_trend[(sym, tl)] = {"h1": h1s, "ema": m1.ema(h1s["c"], tl), "len": tl}

    def variant_rows_xk(v, mult):
        """Re-run one variant with cost multiplier mult (1 or 3).
        Returns list of (ts_in, net_r)."""
        orig = vb.CostEngine.trade_cost_frac

        def xk(self, symbol, entry, t0, t1, lots=1.0, _o=orig, _m=mult):
            return _m * _o(self, symbol, entry, t0, t1, lots)

        try:
            vb.CostEngine.trade_cost_frac = xk
            s, ind = cache[(v["sym"], v["tf"])]
            lead = None
            if v.get("lead_pair"):
                ls = cache[(v["lead_pair"]["lead"], "h1")]
                lead = {"ts": ls[0]["ts"], "c": ls[0]["c"], "k": v["k"]}
            h1g = z_trend.get((v["sym"], v["h1g_len"])) if v.get("h1g_len") else None
            res = m1.run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce,
                                 vol_thr=v["vol_thr"], session=v["session"],
                                 lead=lead, h1g=h1g)
            return [(r[0], r[1]) for r in res.get("_rows", [])]
        finally:
            vb.CostEngine.trade_cost_frac = orig

    cfg_rows: dict = {}
    cfg_rows_x3: dict = {}
    for v in variants:
        for ts_r in variant_rows_xk(v, 1):
            cfg_rows.setdefault(v["cfg"], []).append(ts_r)
        for r1 in variant_rows_xk(v, 3):
            cfg_rows_x3.setdefault(v["cfg"], []).append(r1[1])

    for cfg_id in sorted(cfg_rows):
        arr = np.array(cfg_rows[cfg_id], dtype=np.float64)
        rs = arr[:, 1]
        blk = {"id": "hb1:%s" % cfg_id, "provenance": "HISTORICAL_HB1_RECOMPUTE",
               "source": "prereg v36k_mining_prereg_hb1.json @ da87cbc"}
        blk.update(base_block(rs))
        blk["sharpe_annualized_est"] = sharpe_annual(rs, arr[:, 0])
        blk["calmar"] = calmar(rs, arr[:, 0])
        blk["stress"] = stress_block(rs, costs_x3=cfg_rows_x3[cfg_id])
        out["series"].append(blk)

    # ---------- pools ----------
    for tag, arrs in pool_buf.items():
        pool = np.concatenate(arrs)
        blk = {"id": "pool:%s" % tag, "provenance": "HISTORICAL_OOS_NPZ",
               "members": len(arrs)}
        blk.update(base_block(pool))
        blk["stress"] = stress_block(pool)
        out["pools"].append(blk)

    # ---------- top-level risk gauges (dashboard v2 hook, HB6) ----------
    worst_var99 = min((s.get("var99_hist_R") for s in out["series"]
                       if s.get("var99_hist_R") is not None), default=None)
    worst_cvar99 = min((s.get("cvar99_R") for s in out["series"]
                        if s.get("cvar99_R") is not None), default=None)
    worst_stress_dd = max((s["stress"].get("S1_tail_shock_max_dd_pct", 0) for s in out["series"]),
                          default=0)
    worst_boot_ruin = max((s["stress"].get("S4_bootstrap", {}).get("p_maxdd_ge_15pct", 0)
                           for s in out["series"]), default=0)
    out["risk_gauges"] = {
        "worst_var99_hist_R_across_series": worst_var99,
        "worst_cvar99_R_across_series": worst_cvar99,
        "worst_S1_tail_shock_dd_pct": round(worst_stress_dd, 4),
        "worst_bootstrap_p_ruin15": round(worst_boot_ruin, 4),
        "labels": "HISTORICAL + MOCK_SANDBOX_VALIDATION only; forward counters "
                  "not included (never summed); no orders",
    }

    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("series: %d, pools: %d (%.0fs)"
          % (len(out["series"]), len(out["pools"]), time.time() - t0))
    print(json.dumps(out["risk_gauges"], indent=1))
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

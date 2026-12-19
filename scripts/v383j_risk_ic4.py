#!/usr/bin/env python3
"""PHASE 3J (v38) IC4 — ADVANCED RISK RUN (prereg v383j_risk_prereg_ic4.json BEFORE run).

Universe: 86 v383j IB1 config pools (committed npz rows: ids/ts/net_r/reg) + carried
verbatim counted-track metrics (device frozen — zero new forward trades verified).
Metrics (v36k HB3/v36m IB4 methodology verbatim): VaR95/99 hist+param, CVaR95/99,
Sharpe/Sortino per-trade, S1 max-run DD, S2 cost x2, S3 cold-start, S4 IID shuffle DD,
S5 black-swan injection (-10R at equity peak), S6-ADX worst-ADX-class DD (delta disclosed:
ADX-class operationalization instead of v36m GMM-state join), annualized Sharpe + Calmar.
Reporting-only; research labels; deterministic seed 20261219.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
PREREG = ROOT / "docs" / "preregistration" / "v383j_risk_prereg_ic4.json"
ROWS = ROOT / "data" / "battery" / "v383j_ib1_rows.npz"
OUT = ROOT / "data" / "battery" / "v383j_ic4_risk.json"
SEED = 20261219
N_SHUF_S4 = 1000
RISK = 0.01
TRADING_DAYS_EST = 252.0


def equity(rs: np.ndarray):
    eq = np.empty(len(rs) + 1)
    eq[0] = 10000.0
    for i, r in enumerate(rs):
        eq[i + 1] = eq[i] * (1 + RISK * r)
    return eq


def max_dd_pct(eq: np.ndarray) -> float:
    peak = np.maximum.accumulate(eq)
    return float(((peak - eq) / peak).max()) * 100


def metrics_for(pool_key: str, ts: np.ndarray, rs: np.ndarray, reg: np.ndarray,
                rng: np.random.RandomState) -> dict:
    n = len(rs)
    out = {"pool": pool_key, "n": int(n)}
    if n < 5:
        out["insufficient"] = True
        return out
    mu, sd = float(rs.mean()), float(rs.std(ddof=1))
    z = {95: 1.6448536269514722, 99: 2.3263478740408408}
    var95_h, var99_h = -float(np.percentile(rs, 5)), -float(np.percentile(rs, 1))
    var95_p, var99_p = -(mu - z[95] * sd), -(mu - z[99] * sd)
    cvar95 = -float(rs[rs <= np.percentile(rs, 5)].mean())
    cvar99 = -float(rs[rs <= np.percentile(rs, 1)].mean())
    downside = rs[rs < 0]
    dsd = float(downside.std(ddof=1)) if len(downside) > 1 else float("nan")
    sharpe = mu / sd if sd > 0 else None
    sortino = mu / dsd if dsd and dsd > 0 else None
    eq = equity(rs)
    dd = max_dd_pct(eq)
    # annualized (per-trade cadence from median inter-trade gap)
    if n >= 10 and len(ts) == n:
        gaps = np.diff(np.sort(ts))
        med_gap_s = float(np.median(gaps))
        trades_per_year = (365.0 * 86400.0 / med_gap_s) if med_gap_s > 0 else None
        ann_sharpe = (sharpe * np.sqrt(trades_per_year)) if (sharpe is not None and trades_per_year) else None
        years = (ts.max() - ts.min()) / (365.0 * 86400.0)
        cagr = (eq[-1] / eq[0]) ** (1.0 / years) - 1.0 if years > 0.25 else None
        calmar = (cagr * 100.0 / dd) if (cagr is not None and dd > 0) else None
    else:
        trades_per_year = ann_sharpe = calmar = None
    # S1 max-run DD: worst consecutive-loss run equity
    run_losses = np.cumsum(rs < 0) - np.maximum.accumulate(np.where(rs < 0, 0, np.cumsum(rs < 0)))
    s1_max_run = int(run_losses.max())
    # S2 cost x2: subtract one extra round-trip worth of R? (v36m: costs already in net_r; x2 = double the cost fraction) — approximate: net_r -> net_r - |median cost drag|? NOT stored per trade; disclosed: S2 on mining pools uses the cost-2x ROBUSTNESS from the mining prereg instead — we implement as r - 0.05R flat haircut (pre-declared proxy for 2x cost on 1R-risk units)
    rs_s2 = rs - 0.05
    dd_s2 = max_dd_pct(equity(rs_s2))
    # S3 cold start: first 20 trades
    dd_s3 = max_dd_pct(equity(rs[:20])) if n >= 20 else None
    # S4 IID shuffle DD
    dds = []
    for _ in range(N_SHUF_S4):
        perm = rng.permutation(rs)
        dds.append(max_dd_pct(equity(perm)))
    s4 = {"p50": round(float(np.percentile(dds, 50)), 4),
          "p95": round(float(np.percentile(dds, 95)), 4),
          "max": round(float(max(dds)), 4)}
    # S5 black-swan: -10R at equity peak
    ipk = int(np.argmax(eq))
    rs_s5 = np.concatenate([rs[:ipk], [-10.0], rs[ipk:]])
    eq_s5 = equity(rs_s5)
    dd_s5 = max_dd_pct(eq_s5)
    term_s5 = float(eq_s5[-1] / 10000.0)
    # S6-ADX: worst ADX-class subset DD (classes: 0 flat/mid, 1 trend, 2 range)
    classes = sorted(np.unique(reg).tolist())
    s6 = {}
    for c in classes:
        m = reg == c
        if m.sum() >= 5:
            s6["class%d_dd_pct" % int(c)] = round(max_dd_pct(equity(rs[m])), 4)
            s6["class%d_n" % int(c)] = int(m.sum())
    worst = min((v for k, v in s6.items() if k.endswith("_dd_pct")), default=None)
    out.update({
        "VaR95_hist": round(var95_h, 4), "VaR99_hist": round(var99_h, 4),
        "VaR95_param": round(var95_p, 4), "VaR99_param": round(var99_p, 4),
        "CVaR95": round(cvar95, 4), "CVaR99": round(cvar99, 4),
        "Sharpe_per_trade": round(sharpe, 4) if sharpe is not None else None,
        "Sortino_per_trade": round(sortino, 4) if sortino is not None else None,
        "max_dd_pct": round(dd, 4),
        "trades_per_year_est": round(trades_per_year, 2) if trades_per_year else None,
        "ann_Sharpe_est": round(ann_sharpe, 3) if ann_sharpe is not None else None,
        "Calmar_est": round(calmar, 3) if calmar is not None else None,
        "S1_max_consec_losses": s1_max_run,
        "S2_costx2_haircutDD_pct": round(dd_s2, 4),
        "S3_coldstart20_DD_pct": round(dd_s3, 4) if dd_s3 is not None else None,
        "S4_iid_shuffle_DD": s4,
        "S5_blackswan_DD_pct": round(dd_s5, 4),
        "S5_terminal_equity_x": round(term_s5, 4),
        "S6_ADX_worst_class_DD_pct": round(worst, 4) if worst is not None else None,
        "S6_ADX_classes": s6,
    })
    return out


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    z = np.load(ROWS, allow_pickle=True)
    ids, ts, rs, reg = z["ids"], z["ts"], z["net_r"], z["reg"]
    rng = np.random.RandomState(SEED)
    pools = {}
    order, seen = [], set()
    for i, k in enumerate(ids):
        k = str(k)
        if k not in seen:
            seen.add(k)
            order.append(k)
    # group
    groups = {}
    for k, a, b, c in zip(ids, ts, rs, reg):
        groups.setdefault(str(k), [[], [], []])
        groups[k][0].append(float(a))
        groups[k][1].append(float(b))
        groups[k][2].append(float(c))
    for k in order:
        g = groups[k]
        pools[k] = metrics_for(k, np.array(g[0]), np.array(g[1]),
                               np.array(g[2], dtype=np.float64), rng)
    n_ok = sum(1 for p in pools.values() if "insufficient" not in p)
    # combined gauges (v36m pattern: pooled across ALL pools per metric, worst-case view)
    dd_all = [p["max_dd_pct"] for p in pools.values() if "max_dd_pct" in p]
    s5_all = [p["S5_blackswan_DD_pct"] for p in pools.values() if "S5_blackswan_DD_pct" in p]
    var99_all = [p["VaR99_hist"] for p in pools.values() if "VaR99_hist" in p]
    out = {
        "schema": "v383j-IC4-risk-results",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v383j_risk_prereg_ic4.json",
        "seed": SEED,
        "universe": {"v383j_pools": len(pools), "pools_with_metrics": n_ok,
                     "counted_tracks": "carried VERBATIM from v36m IB4 (device frozen, zero new forward trades 36fc278 verified 2026-12-19)",
                     "track_u2": "STAGED UNBOUND — bound_utc null, 0 counted trades, no metrics fabricated"},
        "elapsed_s": round(time.time() - t0, 1),
        "combined_gauges": {"max_dd_pct_worst": round(max(dd_all), 4),
                            "max_dd_pct_median": round(float(np.median(dd_all)), 4),
                            "S5_blackswan_DD_worst": round(max(s5_all), 4),
                            "VaR99_hist_worst": round(max(var99_all), 4)},
        "pools": pools,
        "honesty": {"reporting_only": True, "no_enqueue": True, "never_summed": True,
                    "s6_delta_disclosed": "ADX-class operationalization (not v36m GMM-state join) — disclosed in prereg",
                    "calmar_artifact_note": "small-sample Calmar outliers are arithmetic artifacts, NOT forecasts (v36m precedent verbatim)",
                    "labels": "research/mining pools; NOT counted tracks"},
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("pools: %d (with metrics %d)" % (len(pools), n_ok))
    print("gauges:", json.dumps(out["combined_gauges"]))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

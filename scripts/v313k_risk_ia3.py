#!/usr/bin/env python3
"""PHASE 3K (v31) IA3 — ADVANCED RISK MODELING v2 RUN (prereg 6240e6d BEFORE run, R13).

DESCRIPTIVE-ONLY (no gates, no BH-FDR, no candidates, no enqueue).
For every committed per-VARIANT pool with n>=30 (frozen 530-pool list in the prereg):
moving-block bootstrap 95% percentile CIs for VaR95/VaR99/CVaR95/CVaR99 (R units),
block b = max(10, n//20) trades ordered by ts, 2000 reps, seed 20261219.
Counted-track + S1-S6 stress carried VERBATIM from v36m IB4 / 3J IC4 (not re-run).
"""
from __future__ import annotations

import json
import pathlib
import sys
import time
import zlib

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v313k_engine as en  # noqa: E402

PREREG = ROOT / "docs" / "preregistration" / "v313k_risk_prereg_ia3.json"
OUT = ROOT / "data" / "battery" / "v313k_ia3_risk_cis.json"
SEED = 20261219
REPS = 2000


def pool_task(args):
    vid, rows = args  # rows: (ts, net_r) arrays for this pool
    ts, r = rows
    n = len(r)
    order = np.argsort(ts, kind="stable")
    r = r[order]
    b = max(10, n // 20)
    nb = int(np.ceil(n / b))
    rng = np.random.RandomState((SEED + zlib.crc32(vid.encode())) % (2**31))
    var95 = np.empty(REPS); var99 = np.empty(REPS)
    cvar95 = np.empty(REPS); cvar99 = np.empty(REPS)
    for i in range(REPS):
        starts = rng.randint(0, n - b, size=nb)
        idx = np.concatenate([np.arange(s, s + b) for s in starts])[:n]
        rs = r[idx]
        q95, q99 = np.percentile(rs, [5, 1])
        var95[i] = q95
        var99[i] = q99
        cvar95[i] = rs[rs <= q95].mean()
        cvar99[i] = rs[rs <= q99].mean()
    def ci(a):
        return [round(float(np.percentile(a, 2.5)), 4),
                round(float(np.percentile(a, 97.5)), 4)]
    sd = float(r.std())
    sharpe = float(r.mean() / sd) if sd > 0 else None
    downside = r[r < 0]
    dsd = float(downside.std()) if len(downside) > 1 and downside.std() > 0 else None
    sortino = float(r.mean() / dsd) if dsd else None
    return vid, {
        "n": int(n),
        "point": {"var95": round(float(np.percentile(r, 5)), 4),
                  "var99": round(float(np.percentile(r, 1)), 4),
                  "cvar95": round(float(r[r <= np.percentile(r, 5)].mean()), 4),
                  "cvar99": round(float(r[r <= np.percentile(r, 1)].mean()), 4),
                  "sharpe_per_trade": round(sharpe, 4) if sharpe is not None else None,
                  "sortino_per_trade": round(sortino, 4) if sortino is not None else None},
        "ci95_block_bootstrap": {"var95": ci(var95), "var99": ci(var99),
                                 "cvar95": ci(cvar95), "cvar99": ci(cvar99)},
        "ci_width_R": {"var95": round(float(np.percentile(var95, 97.5) -
                                             np.percentile(var95, 2.5)), 4),
                       "var99": round(float(np.percentile(var99, 97.5) -
                                             np.percentile(var99, 2.5)), 4)},
        "block": int(b),
    }


def main() -> int:
    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    assert prereg["commit_before_run"] is True
    assert prereg["seed"] == SEED and prereg["reps"] == REPS
    pools = dict(prereg["universe_frozen"]["pools"])

    # gather rows per pool id
    rows_by_id: dict = {}
    for src in ("data/battery/v36m_ib1_rows.npz", "data/battery/v383j_ib1_rows.npz"):
        z = np.load(ROOT / src, allow_pickle=True)
        ids, ts_, rs_ = z["ids"], z["ts"], z["net_r"]
        for i in range(len(ids)):
            vid = str(ids[i])
            if vid in pools:
                rows_by_id.setdefault(vid, ([], []))
                rows_by_id[vid][0].append(float(ts_[i]))
                rows_by_id[vid][1].append(float(rs_[i]))
    assert set(rows_by_id) == set(pools), \
        "universe drift: %d vs %d" % (len(rows_by_id), len(pools))
    tasks = [(vid, (np.array(v[0]), np.array(v[1]))) for vid, v in
             sorted(rows_by_id.items())]
    print("pools: %d (rows %d)" % (len(tasks), sum(len(t[1][1]) for t in tasks)))

    results = en.parallel_map(pool_task, tasks, workers=2)
    pools_out = {vid: r for vid, r in results}

    widths = [pools_out[v]["ci_width_R"]["var99"] for v in pools_out]
    out = {
        "schema": "v313k-IA3-risk-v2",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "prereg": "docs/preregistration/v313k_risk_prereg_ia3.json",
        "prereg_commit": "6240e6d",
        "descriptive_only": True,
        "no_gates_no_bh": True,
        "n_pools": len(pools_out),
        "rows": sum(pools_out[v]["n"] for v in pools_out),
        "reps": REPS,
        "seed": SEED,
        "block_rule": "max(10, n//20) ts-ordered trades",
        "ci_width_var99_R": {"median": round(float(np.median(widths)), 4),
                             "p90": round(float(np.percentile(widths, 90)), 4),
                             "max": round(float(np.max(widths)), 4)},
        "pools": pools_out,
        "carried_verbatim": prereg["carried_verbatim"],
        "honesty": {"no_enqueue": True, "counters_untouched": True,
                    "no_orders": True, "ci_not_forecast": True},
    }
    OUT.write_text(json.dumps(out, indent=1))
    print("median var99 CI width: %.4fR | max %.4fR" %
          (out["ci_width_var99_R"]["median"], out["ci_width_var99_R"]["max"]))
    print("wrote %s (%.0fs)" % (OUT, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

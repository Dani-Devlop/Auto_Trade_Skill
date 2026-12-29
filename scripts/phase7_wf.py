#!/usr/bin/env python3
"""PHASE_7 (P7) WA1-WA4 — MASSIVE WALK-FORWARD runner + OOS verdict.

Frozen choices: docs/bridge/phase7_checkpoints/P7_prereg.md (committed BEFORE run, R13).
Engine-exact: v10_battery functions unchanged; data span extended to 2020-2025 (histdata).
  run : battery replay of ALL registry_v10 scenarios on the 15 FX pairs (resume-safe)
  wf  : OOS walk-forward metrics per cell + BH-FDR + family verdict (WA2/WA3/WA4)

Counting (prereg sec4): TEST = one M1 bar decision-evaluation inside an OOS
window, counted ONCE per pair; scenario-level OOS trades separate; NEVER summed
with 8,125,655 historical replays.
"""
from __future__ import annotations
import argparse
import datetime as dt
import json
import pathlib
import sys
import time

import numpy as np
from scipy import stats as sstats

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import v10_battery as vb  # noqa: E402

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD", "NZDUSD", "USDCHF",
         "EURJPY", "GBPJPY", "EURGBP", "AUDJPY", "CADJPY", "NZDJPY", "CHFJPY",
         "AUDCAD"]
PAIRSET = set(PAIRS)
CKPT = ROOT / "docs" / "bridge" / "phase7_checkpoints"
BAT = ROOT / "data" / "battery"
CELLS_OUT = BAT / "phase7_wf_cells.jsonl"
TRADES_DIR = BAT / "phase7_wf_trades"
OOS_OUT = BAT / "phase7_wf_oos_cells.json"
VERDICT_OUT = BAT / "phase7_walkforward_verdict.json"

WARMUP_S = 182.625 * 86400   # 6 months (prereg sec4)
BLOCK_S = 91.3125 * 86400    # 3 months (prereg sec4)


def oos_windows(first_ts: int, last_ts: int):
    w0 = first_ts + WARMUP_S
    wins = []
    t = w0
    while t < last_ts:
        wins.append((int(t), int(min(t + BLOCK_S, last_ts + 1))))
        t += BLOCK_S
    return wins


def m1_span_and_tests(pair: str):
    ts_parts = []
    for f in sorted(vb.HIST.glob(f"{pair}_m1_*.csv.gz")):
        a = np.genfromtxt(f, delimiter=",", skip_header=1, usecols=(0,),
                          dtype=np.int64)
        if a.ndim == 0:
            a = a.reshape(1)
        ts_parts.append(a)
    if not ts_parts:
        return None
    ts = np.concatenate(ts_parts)
    ts = np.sort(ts)
    first, last = int(ts[0]), int(ts[-1])
    wins = oos_windows(first, last)
    n_oos = 0
    for (a, b) in wins:
        n_oos += int(((ts >= a) & (ts < b)).sum())
    return {"first": first, "last": last, "n_m1_total": int(len(ts)),
            "oos_windows": wins, "oos_m1_bars": n_oos}


# ----------------------------------------------------------------- WA1 run --
def cmd_run(max_n=None) -> int:
    reg = vb.load_registry()
    scens = [s for s in reg if s["symbol"] in PAIRSET]
    if max_n:
        scens = scens[:max_n]
    bysym = {}
    for s in scens:
        bysym.setdefault(s["symbol"], []).append(s)
    done = set()
    if CELLS_OUT.exists():
        with open(CELLS_OUT) as fh:
            for line in fh:
                try:
                    done.add(json.loads(line)["scenario"])
                except Exception:
                    pass
    cost_eng = vb.CostEngine()
    vb.TRADES = TRADES_DIR      # redirect per-trade npz store; prior battery npz untouched
    stats = {"done": 0, "errors": 0, "total": len(scens)}
    t0 = time.time()
    print(f"[WA1] scenarios={len(scens)} resume_done={len(done)}", flush=True)
    for sym in PAIRS:
        lst = bysym.get(sym)
        if not lst:
            continue
        todo = [s for s in lst if s["id"] not in done]
        if not todo:
            continue
        cache = {}
        vb._ind_cache.clear()
        print(f"[WA1] {sym}: {len(todo)} cells", flush=True)
        vb.run_scenarios(todo, cost_eng, CELLS_OUT, done, cache, stats)
        del cache
    el = time.time() - t0
    print(f"[WA1] RUN complete: {stats['done']} cells, errors={stats['errors']}, {el:.0f}s",
          flush=True)
    return 0


# ------------------------------------------------------------- WA2-WA4 wf --
def wf_metrics(net_r: np.ndarray, ts_in: np.ndarray, wins) -> dict | None:
    n = len(net_r)
    if n == 0:
        return None
    wr = float((net_r > 0).mean())
    gw = float(net_r[net_r > 0].sum())
    gl = float(abs(net_r[net_r <= 0].sum()))
    pf = gw / gl if gl > 0 else (999.0 if gw > 0 else 0.0)
    eq = np.empty(n + 1)
    eq[0] = 10000.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1 + 0.01 * net_r[i])
    peak = np.maximum.accumulate(eq)
    dd = float(((peak - eq) / peak).max()) * 100
    exp = float(net_r.mean())
    d0 = int(min(w[0] for w in wins))
    d1 = int(max(w[1] for w in wins))
    daymap = {}
    for d, r in zip(ts_in // 86400, net_r):
        daymap[int(d)] = daymap.get(int(d), 0.0) + float(r)
    daily = []
    t = (d0 // 86400) * 86400
    while t < d1:
        wd = dt.datetime.fromtimestamp(t, dt.timezone.utc).weekday()
        if wd < 5:
            daily.append(daymap.get(t // 86400, 0.0))
        t += 86400
    daily = np.array(daily)
    sd = float(daily.std(ddof=0))
    sharpe = float(daily.mean() / sd * np.sqrt(252)) if sd > 0 else 0.0
    if n >= 2 and float(np.std(net_r, ddof=1)) > 0:
        p = float(sstats.ttest_1samp(net_r, 0.0).pvalue)
    else:
        p = 1.0
    return {"n": n, "expectancy_R": round(exp, 4),
            "profit_factor": round(min(pf, 999), 4), "max_dd_pct": round(dd, 2),
            "win_rate": round(wr, 4), "sharpe_annual": round(sharpe, 3),
            "p_ttest": p}


def bh_fdr(pvals, alpha=0.05):
    p = np.asarray(pvals, dtype=float)
    m = len(p)
    order = np.argsort(p)
    ranked = p[order]
    q = ranked * m / (np.arange(m) + 1)
    q = np.minimum.accumulate(q[::-1])[::-1]
    q = np.minimum(q, 1.0)
    out = np.empty(m)
    out[order] = q
    return out


def cmd_wf() -> int:
    spans = {}
    for pr in PAIRS:
        sp = m1_span_and_tests(pr)
        if sp:
            spans[pr] = sp
    cells = []
    with open(CELLS_OUT) as fh:
        for line in fh:
            try:
                cells.append(json.loads(line))
            except Exception:
                pass
    rows = []
    skipped_no_npz = 0
    missing = {}
    err_cells = 0
    for c in cells:
        sym = c.get("symbol")
        if sym not in PAIRSET:
            continue
        if c.get("missing_data"):
            missing[sym] = missing.get(sym, 0) + 1
            continue
        if c.get("error"):
            err_cells += 1
            continue
        tf_file = c.get("trades_file")
        if not tf_file:
            skipped_no_npz += 1
            continue
        npz = TRADES_DIR / tf_file
        if not npz.exists():
            skipped_no_npz += 1
            continue
        A = np.load(npz, allow_pickle=False)["trades"]
        ts_in = A[:, 0].astype(np.int64)
        net_r = A[:, 7]
        wins = spans[sym]["oos_windows"]
        mask = np.zeros(len(ts_in), dtype=bool)
        for (a, b) in wins:
            mask |= (ts_in >= a) & (ts_in < b)
        m = wf_metrics(net_r[mask], ts_in[mask], wins)
        if m is None:
            skipped_no_npz += 1
            continue
        m.update({"scenario": c["scenario"], "symbol": sym, "tf": c.get("tf"),
                  "family_id": c.get("family_id"), "session": c.get("session"),
                  "regime": c.get("regime"), "intel_gate": c.get("intel_gate"),
                  "dir": c.get("dir"), "exit_family": c.get("exit_family"),
                  "primitive": c.get("primitive"), "n_full": int(c.get("n", 0))})
        rows.append(m)
    cand_idx = [i for i, r in enumerate(rows) if r["n"] >= 10]
    qs = bh_fdr([rows[i]["p_ttest"] for i in cand_idx]) if cand_idx else []
    for i, q in zip(cand_idx, qs):
        rows[i]["q_bh"] = round(float(q), 6)

    def cell_pass(r) -> bool:
        return bool(r["n"] >= 30 and r["expectancy_R"] > 0 and
                    r["profit_factor"] > 1.5 and r["max_dd_pct"] < 15 and
                    r["win_rate"] > 0.5 and r["sharpe_annual"] > 1.0 and
                    r.get("q_bh") is not None and r["q_bh"] < 0.05)

    for r in rows:
        r["cell_pass"] = cell_pass(r)
    fam = {}
    for r in rows:
        if r["cell_pass"]:
            fam.setdefault(r["family_id"], set()).add(r["symbol"])
    fam_pass = {k: sorted(v) for k, v in fam.items() if len(v) >= 2}
    verdict = "PASS" if fam_pass else "FAIL"
    fails = {"n_lt_30": 0, "expectancy_le_0": 0, "PF_le_15": 0, "DD_ge_15": 0,
             "wr_le_05": 0, "Sharpe_le_10": 0, "BHFDR_ge_005": 0}
    n30 = 0
    for r in rows:
        if r["n"] < 30:
            fails["n_lt_30"] += 1
            continue
        n30 += 1
        if r["expectancy_R"] <= 0:
            fails["expectancy_le_0"] += 1
        if r["profit_factor"] <= 1.5:
            fails["PF_le_15"] += 1
        if r["max_dd_pct"] >= 15:
            fails["DD_ge_15"] += 1
        if r["win_rate"] <= 0.5:
            fails["wr_le_05"] += 1
        if r["sharpe_annual"] <= 1.0:
            fails["Sharpe_le_10"] += 1
        if r.get("q_bh") is not None and r["q_bh"] >= 0.05:
            fails["BHFDR_ge_005"] += 1
    tests = {pr: {"oos_m1_bars": spans[pr]["oos_m1_bars"],
                  "n_m1_total": spans[pr]["n_m1_total"],
                  "target": 1000000,
                  "meets_target": spans[pr]["oos_m1_bars"] >= 1000000}
             for pr in spans}
    out = {"generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%FT%TZ"),
           "protocol": "P7 prereg sec4: expanding-train 6mo warmup, non-overlap 3mo OOS blocks, 24h embargo note, fixed registered presets",
           "verdict": verdict,
           "cells_evaluated_oos": len(rows),
           "cells_full_n_ge30": n30,
           "skipped_no_npz_full_n_lt30": skipped_no_npz,
           "error_cells": err_cells,
           "missing_data_cells": missing,
           "n_families_pass_ge2pairs": len(fam_pass),
           "families_pass_ge2pairs": fam_pass,
           "tests_per_pair_m1_bars": tests,
           "tests_total_m1_bars": sum(t["oos_m1_bars"] for t in tests.values()),
           "failure_histogram_n_ge30": fails,
           "hist_replays_8125655_never_summed": True}
    OOS_OUT.write_text(json.dumps(rows, indent=0))
    VERDICT_OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("verdict", "cells_evaluated_oos",
                                          "n_families_pass_ge2pairs",
                                          "tests_total_m1_bars")}, indent=1),
          flush=True)
    print("families_pass:", json.dumps(fam_pass), flush=True)
    print("failures:", json.dumps(fails), flush=True)
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["run", "wf"])
    ap.add_argument("--max", type=int, default=None)
    a = ap.parse_args()
    if a.mode == "run":
        sys.exit(cmd_run(a.max))
    sys.exit(cmd_wf())

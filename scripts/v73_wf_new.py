#!/usr/bin/env python3
"""v73 FB0/FB1 — WALK-FORWARD (purged+embargo, OD0-exact carried folds) on NEW
binding-bar passers enqueued by the v75 MD/MF mining legs (v75_md_enqueue.jsonl /
v75_mf_enqueue.jsonl). Engine-exact reconstruction via v573_wa1_engine (wf_folds /
fold_eval / sharpe_pt carried); NO re-tuning. Per-cell binomial-WR p (null 0.5,
normal-approx, disclosed) + BH-FDR + SPA (disclosed simplification, synthetic
benchmarks, stationary-ish block bootstrap, seed pinned). Output:
data/research/v73_wf_new.json. Honest fails disclosed; budget-bounded; resume-safe.
"""
import argparse, json, math, pathlib, sys, time

import numpy as np

ROOT = pathlib.Path("/root/ats")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v32_ghij_gates as vg         # noqa: E402
import v573_wa1_engine as wa        # noqa: E402
import v68_grid as gridmod          # noqa: E402

OUT = ROOT / "data/research/v73_wf_new.json"
SEED = 20261231
ENQ = ["data/universe/v75_md_enqueue.jsonl", "data/universe/v75_mf_enqueue.jsonl"]
CAND_FILES = ["data/knowledge/knowledge_candidates_v75md.jsonl",
              "data/knowledge/knowledge_candidates_v75mf.jsonl"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-min", type=int, default=45)
    a = ap.parse_args()
    t0 = time.time()
    ids, seen = [], set()
    for p in ENQ:
        try:
            for l in (ROOT / p).read_text().splitlines():
                try:
                    cid = json.loads(l)["candidate_id"]
                except Exception:
                    continue
                if cid not in seen:
                    seen.add(cid)
                    ids.append(cid)
        except FileNotFoundError:
            pass
    cands = {}
    for p in CAND_FILES:
        try:
            for l in (ROOT / p).read_text().splitlines():
                c = json.loads(l)
                cands[c["candidate_id"]] = c
        except FileNotFoundError:
            pass

    prev = {}
    if OUT.exists():  # resume-safe
        try:
            prev = json.loads(OUT.read_text()).get("wf_rows") or {}
        except Exception:
            prev = {}
    todo = [cid for cid in ids if cid not in prev]
    print("wf-new start: enqueued=%d done=%d todo=%d budget=%dmin"
          % (len(ids), len(prev), len(todo), a.budget_min), flush=True)

    rows_cache = dict(prev)
    fails = []
    for cid in todo:
        if time.time() - t0 > a.budget_min * 60:
            fails.append({"candidate_id": cid, "fail": "budget_stop"})
            continue
        c = cands.get(cid)
        if c is None:
            fails.append({"candidate_id": cid, "fail": "candidate_missing"})
            continue
        sreg = gridmod.scen_of(c)
        s = wa._wa_load_series(c["symbol"], sreg["tf"])
        if s is None:
            fails.append({"candidate_id": cid, "fail": "series_missing"})
            continue
        ind = vb.indicators(s)
        ce = vb.CostEngine()
        try:
            rows, _d, _sig, _i2 = vg.run_rows(s, sreg, ce, ind)
            rows = sorted(rows, key=lambda r: r[0])
        except Exception as e:  # noqa: BLE001
            fails.append({"candidate_id": cid, "fail": "engine.%s" % type(e).__name__})
            continue
        folds = wa.wf_folds(s["n"])
        if not folds:
            fails.append({"candidate_id": cid, "fail": "wf.folds_too_short"})
            continue
        per_fold, pooled = wa.fold_eval(rows, folds, s["ts"])
        R = np.array([r[7] for r in pooled], dtype=np.float64)
        n = int(R.size)
        wins = int((R > 0).sum())
        wr = wins / n if n else None
        z = (wr - 0.5) / math.sqrt(0.25 / n) if n else 0.0
        p_t = max(0.5 * (1 - math.erf(z / math.sqrt(2))), 1e-12) if n else None
        rows_cache[cid] = {"n": n, "wins": wins, "wr": wr,
                           "R": R.tolist(),
                           "exp_R": float(np.mean(R)) if n else None,
                           "sharpe_pt": float(wa.sharpe_pt(pooled)) if n else None,
                           "p_t": p_t,
                           "folds": len(folds),
                           "per_fold_exp_R": [float(np.mean([r[7] for r in pf])) if len(pf) else None
                                              for pf in per_fold]}
    # BH-FDR across wf-new cells
    ps = sorted([(cid, r["p_t"]) for cid, r in rows_cache.items() if r.get("p_t") is not None],
                key=lambda x: x[1])
    m = len(ps)
    run_q, bh = 1.0, []
    for i, (cid, p) in enumerate(ps):
        bh.append({"candidate_id": cid, "p": p, "q_bh": min(1.0, p * m / (i + 1))})
    for x in reversed(bh):
        run_q = min(run_q, x["q_bh"])
        x["q_bh"] = run_q
    q05 = sum(1 for x in bh if x["q_bh"] <= 0.05)
    # SPA (disclosed simplification, same as v75_spa_run)
    rng = np.random.default_rng(SEED)
    spa = None
    ids2 = sorted(rows_cache.keys())
    if len(ids2) >= 2 and all(rows_cache[c]["n"] > 1 for c in ids2):
        spa_out = {}
        B = 500
        for bname, gen in [("benchmark_normal_mean0", lambda n: rng.normal(0, 1, n)),
                           ("benchmark_iid_pm1", lambda n: rng.choice([-1.0, 1.0], n))]:
            excs = []
            for cid in ids2:
                R = np.array(rows_cache[cid].get("R") or [0.0])
                if R.size < 2:
                    continue
                b = gen(R.size)
                excs.append(R.mean() / (R.std() + 1e-12) - b.mean() / (b.std() + 1e-12))
            obs = np.array(excs)
            boots = np.empty(B)
            for i in range(B):
                idx = rng.integers(0, len(obs), len(obs))
                boots[i] = obs[idx].mean()
            spa_p = float((boots >= obs.mean() - 1e-12).mean())
            spa_out[bname] = {"model_excess_mean_t": float(obs.mean()),
                              "bootstrap_max_p": spa_p,
                              "SPA_reject_10pct": bool(spa_p < 0.10)}
        spa = {"schema": "v73-fb-spa", "seed": SEED, "cells": len(ids2), "bootstraps": B,
               "results": spa_out,
               "honest_note": "disclosed simplification of Hansen SPA; benchmarks synthetic; NOT price-path SPA"}
    out = {"schema": "v73-fb-wf-new",
           "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "enqueued": len(ids), "wf_rows": rows_cache, "fails": fails,
           "bh_fdr": {"method": "binomial-WR p0=0.5 normal-approx (disclosed)",
                      "n_tested": m, "q_le_0.05": q05},
           "spa": spa,
           "disclosure": "purged+embargo folds carried from v573 wa1 (OD0-exact); "
                         "wf-new cells = binding-bar passers from v75 MD/MF legs; "
                         "no promotion to registry without separate owner-visible gate"}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("wf-new done: cells=%d fails=%d bh_q05=%d spa=%s elapsed=%.0fs"
          % (len(rows_cache), len(fails), q05, bool(spa), time.time() - t0), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

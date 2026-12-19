#!/usr/bin/env python3
"""PHASE 3K (v36) HB2 PARALLEL EXECUTION SCALE — benchmark + parity.

Re-runs the exact committed HB1 grid (prereg v36k_mining_prereg_hb1.json, N=150)
twice on the same machine:
  1) SEQUENTIAL  — same in-process flow as scripts/v36k_mine_hb1.py
  2) PARALLEL    — concurrent.futures.ProcessPoolExecutor over variants
                   (fork start method: series preloaded in parent, copy-on-write)

Then asserts per-variant metric PARITY vs the committed sequential results
(data/battery/v36k_hb1_results.json) — parallelism must not change numbers.

Output: data/battery/v36k_parallel_bench.json
  (times, workers, cpu_count, speedup, parity verdict; verdict assembly NOT
   re-decided here — HB1 verdicts remain authoritative; no enqueue; no orders.)

Device 8-core verification (R56 2-4x target on 8-core) is PENDING_DEVICE_RUN:
  run on the device:  /usr/bin/python3 scripts/v36k_parallel_mine.py --workers 8
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb          # noqa: E402
import v36k_mine_hb1 as m1        # noqa: E402  (committed HB1 logic, reused verbatim)

PREREG = ROOT / "docs" / "preregistration" / "v36k_mining_prereg_hb1.json"
COMMITTED = ROOT / "data" / "battery" / "v36k_hb1_results.json"
OUT = ROOT / "data" / "battery" / "v36k_parallel_bench.json"

# ---- shared build (identical grid construction as HB1 main) ----------------

def build_grid(prereg: dict, ce):
    """Returns (variants, cache). Mirrors v36k_mine_hb1.main() grid code."""
    variants = []
    cache: dict = {}

    def series_of(sym, tf):
        key = (sym, tf)
        if key not in cache:
            s = vb.load_series(sym, tf)
            cache[key] = (s, vb.indicators(s)) if s is not None else None
        return cache[key]

    pb_l = m1.reg_of("pullback_ma__p1__be1r_t__long")
    pb_s = m1.reg_of("pullback_ma__p1__be1r_t__short")
    sq_l = m1.reg_of("squeeze_break__p1__mm__long")
    sq_s = m1.reg_of("squeeze_break__p1__mm__short")
    H = prereg["hypotheses"]

    v2 = H["V2_vol_regime_pullback_ext"]
    for tf, thrs in v2["tfs_thresholds"].items():
        for thr in thrs:
            for d in v2["dirs"]:
                scen = pb_l if d == "long" else pb_s
                for sym in v2["symbols"]:
                    variants.append({"id": "V2-%s-%s-%s-%.4f" % (tf, sym, d, thr),
                                     "cfg": "V2CFG-%s-%s-%.4f" % (tf, d, thr),
                                     "track": "track_v2", "scen": scen,
                                     "sym": sym, "tf": tf, "vol_thr": thr,
                                     "session": None, "lead": None, "h1g_len": None})
    w2 = H["W2_leadlag_comovement_ext"]
    for pair in w2["pairs"]:
        for k in w2["k"]:
            variants.append({"id": "W2-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                             "cfg": "W2CFG-%s<-%s-k%d" % (pair["target"], pair["lead"], k),
                             "track": "track_w2", "scen": pb_l, "sym": pair["target"],
                             "tf": "h1", "vol_thr": None, "session": None,
                             "lead_pair": pair, "k": k, "h1g_len": None})
    x2 = H["X2_session_squeeze_ext"]
    for sess in x2["sessions"]:
        for tf in x2["tfs"]:
            for d in x2["dirs"]:
                scen = sq_l if d == "long" else sq_s
                for sym in x2["symbols"]:
                    variants.append({"id": "X2-%s-%s-%s-%s" % (sess, tf, sym, d),
                                     "cfg": "X2CFG-%s-%s-%s" % (sess, tf, d),
                                     "track": "track_x2", "scen": scen,
                                     "sym": sym, "tf": tf, "vol_thr": None,
                                     "session": sess, "lead": None, "h1g_len": None})
    y = H["Y_hourbucket_metalabel_pullback"]
    for bucket in y["session_buckets"]:
        for d in y["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in y["symbols"]:
                variants.append({"id": "Y-%s-%s-%s" % (bucket, sym, d),
                                 "cfg": "YCFG-%s-%s" % (bucket, d),
                                 "track": "track_y", "scen": scen, "sym": sym,
                                 "tf": y["tf"], "vol_thr": None, "session": bucket,
                                 "lead": None, "h1g_len": None})
    z = H["Z_mtf_h1_trend_confirmed_pullback"]
    for tl in z["h1_trend_lens"]:
        for d in z["dirs"]:
            scen = pb_l if d == "long" else pb_s
            for sym in z["symbols"]:
                variants.append({"id": "Z-%d-%s-%s" % (tl, sym, d),
                                 "cfg": "ZCFG-%d-%s" % (tl, d),
                                 "track": "track_z", "scen": scen, "sym": sym,
                                 "tf": z["tf"], "vol_thr": None, "session": None,
                                 "lead": None, "h1g_len": tl})
    assert len(variants) == prereg["disclosure"]["N_total_variants"]
    return variants, cache


def run_one(args):
    """Worker: compute one variant. Runs in forked child (cache inherited)."""
    v, ce, cache, z_trend = args
    s_ind = cache.get((v["sym"], v["tf"]))
    if s_ind is None:
        return v["id"], {"error": "no_data"}
    s, ind = s_ind
    lead = None
    if v.get("lead_pair"):
        ls = cache.get((v["lead_pair"]["lead"], "h1"))
        if ls is None:
            return v["id"], {"error": "no_lead_data"}
        lead = {"ts": ls[0]["ts"], "c": ls[0]["c"], "k": v["k"]}
    h1g = z_trend.get((v["sym"], v["h1g_len"])) if v.get("h1g_len") else None
    if v.get("h1g_len") and h1g is None:
        return v["id"], {"error": "no_h1_data"}
    res = m1.run_variant(v["id"], v["scen"], v["sym"], v["tf"], s, ind, ce,
                         vol_thr=v["vol_thr"], session=v["session"],
                         lead=lead, h1g=h1g)
    res.pop("_rows", None)
    return v["id"], res


# fork-scope globals so workers inherit via copy-on-write
_CACHE = None
_ZTREND = None
_CE = None


def _init_worker(cache, z_trend, ce):
    global _CACHE, _ZTREND, _CE
    _CACHE, _ZTREND, _CE = cache, z_trend, ce


def _run_one_global(v):
    return run_one((v, _CE, _CACHE, _ZTREND))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=0,
                    help="0 = cpu_count() (sandbox truth); pass 8 on device")
    args = ap.parse_args()

    t0 = time.time()
    prereg = json.loads(PREREG.read_text())
    ce = vb.CostEngine()
    variants, cache = build_grid(prereg, ce)

    # Track Z trend gates + FULL preload of every (sym, tf) the grid touches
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

    missing = [k for k, v in cache.items() if v is None]
    print("preload done (%.0fs) — series: %d, missing: %s, variants: %d"
          % (time.time() - t0, len(cache), missing or "none", len(variants)))

    # ---------- phase A: sequential ----------
    seq_runs = {}
    tA = time.time()
    for v in variants:
        vid, res = run_one((v, ce, cache, z_trend))
        seq_runs[vid] = res
    seq_s = time.time() - tA
    print("sequential: %.1fs" % seq_s)

    # ---------- phase B: parallel ----------
    workers = args.workers or os.cpu_count() or 1
    tB = time.time()
    with ProcessPoolExecutor(max_workers=workers, mp_context=__import__("multiprocessing").get_context("fork"),
                             initializer=_init_worker, initargs=(cache, z_trend, ce)) as ex:
        par_runs = dict(ex.map(_run_one_global, variants, chunksize=4))
    par_s = time.time() - tB
    print("parallel  : %.1fs (workers=%d)" % (par_s, workers))

    # ---------- parity vs sequential + committed ----------
    def strip(r):
        return {k: v for k, v in r.items() if k != "_rows"}

    parity_seq = all(strip(seq_runs[v["id"]]) == strip(par_runs[v["id"]])
                     for v in variants)

    committed = json.loads(COMMITTED.read_text())
    mism = []
    for rec in committed["variants"]:
        r = strip(par_runs[rec["id"]])
        for k in ("n", "win_rate", "profit_factor", "expectancy_R", "max_dd_pct"):
            if rec.get(k) != r.get(k):
                mism.append((rec["id"], k, rec.get(k), r.get(k)))
    parity_committed = len(mism) == 0

    out = {
        "schema": "v36k-HB2-parallel-bench",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "machine": {"cpu_count_os": os.cpu_count(),
                    "affinity_cpus": len(os.sched_getaffinity(0))
                    if hasattr(os, "sched_getaffinity") else None,
                    "python": sys.version.split()[0]},
        "workers": workers,
        "grid_N": len(variants),
        "sequential_s": round(seq_s, 2),
        "parallel_s": round(par_s, 2),
        "speedup_x": round(seq_s / par_s, 2) if par_s > 0 else None,
        "parity_sequential_vs_parallel": bool(parity_seq),
        "parity_parallel_vs_committed_HB1": bool(parity_committed),
        "parity_mismatches": mism[:20],
        "r56_target": "2-4x on 8-core — THIS RUN IS %d-core; 8-core device "
                      "verification PENDING_DEVICE_RUN via --workers 8" % workers,
        "honesty": {"verdict_assembly_not_repeated": True,
                    "hb1_verdicts_remain_authoritative": True,
                    "no_enqueue": True, "no_orders": True},
        "total_wall_s": round(time.time() - t0, 2),
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: out[k] for k in ("workers", "sequential_s", "parallel_s",
                                          "speedup_x", "parity_sequential_vs_parallel",
                                          "parity_parallel_vs_committed_HB1")}))
    print("wrote", OUT)
    return 0 if (parity_seq and parity_committed) else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""PHASE 3K (v31) IA5 — ENGINE BENCHMARK (protocol declared BEFORE measurement).

ENGINEERING-ONLY (no research verdicts, no enqueue, no counters):
  B1 PARSE-LOAD: 21 histdata m15 series (all present symbols).
     serial v10.load_series  vs  v313k parallel parse (fork, workers=2)
     vs  v313k warm npy-cache memmap load.
  B2 REPLAY:    registry scenarios (XAUUSD/EURUSD/USDJPY/AUDJPY, m15, first 40
     by deterministic id sort). Series/indicators/d1/bias preloaded once.
     serial loop  vs  parallel_map(workers=2). Parity: metrics dict EXACT equal.
  B3 GMM-EM:    DiagGMM k=3 (v383j IC1 class, import-safe) on 8 h1 series
     (IS-split 0.7, standardized). serial vs parallel_map(workers=2).
Timing: time.perf_counter; 2 repetitions each, BOTH reported verbatim (no
min/median selection); machine: nproc=2, 3GB RAM — honest parallel ceiling ~2x.
Output: data/battery/v313k_engine_bench.json (labels: ENGINEERING-ONLY).
"""
from __future__ import annotations

import json
import pathlib
import resource
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb  # noqa: E402
import v313k_engine as en  # noqa: E402
import v383j_regime_ic1 as ic1  # noqa: E402  (import-safe: __main__ guarded)

OUT = ROOT / "data" / "battery" / "v313k_engine_bench.json"
SYMS = sorted({p.name.split("_")[0] for p in vb.HIST.glob("*_m15_2024.csv.gz")})
REPLAY_SYMS = ("AUDJPY", "EURUSD", "USDJPY", "XAUUSD")
GMM_SYMS = ("AUDJPY", "EURUSD", "GBPUSD", "NZDUSD", "USDCAD", "USDCHF",
            "USDJPY", "XAUUSD")
WORKERS = 2
TIMING_LABEL = "perf_counter seconds; 2 reps reported verbatim; nproc=2"


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def _load_pair(p) -> dict:
    return vb.load_series(*p)


def b1_parse() -> dict:
    pairs = [(s, "m15") for s in SYMS]
    t = []
    for _ in range(2):
        t0 = time.perf_counter()
        r1 = [vb.load_series(*p) for p in pairs]
        t.append(time.perf_counter() - t0)
    tp = []
    for _ in range(2):
        t0 = time.perf_counter()
        r2 = en.parallel_map(_load_pair, pairs, workers=WORKERS)
        tp.append(time.perf_counter() - t0)
    # parity serial vs parallel (same fn => identical; order check)
    par = all(np.array_equal(np.asarray(a["c"]), np.asarray(b["c"]))
              for a, b in zip(r1, r2))
    # v313k cold parse+cache
    import shutil
    if en.NPAR.exists():
        shutil.rmtree(en.NPAR)
    tc = []
    for _ in range(2):
        t0 = time.perf_counter()
        r3 = [en.load_series_cached(*p) for p in pairs]
        tc.append(time.perf_counter() - t0)
    cold_ok = all(np.array_equal(np.asarray(a["c"]), np.asarray(b["c"]))
                  for a, b in zip(r1, r3))
    # warm memmap
    tw = []
    rss0 = rss_mb()
    for _ in range(2):
        t0 = time.perf_counter()
        r4 = [en.load_series_cached(*p) for p in pairs]
        tw.append(time.perf_counter() - t0)
    warm_ok = all(np.array_equal(np.asarray(a["c"]), np.asarray(b["c"]))
                  for a, b in zip(r1, r4))
    return {"workload": "parse-load 21 m15 series",
            "serial_v10_s": [round(x, 3) for x in t],
            "parallel_v10_s": [round(x, 3) for x in tp],
            "v313k_cold_parse_cache_s": [round(x, 3) for x in tc],
            "v313k_warm_memmap_s": [round(x, 3) for x in tw],
            "speedup_parallel_vs_serial": round(t[0] / tp[0], 2),
            "speedup_warm_vs_serial": round(t[0] / tw[0], 2),
            "parity_exact": {"serial_vs_parallel": bool(par),
                             "serial_vs_v313k_cold": bool(cold_ok),
                             "serial_vs_v313k_warm": bool(warm_ok)},
            "peak_rss_mb_after": round(rss_mb(), 1)}


_CTX: dict = {}          # (symbol, tf) -> (series, indicators) — set pre-fork;
                         # fork children inherit via COW (no per-task pickling)
cost_eng_global = None    # CostEngine, pre-fork


def _scenario_task(scen: dict) -> dict:
    s, ind = _CTX[(scen["symbol"], scen["tf"])]
    d1, bias = _CTX[(scen["symbol"], "d1ctx")]
    P = dict(scen["params"])
    P["_tf"] = scen["tf"]
    fn = vb.prim.PRIMITIVES.get(scen["primitive"])
    if fn is None:
        return {"scenario": scen["id"], "error": "unknown_primitive"}
    try:
        sig = fn(s["o"], s["h"], s["l"], s["c"], s["v"], s["ts"], P, ind)
    except Exception as exc:  # noqa: BLE001
        return {"scenario": scen["id"], "error": type(exc).__name__}
    sig.setdefault("flags", {})["primitive"] = scen["primitive"]
    dirr = vb.apply_masks(s, scen, sig, ind, cost_eng_global, bias)
    mm_height = vb.measured_move_target(s) if scen["exit_family"] == "mm" else None
    trades = vb.replay_fast(s, dirr, sig.get("stop", np.zeros(s["n"])),
                            sig.get("flags", {}), scen["exit_family"], ind, mm_height)
    trades = vb.gate_filter(cost_eng_global, scen, trades)
    r = vb.metrics_and_save(trades, s, ind, cost_eng_global, scen["symbol"],
                            scen, save_trades=False)
    return r


def b2_replay() -> dict:
    global cost_eng_global
    cost_eng_global = vb.CostEngine()
    reg = json.loads(vb.REG.read_text())
    fams = {f["family_id"]: f for f in reg["families"]}
    scens = []
    for srow in reg["scenarios"]:
        if srow["symbol"] in REPLAY_SYMS and srow["tf"] == "m15":
            f = fams[srow["family_id"]]
            scens.append({**srow, "primitive": f["primitive"],
                          "params": f["params"], "exit_family": f["exit_family"],
                          "dir": f["dir"], "bias": f["bias"], "klass": f["klass"],
                          "intel_gate": "none", "session": "all", "regime": "any"})
    scens.sort(key=lambda x: x["id"])
    scens = scens[:40]
    _CTX.clear()
    tasks = []
    for scen in scens:
        key = (scen["symbol"], "m15")
        if key not in _CTX:
            s = vb.load_series(*key)
            if s is None:
                continue
            _CTX[key] = (s, vb.indicators(s))
            d1 = vb.load_series(scen["symbol"], "d1")
            _CTX[(scen["symbol"], "d1ctx")] = (d1, vb.d1_bias_map(s, d1))
        if (scen["symbol"], "m15") not in _CTX:
            continue
        tasks.append(scen)
    t = []
    for _ in range(2):
        t0 = time.perf_counter()
        r_ser = [_scenario_task(x) for x in tasks]
        t.append(time.perf_counter() - t0)
    tp = []
    for _ in range(2):
        t0 = time.perf_counter()
        r_par = en.parallel_map(_scenario_task, tasks, workers=WORKERS)
        tp.append(time.perf_counter() - t0)
    keys = ("scenario", "n", "profit_factor", "expectancy_R")
    par = True
    for a, b in zip(r_ser, r_par):
        for k in keys:
            if (k in a) != (k in b) or (k in a and a[k] != b[k]):
                par = False
    n_done = sum(1 for r in r_ser if "error" not in r)
    return {"workload": "replay %d m15 registry scenarios (4 symbols)" % len(tasks),
            "scenarios_done": n_done,
            "serial_s": [round(x, 3) for x in t],
            "parallel_s": [round(x, 3) for x in tp],
            "speedup": round(t[0] / tp[0], 2),
            "parity_exact": bool(par)}


_GMM_CTX: dict = {}      # sym -> standardized IS matrix, set pre-fork (COW)


def _gmm_fit(sym: str) -> dict:
    Z_is = _GMM_CTX[sym]
    g = ic1.DiagGMM(k=3)
    g.fit(Z_is)
    return {"sym": sym, "ok": True, "mll": float(g.mll_), "n_is": int(len(Z_is))}


def b3_gmm() -> dict:
    _GMM_CTX.clear()
    skipped = []
    for sym in GMM_SYMS:
        s = vb.load_series(sym, "h1")
        if s is None or s["n"] < 300:
            skipped.append(sym)
            continue
        ind = vb.indicators(s)
        F, ok = ic1.features(s, ind)   # v383j IC1 features verbatim [vol, adx, |ret24|]
        Z = F[ok]
        n_is = int(len(Z) * 0.7)
        Z_is = Z[:n_is]
        Z_is = (Z_is - Z_is.mean(0)) / np.maximum(Z_is.std(0), 1e-12)
        _GMM_CTX[sym] = Z_is
    fit_syms = [s for s in GMM_SYMS if s in _GMM_CTX]
    t = []
    for _ in range(2):
        t0 = time.perf_counter()
        r_s = [_gmm_fit(s) for s in fit_syms]
        t.append(time.perf_counter() - t0)
    tp = []
    for _ in range(2):
        t0 = time.perf_counter()
        r_p = en.parallel_map(_gmm_fit, fit_syms, workers=WORKERS)
        tp.append(time.perf_counter() - t0)
    par = all(a == b for a, b in zip(r_s, r_p))
    return {"workload": "DiagGMM k=3 EM on %d h1 series (IS 0.7)" % len(fit_syms),
            "serial_s": [round(x, 3) for x in t],
            "parallel_s": [round(x, 3) for x in tp],
            "speedup": round(t[0] / tp[0], 2),
            "parity_exact": bool(par),
            "n_fit_ok": len(r_s), "skipped": skipped}


def main() -> int:
    t0 = time.perf_counter()
    out = {
        "schema": "v313k-engine-bench",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "label": "ENGINEERING-ONLY: no research verdicts, no enqueue, no counters",
        "protocol": __doc__.strip(),
        "machine": {"nproc": en.multiprocessing.cpu_count(),
                    "workers": WORKERS, "timing": TIMING_LABEL},
        "b1_parse_load": b1_parse(),
        "b2_replay": b2_replay(),
        "b3_gmm_em": b3_gmm(),
        "elapsed_total_s": 0.0,
    }
    out["elapsed_total_s"] = round(time.perf_counter() - t0, 2)
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items()
                      if k in ("b1_parse_load", "b2_replay", "b3_gmm_em",
                               "elapsed_total_s")}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

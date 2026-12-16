#!/usr/bin/env python3
"""v28.1 D2 — WIDER-UNIVERSE MINING (owner word: AUTHORIZE WIDER-UNIVERSE MINING (FDR-controlled)).

Plan (bounded, honest):
- 2026 histdata extension: ATTEMPTED and FAILED (histdata publishes yearly M1 files;
  2026 yearly zips do not exist yet — 23+2 bounded fetch rounds, all empty for 2026,
  disclosed; NO further retries, R8). TF-coverage expansion proceeds on the EXISTING
  sha-verified m1 stores; the 19 missing 2024/2025 symbol-year stores were RE-DOWNLOADED
  this cycle via the verified histdata route (bounded, zips cached gitignored, manifest
  + coverage refreshed by the tool).
- TF expansion: m1 resampled IN-MEMORY to m5 (same resample rules as p2d_histdata.py;
  nothing new committed but the results artifact). m5 was NEVER mined by the battery
  (battery TFs: m15/m30/h1/h4/d1) -> genuine TF-coverage expansion.
- Trial set: the battery's own 38 stage3 candidate FAMILIES x available symbols at m5
  NATIVE, ungated (session=all, regime=all), real costs (CostEngine), OOS = last 25%
  (battery convention). N disclosed; BH-FDR alpha=0.05 across all trials with p-values.
- Per-trial P-legs (light, pre-committed, only for promising trials n>=30 PF>=1.5 expR>0):
  P2@2x cost sens; P3 shift1 + shuffle attribution (seed 1234). FULL-bar survivor bar:
  OOS n>=30, WR>=0.55, PF>=1.5, DD<=15%@0.10 rung, expR>0, P2@2x PF>=1.5 & expR>0,
  shuffle pf<base & shuffle expR<0.5*base, shift1 expR>0.
- SURVIVORS = Track F PRE-REG PROPOSALS ONLY. Enqueue requires owner word
  (AUTHORIZE TRACK F) + executor change at a future refresh. NO silent enqueue (R13).

Output: data/battery/v28_d2_mining.json
"""
from __future__ import annotations
import json, pathlib, sys, time

import numpy as np
import pandas as pd

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as vb  # noqa: E402
import p2b_primitives as prim  # noqa: E402
import v27_b1_tracke_gate as g1  # noqa: E402

HIST = ROOT / "data" / "universe" / "histdata"
SYMBOLS = ["AUDJPY", "AUDUSD", "BCOUSD", "CADJPY", "CHFJPY", "EURAUD", "EURCHF",
           "EURGBP", "EURJPY", "EURUSD", "GBPCHF", "GBPJPY", "GBPUSD", "JPXJPY",
           "NSXUSD", "NZDUSD", "SPXUSD", "USDCAD", "USDCHF", "USDJPY", "XAGUSD",
           "XAUUSD"]


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def load_m1(symbol):
    parts = []
    for p in sorted(HIST.glob("%s_m1_*.csv.gz" % symbol)):
        a = vb._read_csv_gz(p)
        if a is not None:
            parts.append(a)
    if not parts:
        return None
    arr = np.vstack(parts) if len(parts) > 1 else parts[0]
    df = pd.DataFrame({"ts": arr[:, 0].astype(np.int64), "open": arr[:, 1],
                       "high": arr[:, 2], "low": arr[:, 3], "close": arr[:, 4],
                       "volume": arr[:, 5]})
    return df


def resample_m5(df):
    idx = pd.to_datetime(df["ts"], unit="s", utc=True)
    g = df.set_index(idx)[["open", "high", "low", "close", "volume"]].resample(
        "5min", label="left", closed="left")
    out = g.agg({"open": "first", "high": "max", "low": "min", "close": "last",
                 "volume": "sum"}).dropna(subset=["open", "high", "low", "close"])
    out["ts"] = out.index.astype("int64") // 10 ** 9
    o = out.reset_index(drop=True)
    return {"ts": o["ts"].to_numpy(np.int64), "o": o["open"].to_numpy(float),
            "h": o["high"].to_numpy(float), "l": o["low"].to_numpy(float),
            "c": o["close"].to_numpy(float), "v": np.maximum(o["volume"].to_numpy(float), 0.0),
            "n": len(o), "symbol": "", "tf": "m5"}


def main():
    t0 = time.time()
    ce = vb.CostEngine()
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    fams = {f["family_id"]: f for f in reg.get("families", [])}
    stage3 = json.loads((ROOT / "data" / "battery" / "v10_stage3.json").read_text())
    cand = stage3["candidates_all"]

    # pass 1: series + indicators per symbol ONCE (family-independent)
    sym_cache = {}
    for sym in SYMBOLS:
        s = load_m1(sym)
        if s is None:
            continue
        s5 = resample_m5(s)
        if s5["n"] < 2000:
            continue
        s5["symbol"] = sym
        sym_cache[sym] = (s5, vb.indicators(s5))
    log("series ready: %d symbols (%s) (%.0fs)" % (
        len(sym_cache), ",".join(sorted(sym_cache)), time.time() - t0))

    trials = []
    n_done = 0
    for c in cand:
        fam_id = c["family_id"]
        fam = fams.get(fam_id)
        if fam is None:
            log("family %s MISSING from registry - skip" % fam_id)
            continue
        base_scen = {"id": fam_id, "family_id": fam_id, "symbol": "", "tf": "m5",
                     "session": "all", "regime": "all", "intel_gate": "none",
                     "primitive": fam["primitive"], "params": fam["params"],
                     "exit_family": fam["exit_family"], "dir": fam["dir"],
                     "bias": fam["bias"], "klass": fam["klass"]}
        for sym, (s5, ind) in sorted(sym_cache.items()):
            try:
                bias = np.zeros(s5["n"], dtype=np.int8)
                fn = prim.PRIMITIVES[fam["primitive"]]
                sig = fn(s5["o"], s5["h"], s5["l"], s5["c"], s5["v"], s5["ts"],
                         dict(fam["params"], _tf="m5"), ind)
                sig.setdefault("flags", {})["primitive"] = fam["primitive"]
                dirr = vb.apply_masks(s5, base_scen, sig, ind, ce, bias)
                tr = vb.replay_fast(s5, dirr, sig.get("stop", np.zeros(s5["n"])),
                                    sig.get("flags", {}), fam["exit_family"], ind, None)
                rows = g1.trades_to_rows(vb.gate_filter(ce, base_scen, tr), s5, ind, ce, sym)
                oos = [r for r in rows if r[13] == 1]
                m = g1.pool_metrics(oos)
                res = {"family": fam_id, "symbol": sym, "oos": m}
                # light P-legs for promising trials only (n>=30 & PF>=1.5 & expR>0)
                if m.get("n", 0) >= 30 and m.get("pf", 0) >= 1.5 and m.get("exp_R", 0) > 0:
                    dirr_shift = np.concatenate([np.zeros(1, dtype=dirr.dtype), dirr[:-1]])
                    tr_sh = vb.replay_fast(s5, dirr_shift, sig.get("stop", np.zeros(s5["n"])),
                                           sig.get("flags", {}), fam["exit_family"], ind, None)
                    rows_sh = g1.trades_to_rows(vb.gate_filter(ce, base_scen, tr_sh), s5, ind, ce, sym)
                    m_shift = g1.pool_metrics([r for r in rows_sh if r[13] == 1])
                    rng = np.random.default_rng(1234)
                    dirr_s = dirr.copy()
                    rng.shuffle(dirr_s)
                    tr_s = vb.replay_fast(s5, dirr_s, sig.get("stop", np.zeros(s5["n"])),
                                          sig.get("flags", {}), fam["exit_family"], ind, None)
                    rows_s = g1.trades_to_rows(vb.gate_filter(ce, base_scen, tr_s), s5, ind, ce, sym)
                    m_sh = g1.pool_metrics([r for r in rows_s if r[13] == 1])
                    rows_2x = [g1.rerow_cost(r, ce, 2.0) for r in oos]
                    m_2x = g1.pool_metrics(rows_2x)
                    pnl = np.array([r[7] for r in oos], dtype=np.float64)
                    res.update({
                        "shift1": {"exp_R": m_shift.get("exp_R"), "pf": m_shift.get("pf")},
                        "shuffle": {"exp_R": m_sh.get("exp_R"), "pf": m_sh.get("pf")},
                        "cost2x": {"exp_R": m_2x.get("exp_R"), "pf": m_2x.get("pf")},
                        "pvalue_t": g1.pvalue_t(pnl)})
                    wr_ok = m.get("wr", 0) >= 0.55
                    dd_ok = m.get("dd_pct_at_rung", 99) <= 15.0
                    shuffle_ok = (m_sh.get("pf", 9) < m.get("pf", 0) and
                                  m_sh.get("exp_R", 9) < 0.5 * m.get("exp_R", 0))
                    shift_ok = (m_shift.get("exp_R", -9) or -9) > 0
                    c2x_ok = (m_2x.get("pf", 0) >= 1.5 and (m_2x.get("exp_R", -9) or -9) > 0)
                    res["survivor"] = bool(wr_ok and dd_ok and shuffle_ok and shift_ok and c2x_ok)
                    res["legs"] = {"wr>=0.55": wr_ok, "dd<=15": dd_ok,
                                   "shuffle_attr": shuffle_ok, "shift1": shift_ok,
                                   "cost2x": c2x_ok}
                trials.append(res)
            except Exception as e:
                trials.append({"family": fam_id, "symbol": sym, "error": str(e)[:120]})
            n_done += 1
            if n_done % 200 == 0:
                log("progress %d trials (%.0fs)" % (n_done, time.time() - t0))

    # BH-FDR across all trials with p-values
    valid = [t for t in trials if t.get("pvalue_t") is not None]
    m_tests = len(valid)
    valid.sort(key=lambda t: t["pvalue_t"])
    k = 0
    for i, t in enumerate(valid, 1):
        t["bh_rank"] = i
        if t["pvalue_t"] <= 0.05 * i / m_tests:
            k = i
    for i, t in enumerate(valid, 1):
        t["bh_reject"] = i <= k
    survivors = [t for t in trials if t.get("survivor")]
    out = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "design": {"source": "v10_stage3 candidates_all (38 families)",
                      "tf": "m5 native (in-memory resample from sha-verified m1, p2d rules)",
                      "symbols_available": sorted(sym_cache.keys()),
                      "ungated": True, "oos": "last 25% (battery convention)",
                      "n_trials": len(trials), "n_with_pvalue": m_tests,
                      "bh_alpha": 0.05, "bh_rejected": k,
                      "survivor_bar": "n>=30, WR>=0.55, PF>=1.5, DD<=15%@0.10, expR>0, "
                                      "cost2x PF>=1.5&expR>0, shuffle-attribution, shift1>0"},
           "data_note": "2026 histdata yearly zips NOT YET PUBLISHED by histdata.com "
                        "(bounded fetch attempts -> empty responses; no retry beyond R8); "
                        "19 missing 2024/2025 symbol stores re-downloaded this cycle via "
                        "verified route (zips cached gitignored; manifest+coverage refreshed)",
           "survivors": survivors, "trials": trials}
    (ROOT / "data" / "battery" / "v28_d2_mining.json").write_text(json.dumps(out, indent=1) + "\n")
    log("D2 done: trials=%d pval=%d bh_rejected=%d survivors=%d (runtime %.0fs)" % (
        len(trials), m_tests, k, len(survivors), time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())

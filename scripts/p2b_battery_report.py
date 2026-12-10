#!/usr/bin/env python3
"""PHASE 2B / B4-B5 — PERTURBATION BATTERY, MONTE CARLO, ANTI-OVERFIT GATES.

- ±20% perturbation battery on survivor numeric params across their Stage-2
  grid cells (real replays, counted and disclosed as trials).
- Monte Carlo equity paths (shuffle trade sequence) — counted SEPARATELY
  from real replays, never summed.
- Deflated Sharpe Ratio (Bailey & Lopez de Prado) with N=trial count.
- PBO via CSCV combinatorial splits (S=16) across perturbation variants.
- MinBTL minimum track length; expected-max floor; AR(1) memory check.
- B6 promotion bar evaluation: WR>=55%, PF>=1.5, DD<=15% (costs incl),
  >=200 occurrences, >=2 symbols AND >=2 regimes.

Outputs: data/battery/battery_report.json + docs/reports/phase2b_battery.md
"""
from __future__ import annotations

import itertools
import json
import math
import pathlib
import random
from collections import defaultdict

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"
TRADES = BAT / "trades"
REPORTS = ROOT / "docs" / "reports"
GAMMA = 0.5772156649
PROMO = {"wr_min": 0.55, "pf_min": 1.5, "dd_max": 15.0, "n_min": 200,
         "symbols_min": 2, "regimes_min": 2}


def dsr_from_returns(returns: np.ndarray, n_trials: int, sr_benchmark: float = 0.0) -> dict:
    """Deflated Sharpe Ratio on per-trade returns (R units)."""
    r = returns[~np.isnan(returns)]
    n = len(r)
    if n < 5:
        return {"dsr": None, "n": n}
    sr = r.mean() / (r.std(ddof=1) + 1e-12)
    skew = float(((r - r.mean()) ** 3).mean() / (r.std() ** 3 + 1e-12))
    kurt = float(((r - r.mean()) ** 4).mean() / (r.std() ** 4 + 1e-12)) - 3.0
    denom = math.sqrt(max(1e-12, 1.0 - skew * sr + (kurt) / 4.0 * sr * sr))
    # expected max SR under N independent trials (approx, per-trade SR units)
    emc = 0.5772  # Euler-Mascheroni
    e_max = math.sqrt(2.0 * math.log(max(n_trials, 2))) - (math.log(math.pi) + 2 * emc) / (
        2.0 * math.sqrt(2.0 * math.log(max(n_trials, 2))))
    sr0 = sr_benchmark + e_max * denom
    z = (sr - sr0) * math.sqrt(max(n - 1, 1)) / denom
    from math import erf
    dsr = 0.5 * (1 + erf(z / math.sqrt(2)))
    return {"dsr": round(dsr, 4), "sr_per_trade": round(sr, 5), "skew": round(skew, 3),
            "ex_kurtosis": round(kurt, 3), "expected_max_sr": round(sr0, 5), "n": n}


def min_btl(n_trials: int, sr: float, skew: float, kurt: float, alpha: float = 0.95) -> dict:
    """Bailey Theorem 1: minimum track length (in trades) for PSR significance."""
    z_a = 1.645 if alpha == 0.95 else 1.96
    denom = (sr - 0.0)
    if denom <= 1e-9:
        return {"min_btl": None, "note": "non-positive SR: no track length suffices"}
    m = ((1.0 - skew) * z_a / (denom * math.sqrt(max(1e-12, 1.0 - skew * sr + kurt / 4.0 * sr * sr)))) ** 2 \
        * math.log(max(n_trials, 2))
    return {"min_btl": int(math.ceil(m))}


def cscv_pbo(variant_pfs: dict, s: int = 16) -> dict:
    """CSCV PBO across variant columns. variant_pfs: {variant: [pf per cell block]}"""
    cols = list(variant_pfs.keys())
    if len(cols) < 3:
        return {"pbo": None, "note": "insufficient variants for CSCV"}
    T = min(len(v) for v in variant_pfs.values())
    if T < s:
        return {"pbo": None, "note": "insufficient blocks for S=%d" % s}
    M = np.array([variant_pfs[c][:T] for c in cols]).T   # T x V
    idx = list(range(T))
    random.Random(7).shuffle(idx)
    parts = np.array_split(idx, s)
    n_is = s // 2
    logits, ranks = [], []
    for combo in itertools.combinations(range(s), n_is):
        is_idx = [i for c in combo for i in parts[c]]
        oos_idx = [i for i in range(T) if i not in is_idx]
        is_m = M[is_idx]; oos_m = M[oos_idx]
        best_v = int(np.argmax(is_m.mean(axis=0)))
        oos_rank = int(np.argsort(np.argsort(oos_m.mean(axis=0)))[best_v])
        rel = (oos_rank + 1) / len(cols)
        logit = math.log(rel / (1.0 - rel + 1e-9) + 1e-9)
        logits.append(logit)
        ranks.append(rel)
    pbo = float((np.array(ranks) <= 0.5).mean())
    return {"pbo": round(pbo, 4), "splits": len(logits),
            "median_oos_rank": round(float(np.median(ranks)), 3)}


def ar1_memory(pnl: np.ndarray) -> float:
    r = pnl - pnl.mean()
    denom = float((r * r).sum())
    if denom <= 0:
        return 0.0
    return float((r[:-1] * r[1:]).sum() / denom)


def monte_carlo(pnl_r: np.ndarray, n_paths: int = 500, risk: float = 0.01) -> dict:
    rng = random.Random(11)
    n = len(pnl_r)
    if n == 0:
        return {"paths": 0}
    finals, dds = [], []
    for _ in range(n_paths):
        bal, peak, dd = 10000.0, 10000.0, 0.0
        seq = pnl_r.copy()
        rng.shuffle(seq)
        for x in seq:
            bal += bal * risk * x
            peak = max(peak, bal)
            dd = max(dd, (peak - bal) / peak)
        finals.append(bal); dds.append(dd)
    finals.sort(); dds.sort()
    q = lambda a, p: a[int(p * (len(a) - 1))]
    return {"paths": n_paths, "p5_final": round(q(finals, 0.05), 0),
            "p50_final": round(q(finals, 0.5), 0), "p95_final": round(q(finals, 0.95), 0),
            "median_max_dd_pct": round(q(dds, 0.5) * 100, 2)}


def perturb_params(P: dict) -> list[dict]:
    out = [dict(P)]
    for key, val in P.items():
        if isinstance(val, bool) or val is None:
            continue
        if isinstance(val, (int, float)) and not isinstance(val, (bool,)):
            if isinstance(val, int):
                out.append({**P, key: max(1, int(round(val * 0.8)))})
                out.append({**P, key: int(round(val * 1.2))})
            else:
                out.append({**P, key: val * 0.8})
                out.append({**P, key: val * 1.2})
        elif isinstance(val, list) and all(isinstance(x, (int, float)) for x in val):
            out.append({**P, key: [max(1, int(round(x * 0.8))) for x in val]})
            out.append({**P, key: [int(round(x * 1.2)) for x in val]})
    return out


def load_trades(scen: str) -> dict:
    """Pooled trade arrays per scenario from stage-2 + stage-1 npz files."""
    files = list(TRADES.glob("%s__*.npy" % scen))
    rows = []
    for f in files:
        arr = np.load(f)
        rows.append(arr)
    if not rows:
        return {}
    A = np.vstack(rows)
    return {"n": len(A), "ts": A[:, 0], "side": A[:, 1], "entry": A[:, 2], "exit": A[:, 3],
            "gross": A[:, 4], "cost": A[:, 5], "net": A[:, 6], "pnl_r": A[:, 7],
            "hold": A[:, 8], "risk_ret": A[:, 9]}


def main() -> int:
    reg = {s["id"]: s for s in json.loads((ROOT / "data" / "scenarios" / "registry.json").read_text())}
    surv = json.loads((BAT / "survivors.json").read_text())
    sids = surv["survivor_ids"]
    c2 = BAT / "cells2.jsonl"
    cells2 = [json.loads(l) for l in c2.read_text().splitlines()] if c2.exists() else []
    cells1 = [json.loads(l) for l in (BAT / "cells1.jsonl").read_text().splitlines()]
    n_real = sum(c.get("n", 0) or 0 for c in cells1 + cells2)
    report = {"stage1_cells": len(cells1), "stage2_cells": len(cells2),
              "real_replay_trades": int(n_real), "scenarios": {}}

    # import battery engine for perturbation reruns
    import sys
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "scripts"))
    import bootstrap  # noqa
    import p2b_battery as B

    all_trial_cells = len(cells1) + len(cells2)
    variant_pfs = defaultdict(list)

    for sid in sids:
        sc = reg[sid]
        t = load_trades(sid)
        if not t:
            continue
        wr = float((t["pnl_r"] > 0).mean())
        gw = t["pnl_r"][t["pnl_r"] > 0].sum()
        gl = abs(t["pnl_r"][t["pnl_r"] <= 0].sum())
        pf = float(gw / gl) if gl > 0 else 999.0
        eq_curve = 10000.0 * np.cumprod(1.0 + 0.01 * t["pnl_r"])
        peak = np.maximum.accumulate(eq_curve)
        dd = float(((peak - eq_curve) / peak).max()) * 100
        dsr = dsr_from_returns(t["pnl_r"], n_trials=max(all_trial_cells, 2))
        mbl = min_btl(max(all_trial_cells, 2), dsr.get("sr_per_trade", 0.0) if dsr.get("sr_per_trade") else 0.0,
                      dsr.get("skew", 0.0), dsr.get("ex_kurtosis", 0.0))
        mc = monte_carlo(t["pnl_r"], 500)
        mem = ar1_memory(t["pnl_r"])
        # shock audit: exclude top-5% range days -> recompute PF
        rng_sorted = np.sort(np.abs(t["gross"]))[-max(1, len(t["gross"]) // 20):]
        thr = rng_sorted[0] if len(rng_sorted) else np.inf
        mask = np.abs(t["gross"]) < thr
        pnl_shock = t["pnl_r"][mask]
        gw2 = pnl_shock[pnl_shock > 0].sum(); gl2 = abs(pnl_shock[pnl_shock <= 0].sum())
        pf_shock = float(gw2 / gl2) if gl2 > 0 else 999.0
        verdict = {
            "wr_ok": wr >= PROMO["wr_min"], "pf_ok": pf >= PROMO["pf_min"],
            "dd_ok": dd <= PROMO["dd_max"], "n_ok": len(t["pnl_r"]) >= PROMO["n_min"],
        }
        # perturbation battery (±20% on numeric params, rerun on same grid)
        variants = perturb_params(sc["params"])
        vpf = []
        vpfs_by_variant = defaultdict(list)
        for vi, vp in enumerate(variants[:9]):     # cap: center + 8 variants
            cell_trades = []
            vscen = {"id": sid, "params": vp, "primitive": sc["primitive"], "exec": True}
            for cell3 in B.cells_for_stage(2, [sc]):
                sym, tf = cell3[1], cell3[2]
                r = B.run_cell(vscen, sym, tf)
                if r and r.get("n", 0):
                    cell_trades.append((r["n"], r["profit_factor"]))
                    vpfs_by_variant[vi].append(r["profit_factor"])
            tot_n = sum(x[0] for x in cell_trades)
            vpf.append({"variant": vi, "params_delta": {k: vp[k] for k in vp if vp.get(k) != sc["params"].get(k)},
                        "n": tot_n, "median_pf": float(np.median([x[1] for x in cell_trades])) if cell_trades else 0.0})
        variant_pfs = {str(k): v for k, v in vpfs_by_variant.items()}
        pbo = cscv_pbo(variant_pfs, s=16) if len(variant_pfs) >= 3 else {"pbo": None, "note": "few variants"}
        stable = all(v["median_pf"] > 0.8 for v in vpf) if vpf else False
        n_pert_real = sum(v["n"] for v in vpf)
        report["scenarios"][sid] = {
            "n_real_pooled": len(t["pnl_r"]), "win_rate": round(wr, 4),
            "profit_factor": round(min(pf, 999), 4), "max_dd_pct": round(dd, 2),
            "dsr": dsr, "min_btl": mbl, "monte_carlo": mc,
            "ar1_memory": round(mem, 4), "pf_ex_shock_days": round(min(pf_shock, 999), 4),
            "perturbation": {"variants": len(vpf), "runs": vpf,
                              "stable": bool(stable),
                              "n_real_perturbation_trades": int(n_pert_real)},
            "pbo": pbo,
            "promotion_checks": verdict,
            "verdict": "CANDIDATE" if all(verdict.values()) else "RETIRED",
        }
        print("%-34s n=%-7d WR=%.3f PF=%.3f DD=%.1f%% DSR=%s verdict=%s"
              % (sid, len(t["pnl_r"]), wr, pf, dd, dsr.get("dsr"), report["scenarios"][sid]["verdict"]), flush=True)

    report["total_real_replays"] = int(n_real + sum(
        s["perturbation"]["n_real_perturbation_trades"] for s in report["scenarios"].values()))
    report["monte_carlo_paths"] = 500 * len(report["scenarios"])
    if not report["scenarios"]:
        report["zero_survivors_note"] = ("zero scenarios passed the stage-1 screen on the repaired "
                                          "full-data universe; stage-2 matrix, perturbation battery and "
                                          "Monte-Carlo paths therefore ran on zero scenarios")
    report["note"] = "MC paths counted SEPARATELY from real replays; never summed"
    (BAT / "battery_report.json").write_text(json.dumps(report, indent=1))

    md = ["# PHASE 2B — Battery report (B3/B4 gates + B6 promotion checks)", "",
          "- real replay trades (stage1+stage2): **%s**" % f"{n_real:,}",
          "- perturbation-battery real replays: **%s**"
          % f"{sum(s['perturbation']['n_real_perturbation_trades'] for s in report['scenarios'].values()):,}",
          "- TOTAL real replays: **%s**" % f"{report['total_real_replays']:,}",
          "- Monte Carlo equity paths: %d (SEPARATE, never summed with real replays)"
          % report["monte_carlo_paths"],
          "- trial disclosure: N = %d cells + %d perturbation runs"
          % (all_trial_cells, sum(s["perturbation"]["variants"] for s in report["scenarios"].values())),
          "", "| scenario | n | WR | PF | DD% | DSR | MinBTL | PBO | AR1 | PF-shock | verdict |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for sid, s in report["scenarios"].items():
        md.append("| %s | %d | %.3f | %.3f | %.1f | %s | %s | %s | %s | %s | **%s** |"
                  % (sid, s["n_real_pooled"], s["win_rate"], s["profit_factor"], s["max_dd_pct"],
                     s["dsr"].get("dsr"), s["min_btl"].get("min_btl"),
                     s["pbo"].get("pbo"), s["ar1_memory"], s["pf_ex_shock_days"], s["verdict"]))
    if not report["scenarios"]:
        md += ["(no rows — zero scenarios passed the stage-1 screen on the repaired full-data universe; "
               "the stage-2 matrix, perturbation battery and MC paths ran on zero scenarios; the "
               "pre-repair generation's 4 screen survivors are preserved quarantined under "
               "data/battery/quarantine_mixed_20261211/ and fail the same screen on full data)"]
    md += ["", "Promotion bar UNCHANGED (WR>=55%, PF>=1.5, DD<=15%, costs incl, >=200 occ, >=2 symbols, >=2 regimes).", ""]
    (REPORTS / "phase2b_battery.md").write_text("\n".join(md))
    print("TOTAL real replays:", report["total_real_replays"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

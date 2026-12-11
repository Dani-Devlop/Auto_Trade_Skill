#!/usr/bin/env python3
"""v10 (PHASE 2E-GENERATIVE) G3 — NICHE FUNNEL (replaces pooled screen).

stage-0  per-niche (symbol x TF x session x regime) cost-adjusted expectancy>0
         on IS trades (n_is>=30) + BH-FDR across niches (q=0.05, one-sided
         t-test on IS per-trade net R).
stage-1  sub-period stability (>=ceil(3/4 * 6)=5 of 6 IS quarters exp_R>0 at
         n_q>=8) AND +/-20% perturbation on the family's key param (both
         directions must keep exp_R_is>0 at n_is>=15).
stage-2  walk-forward OOS confirmation on held-out last 25%: exp_R_oos>0,
         n_oos>=10, PF_oos>1.0.
stage-3  family-level promotion bar UNCHANGED (WR>=55, PF>=1.5, DD<=15,
         costs incl, >=200 occ, >=2 symbols AND >=2 regimes measured at
         entry) + DSR / MinBTL / PBO-CSCV / AR1 disclosure + MC paths
         (separate counter, never summed with real replays).

Also produces the G1 sensitivity artifact: exact 0.5x/1x/2x cost re-pricing
of every stage-0 passer from its saved trades (funding never swept) plus the
old-2B cost model re-applied to the SAME trades (old-vs-new quantified).

Outputs:
  data/battery/v10_stage0_ids.json, v10_stage1_ids.json, v10_stage2_ids.json
  data/battery/v10_funnel_report.json, v10_stage3.json,
  data/battery/v10_cost_sensitivity.json
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve()
REPO = ROOT.parents[1]
_scripts = str(REPO / "scripts")
if _scripts not in sys.path:
    sys.path.insert(0, _scripts)

BAT = REPO / "data" / "battery"
TRADES = BAT / "v10_trades"
Q_FDR = 0.05
STAGE1_Q_MIN_N = 8
STAGE1_Q_PASS = 5          # >=5 of 6 IS quarters
PERT_MIN_N = 15
OOS_MIN_N = 10
PROMO = {"wr_min": 0.55, "pf_min": 1.5, "dd_max_pct": 15.0, "n_min": 200,
         "symbols_min": 2, "regimes_min": 2}
RISK = 0.01

HIGH_WR_CLASSES = {"meanrev", "session"}
HIGH_R_CLASSES = {"trend", "breakout", "daily"}


def load_cells(name: str) -> list[dict]:
    out = []
    p = BAT / name
    if not p.exists():
        return out
    for line in p.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def ttest_p_one_sided(x: np.ndarray) -> float:
    n = len(x)
    if n < 2:
        return 1.0
    mu = x.mean(); sd = x.std(ddof=1)
    if sd <= 1e-12:
        return 0.0 if mu > 0 else 1.0
    t = mu / (sd / math.sqrt(n))
    # normal approx (n>=30 everywhere by construction)
    return 0.5 * math.erfc(t / math.sqrt(2))


def bh_fdr(pvals: list[float], q: float) -> int:
    """Returns number of rejected hypotheses (BH step-up)."""
    m = len(pvals)
    if m == 0:
        return 0
    sp = sorted(pvals)
    k = 0
    for i in range(m):
        if sp[i] <= (i + 1) * q / m:
            k = i + 1
    return k


def load_trades_npz(scen_id: str) -> np.ndarray | None:
    f = TRADES / ("%s.npz" % scen_id)
    if not f.exists():
        return None
    return np.load(f)["trades"]


# old 2B cost model (verbatim semantics of p2b_battery.exec_cost) for delta
OLD_COSTS = {
    "fx_major":  {"spread": 0.00010, "comm": 0.00006, "slip": 0.00003,
                  "asia_extra": 0.00006, "rollover_extra": 0.00030, "swap": 0.0000015},
    "fx_cross":  {"spread": 0.00015, "comm": 0.00006, "slip": 0.00003,
                  "asia_extra": 0.00008, "rollover_extra": 0.00030, "swap": 0.0000020},
    "metal":     {"spread": 0.00035, "comm": 0.00006, "slip": 0.00005,
                  "asia_extra": 0.00010, "rollover_extra": 0.00030, "swap": 0.0000030},
}
FX_MAJORS = {"EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD", "NZDUSD"}
BAR_MIN = {"m15": 15, "m30": 30, "h1": 60, "h4": 240, "d1": 1440}


def old_cost_frac(symbol: str, entry: float, hour_in: int, hold_bars: int,
                  tf: str) -> float:
    if symbol in FX_MAJORS:
        cc = OLD_COSTS["fx_major"]
    elif symbol.endswith("USDT"):
        return 0.0  # crypto old model handled by measured-funding note; tiers differ
    elif symbol in ("XAUUSD", "XAGUSD"):
        cc = OLD_COSTS["metal"]
    else:
        cc = OLD_COSTS["fx_cross"]
    cost = cc["spread"] + cc["comm"] + cc["slip"]
    if 22 <= hour_in or hour_in < 7:
        cost += cc["asia_extra"]
    if hour_in == 21:
        cost += cc["rollover_extra"]
    cost += cc["swap"] * max(hold_bars, 0)
    return cost


def stage0(cells: list[dict]) -> tuple[list[dict], dict]:
    cands = []
    for c in cells:
        if c.get("error") or c.get("missing_data"):
            continue
        if c.get("n_is", 0) >= 30 and c.get("exp_R_is", 0) > 0:
            cands.append(c)
    # BH-FDR on IS per-trade R
    tested = []
    for c in cands:
        A = load_trades_npz(c["scenario"])
        if A is None:
            continue
        isx = A[:, 13] == 0
        if isx.sum() < 30:
            continue
        p = ttest_p_one_sided(A[isx, 7])
        tested.append((c, p, float(A[isx, 7].mean()), float(A[isx, 7].std(ddof=1))))
    k = bh_fdr([p for _, p, _, _ in tested], Q_FDR)
    tested.sort(key=lambda x: x[1])
    passed = [t[0] for t in tested[:k]]
    info = {"candidates_n30": len(cands), "tested_bh": len(tested), "m": len(tested),
            "bh_k_rejected": k, "q": Q_FDR,
            "max_p_at_k": round(tested[k - 1][1], 6) if k else None,
            "passed": len(passed)}
    return passed, info


def stage1(passed: list[dict], cells_by_id: dict, pert_cells: list[dict]) -> tuple[list[dict], dict]:
    stable = []
    for c in passed:
        qs = c.get("quarters_is", [])
        ok_q = sum(1 for qq in qs if qq["n"] >= STAGE1_Q_MIN_N and qq["exp_R"] > 0)
        if ok_q >= STAGE1_Q_PASS:
            stable.append(c)
    pert_by_parent: dict[str, list[dict]] = {}
    for p in pert_cells:
        parent = p.get("parent_scenario")
        if not parent:  # resume-safe fallback: parse the __d20/__u20 suffix
            pid = p.get("scenario") or ""
            parent = pid.rsplit("__d20", 1)[0].rsplit("__u20", 1)[0] \
                if ("__d20" in pid or "__u20" in pid) else ""
        pert_by_parent.setdefault(parent, []).append(p)
    surv = []
    detail = {}
    for c in stable:
        runs = pert_by_parent.get(c["scenario"], [])
        ok = [r for r in runs if r.get("n_is", 0) >= PERT_MIN_N
              and r.get("exp_R_is", 0) > 0]
        detail[c["scenario"]] = {"quarters_pass": sum(
            1 for qq in c.get("quarters_is", []) if qq["n"] >= STAGE1_Q_MIN_N
            and qq["exp_R"] > 0), "pert_runs": len(runs), "pert_ok": len(ok)}
        if len(runs) >= 2 and len(ok) >= 2:
            surv.append(c)
    info = {"stage0_passed": len(passed), "quarter_stable": len(stable),
            "perturbation_stable": len(surv), "detail_sample":
                {k: v for k, v in list(detail.items())[:5]}}
    return surv, info


def stage2(surv: list[dict]) -> tuple[list[dict], dict]:
    conf = []
    for c in surv:
        if c.get("n_oos", 0) >= OOS_MIN_N and c.get("exp_R_oos", 0) > 0 \
                and c.get("pf_oos", 0) > 1.0:
            conf.append(c)
    info = {"stage1": len(surv), "oos_confirmed": len(conf)}
    return conf, info


def stage3(conf: list[dict], reg: dict, n_trials: int) -> tuple[list[dict], dict]:
    import p2b_battery_report as rep  # dsr/min_btl/cscv/mc/ar1
    by_fam: dict[str, list[dict]] = {}
    for c in conf:
        by_fam.setdefault(c["family_id"], []).append(c)
    candidates, pool_meta = [], []
    for fam, niches in sorted(by_fam.items()):
        niches.sort(key=lambda c: (-(c.get("exp_R_is") or 0)))
        chosen, seen_st = set(), []
        for c in niches:
            st = (c["symbol"], c["tf"])
            if st in chosen:
                continue
            chosen.add(st)
            seen_st.append(c)
        rows = []
        for c in seen_st:
            A = load_trades_npz(c["scenario"])
            if A is None:
                continue
            rows.append(A)
        if not rows:
            continue
        A = np.vstack(rows)
        pnl = A[:, 7]
        n = len(pnl)
        if n < PROMO["n_min"]:
            pool_meta.append({"family_id": fam, "n_pool": n, "verdict": "n<200"})
            continue
        wr = float((pnl > 0).mean())
        gw = pnl[pnl > 0].sum(); gl = abs(pnl[pnl <= 0].sum())
        pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
        order = np.argsort(A[:, 0], kind="stable")
        pnl_ch = pnl[order]
        eq = np.empty(n + 1); eq[0] = 10000.0
        for i in range(n):
            eq[i + 1] = eq[i] * (1 + RISK * pnl_ch[i])
        peak = np.maximum.accumulate(eq)
        dd = float(((peak - eq) / peak).max()) * 100
        syms = len(set(A[:, 0].astype(int) * 0 + 1)) if False else \
            len({c["symbol"] for c in seen_st})
        regs = len({int(v) for v in A[:, 12]})
        dsr = rep.dsr_from_returns(pnl, n_trials)
        mbtl = rep.min_btl(n_trials, dsr.get("sr_per_trade") or 0.0,
                           dsr.get("skew") or 0.0, dsr.get("ex_kurtosis") or 0.0)
        ar1 = rep.ar1_memory(pnl)
        passed_bar = (wr >= PROMO["wr_min"] and pf >= PROMO["pf_min"]
                      and dd <= PROMO["dd_max_pct"] and n >= PROMO["n_min"]
                      and syms >= PROMO["symbols_min"] and regs >= PROMO["regimes_min"])
        rec = {"family_id": fam, "primitive": niches[0]["primitive"],
               "klass": niches[0]["klass"], "exit_family": niches[0]["exit_family"],
               "niches_pool": len(seen_st), "n": n, "wr": round(wr, 4),
               "pf": round(min(pf, 999), 4), "dd_pct": round(dd, 2),
               "symbols": syms, "regimes": regs,
               "exp_R": round(float(pnl.mean()), 4),
               "dsr": dsr, "min_btl": mbtl, "ar1": round(ar1, 3),
               "pass_bar": passed_bar, "scen_ids": [c["scenario"] for c in seen_st]}
        candidates.append(rec)
        pool_meta.append({"family_id": fam, "n_pool": n,
                          "verdict": "PASS_BAR" if passed_bar else "fail_bar"})
    # PBO-CSCV across candidate families (8 blocks: 6 IS quarters + 2 OOS)
    pbo = {"pbo": None, "note": "needs >=3 candidates"}
    cands = [c for c in candidates if c["n"] > 0]
    if len(cands) >= 3:
        variant_pfs = {}
        for c in cands:
            A = np.vstack([load_trades_npz(sid) for sid in c["scen_ids"]
                           if load_trades_npz(sid) is not None])
            order = np.argsort(A[:, 0], kind="stable")
            pnl = A[order, 7]
            blocks = np.array_split(pnl, 8)
            pf_blocks = []
            for b in blocks:
                g = b[b > 0].sum(); los = abs(b[b <= 0].sum())
                pf_blocks.append(min(g / los, 999) if los > 0 else (999.0 if g > 0 else 0.0))
            variant_pfs[c["family_id"]] = pf_blocks
        pbo = rep.cscv_pbo(variant_pfs, s=8)
    promoted = [c for c in candidates if c["pass_bar"]]
    mc = {"paths": 0}
    if promoted:
        for c in promoted:
            A = np.vstack([load_trades_npz(sid) for sid in c["scen_ids"]
                           if load_trades_npz(sid) is not None])
            res = rep.monte_carlo(A[:, 7], n_paths=10000, risk=RISK)
            c["mc_separate_counter"] = res
            mc = {"paths": res["paths"], "note": "MC equity paths, SEPARATE from "
                  "real replay trades, never summed"}
    info = {"stage2": len(conf), "families_grouped": len(by_fam),
            "candidates": len(candidates), "promoted": len(promoted),
            "pbo_cscv": pbo, "mc": mc, "pool_meta_sample": pool_meta[:10]}
    return candidates, promoted, info


def sensitivity(passed0: list[dict], stage3_out: list[dict],
                cost_eng, cells_by_id: dict) -> dict:
    """Exact 0.5x/1x/2x re-pricing from saved trades + old-vs-new quantified."""
    out = {"multipliers": [0.5, 1.0, 2.0], "funding": "measured, never swept",
           "per_scenario": [], "old_vs_new": {}}
    cnt = {0.5: 0, 1.0: 0, 2.0: 0}
    old_exp, new_exp, ratios = [], [], []
    for c in passed0:
        A = load_trades_npz(c["scenario"])
        if A is None:
            continue
        sym = c["symbol"]
        row = {"scenario": c["scenario"], "klass": c.get("klass"),
               "exp_R": {}}
        for mult in (0.5, 1.0, 2.0):
            pnl = []
            for t in A:
                ts_in, side, entry, ex, gross = t[0], t[1], t[2], t[3], t[4]
                hold_bars = int(t[8]); ts_out = int(t[10])
                risk_ret = t[9]
                cst = cost_eng.trade_cost_frac(sym, float(entry), int(ts_in),
                                               ts_out, mult)
                if sym.endswith("USDT"):
                    cst += cost_eng.funding_cost_frac(sym, int(side), int(ts_in), ts_out)
                pnl.append((gross - cst) / risk_ret)
            pnl = np.array(pnl)
            row["exp_R"][str(mult)] = round(float(pnl.mean()), 4)
            if pnl.mean() > 0:
                cnt[mult] += 1
        # old 2B cost on same trades (fx/metal only; crypto tiers differ by design)
        if not sym.endswith("USDT"):
            olds, news = [], []
            for t in A:
                entry = float(t[2]); risk_ret = t[9]
                hour_in = int(t[11])
                hold_bars = int(t[8])
                oc = old_cost_frac(sym, entry, hour_in, hold_bars, c["tf"])
                news.append(t[7])  # net_r at 1x already costed
                olds.append((t[4] - oc) / risk_ret)
            if olds:
                old_exp.append(float(np.mean(olds)))
                new_exp.append(float(np.mean(news)))
                ratios.append(float(np.mean(olds) / np.mean(news)) if np.mean(news) else 0.0)
        out["per_scenario"].append(row)
    out["summary_stage0_passers"] = {
        "n": len(out["per_scenario"]),
        "exp_positive_at_0.5x": cnt[0.5],
        "exp_positive_at_1x": cnt[1.0],
        "exp_positive_at_2x": cnt[2.0]}
    if ratios:
        out["old_vs_new"] = {
            "n_passers_fxmetal": len(ratios),
            "median_old_exp_R": round(float(np.median(old_exp)), 4),
            "median_new_exp_R": round(float(np.median(new_exp)), 4),
            "median_ratio_old_over_new": round(float(np.median(ratios)), 2),
            "note": "old = 2B class-table cost re-applied to the SAME trades "
                    "(incl asia/rollover extras); new = v10 per-symbol documented "
                    "RT at 1x. Old>1 means the old model overstated costs."}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-perturb-check", action="store_true")
    args = ap.parse_args()
    reg = json.loads((REPO / "data" / "scenarios" / "registry_v10.json").read_text())
    cells = load_cells("v10_cells.jsonl")
    cells_by_id = {c["scenario"]: c for c in cells}
    n_base = reg["header"]["counts"]["scenarios_base"]
    n_total = reg["header"]["counts"]["scenarios_total"]
    real_trades = sum(c.get("n", 0) for c in cells if not c.get("error")
                      and not c.get("missing_data"))

    s0, info0 = stage0(cells)
    (BAT / "v10_stage0_ids.json").write_text(
        json.dumps([c["scenario"] for c in s0]))
    pert = load_cells("v10_perturb.jsonl")
    s3_all = []
    if args.skip_perturb_check or not pert:
        s1, info1 = [], {"stage0_passed": len(s0), "quarter_stable": None,
                         "perturbation_stable": 0, "note": "perturb runs pending"}
        s2, info2 = [], {"stage1": 0, "oos_confirmed": 0}
        s3, info3 = [], {"stage2": 0, "families_grouped": 0, "candidates": 0,
                         "promoted": 0, "pbo_cscv": {"pbo": None},
                         "mc": {"paths": 0}}
    else:
        s1, info1 = stage1(s0, cells_by_id, pert)
        s2, info2 = stage2(s1)
        s3_all, s3, info3 = stage3(s2, reg, n_base)
    (BAT / "v10_stage1_ids.json").write_text(json.dumps([c["scenario"] for c in s1]))
    (BAT / "v10_stage2_ids.json").write_text(json.dumps([c["scenario"] for c in s2]))
    (BAT / "v10_stage3.json").write_text(json.dumps({
        "promoted": s3,
        "candidates_all": s3_all}, indent=1, default=str))

    cost_eng = None
    sens = {}
    if s0:
        import v10_battery as vb
        cost_eng = vb.CostEngine()
        sens = sensitivity(s0, s3, cost_eng, cells_by_id)
        (BAT / "v10_cost_sensitivity.json").write_text(json.dumps(sens, indent=1))

    by_track = {"high_WR": {"s0": 0, "s1": 0}, "high_R": {"s0": 0, "s1": 0}}
    by_track["high_WR"]["s0"] = sum(1 for c in s0 if c.get("klass") in HIGH_WR_CLASSES)
    by_track["high_R"]["s0"] = sum(1 for c in s0 if c.get("klass") in HIGH_R_CLASSES)
    by_track["high_R"]["s1"] = sum(1 for c in s1 if c.get("klass") in HIGH_R_CLASSES)

    report = {
        "funnel_counts": {
            "registry_total": n_total, "registry_base": n_base,
            "cells_run": len(cells),
            "real_replay_trades_this_run": int(real_trades),
            "stage0_candidates_n30": info0.get("candidates_n30"),
            "stage0_bh_tested_m": info0.get("m"),
            "stage0_passed": info0.get("passed"),
            "stage1_quarter_stable": info1.get("quarter_stable"),
            "stage1_perturbation_stable": info1.get("perturbation_stable"),
            "stage2_oos_confirmed": info2.get("oos_confirmed"),
            "stage3_candidates": info3.get("candidates"),
            "stage3_promoted": info3.get("promoted"),
        },
        "tracks": by_track,
        "stage_details": {"stage0": info0, "stage1": info1,
                          "stage2": info2, "stage3": info3},
        "mc_separate": {"paths": info3.get("mc", {}).get("paths", 0),
                        "note": "Monte-Carlo equity paths counted SEPARATELY, "
                                "never summed with real replay trades"},
        "discipline": {"is_oos": "IS = first 75% of each symbol span; OOS = last 25%; "
                        "selection used IS only; stage-2 confirms OOS",
                       "bh_fdr_q": Q_FDR},
    }
    (BAT / "v10_funnel_report.json").write_text(json.dumps(report, indent=1, default=str))
    print(json.dumps(report["funnel_counts"], indent=1))
    print("TRACKS:", json.dumps(by_track))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

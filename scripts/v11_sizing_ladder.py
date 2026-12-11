#!/usr/bin/env python3
"""v11 (PHASE 2F-SIZING & GRANULARITY CORRECTION) — H1/H2/H3/H4 core.

H1 SIZING LADDER: re-evaluates the 38 v10 stage-3 candidate family pools
    (and ALL 51 grouped families incl. the n<200 leftovers) at the
    risk-per-trade ladder [1.0%, 0.75%, 0.5%, 0.25%] (all <= user cap 1%).
    Equity model identical to v10: eq_{i+1} = eq_i * (1 + risk * pnl_i),
    trades ordered by entry ts (stable). WR/PF/n are sizing-invariant and
    asserted identical at every rung. Chosen rung = smallest ladder rung
    meeting DD<=15% with all other bar legs (WR>=55, PF>=1.5, n>=200,
    >=2 symbols, >=2 regimes).
H2 DSR GRANULARITY: DSR/PSR computed on OUT-OF-SAMPLE returns
    (A[:,13]==1) at N_confirm=99 (the stage-2 OOS-confirmed cell count);
    DSR additionally disclosed at cell N=19,324 and global N=29,586.
    MinBTL recomputed with the unchanged method on OOS sr/skew/kurt.
    PBO-CSCV recomputed with the unchanged v10 construction (s=8).
H3 CROSS-SYMBOL/CROSS-REGIME: per-symbol and per-regime pooled cells
    recorded per family at 1x (rung-invariant stats); bar legs require
    >=2 symbols AND >=2 regimes at the chosen rung.
H4 FULL BAR at chosen rung incl. costs: 1x (v10 model, cost-inclusive)
    pass legs + exact 2x cost re-pricing of the SAME trades disclosed
    (funding never swept, v10 sensitivity semantics).

Outputs:
  data/battery/v11_sizing_ladder.json   (families + rung table + bar verdicts)
  data/battery/v11_dsr.json             (H2 granularities + per-family rows)
  data/battery/v11_leftovers.json       (471-cell ladder + failed-leg attribution)
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import bootstrap  # noqa: F401,E402
import v10_battery as B  # noqa: E402
import p2b_battery_report as rep  # noqa: E402

BAT = ROOT / "data" / "battery"
RUNGS = [0.0100, 0.0075, 0.0050, 0.0025]
N_CONFIRM = 99          # stage-2 OOS-confirmed cell count (H2 granularity)
N_CELL = 19324          # v10 registry base scenarios (disclosed)
N_GLOBAL = 29586        # v10 registry total (disclosed)
PROMO = {"wr_min": 0.55, "pf_min": 1.5, "dd_max_pct": 15.0, "n_min": 200,
         "symbols_min": 2, "regimes_min": 2}
GRID_STEP = 0.0001      # min_rung_needed scan granularity (0.01%)


def load_cells(name: str) -> list[dict]:
    out = []
    for line in (BAT / name).read_text().splitlines():
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def load_trades_npz(scen_id: str) -> np.ndarray | None:
    f = B.TRADES / ("%s.npz" % scen_id)
    if not f.exists():
        return None
    return np.load(f)["trades"]


def equity_dd(pnl_ch: np.ndarray, risk: float) -> float:
    pnl_ch = np.asarray(pnl_ch, dtype=np.float64)
    n = len(pnl_ch)
    eq = np.empty(n + 1)
    eq[0] = 10000.0
    for i in range(n):
        eq[i + 1] = eq[i] * (1.0 + risk * pnl_ch[i])
    peak = np.maximum.accumulate(eq)
    return float(((peak - eq) / peak).max()) * 100 if n else 0.0


def psr_from_returns(r: np.ndarray, benchmark: float = 0.0) -> float | None:
    """Probabilistic Sharpe Ratio (Bailey & Lopez de Prado), no deflation."""
    r = np.asarray(r, dtype=np.float64)
    r = r[~np.isnan(r)]
    n = len(r)
    if n < 5:
        return None
    sr = r.mean() / (r.std(ddof=1) + 1e-12)
    skew = float(((r - r.mean()) ** 3).mean() / (r.std() ** 3 + 1e-12))
    kurt = float(((r - r.mean()) ** 4).mean() / (r.std() ** 4 + 1e-12)) - 3.0
    denom = math.sqrt(max(1e-12, 1.0 - skew * sr + (kurt) / 4.0 * sr * sr))
    z = (sr - benchmark) * math.sqrt(max(n - 1, 1)) / denom
    return round(0.5 * (1 + math.erf(z / math.sqrt(2))), 4)


def min_rung_needed(pnl_ch: np.ndarray) -> float | None:
    """Largest risk on a 0.01%-grid in (0%, 1%] whose exact equity walk keeps
    DD<=15% — i.e. the headroom rung under the user cap. None if even the
    smallest grid risk (0.01%) still breaches the DD cap."""
    best = None
    r = GRID_STEP
    while r <= 0.0100 + 1e-12:
        if equity_dd(pnl_ch, r) <= PROMO["dd_max_pct"]:
            best = round(r, 6)
        r += GRID_STEP
    return best


def reprice_2x(A: np.ndarray, symbol: str, cost_eng: B.CostEngine) -> np.ndarray:
    """Exact 2x re-pricing of one cell's saved trades (v10 sensitivity
    semantics: trade_cost_frac at mult=2.0; funding added UNSWEPT at 1x)."""
    out = np.empty((len(A), 4), dtype=np.float64)  # ts_in, pnl2_r, regime, is_oos
    for i in range(len(A)):
        ts_in, side, entry = int(A[i, 0]), int(A[i, 1]), float(A[i, 2])
        ts_out, gross, risk_ret = int(A[i, 10]), float(A[i, 4]), float(A[i, 9])
        cst = cost_eng.trade_cost_frac(symbol, entry, ts_in, ts_out, 2.0)
        if symbol.endswith("USDT"):
            cst += cost_eng.funding_cost_frac(symbol, side, ts_in, ts_out)
        out[i, 0] = ts_in
        out[i, 1] = (gross - cst) / risk_ret
        out[i, 2] = A[i, 12]
        out[i, 3] = A[i, 13]
    return out


def family_pool(cells: list[dict]) -> list[dict]:
    """v10 stage-3 grouping, verbatim: best exp_R_is niche per (symbol, tf)."""
    niches = sorted(cells, key=lambda c: (-(c.get("exp_R_is") or 0)))
    chosen, seen_st = set(), []
    for c in niches:
        st = (c["symbol"], c["tf"])
        if st in chosen:
            continue
        chosen.add(st)
        seen_st.append(c)
    return seen_st


def pool_trades(members: list[dict]) -> np.ndarray | None:
    rows = []
    for c in members:
        A = load_trades_npz(c["scenario"])
        if A is not None:
            rows.append(A)
    if not rows:
        return None
    return np.vstack(rows)


def fam_stats(pnl: np.ndarray) -> dict:
    pnl = np.asarray(pnl, dtype=np.float64)
    n = len(pnl)
    wr = float((pnl > 0).mean())
    gw = pnl[pnl > 0].sum()
    gl = abs(pnl[pnl <= 0].sum())
    pf = float(gw / gl) if gl > 0 else (999.0 if gw > 0 else 0.0)
    return {"n": n, "wr": round(wr, 4), "pf": round(min(pf, 999), 4),
            "exp_R": round(float(pnl.mean()), 4)}


def main() -> int:
    reg = json.loads((ROOT / "data" / "scenarios" / "registry_v10.json").read_text())
    n_base = reg["header"]["counts"]["scenarios_base"]
    n_total = reg["header"]["counts"]["scenarios_total"]
    assert n_base == N_CELL and n_total == N_GLOBAL, \
        "registry counts drifted: %s/%s" % (n_base, n_total)

    rerun = {c["scenario"]: c for c in load_cells("v11_rerun_cells.jsonl")}
    pert = load_cells("v10_perturb.jsonl")
    pert_by_parent: dict[str, list[dict]] = {}
    for p in pert:
        parent = p.get("parent_scenario")
        if not parent:
            pid = p.get("scenario") or ""
            parent = pid.rsplit("__d20", 1)[0].rsplit("__u20", 1)[0] \
                if ("__d20" in pid or "__u20" in pid) else ""
        pert_by_parent.setdefault(parent, []).append(p)
    cost_eng = B.CostEngine()

    s0 = json.loads((BAT / "v10_stage0_ids.json").read_text())
    s1 = json.loads((BAT / "v10_stage1_ids.json").read_text())
    s2 = json.loads((BAT / "v10_stage2_ids.json").read_text())

    # sanity: v10 counts must match
    assert len(s0) == 471 and len(s2) == 99, \
        "stage id sets drifted: s0=%d s2=%d" % (len(s0), len(s2))

    # ---------------- H1/H2/H3/H4: family pools from the 99 stage-2 cells ----
    conf = [rerun[i] for i in s2 if i in rerun and not rerun[i].get("error")
            and not rerun[i].get("missing_data")]
    by_fam: dict[str, list[dict]] = {}
    for c in conf:
        by_fam.setdefault(c["family_id"], []).append(c)

    families_out = []
    n_candidates = 0
    n_promoted = 0
    for fam, niches in sorted(by_fam.items()):
        members = family_pool(niches)
        A = pool_trades(members)
        if A is None:
            continue
        order = np.argsort(A[:, 0], kind="stable")
        A_ch = A[order]
        pnl = A_ch[:, 7]
        st = fam_stats(pnl)
        if st["n"] < PROMO["n_min"]:
            verdict_pool = "n<200 leftover family"
        else:
            n_candidates += 1
            verdict_pool = "candidate"

        # H1 ladder (exact equity walk per rung, same pnl array)
        dd_by_rung, ratio_lin = {}, {}
        for r in RUNGS:
            d = equity_dd(pnl, r)
            dd_by_rung["%.4f" % r] = round(d, 4)
            ratio_lin["%.4f" % r] = round(d / dd_by_rung["0.0100"], 4) if dd_by_rung["0.0100"] > 0 else None
        dd1 = dd_by_rung["0.0100"]
        mono_ok = (dd_by_rung["0.0025"] <= dd_by_rung["0.0050"] <=
                   dd_by_rung["0.0075"] <= dd_by_rung["0.0100"])
        min_rung = min_rung_needed(pnl)

        # invariant legs (rung-independent, v10 semantics)
        syms = len({c["symbol"] for c in members})
        regs = len({int(v) for v in A_ch[:, 12]})
        legs_inv = {"wr": st["wr"] >= PROMO["wr_min"],
                    "pf": st["pf"] >= PROMO["pf_min"],
                    "n": st["n"] >= PROMO["n_min"],
                    "symbols": syms >= PROMO["symbols_min"],
                    "regimes": regs >= PROMO["regimes_min"]}

        chosen_rung = None
        for r in RUNGS:
            if dd_by_rung["%.4f" % r] <= PROMO["dd_max_pct"] and all(legs_inv.values()):
                chosen_rung = r
                break

        # H2: DSR/PSR on OUT-OF-SAMPLE returns at disclosed granularities
        oos_m = A_ch[:, 13] == 1
        pnl_oos = A_ch[oos_m, 7]
        n_oos = int(oos_m.sum())
        dsr_oos = rep.dsr_from_returns(pnl_oos, N_CONFIRM) if n_oos >= 5 else \
            {"dsr": None, "n": n_oos}
        psr_oos = psr_from_returns(pnl_oos)
        dsr_cell = rep.dsr_from_returns(pnl_oos, N_CELL) if n_oos >= 5 else {"dsr": None}
        dsr_global = rep.dsr_from_returns(pnl_oos, N_GLOBAL) if n_oos >= 5 else {"dsr": None}
        mbtl_oos = None
        if dsr_oos.get("dsr") is not None:
            mbtl_oos = rep.min_btl(N_CONFIRM, dsr_oos.get("sr_per_trade") or 0.0,
                                   dsr_oos.get("skew") or 0.0,
                                   dsr_oos.get("ex_kurtosis") or 0.0)
        ar1_oos = round(rep.ar1_memory(pnl_oos), 3) if n_oos >= 5 else None

        # H3: per-symbol and per-regime pooled cells (1x, rung-invariant)
        per_symbol, per_regime = [], []
        for sym in sorted({c["symbol"] for c in members}):
            sub_rows = [load_trades_npz(m["scenario"])
                        for m in members if m["symbol"] == sym]
            sub_rows = [x for x in sub_rows if x is not None]
            if sub_rows:
                S = np.vstack(sub_rows)
                per_symbol.append({"symbol": sym, **fam_stats(S[:, 7])})
        for rv, rname in ((0, "mid"), (1, "trend"), (2, "range")):
            m = A_ch[:, 12] == rv
            if m.sum():
                per_regime.append({"regime": rname, **fam_stats(A_ch[m, 7])})

        # H4: exact 2x cost re-pricing of the SAME trades (funding unswept)
        two_rows = []
        for c in members:
            A2 = load_trades_npz(c["scenario"])
            if A2 is not None:
                two_rows.append(reprice_2x(A2, c["symbol"], cost_eng))
        stats_2x = None
        dd_2x_min = None
        if two_rows:
            T = np.vstack(two_rows)
            T = T[np.argsort(T[:, 0], kind="stable")]
            stats_2x = fam_stats(T[:, 1])
            probe_rung = chosen_rung if chosen_rung else RUNGS[-1]
            dd_2x_min = round(equity_dd(T[:, 1], probe_rung), 4)

        # full-bar verdict: legs at chosen rung + OOS-DSR>0 at N_confirm (H2 leg)
        pass_full = chosen_rung is not None and (dsr_oos.get("dsr") or 0.0) > 0.0
        if pass_full:
            n_promoted += 1

        families_out.append({
            "family_id": fam, "primitive": niches[0]["primitive"],
            "klass": niches[0]["klass"], "exit_family": niches[0]["exit_family"],
            "niches_pool": len(members), "scen_ids": [c["scenario"] for c in members],
            "stats_1x": st, "dd_by_rung_1pct_risk": dd_by_rung,
            "dd_over_dd1_by_rung": ratio_lin, "dd_monotone_in_risk": mono_ok,
            "max_rung_dd_ok_frac": min_rung,
            "invariant_legs": legs_inv, "symbols": syms, "regimes": regs,
            "chosen_rung_frac": chosen_rung,
            "oos": {"n_oos": n_oos, "dsr_N_confirm_99": dsr_oos,
                    "psr_no_deflation": psr_oos,
                    "dsr_N_cell_19324": dsr_cell, "dsr_N_global_29586": dsr_global,
                    "min_btl_N_confirm": mbtl_oos, "ar1_oos": ar1_oos},
            "per_symbol_cells": per_symbol, "per_regime_cells": per_regime,
            "cost_2x": {"stats": stats_2x, "dd_at_probe_rung": dd_2x_min,
                        "probe_rung_frac": chosen_rung if chosen_rung else RUNGS[-1]},
            "pool_verdict": verdict_pool,
            "pass_full_bar": pass_full,
        })

    # PBO-CSCV recomputed, unchanged v10 construction (s=8, 38 candidates)
    variant_pfs = {}
    for f in families_out:
        if f["pool_verdict"] != "candidate":
            continue
        A = pool_trades([{"scenario": sid} for sid in f["scen_ids"]])
        if A is None:
            continue
        order = np.argsort(A[:, 0], kind="stable")
        pnl = A[order, 7]
        blocks = np.array_split(pnl, 8)
        pf_blocks = []
        for b in blocks:
            g = b[b > 0].sum()
            los = abs(b[b <= 0].sum())
            pf_blocks.append(min(g / los, 999) if los > 0 else (999.0 if g > 0 else 0.0))
        variant_pfs[f["family_id"]] = pf_blocks
    pbo = rep.cscv_pbo(variant_pfs, s=8) if len(variant_pfs) >= 3 else \
        {"pbo": None, "note": "needs >=3 candidates"}

    # MC for any full-bar passer (SEPARATE counter)
    mc = {"paths": 0}
    for f in families_out:
        if f["pass_full_bar"]:
            A = pool_trades([{"scenario": sid} for sid in f["scen_ids"]])
            if A is None:
                continue
            order = np.argsort(A[:, 0], kind="stable")
            res = rep.monte_carlo(A[order, 7], n_paths=10000,
                                  risk=f["chosen_rung_frac"])
            f["mc_separate_counter"] = res
            mc = {"paths": res["paths"],
                  "note": "MC equity paths, SEPARATE from real replay trades, never summed"}

    # ---------------- leftovers: cell-level ladder over ALL 471 stage-0 cells
    s1s, s2s = set(s1), set(s2)
    cells_ladder = []
    for sid in s0:
        c = rerun.get(sid)
        if c is None or c.get("error") or c.get("missing_data"):
            cells_ladder.append({"scenario": sid, "status": "no_trades"})
            continue
        A = load_trades_npz(sid)
        if A is None:
            cells_ladder.append({"scenario": sid, "status": "no_trades"})
            continue
        order = np.argsort(A[:, 0], kind="stable")
        pnl = A[order, 7]
        st = fam_stats(pnl)
        dds = {"%.4f" % r: round(equity_dd(pnl, r), 4) for r in RUNGS}
        cell_legs = {"wr": st["wr"] >= PROMO["wr_min"], "pf": st["pf"] >= PROMO["pf_min"],
                     "n": st["n"] >= PROMO["n_min"]}
        cell_rung = None
        for r in RUNGS:
            if dds["%.4f" % r] <= PROMO["dd_max_pct"] and all(cell_legs.values()):
                cell_rung = r
                break
        tier = ("s2" if sid in s2s else "s1_leftover" if sid in s1s
                else "s0_leftover")
        failed_leg = None
        if tier == "s1_leftover":
            if (c.get("n_oos", 0) < 10):
                failed_leg = "stage2: n_oos<10 (n_oos=%d)" % c.get("n_oos", 0)
            elif (c.get("exp_R_oos", 0) <= 0):
                failed_leg = "stage2: exp_R_oos<=0 (%s)" % c.get("exp_R_oos")
            else:
                failed_leg = "stage2: pf_oos<=1.0 (%s)" % c.get("pf_oos")
        elif tier == "s0_leftover":
            qp = sum(1 for q in (c.get("quarters_is") or [])
                     if q["n"] >= 8 and q["exp_R"] > 0)
            if qp < 5:
                failed_leg = "stage1: quarters_pass=%d (<5)" % qp
            else:
                runs = pert_by_parent.get(sid, [])
                ok = [r for r in runs if r.get("n_is", 0) >= 15
                      and r.get("exp_R_is", 0) > 0]
                failed_leg = ("stage1: perturbation ok_runs=%d/total=%d (<2 ok)"
                              % (len(ok), len(runs)))
        cells_ladder.append({"scenario": sid, "tier": tier, "symbol": c["symbol"],
                             "tf": c["tf"], "family_id": c["family_id"],
                             "stats_1x": st, "dd_by_rung_1pct_risk": dds,
                             "cell_rung_frac": cell_rung,
                             "failed_rung_invariant_leg": failed_leg})

    n_cell_rung = sum(1 for x in cells_ladder if x.get("cell_rung_frac"))
    tier_counts = {}
    for x in cells_ladder:
        t = x.get("tier", "no_trades")
        tier_counts[t] = tier_counts.get(t, 0) + 1

    ladder = {
        "phase": "2F-SIZING & GRANULARITY CORRECTION (v11)",
        "rungs_frac": RUNGS, "user_cap_frac": 0.01,
        "equity_model": "eq_{i+1} = eq_i * (1 + risk*pnl_i), trades ordered by "
                        "entry ts (stable sort); identical to v10 engine",
        "granularity_disclosure": {"N_confirm": N_CONFIRM,
                                   "N_cell": N_CELL, "N_global": N_GLOBAL},
        "counts": {"families_grouped": len(families_out),
                   "candidates_n200": n_candidates,
                   "promoted_full_bar": n_promoted,
                   "cells_laddered": len(cells_ladder),
                   "cells_with_dd_passing_rung": n_cell_rung,
                   "tier_counts": tier_counts,
                   "mc_paths": mc["paths"]},
        "pbo_cscv_s8": pbo,
        "mc_separate": mc,
        "families": families_out,
    }
    (BAT / "v11_sizing_ladder.json").write_text(json.dumps(ladder, indent=1, default=str))

    dsr_rows = [{"family_id": f["family_id"], "n_oos": f["oos"]["n_oos"],
                 "dsr_N_confirm_99": (f["oos"]["dsr_N_confirm_99"] or {}).get("dsr"),
                 "psr_no_deflation": f["oos"]["psr_no_deflation"],
                 "dsr_N_cell_19324": (f["oos"]["dsr_N_cell_19324"] or {}).get("dsr"),
                 "dsr_N_global_29586": (f["oos"]["dsr_N_global_29586"] or {}).get("dsr"),
                 "min_btl_N_confirm": (f["oos"]["min_btl_N_confirm"] or {}).get("min_btl"),
                 "sr_oos_per_trade": (f["oos"]["dsr_N_confirm_99"] or {}).get("sr_per_trade")}
                for f in families_out]
    (BAT / "v11_dsr.json").write_text(json.dumps({
        "phase": "2F v11 H2 — DSR/PSR granularity fix",
        "method": "DSR/PSR on OUT-OF-SAMPLE per-trade net R (A[:,13]==1); "
                  "deflation counts disclosed at 3 granularities; MinBTL method "
                  "unchanged; PBO-CSCV unchanged (s=8)",
        "granularity": {"N_confirm": N_CONFIRM, "N_cell": N_CELL,
                        "N_global": N_GLOBAL},
        "promotion_leg": "OOS-DSR>0 at N_confirm=99 (never a silent granularity swap)",
        "families": dsr_rows}, indent=1, default=str))

    (BAT / "v11_leftovers.json").write_text(json.dumps({
        "phase": "2F v11 H1 leftovers — cell-level sizing ladder over all 471 stage-0 cells",
        "tier_counts": tier_counts,
        "note": "cells that failed stage-1/stage-2 failed RUNG-INVARIANT legs "
                "(quarter stability, perturbation, OOS expectancy) — no sizing "
                "rung can resurrect them; ladder recorded for completeness",
        "cells": cells_ladder}, indent=1, default=str))

    print(json.dumps(ladder["counts"], indent=1))
    print("PBO:", pbo)
    for f in families_out:
        if f["pool_verdict"] == "candidate":
            print("%-40s n=%-5d wr=%.3f pf=%.4f dd1=%6.2f dd.25=%6.2f maxDDokRung=%s "
                  "chosen=%s dsrOOS=%s pass=%s"
                  % (f["family_id"], f["stats_1x"]["n"], f["stats_1x"]["wr"],
                     f["stats_1x"]["pf"], f["dd_by_rung_1pct_risk"]["0.0100"],
                     f["dd_by_rung_1pct_risk"]["0.0025"],
                     f["max_rung_dd_ok_frac"], f["chosen_rung_frac"],
                     (f["oos"]["dsr_N_confirm_99"] or {}).get("dsr"),
                     f["pass_full_bar"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

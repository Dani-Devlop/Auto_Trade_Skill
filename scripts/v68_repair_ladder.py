#!/usr/bin/env python3
"""v68 IC0/IC1/IC2 — REPAIR-FIRST LADDER (R242): never delete before the ladder
is exhausted; re-backtest after EACH rung; keep improvements; log ALL attempts.

Engine-exact reuse (R233 lineage): the SAME engine path as the v57.3 WA plane —
  vb.load_series -> vb.indicators -> vg.run_rows (v32_ghij_gates) -> g1.pool_metrics
Completed-bar (R220), no lookahead, cost-aware (vb.CostEngine measured model).

Scope: REPAIRABLE cells from the v68 universe ledger ranked by proximity to the
carried bar (exp_R then pf, n_test>=30) from the v57.3 WA results plane, PLUS
forced cells: the 1 thin WA pass (AK-005 XAUUSD n15) and the 2 BH-failed gate
passers (occurrence-expanders applied).

Rungs (deterministic, applied per cell in order; every attempt logged):
  base       baseline re-evaluation (full-sample 2024-2025 histdata)
  exit_x1    exit_family swap (R3<->R2, R4, be1r_t, atr_trail, mm, partial)
  exit_x2    second exit variant
  param_lo   first numeric param stepped DOWN (>= floor)
  param_hi   first numeric param stepped UP
  tf_shift   one TF step (m15<->m30<->h1<->h4; d1 excluded from shifts)
  regime     trend<->range flip (all -> trend)
  session    specific -> all (loosen) ; all -> overlap (tighten)
  bias_d1    bias any -> d1
  loosen     session all + regime all (thin/near-zero occurrence expander)

Promotion (IC2): variant passes the CARRIED bar (wr>0.55, pf>=1.5, dd<=15%,
n>=30 — R-carry, NO bar lowering) AND a stability rung: exp_R>0 on BOTH
halves of the series (cheap overfit guard; full purged WF re-check is II0).
Promoted cells -> status REPAIRED in the v68 repair ledger (universe ledger
status update happens in IC2 commit).

IRREPARABLE (IC1): marked ONLY when every rung for a cell was tried and failed
(ladder exhausted) — logged with the reason; the cell stays in the universe
(status changes to IRREPARABLE, never deleted).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402 (pool_metrics engine-exact)
import v32_ghij_gates as vg         # noqa: E402 (run_rows engine-exact)
import v35_ab1_walkforward as ab1   # noqa: E402 (SCENS/FAMS registry)

LEDGER = ROOT / "data" / "universe" / "repair_ledger_v68.jsonl"
SUMMARY = ROOT / "data" / "universe" / "repair_summary_v68.json"

BAR = {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0, "min_n": 30}

TF_ORDER = ["m15", "m30", "h1", "h4"]
EXIT_SETS = {
    "R3": ["R2", "be1r_t", "R4", "atr_trail"],
    "R2": ["R3", "be1r_t", "atr_trail", "mm"],
    "R4": ["R3", "be1r_t", "partial", "atr_trail"],
    "be1r_t": ["R3", "atr_trail", "R2", "mm"],
    "atr_trail": ["R3", "be1r_t", "R2"],
    "mm": ["R3", "R2", "be1r_t"],
    "partial": ["R3", "R4", "be1r_t"],
}
PARAM_STEP = {  # numeric param ladder steps (deterministic; floor/ceil guarded)
    "trend_ema": (10, 0.7, 1.4), "atr_n": (4, 0.7, 1.4), "mult": (0.5, 0.8, 1.25),
    "lookback": (5, 0.7, 1.4), "period": (5, 0.7, 1.4), "len": (5, 0.7, 1.4),
    "n": (5, 0.7, 1.4), "window": (5, 0.7, 1.4), "ema": (10, 0.7, 1.4),
    "fast": (2, 0.7, 1.4), "slow": (4, 0.7, 1.4), "thresh": (0.1, 0.8, 1.2),
    "z": (0.25, 0.8, 1.2), "k": (0.2, 0.8, 1.2), "pct": (0.2, 0.8, 1.2),
}


def scen_of(base_id: str, symbol: str, tf_override=None) -> dict | None:
    """Engine-exact registry retarget (symbol swap ONLY) — v573 rows_for mirror."""
    if base_id not in ab1.SCENS:
        return None
    sreg = dict(ab1.SCENS[base_id])
    fam = ab1.FAMS[sreg["family_id"]]
    sreg.update({"primitive": fam["primitive"], "params": dict(fam["params"]),
                 "exit_family": fam["exit_family"], "dir": fam["dir"],
                 "bias": fam["bias"], "klass": fam["klass"]})
    sreg["symbol"] = symbol
    if tf_override:
        sreg["tf"] = tf_override
    return sreg


def run_rows(sreg: dict):
    s = vb.load_series(sreg["symbol"], sreg["tf"])
    if s is None or not s.get("n"):
        return None, "series_missing_%s_%s" % (sreg["symbol"], sreg["tf"])
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    try:
        rows, _dirr, _sig, _ind = vg.run_rows(s, sreg, ce, ind)
    except Exception as e:  # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, str(e)[:120])
    return sorted(rows, key=lambda r: r[0]), None


def metrics(rows) -> dict:
    m = g1.pool_metrics(list(rows))
    m.pop("regime_counts", None)
    m.pop("session_counts", None)
    return m


def stability_half(rows) -> bool:
    """Cheap overfit guard: exp_R>0 on BOTH time halves (before/after median ts)."""
    if len(rows) < 8:
        return False
    pnl = np.array([r[7] for r in rows], dtype=np.float64)
    ts = np.array([r[0] for r in rows], dtype=np.int64)
    med = np.median(ts)
    a, b = pnl[ts <= med], pnl[ts > med]
    return len(a) >= 3 and len(b) >= 3 and a.mean() > 0 and b.mean() > 0


def passes_bar(m) -> bool:
    return (m.get("n", 0) >= BAR["min_n"] and (m.get("wr") or 0) > BAR["wr"]
            and (m.get("pf") or 0) >= BAR["pf"]
            and (m.get("dd_pct_at_rung") or 99) <= BAR["dd_pct"])


def variants(sreg: dict) -> list[tuple[str, str, dict]]:
    """(rung, description, sreg_variant) — deterministic order."""
    out = []
    base_tf = sreg["tf"]
    fam = ab1.FAMS[sreg["family_id"]]
    ef = fam["exit_family"]
    exs = EXIT_SETS.get(ef, ["R3", "R2"])
    if len(exs) >= 1:
        v = dict(sreg); v["exit_family"] = exs[0]
        out.append(("exit_x1", "exit %s->%s" % (ef, exs[0]), v))
    if len(exs) >= 2:
        v = dict(sreg); v["exit_family"] = exs[1]
        out.append(("exit_x2", "exit %s->%s" % (ef, exs[1]), v))
    # param rungs: first numeric param in PARAM_STEP
    p0 = None; pk = None
    for k in sorted(fam["params"]):
        if isinstance(fam["params"][k], (int, float)) and k in PARAM_STEP:
            p0 = float(fam["params"][k]); pk = k
            break
    if pk and p0:
        floor, lo_m, hi_m = PARAM_STEP[pk]
        v = dict(sreg); v["params"] = dict(fam["params"])
        v["params"][pk] = max(floor, p0 * lo_m)
        out.append(("param_lo", "%s %.2f->%.2f" % (pk, p0, v["params"][pk]), v))
        v2 = dict(sreg); v2["params"] = dict(fam["params"])
        v2["params"][pk] = p0 * hi_m
        out.append(("param_hi", "%s %.2f->%.2f" % (pk, p0, v2["params"][pk]), v2))
    if base_tf in TF_ORDER:
        i = TF_ORDER.index(base_tf)
        for j in (i - 1, i + 1):
            if 0 <= j < len(TF_ORDER):
                v = dict(sreg); v["tf"] = TF_ORDER[j]
                out.append(("tf_shift", "tf %s->%s" % (base_tf, TF_ORDER[j]), v))
                break
    rg = sreg.get("regime", "all")
    v = dict(sreg)
    v["regime"] = {"trend": "range", "range": "trend", "all": "trend"}[rg]
    out.append(("regime", "regime %s->%s" % (rg, v["regime"]), v))
    ss = sreg.get("session", "all")
    v = dict(sreg); v["session"] = "all" if ss != "all" else "overlap"
    out.append(("session", "session %s->%s" % (ss, v["session"]), v))
    if sreg.get("bias") != "d1":
        v = dict(sreg); v["bias"] = "d1"
        out.append(("bias_d1", "bias any->d1", v))
    # loosen expander (always last)
    v = dict(sreg); v["session"] = "all"; v["regime"] = "all"; v["bias"] = fam["bias"]
    out.append(("loosen", "session all+regime all (occurrence expander)", v))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=100)
    ap.add_argument("--budget-min", type=int, default=50)
    ap.add_argument("--force", default="TRACKAK-005|XAUUSD,TRACKAS-017|EURUSD")
    a = ap.parse_args()
    t0 = time.time()
    budget = a.budget_min * 60

    wa = json.loads((ROOT / "data/battery/v573_wa_run.json").read_text())
    cands = []
    for r in wa.get("results", []):
        if r.get("verdict") == "FAIL" and (r.get("n_test") or 0) >= BAR["min_n"]:
            cands.append((-(r.get("exp_R") or -9), -(r.get("pf") or 0),
                          r["cell"], r["symbol"], r.get("base")))
    cands.sort()
    sel = [c for c in cands[: a.top]]
    forced = [tuple(x.split("|")) for x in a.force.split(",") if x]
    for cell, sym in forced:
        hit = [c for c in cands if c[2] == cell and c[3] == sym]
        if hit:
            sel.append(hit[0])
        else:  # thin/bh-failed rows may not be in FAIL set — resolve base from bh list
            for b in wa.get("bh_survivors", []):
                if b["cell"] == cell and b.get("symbol") == sym:
                    sel.append((0.0, 0.0, cell, sym, b["base"]))
    # dedupe
    seen = set(); sel2 = []
    for c in sel:
        k = (c[2], c[3])
        if k not in seen:
            seen.add(k); sel2.append(c)
    sel = sel2
    print("repair-ladder start: %d cells, budget %d min" % (len(sel), a.budget_min), flush=True)

    attempted = promoted = irreparable = skipped_data = 0
    promoted_list: list[dict] = []
    LEDGER.write_text("")  # fresh cycle ledger (attempts logged per cell)
    with LEDGER.open("a") as lf:
        for ci, (neg_exp, neg_pf, cell, sym, base) in enumerate(sel):
            if time.time() - t0 > budget:
                print("BUDGET_STOP after %d cells (disclosed, resume-safe)" % ci, flush=True)
                break
            sreg = scen_of(base, sym) if base else None
            if sreg is None:
                lf.write(json.dumps({"cell": cell, "symbol": sym, "rung": "base",
                                     "error": "base_missing:%s" % base}) + "\n")
                continue
            rec_cell = {"cell": cell, "symbol": sym, "base": base}
            base_rows, err = run_rows(sreg)
            if base_rows is None:
                skipped_data += 1
                lf.write(json.dumps({**rec_cell, "rung": "base", "error": err}) + "\n")
                continue
            bm = metrics(base_rows)
            best = {"m": bm, "rung": "base", "sreg": None}
            lf.write(json.dumps({**rec_cell, "rung": "base", "desc": "baseline",
                                 **bm}) + "\n")
            attempted += 1
            cell_promoted = False
            for rung, desc, v in variants(sreg):
                rows, verr = run_rows(v)
                if rows is None:
                    lf.write(json.dumps({**rec_cell, "rung": rung, "desc": desc,
                                         "error": verr}) + "\n")
                    continue
                m = metrics(rows)
                improved = ((m.get("exp_R") or -9) > (bm.get("exp_R") or -9)
                            and (m.get("pf") or 0) > (bm.get("pf") or 0))
                promoted_ok = passes_bar(m) and stability_half(rows)
                lf.write(json.dumps({**rec_cell, "rung": rung, "desc": desc, **m,
                                     "improved": bool(improved),
                                     "bar_pass": bool(promoted_ok)}) + "\n")
                attempted += 1
                if promoted_ok and not cell_promoted:
                    promoted += 1
                    cell_promoted = True
                    promoted_list.append({**rec_cell, "rung": rung, "desc": desc, **m})
                    print("PROMOTED %s %s via %s (%s): n=%s wr=%s pf=%s exp_R=%s dd=%s"
                          % (cell, sym, rung, desc, m.get("n"), m.get("wr"),
                             m.get("pf"), m.get("exp_R"), m.get("dd_pct_at_rung")),
                          flush=True)
            if not cell_promoted:
                # IC1: ladder fully exhausted for this cell (all rungs tried, none
                # passed the carried bar) -> IRREPARABLE with logged reason
                irreparable += 1
                lf.write(json.dumps({**rec_cell, "rung": "LADDER_EXHAUSTED",
                                     "verdict": "IRREPARABLE",
                                     "reason": "all rungs tried; none passed carried bar"}) + "\n")
            if (ci + 1) % 25 == 0:
                print("chunk %d/%d done: att=%d prom=%d irrep=%d skip=%d elapsed=%.0fs"
                      % (ci + 1, len(sel), attempted, promoted, irreparable,
                         skipped_data, time.time() - t0), flush=True)

    summary = {
        "schema": "v68-repair-ladder", "cells_selected": len(sel),
        "attempts_logged": attempted, "promoted_repaired": promoted,
        "irreparable_marked": irreparable, "skipped_data_missing": skipped_data,
        "promoted_list": promoted_list,
        "bar": BAR, "stability_rung": "exp_R>0 both halves (cheap guard; II0 full WF applies to promotions)",
        "elapsed_s": round(time.time() - t0, 1),
        "note": "R242: no deletion; IRREPARABLE only after full ladder; all attempts logged",
    }
    SUMMARY.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "promoted_list"}, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""v70 ME0/ME1/ME2 — REPAIR-FIRST DEEP LADDER (R242), additive, resumable.

Scope: REPAIRABLE cells from universe_ledger_v68.jsonl ranked by exp_R (n>=30),
top --top cells, PLUS forced thin survivors (AK-005 XAUUSD thin, AS-017 EURUSD
BH-failed) per v70 spec. Engine-exact helpers imported from v68_repair_ladder
(vb.load_series -> vb.indicators -> vg.run_rows -> g1.pool_metrics; same path
as v57.3 WA / v68 IC ladder). Every rung attempt logged; promotion = carried
bar (NO lowering) + both-halves stability; IRREPARABLE only after all rungs
tried and failed (logged verbatim). Status updates land in the v70 universe
ledger at commit time (the v68 ledger file is never mutated — R214).

Resume-safe (R250): cells with a terminal line in the v70 ledger are skipped.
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

import v68_repair_ladder as rl  # noqa: E402 (engine-exact helpers)

UL68 = ROOT / "data" / "universe" / "universe_ledger_v68.jsonl"
LEDGER = ROOT / "data" / "universe" / "repair_ledger_v70.jsonl"
SUMMARY = ROOT / "data" / "universe" / "repair_summary_v70.json"
BAR = rl.BAR
TERMINAL = {"PROMOTED", "LADDER_EXHAUSTED", "BASE_MISSING"}


def select_cells(top: int, force: list) -> list:
    rows = []
    for ln in UL68.read_text().splitlines():
        if not ln.strip():
            continue
        r = json.loads(ln)
        if r.get("status") != "REPAIRABLE":
            continue
        m = r.get("metrics") or {}
        n = m.get("n") or 0
        if n >= BAR["min_n"]:
            rows.append((-(m.get("exp_R") or -9), -(m.get("pf") or 0),
                         r["klass"], r.get("symbol") or "", r))
    rows.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    sel = [(k, s, b, r) for (_e, _p, k, s, r) in rows[:top] for k, s, b, r in
           [(k, s, r.get("provenance", ""), r)]]
    # forced thin survivors
    out = [(k, s, None, r) for (k, s, _b, r) in sel]
    for klass, sym in force:
        hit = [x for x in out if x[0] == klass and x[1] == sym]
        if not hit:
            out.append((klass, sym, None, {"cell_id": "WA|%s|%s" % (klass, sym),
                                           "metrics": {}, "forced": True}))
    # dedupe by (klass, symbol)
    seen = set()
    fin = []
    for k, s, b, r in out:
        key = (k, s)
        if key in seen:
            continue
        seen.add(key)
        fin.append((k, s, b, r))
    return fin


def already_terminal() -> set:
    done = set()
    if LEDGER.exists():
        for ln in LEDGER.read_text().splitlines():
            try:
                o = json.loads(ln)
            except Exception:
                continue
            if o.get("terminal") in TERMINAL:
                done.add((o["cell"], o["symbol"]))
    return done


def resolve_base(klass: str, sym: str) -> str | None:
    """Resolve a base registry id for a klass/symbol pair from the WA plane."""
    wa = json.loads((ROOT / "data/battery/v573_wa_run.json").read_text())
    for r in wa.get("results", []):
        if r.get("cell", "").startswith(klass) and r.get("symbol") == sym \
                and r.get("base"):
            return r["base"]
    for b in wa.get("bh_survivors", []):
        if b.get("cell", "").startswith(klass) and b.get("symbol") == sym:
            return b["base"]
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=150)
    ap.add_argument("--budget-min", type=int, default=60)
    ap.add_argument("--force", default="TRACKAK-005|XAUUSD,TRACKAS-017|EURUSD")
    a = ap.parse_args()
    t0 = time.time()
    budget = a.budget_min * 60
    sel = select_cells(a.top, [tuple(x.split("|")) for x in a.force.split(",") if x])
    done = already_terminal()
    print("repair-ladder v70 start: %d candidate cells (%d already terminal), budget %d min"
          % (len(sel), len(done), a.budget_min), flush=True)
    attempted = promoted = exhausted = skipped = 0
    promoted_list = []
    with LEDGER.open("a") as lf:
        for ci, (klass, sym, _b, row) in enumerate(sel):
            if time.time() - t0 > budget:
                print("BUDGET_STOP after %d cells (resume-safe)" % ci, flush=True)
                break
            if (klass, sym) in done:
                skipped += 1
                continue
            base = resolve_base(klass, sym)
            sreg = rl.scen_of(base, sym) if base else None
            rec_cell = {"cell": klass, "symbol": sym, "base": base}
            if sreg is None:
                lf.write(json.dumps({**rec_cell, "rung": "base",
                                     "terminal": "BASE_MISSING",
                                     "reason": "no registry base resolved"}) + "\n")
                done.add((klass, sym))
                continue
            base_rows, err = rl.run_rows(sreg)
            if base_rows is None:
                lf.write(json.dumps({**rec_cell, "rung": "base", "error": err}) + "\n")
                continue
            bm = rl.metrics(base_rows)
            lf.write(json.dumps({**rec_cell, "rung": "base", "desc": "baseline",
                                 **bm}) + "\n")
            attempted += 1
            best = None
            if rl.passes_bar(bm) and rl.stability_half(base_rows):
                best = {"m": bm, "rung": "base", "sreg": None}
            for rung, desc, v in rl.variants(sreg):
                rows, err = rl.run_rows(v)
                if rows is None:
                    lf.write(json.dumps({**rec_cell, "rung": rung, "error": err}) + "\n")
                    continue
                m = rl.metrics(rows)
                ok = rl.passes_bar(m) and rl.stability_half(rows)
                lf.write(json.dumps({**rec_cell, "rung": rung, "desc": desc,
                                     "pass": bool(ok), **m}) + "\n")
                if ok and (best is None or (m.get("exp_R") or -9) > (best["m"].get("exp_R") or -9)):
                    best = {"m": m, "rung": rung, "sreg": v}
            if best:
                promoted += 1
                promoted_list.append({"cell": klass, "symbol": sym,
                                      "rung": best["rung"], **best["m"]})
                lf.write(json.dumps({**rec_cell, "rung": best["rung"],
                                     "terminal": "PROMOTED",
                                     "promoted_via": best["rung"],
                                     **best["m"]}) + "\n")
            else:
                exhausted += 1
                lf.write(json.dumps({**rec_cell, "rung": "ladder_end",
                                     "terminal": "LADDER_EXHAUSTED",
                                     "reason": "all deterministic rungs tried; "
                                               "none passed carried bar + stability"}) + "\n")
            done.add((klass, sym))
            if (ci + 1) % 25 == 0:
                print("chunk %d/%d att=%d prom=%d exh=%d elapsed=%.0fs"
                      % (ci + 1, len(sel), attempted, promoted, exhausted,
                         time.time() - t0), flush=True)
    SUMMARY.write_text(json.dumps({
        "schema": "v70-repair-summary", "utc": time.strftime("%FT%TZ", time.gmtime()),
        "cells_selected": len(sel), "attempted": attempted, "promoted": promoted,
        "ladder_exhausted": exhausted, "skipped_terminal": skipped,
        "promoted_list": promoted_list[:50],
        "bar": BAR, "note": "engine-exact helpers from v68_repair_ladder; "
                            "bar NOT lowered (R-carry); v68 ledger untouched",
    }, indent=1) + "\n")
    print("done: att=%d prom=%d exh=%d skip=%d" % (attempted, promoted, exhausted, skipped))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

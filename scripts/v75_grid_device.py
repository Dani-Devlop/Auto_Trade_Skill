#!/usr/bin/env python3
"""v70 MF0 — MASSIVE VALIDATION GRID (breadth, honest, resumable R250).

Engine-exact helpers imported from v68_grid (vb -> vg.run_rows -> g1.pool_metrics;
completed-bar R220; cost-aware vb.CostEngine; prereg sha16 pinned). Evaluates
knowledge_candidates_v712.jsonl (14,306 prereg'd NEW cells) — forex-first 12 FX
+ BTC/ETH crypto. Missing series are DISCLOSED (error lines), never fabricated.

Resume-safe: appends to grid_results_v70.jsonl; already-evaluated candidate
ids are skipped on restart. Confluence rung (entry-quality DEMO/LIVE
thresholds) runs on the top cells by exp_R after the pass (recomputed from
results on resume).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path("/root/ats")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v68_grid as g  # noqa: E402 (engine-exact helpers)
import entry_quality_v68 as eq  # noqa: E402

CAND = ROOT / "data" / "knowledge" / "knowledge_candidates_v712.jsonl"  # v75: overridden via --cand
PREREG = ROOT / "docs" / "preregistration" / "v712_mining2000_prereg.json"  # v75: overridden via --prereg
PREREG_SHA = ROOT / "docs" / "preregistration" / "v712_mining2000_prereg.sha16"  # v75: overridden via --preregsha
RESULTS = ROOT / "data" / "universe" / "grid_v712_results.jsonl"
SUMMARY = ROOT / "data" / "universe" / "grid_v712_summary.json"
BAR = g.BAR


def assert_prereg712() -> str:
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    want = PREREG_SHA.read_text().strip()
    assert sha == want, "prereg drift: %s != %s" % (sha, want)
    return sha


def main() -> int:
    global RESULTS, SUMMARY
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-min", type=int, default=120)
    ap.add_argument("--cand", default=None)
    ap.add_argument("--prereg", default=None)
    ap.add_argument("--preregsha", default=None)
    ap.add_argument("--conf-top", type=int, default=24)
    ap.add_argument("--results", default=None, help="override RESULTS path (v70.2 resume into v2 file)")
    ap.add_argument("--summary", default=None, help="override SUMMARY path")
    a = ap.parse_args()
    global CAND, PREREG, PREREG_SHA
    if a.cand:
        CAND = pathlib.Path(a.cand)
    if a.prereg:
        PREREG = pathlib.Path(a.prereg)
    if a.preregsha:
        PREREG_SHA = pathlib.Path(a.preregsha)
    if a.results:
        RESULTS = pathlib.Path(a.results)
    if a.summary:
        SUMMARY = pathlib.Path(a.summary)
    t0 = time.time()
    sha = assert_prereg712()
    cands = [json.loads(l) for l in CAND.read_text().splitlines() if l.strip()]
    assert all(c["prereg_sha16"] == sha for c in cands)
    done = set()
    if RESULTS.exists():
        for ln in RESULTS.read_text().splitlines():
            try:
                done.add(json.loads(ln)["candidate_id"])
            except Exception:
                continue
    todo = [c for c in cands if c["candidate_id"] not in done]
    print("grid v70 start: %d prereg'd candidates, %d already evaluated, %d todo, budget %d min"
          % (len(cands), len(done), len(todo), a.budget_min), flush=True)

    n_eval = n_bar = n_missing = 0
    style_counts: dict[str, list] = {}
    t0e = time.time()
    with RESULTS.open("a") as f:
        for ci, c in enumerate(todo):
            if time.time() - t0 > a.budget_min * 60:
                print("BUDGET_STOP after %d of %d todo (resume-safe)" % (ci, len(todo)), flush=True)
                break
            sreg = g.scen_of(c)
            rows, si, err = g.run_rows(sreg)
            if rows is None:
                n_missing += 1
                f.write(json.dumps({"candidate_id": c["candidate_id"],
                                    "error": err}) + "\n")
                continue
            m = g.metrics(rows)
            n_eval += 1
            ok = g.passes_bar(m)
            n_bar += int(ok)
            style_counts.setdefault(c["style"], []).append(
                {"candidate_id": c["candidate_id"], **m})
            rec = {"candidate_id": c["candidate_id"], "style": c["style"],
                   "anchor": c.get("anchor"), "symbol": c["symbol"], "tf": c["tf"],
                   "session": c["session"], "regime": c["regime"],
                   "primitive": c["primitive"], **m, "bar_pass": bool(ok)}
            f.write(json.dumps(rec) + "\n")
            if (ci + 1) % 200 == 0:
                print("chunk %d/%d eval=%d bar=%d missing=%d elapsed=%.0fs"
                      % (ci + 1, len(todo), n_eval, n_bar, n_missing,
                         time.time() - t0), flush=True)

        # ---- confluence rung on top cells (by exp_R from THIS pass + prior results)
        scored: list = []
        for ln in RESULTS.read_text().splitlines():
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("bar_pass") or ((r.get("n") or 0) >= BAR["min_n"]
                                     and (r.get("exp_R") or -9) > 0):
                scored.append((r.get("exp_R") or -9, r))
        scored.sort(key=lambda x: -x[0])
        seen_c = set()
        top = []
        for e, r in scored:
            if r["candidate_id"] in seen_c:
                continue
            seen_c.add(r["candidate_id"])
            top.append(r)
            if len(top) >= a.conf_top:
                break
        conf_n = 0
        for rec in top:
            c = next((x for x in cands if x["candidate_id"] == rec["candidate_id"]), None)
            if c is None:
                continue
            sreg = g.scen_of(c)
            rows, si, err = g.run_rows(sreg)
            if rows is None:
                continue
            s, ind = si
            kept_d = g.confluence_rows(rows, s, ind, eq.DEMO_RELAXED)
            md = g.metrics(kept_d) if kept_d else {"n": 0}
            kept_l = g.confluence_rows(rows, s, ind, eq.LIVE_STRICT)
            ml = g.metrics(kept_l) if kept_l else {"n": 0}
            f.write(json.dumps({"candidate_id": rec["candidate_id"],
                                "rung": "confluence_demo", **md,
                                "threshold": eq.DEMO_RELAXED}) + "\n")
            f.write(json.dumps({"candidate_id": rec["candidate_id"],
                                "rung": "confluence_live", **ml,
                                "threshold": eq.LIVE_STRICT}) + "\n")
            conf_n += 1
    # ---- summary (honest, breadth-first)
    style_break = {}
    for ln in RESULTS.read_text().splitlines():
        try:
            r = json.loads(ln)
        except Exception:
            continue
        if r.get("style"):
            s = r["style"]
            d = style_break.setdefault(s, {"cells": 0, "bar_pass": 0, "best_exp_R": -9})
            d["cells"] += 1
            d["bar_pass"] += int(r.get("bar_pass", False))
            d["best_exp_R"] = max(d["best_exp_R"], r.get("exp_R") or -9)
    SUMMARY.write_text(json.dumps({
        "schema": "v70-grid", "prereg_sha16": sha,
        "candidates_declared": len(cands),
        "evaluated_cumulative": len(done) + n_eval,
        "this_pass": {"evaluated": n_eval, "missing": n_missing, "bar_pass": n_bar},
        "style_breakdown": style_break,
        "confluence_cells": conf_n,
        "elapsed_s": round(time.time() - t0, 1),
        "bar": BAR,
        "honest_note": "missing series disclosed; breadth-first; no bar lowering",
    }, indent=1) + "\n")
    print("done: eval=%d bar=%d missing=%d conf=%d elapsed=%.0fs"
          % (n_eval, n_bar, n_missing, conf_n, time.time() - t0), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

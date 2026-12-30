#!/usr/bin/env python3
"""v68 IF0/IF1 — MASSIVE BACKTEST GRID (completed-bar R220, no-lookahead,
cost-aware vb.CostEngine): knowledge-library candidates x pairs x TFs + the
entry-quality confluence rung on top cells.

Prereg-first enforced at load: docs/preregistration/v68_knowledge_mining_prereg
.sha16 must match the prereg bytes AND every candidate's prereg_sha16 (R221/R224).

Candidate -> scen mapping (deterministic, disclosed BEFORE the grid ran —
fixed in this file and in the v68 checkpoint):
  primitive/params/tf/session/regime/symbol from the candidate row (verbatim)
  dir = "both" (apply_masks handles +/-); bias = "any"
  exit_family by style: tec->R3, ict->R3, pa->be1r_t, wyckoff->R3, vol->atr_trail

Confluence rung (IE): for the best cells AFTER the base grid pass, re-evaluate
with trades filtered by entry-bar confluence score (entry_quality_v68.score via
pct_rank past-window — no lookahead) at DEMO_RELAXED and LIVE_STRICT thresholds;
metrics recomputed on the kept trades; both logged (R246 score-not-kill: the
ungated metrics stay in the ledger; the gate only ranks execution variants).

Outputs:
  data/universe/grid_v68_results.jsonl   (one line per candidate evaluation)
  data/universe/grid_v68_summary.json    (counts, style breakdown, top list)
"""
from __future__ import annotations

import argparse
import hashlib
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
import entry_quality_v68 as eq      # noqa: E402 (IE scorer)

CAND = ROOT / "data" / "knowledge" / "knowledge_candidates_v68.jsonl"
PREREG = ROOT / "docs" / "preregistration" / "v68_knowledge_mining_prereg.json"
PREREG_SHA = ROOT / "docs" / "preregistration" / "v68_knowledge_mining_prereg.sha16"
RESULTS = ROOT / "data" / "universe" / "grid_v68_results.jsonl"
SUMMARY = ROOT / "data" / "universe" / "grid_v68_summary.json"

EXIT_BY_STYLE = {"tec": "R3", "ict": "R3", "pa": "be1r_t", "wyckoff": "R3",
                 "vol": "atr_trail",
                 # v70.2 OA0 reconstruction (disclosed): sess = session ORB/momentum
                 # breakout family -> R3, consistent with the other momentum styles
                 # (tec/ict/wyckoff). The killed session's uncommitted fix is not
                 # recoverable; this is the family-canonical choice, prereg sha unchanged.
                 "sess": "R3"}


def prim_key(name: str) -> str:
    """v70.2 OA0 reconstruction (disclosed): alias fn-name -> registry key.
    Knowledge candidates carry p_-prefixed fn names (p_orb_session); the engine
    PRIMITIVES + p2b_registry.P spec tables use unprefixed keys. Mirrors the
    'alias fn-name->key engine-exact' fix the killed session ran but never
    committed (v701_grid3.log is the witness)."""
    return name[2:] if isinstance(name, str) and name.startswith("p_") else name


def spec_params(primitive: str, params: dict) -> dict:
    """v70.2 OA0 reconstruction (disclosed): merge the primitive's canonical
    p2b_registry.P spec defaults under the candidate's explicit params, so thin
    params ({"p": 1}) evaluate with the engine-canonical spec instead of
    primitive-internal ad-hoc fallbacks. Engine-exact: the forward engine runs
    registry cells that carry full params = registry spec + overrides."""
    import p2b_registry as _p2r  # noqa: PLC0415 (lazy, keeps import graph stable)
    base = _p2r.P.get(prim_key(primitive), {})
    merged = dict(base)
    merged.update(params or {})
    return merged


BAR = {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0, "min_n": 30}


def assert_prereg() -> str:
    sha = hashlib.sha256(PREREG.read_bytes()).hexdigest()[:16]
    want = PREREG_SHA.read_text().strip()
    assert sha == want, "prereg drift: %s != %s" % (sha, want)
    return sha


def scen_of(c: dict) -> dict:
    return {
        "id": c["candidate_id"], "primitive": prim_key(c["primitive"]),
        "params": spec_params(c["primitive"], c.get("params") or {}),
        "exit_family": EXIT_BY_STYLE[c["style"]],
        "dir": "both", "bias": "any", "klass": c["style"],
        "symbol": c["symbol"], "tf": c["tf"], "session": c["session"],
        "regime": c["regime"], "intel_gate": "none",
    }


def run_rows(sreg: dict):
    s = vb.load_series(sreg["symbol"], sreg["tf"])
    if s is None or not s.get("n"):
        return None, None, "series_missing_%s_%s" % (sreg["symbol"], sreg["tf"])
    ind = vb.indicators(s)
    ce = vb.CostEngine()
    try:
        rows, _dirr, _sig, _ind = vg.run_rows(s, sreg, ce, ind)
    except Exception as e:  # noqa: BLE001
        return None, None, "%s: %s" % (type(e).__name__, str(e)[:120])
    return sorted(rows, key=lambda r: r[0]), (s, ind), None


def metrics(rows) -> dict:
    m = g1.pool_metrics(list(rows))
    m.pop("regime_counts", None)
    m.pop("session_counts", None)
    return m


def confluence_rows(rows, s, ind, threshold) -> list:
    """Keep trades whose ENTRY-bar confluence score >= threshold (no lookahead:
    score uses entry bar close and earlier only)."""
    if not rows:
        return []
    scores = eq.series_scores(s, ind, None)
    ts_arr = s["ts"]
    kept = []
    for r in rows:
        i = np.searchsorted(ts_arr, r[0])
        if i >= len(ts_arr):
            i = len(ts_arr) - 1
        if ts_arr[i] != r[0] and i > 0 and ts_arr[i] > r[0]:
            i -= 1
        if scores[i] >= threshold:
            kept.append(r)
    return kept


def passes_bar(m) -> bool:
    return (m.get("n", 0) >= BAR["min_n"] and (m.get("wr") or 0) > BAR["wr"]
            and (m.get("pf") or 0) >= BAR["pf"]
            and (m.get("dd_pct_at_rung") or 99) <= BAR["dd_pct"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-min", type=int, default=40)
    ap.add_argument("--conf-top", type=int, default=24,
                    help="top cells by exp_R that also get the confluence rung")
    a = ap.parse_args()
    t0 = time.time()
    sha = assert_prereg()
    cands = [json.loads(l) for l in CAND.read_text().splitlines() if l.strip()]
    assert all(c["prereg_sha16"] == sha for c in cands)
    print("grid start: %d prereg'd candidates, budget %d min" % (len(cands), a.budget_min), flush=True)

    n_eval = n_bar = n_missing = 0
    style_counts: dict[str, list] = {}
    scored: list[dict] = []
    cache: dict[str, tuple] = {}  # symbol|tf -> (s, ind) for confluence reuse
    RESULTS.write_text("")
    with RESULTS.open("a") as f:
        for ci, c in enumerate(cands):
            if time.time() - t0 > a.budget_min * 60:
                print("BUDGET_STOP after %d candidates (disclosed; resume-safe)" % ci, flush=True)
                break
            sreg = scen_of(c)
            rows, si, err = run_rows(sreg)
            if rows is None:
                n_missing += 1
                f.write(json.dumps({"candidate_id": c["candidate_id"],
                                    "error": err}) + "\n")
                continue
            m = metrics(rows)
            n_eval += 1
            ok = passes_bar(m)
            n_bar += int(ok)
            style_counts.setdefault(c["style"], []).append(
                {"candidate_id": c["candidate_id"], **m})
            rec = {"candidate_id": c["candidate_id"], "style": c["style"],
                   "anchor": c.get("anchor"), "symbol": c["symbol"], "tf": c["tf"],
                   "session": c["session"], "regime": c["regime"],
                   "primitive": c["primitive"], **m, "bar_pass": bool(ok)}
            f.write(json.dumps(rec) + "\n")
            if m.get("n", 0) >= BAR["min_n"] and (m.get("exp_R") or -9) > 0:
                scored.append((m.get("exp_R"), rec, rows, si))
            if (ci + 1) % 50 == 0:
                print("chunk %d/%d eval=%d bar=%d missing=%d elapsed=%.0fs"
                      % (ci + 1, len(cands), n_eval, n_bar, n_missing, time.time() - t0), flush=True)

        # ---- confluence rung on the top cells (entry-quality gate variants)
        scored.sort(key=lambda x: -x[0])
        conf_recs = []
        for exp, rec, rows, si in scored[: a.conf_top]:
            s, ind = si
            kept_d = confluence_rows(rows, s, ind, eq.DEMO_RELAXED)
            md = metrics(kept_d) if kept_d else {"n": 0}
            kept_l = confluence_rows(rows, s, ind, eq.LIVE_STRICT)
            ml = metrics(kept_l) if kept_l else {"n": 0}
            conf_recs.append({"candidate_id": rec["candidate_id"],
                              "base_exp_R": rec.get("exp_R"),
                              "demo_relaxed": md, "live_strict": ml})
            f.write(json.dumps({"candidate_id": rec["candidate_id"],
                                "rung": "confluence_demo", **md,
                                "threshold": eq.DEMO_RELAXED}) + "\n")
            f.write(json.dumps({"candidate_id": rec["candidate_id"],
                                "rung": "confluence_live", **ml,
                                "threshold": eq.LIVE_STRICT}) + "\n")

    style_summary = {k: {"cells": len(v), "bar_pass": sum(1 for x in v if passes_bar(x)),
                         "best_exp_R": max((x.get("exp_R") or -9) for x in v)}
                     for k, v in style_counts.items()}
    summary = {
        "schema": "v68-grid", "prereg_sha16": sha,
        "candidates_declared": len(cands), "evaluated": n_eval,
        "series_missing": n_missing, "bar_pass": n_bar,
        "style_breakdown": style_summary,
        "confluence_rung": {"cells": len(conf_recs), "records": conf_recs,
                            "demo_relaxed_threshold": eq.DEMO_RELAXED,
                            "live_strict_threshold": eq.LIVE_STRICT,
                            "note": "ungated metrics kept in ledger (score-not-kill)"},
        "elapsed_s": round(time.time() - t0, 1),
        "bar": BAR,
    }
    SUMMARY.write_text(json.dumps(summary, indent=2) + "\n")
    slim = dict(summary)
    slim["confluence_rung"] = {"cells": len(conf_recs)}
    print(json.dumps(slim, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

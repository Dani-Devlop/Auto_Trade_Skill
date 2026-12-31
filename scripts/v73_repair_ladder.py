#!/usr/bin/env python3
"""v73 FC0-FC2 — REPAIR LADDER on 200 repairable cells (engine-exact, bounded, resume-safe).

Prereg: docs/preregistration/v73_repair_plan.json sha16-pinned, committed BEFORE run (FA0-analog).
Selection: carried grid results (v68/v70/v70v2/v712/v75md), unique candidate_id,
  n>=30 AND not bar_pass AND resolvable candidate; ranked by gate-proximity asc; first 200.
Rungs (each re-backtested engine-exact via v68_grid helpers; completed-bar R220; cost-aware):
  R1 tf_shift (adjacent TFs in ladder m5<m15<h1<h4<d1; up to 2 variants)
  R2 regime_filter (trend/range/all excluding current; up to 2 variants)
  R3 session_filter (asia/london/ny/all excluding current; up to 2 variants)
  R4 entry confluence (eq.DEMO_RELAXED keep; engine-exact confluence_rows)
  R5 param perturbation (only when candidate params contain numeric values; +/-25%)
Promotion (disclosed, no bar lowering): rung metrics pass BINDING bar (wr>0.55, pf>1.5,
  dd<15, n>=30) while base cell does NOT pass. All attempts logged verbatim.
Budget bounded; resume-safe (skips cells already attempted in results file).
"""
import argparse, hashlib, json, pathlib, sys, time

ROOT = pathlib.Path("/root/ats")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v68_grid as g  # noqa: E402 engine-exact helpers
import entry_quality_v68 as eq  # noqa: E402

PLAN = ROOT / "docs/preregistration/v73_repair_plan.json"
PLAN_SHA = ROOT / "docs/preregistration/v73_repair_plan.sha16"
OUT = ROOT / "data/universe/v73_repair_results.jsonl"
SUMMARY = ROOT / "data/research/v73_repair_summary.json"
BAR = g.BAR  # {"wr":0.55,"pf":1.5,"dd_pct":15.0,"min_n":30}
TF_LADDER = ["m5", "m15", "h1", "h4", "d1"]
POOLS = ["data/universe/grid_v712_results.jsonl", "data/universe/grid_v75md_results.jsonl",
         "data/universe/grid_v70_results_v2.jsonl", "data/universe/grid_v70_results.jsonl",
         "data/universe/grid_v68_results.jsonl"]
CAND_FILES = ["data/knowledge/knowledge_candidates_v712.jsonl",
              "data/knowledge/knowledge_candidates_v75md.jsonl",
              "data/knowledge/knowledge_candidates_v70.jsonl",
              "data/knowledge/knowledge_candidates_v68.jsonl"]


def prox(m):
    wr = m.get("wr") or 0.0
    pf = m.get("pf") or 0.0
    dd = m.get("dd_pct_at_rung", 100.0)
    if dd is None:
        dd = 100.0
    n = m.get("n") or 0
    return (0.55 * max(0.0, (BAR["wr"] - wr) / BAR["wr"])
            + 0.25 * max(0.0, (BAR["pf"] - pf) / BAR["pf"])
            + 0.15 * max(0.0, (BAR["dd_pct"] - dd) / BAR["dd_pct"])
            + 0.05 * max(0.0, (BAR["min_n"] - n) / BAR["min_n"]))


def passes_bar(m):
    return (g.passes_bar(m) if hasattr(g, "passes_bar") else
            ((m.get("n") or 0) >= BAR["min_n"] and (m.get("wr") or 0) > BAR["wr"]
             and (m.get("pf") or 0) > BAR["pf"]
             and (m.get("dd_pct_at_rung", 100) or 100) < BAR["dd_pct"]))


def load_jsonl(p):
    try:
        return [json.loads(l) for l in pathlib.Path(p).read_text().splitlines() if l.strip()]
    except FileNotFoundError:
        return []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget-min", type=int, default=95)
    ap.add_argument("--cells", type=int, default=200)
    a = ap.parse_args()
    t0 = time.time()
    sha = hashlib.sha256(PLAN.read_bytes()).hexdigest()[:16]
    want = PLAN_SHA.read_text().strip()
    assert sha == want, "prereg drift: %s != %s" % (sha, want)

    pool = {}
    for p in POOLS:
        for r in load_jsonl(ROOT / p):
            cid = r.get("candidate_id")
            if cid and r.get("style") and r.get("n") is not None:
                pool[cid] = r  # latest wins
    cands = {}
    for p in CAND_FILES:
        for c in load_jsonl(ROOT / p):
            cands[c["candidate_id"]] = c

    done = set()
    if OUT.exists():
        for ln in OUT.read_text().splitlines():
            try:
                done.add(json.loads(ln)["cell"])
            except Exception:
                continue

    repairable = [r for cid, r in pool.items()
                  if (r.get("n") or 0) >= BAR["min_n"] and not r.get("bar_pass")
                  and cid in cands and cid not in done]
    repairable.sort(key=lambda r: (prox(r), -(r.get("n") or 0)))
    todo = repairable[:a.cells]
    print("repair ladder start: pool=%d repairable=%d done=%d todo=%d budget=%dmin"
          % (len(pool), len(repairable), len(done), len(todo), a.budget_min), flush=True)

    n_att = n_prom = n_impr = n_nocand = 0
    with OUT.open("a") as f:
        for ci, base in enumerate(todo):
            if time.time() - t0 > a.budget_min * 60:
                print("BUDGET_STOP after %d of %d cells (resume-safe)" % (ci, len(todo)), flush=True)
                break
            cid = base["candidate_id"]
            c = cands[cid]
            scen = g.scen_of(c)
            rows, si, err = g.run_rows(scen)
            attempts = []
            base_pass = False
            if rows is not None:
                m0 = g.metrics(rows)
                base_pass = passes_bar(m0)
                attempts.append({"rung": "base", "variant": "as_is",
                                 "n": m0.get("n"), "wr": m0.get("wr"), "pf": m0.get("pf"),
                                 "exp_R": m0.get("exp_R"),
                                 "dd_pct_at_rung": m0.get("dd_pct_at_rung"),
                                 "bar_pass": bool(base_pass), "prox": round(prox(m0), 6)})
            variants = []
            tfi = TF_LADDER.index(scen["tf"]) if scen["tf"] in TF_LADDER else -1
            if tfi > 0:
                variants.append(("tf_shift", TF_LADDER[tfi - 1], {"tf": TF_LADDER[tfi - 1]}))
            if 0 <= tfi < len(TF_LADDER) - 1:
                variants.append(("tf_shift", TF_LADDER[tfi + 1], {"tf": TF_LADDER[tfi + 1]}))
            regs = [r for r in ("trend", "range", "all") if r != scen["regime"]]
            for r2 in regs[:2]:
                variants.append(("regime_filter", r2, {"regime": r2}))
            sess = [s2 for s2 in ("asia", "london", "ny", "all") if s2 != scen["session"]]
            for s2 in sess[:2]:
                variants.append(("session_filter", s2, {"session": s2}))
            params = c.get("params") or {}
            nums = {k: v for k, v in params.items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
            for k, v in list(nums.items())[:2]:
                variants.append(("param_tune", "%s*1.25" % k,
                                 {"params": dict(params, **{k: v * 1.25})}))
                variants.append(("param_tune", "%s*0.8" % k,
                                 {"params": dict(params, **{k: v * 0.8})}))
            best = None
            for rung, variant, ov in variants[:6]:
                if time.time() - t0 > a.budget_min * 60:
                    break
                scen2 = dict(scen, **ov)
                if "params" in ov:
                    scen2["params"] = g.spec_params(c["primitive"], ov["params"])
                rows2, si2, err2 = g.run_rows(scen2)
                if rows2 is None:
                    attempts.append({"rung": rung, "variant": variant, "fail": err2})
                    f.write(json.dumps({"cell": cid, "rung": rung, "variant": variant,
                                        "fail": err2, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n")
                    continue
                m2 = g.metrics(rows2)
                rec = {"rung": rung, "variant": variant, "n": m2.get("n"),
                       "wr": m2.get("wr"), "pf": m2.get("pf"), "exp_R": m2.get("exp_R"),
                       "dd_pct_at_rung": m2.get("dd_pct_at_rung"),
                       "bar_pass": bool(passes_bar(m2)), "prox": round(prox(m2), 6)}
                attempts.append(rec)
                f.write(json.dumps({"cell": cid, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                    **rec}) + "\n")
                if rows2 is not None and m2.get("n"):
                    if best is None or rec["prox"] < best["prox"]:
                        best = rec
            if rows is not None and si is not None:
                s, ind = si
                try:
                    kept = g.confluence_rows(rows, s, ind, eq.DEMO_RELAXED)
                    m4 = g.metrics(kept) if kept else {"n": 0}
                    rec4 = {"rung": "entry_confluence", "variant": "demo_relaxed",
                            "n": m4.get("n"), "wr": m4.get("wr"), "pf": m4.get("pf"),
                            "exp_R": m4.get("exp_R"),
                            "dd_pct_at_rung": m4.get("dd_pct_at_rung"),
                            "bar_pass": bool(passes_bar(m4)) if m4.get("n") else False,
                            "prox": round(prox(m4), 6) if m4.get("n") else 1.0}
                    attempts.append(rec4)
                    f.write(json.dumps({"cell": cid, "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                        **rec4}) + "\n")
                    if rec4["bar_pass"] and not base_pass:
                        best = rec4 if (best is None or rec4["prox"] < best["prox"]) else best
                except Exception as e:  # noqa: BLE001
                    f.write(json.dumps({"cell": cid, "rung": "entry_confluence",
                                        "fail": "%s: %s" % (type(e).__name__, str(e)[:120]),
                                        "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n")
            n_att += len(attempts)
            promoted = bool(best and best.get("bar_pass") and not base_pass)
            improved = bool(best and not base_pass and not promoted
                            and best.get("prox", 1.0) < prox(base))
            n_prom += int(promoted)
            n_impr += int(improved)
            f.write(json.dumps({"cell": cid, "rung": "verdict", "promoted": promoted,
                                "improved": improved, "base_pass": base_pass,
                                "attempts": len(attempts),
                                "best": best,
                                "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n")
            if (ci + 1) % 10 == 0:
                print("cells %d/%d att=%d promoted=%d improved=%d elapsed=%.0fs"
                      % (ci + 1, len(todo), n_att, n_prom, n_impr, time.time() - t0), flush=True)
        else:
            n_nocand = 0
    n_done_cells = len(done) + len(todo)
    summary = {"schema": "v73-fc-repair-summary",
               "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "prereg_sha16": sha, "pool_unique": len(pool),
               "repairable_selected": len(todo), "attempts_logged": n_att,
               "promoted": n_prom, "improved_not_promoted": n_impr,
               "promoted_rate": round(n_prom / max(1, len(todo)), 4),
               "binding_bar": BAR,
               "disclosure": "promotion = rung passes binding bar while base did NOT; no bar lowering; "
                             "attempts logged verbatim incl fails; budget-bounded resume-safe"}
    SUMMARY.write_text(json.dumps(summary, indent=1) + "\n")
    print("done: cells=%d att=%d promoted=%d improved=%d elapsed=%.0fs"
          % (len(todo), n_att, n_prom, n_impr, time.time() - t0), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

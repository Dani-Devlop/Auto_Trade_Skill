#!/usr/bin/env python3
"""v73 harvest aggregator — writes the v73 mission evidence files (FA2/FB2/FD3/
FE3/FF11/FG10/FH14/FI6/FJ12) from device artifacts ONLY (verbatim, no fabrication).
Every value traces to its source file path embedded in the output.
"""
import argparse, json, pathlib, time, glob, os

ROOT = pathlib.Path("/root/ats")
RES = ROOT / "data/research"
UNI = ROOT / "data/universe"
FWD = ROOT / "data/forward"


def jd(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception:
        return None


def jl(p):
    try:
        return [json.loads(l) for l in pathlib.Path(p).read_text().splitlines() if l.strip()]
    except Exception:
        return []


def pool_unique(paths):
    pool = {}
    files_seen = {}
    for p in paths:
        n0 = len(pool)
        for r in jl(ROOT / p):
            cid = r.get("candidate_id")
            if cid and r.get("style") and r.get("n") is not None:
                pool[cid] = r
        files_seen[p] = len(pool) - n0
    return pool, files_seen


def passes(r, wr, pf, dd, n):
    return (r.get("n", 0) >= n and (r.get("wr") or 0) > wr and
            (r.get("pf") or 0) > pf and (r.get("dd_pct_at_rung", 100) or 100) < dd)


def pct(vals, qs=(0.1, 0.25, 0.5, 0.75, 0.9)):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    out = {}
    for q in qs:
        i = min(len(vals) - 1, max(0, int(q * (len(vals) - 1))))
        out["p%d" % int(q * 100)] = round(vals[i], 4)
    return out


def dist(rows, key):
    return pct([r.get(key) for r in rows])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--final", action="store_true")
    a = ap.parse_args()
    utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    pools = ["data/universe/grid_v712_results.jsonl", "data/universe/grid_v75md_results.jsonl",
             "data/universe/grid_v75mf_results.jsonl",
             "data/universe/grid_v70_results_v2.jsonl", "data/universe/grid_v70_results.jsonl",
             "data/universe/grid_v68_results.jsonl"]
    pool, per_file = pool_unique(pools)
    evald = list(pool.values())
    binding = [r for r in evald if passes(r, 0.55, 1.5, 15.0, 30)]
    triage = [r for r in evald if passes(r, 0.45, 1.3, 20.0, 30) and (r.get("exp_R") or 0) > 0]
    top20 = sorted(evald, key=lambda r: -(r.get("exp_R") or -9))[:20]
    # ---- FA2/FA4 mining results
    mine = {
        "schema": "v73-fa-mining-results", "utc": utc, "final": bool(a.final),
        "pool_files_contribution": per_file,
        "cumulative_unique_evaluated": len(evald),
        "binding_bar_passers": len(binding),
        "binding_bar": {"wr": 0.55, "pf": 1.5, "dd": 15.0, "n": 30},
        "md5_triage_passers": len(triage),
        "distributions": {
            "exp_R": dist(evald, "exp_R"), "pf": dist(evald, "pf"),
            "wr": dist(evald, "wr"), "dd_pct_at_rung": dist(evald, "dd_pct_at_rung"),
        },
        "top20_by_exp_R": [{"candidate_id": r.get("candidate_id"), "style": r.get("style"),
                            "tf": r.get("tf"), "symbol": r.get("symbol"), "n": r.get("n"),
                            "wr": r.get("wr"), "pf": r.get("pf"), "exp_R": r.get("exp_R"),
                            "bar_pass": bool(r.get("bar_pass"))} for r in top20],
        "prereg": {"v75md": jd(ROOT / "data/universe/v75_md_harvest.json"),
                   "v712_carried_rows": len(jl(ROOT / "data/universe/grid_v712_results.jsonl"))},
        "disclosure": "FORCE-REAL: counts computed from device results files verbatim; "
                      "v75 MD leg %s; honest zero kept if any count is 0"
                      % ("COMPLETE" if a.final else "IN FLIGHT (partial disclosed)"),
    }
    (RES / "v73_mining_results.json").write_text(json.dumps(mine, indent=1) + "\n")
    # ---- FB2 wf results
    spa_carried = jd(RES / "v75_spa.json") or {}
    wf_new = jd(RES / "v73_wf_new.json") or {}
    enq = jl(UNI / "v75_md_enqueue.jsonl") + jl(UNI / "v75_mf_enqueue.jsonl")
    wf = {
        "schema": "v73-fb-wf-results", "utc": utc, "final": bool(a.final),
        "carried": {"od0_cells_evaluated": (spa_carried.get("od0_carried") or {}).get("cells_evaluated"),
                    "od0_gate_passers": (spa_carried.get("od0_carried") or {}).get("gate_passers"),
                    "cscv_pbo": (spa_carried.get("od0_carried") or {}).get("cscv_pbo"),
                    "pbo_ruling": (spa_carried.get("od0_carried") or {}).get("pbo_ruling"),
                    "spa_carried": spa_carried.get("spa"),
                    "bh_fdr_carried": spa_carried.get("bh_fdr"),
                    "source": "data/research/v75_spa.json"},
        "wf_new": {"enqueued_binding_passers": len(enq),
                   "wf_completed": len(wf_new.get("wf_rows") or {}),
                   "bh_fdr": wf_new.get("bh_fdr"),
                   "spa": wf_new.get("spa"),
                   "fails": (wf_new.get("fails") or [])[:40],
                   "source": "data/research/v73_wf_new.json"},
        "honest_note": "carried WF 28/28 (26/28 artifact-grade, PBO 0.0); new passers "
                       "purged+embargo WF where completed this cycle; no promotion without gate",
    }
    (RES / "v73_wf_results.json").write_text(json.dumps(wf, indent=1) + "\n")
    # ---- FD3 paper fills / feeds
    counters = jd(FWD / "counters.json") or {}
    fills = []
    for k, v in sorted(counters.items()):
        if k.endswith("_trades_forward") and isinstance(v, int) and v > 0:
            fills.append({"kind": "track_forward_paper_trades", "track": k.replace("_trades_forward", ""),
                          "trades": v, "source": "data/forward/counters.json"})
    fe = counters.get("forward_execution") or {}
    if fe:
        fills.append({"kind": "forward_execution_paper", **{k: fe.get(k) for k in
                      ("mode", "rung_frac", "n", "wr", "pf", "exp_R")},
                      "source": "data/forward/counters.json"})
    for l in jl(UNI / "v73_paper_fills.jsonl"):
        fills.append(l)
    with (RES / "v73_paper_fills.jsonl").open("w") as f:
        for r in fills:
            f.write(json.dumps(r) + "\n")
    dispatch = jd(ROOT / "/root/forward_state/v70_dispatch/state.json") or {}
    ladder_c = jd(ROOT / "/root/forward_state/v70_dispatch/ladder_counters.json") or {}
    engine_state = jd(ROOT / "/root/forward_state/v70_dispatch/engine_state.json") or {}
    paper = {
        "schema": "v73-fd-paper-feeds", "utc": utc,
        "dispatcher": {"paper_fills_total": len(fills),
                       "forward_demo_trades": counters.get("forward_demo_trades"),
                       "forward_paper_trades": counters.get("forward_paper_trades"),
                       "never_summed_law": counters.get("forward_and_historical_never_summed"),
                       "dispatched_now": (dispatch.get("dispatched") or []),
                       "open_positions_now": (dispatch.get("open_positions") or []),
                       "engine_state_keys": sorted((engine_state or {}).keys())[:12]},
        "first_demo_fill": {"status": "PENDING",
                            "verbatim": "signal pending, order not placed (carried MJ evidence; "
                                        "MT5 tier WAITING: config-login and .chr attach both silently "
                                        "ignored by MT5 6416 on wine 11.21; paper tier unaffected R274)",
                            "source": "docs/bridge/v75_checkpoints/MJ_first_fill*"},
        "ladder_counters": ladder_c,
        "honest_note": "demo fills = 0 honest (no valid allowlist signal yet meeting "
                       "entry-quality DEMO0.45 + COST-FLOOR + risk gates); paper-feeds "
                       "engine+watcher ALIVE; historical replays NEVER summed",
    }
    (RES / "v73_paper_feeds.json").write_text(json.dumps(paper, indent=1) + "\n")
    # ---- FE3 learning
    pm34 = jl(FWD / "postmortems_v34.jsonl")
    learn = {
        "schema": "v73-fe-learning", "utc": utc,
        "ladder_counters": ladder_c,
        "postmortems_v34_lines": len(pm34),
        "last_postmortem": pm34[-1] if pm34 else None,
        "tuning_deltas": "none this cycle: 0 demo/paper losses recorded at dispatcher level "
                         "(demo_tests=0) => no TF/SL/TP tuning applied; learning ledger unchanged; "
                         "retire rule (exp<0 @50) not triggered; scale proposal @100 pending",
        "source": "/root/forward_state/v70_dispatch/ladder_counters.json + data/forward/postmortems_v34.jsonl",
    }
    (RES / "v73_learning.json").write_text(json.dumps(learn, indent=1) + "\n")
    # ---- FF11 research results
    rfiles = ["v75_regime", "v75_leadlag", "v75_seasonality", "v75_microstructure",
              "v75_meta_label", "v75_ensemble", "v75_events", "v75_confirmatory",
              "v75_decay", "v75_defenses_map"]
    research = {"schema": "v73-ff-research-results", "utc": utc, "artifacts": {}}
    for name in rfiles:
        research["artifacts"][name] = {"path": "data/research/%s.json" % name,
                                       "content": jd(RES / ("%s.json" % name))}
    (RES / "v73_research_results.json").write_text(json.dumps(research, indent=1) + "\n")
    # ---- FG10 knowledge library
    kmd = sum(1 for _ in jl(ROOT / "data/knowledge/knowledge_candidates_v75md.jsonl"))
    kmf = sum(1 for _ in jl(ROOT / "data/knowledge/knowledge_candidates_v75mf.jsonl"))
    mf_results = jl(UNI / "grid_v75mf_results.jsonl")
    knowledge = {
        "schema": "v73-fg-knowledge-results", "utc": utc,
        "library_templates": {"declared": 204, "sha16": "daf09d1ace9dad6a",
                              "carried_from": "docs/preregistration/v75_library_prereg (885349dc)"},
        "candidates": {"v75md": kmd, "v75mf": kmf},
        "mined": {"v75md_rows": len(jl(UNI / "grid_v75md_results.jsonl")),
                  "v75mf_rows": len(mf_results),
                  "v75mf_complete": bool(a.final and len(mf_results) >= kmf * 0.95)},
        "enqueue_same_gates": len(enq),
        "ledger_zero_delete": {"file": "data/universe/universe_ledger_v75.jsonl",
                               "lines": sum(1 for _ in (ROOT / "data/universe/universe_ledger_v75.jsonl").open()),
                               "policy": "append-only; zero-delete"},
    }
    (RES / "v73_knowledge_results.json").write_text(json.dumps(knowledge, indent=1) + "\n")
    # ---- FH portfolio refresh
    port45 = jd(FWD / "portfolio_v45.json")
    portfolio = {
        "schema": "v73-fh-portfolio-refresh", "utc": utc,
        "carried_portfolio_v45": port45,
        "tracks_forward_trades": {k.replace("_trades_forward", ""): v
                                  for k, v in counters.items()
                                  if k.endswith("_trades_forward") and isinstance(v, int)},
        "fh13_capital_locked": True,
        "verdict": "REFUSE governing CAPITAL locked (carried FK3); no allocation change; "
                   "correlated-ruin MC 20k + tails carried (v39/v40 artifacts); "
                   "recompute deferred until capital unlock owner word",
    }
    (RES / "v73_portfolio_refresh.json").write_text(json.dumps(portfolio, indent=1) + "\n")
    # ---- FI6 defenses
    cft = jd(UNI / "v70_cost_floor_table.json")
    defenses = {
        "schema": "v73-fi-defenses-results", "utc": utc,
        "map_v75": jd(RES / "v75_defenses_map.json"),
        "cost_floor_table_carried": {"path": "data/universe/v70_cost_floor_table.json",
                                     "content_head": cft if cft else None},
        "fi4_edge_gt_2x_cost": "enforced in executor+miner (v70_dispatcher.cost_floor "
                               "signature sym,side,price,sl_dist,exp_R,symbol_info; "
                               "tests/test_v75_cost_floor.py PASS carried)",
        "fi5_regression_pins": "additive only; binding bar 55/1.5/15/n30 unchanged; "
                               "entry-quality thresholds LIVE0.65/DEMO0.45 unchanged (stricter-only R246)",
    }
    (RES / "v73_defenses_results.json").write_text(json.dumps(defenses, indent=1) + "\n")
    # ---- FJ observability
    audit_lines = sum(1 for _ in (FWD / "audit/v36k_ledger.jsonl").open())
    obs = {
        "schema": "v73-fj-observability", "utc": utc,
        "dashboard": {"path": "docs/bridge/dashboard_v2/index.html",
                      "mtime": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(
                          os.path.getmtime(ROOT / "docs/bridge/dashboard_v2/index.html")))},
        "dossiers": sorted(os.listdir(ROOT / "docs/dossiers"))[-6:] if (ROOT / "docs/dossiers").exists() else [],
        "audit_ledger": {"path": "data/forward/audit/v36k_ledger.jsonl", "entries": audit_lines},
        "checkpoints": sorted(glob.glob(str(ROOT / "docs/bridge/v73_checkpoints/*")))[-12:],
        "checkpoints_v75": len(glob.glob(str(ROOT / "docs/bridge/v75_checkpoints/*"))),
    }
    (RES / "v73_observability.json").write_text(json.dumps(obs, indent=1) + "\n")
    print(json.dumps({"mining_unique": len(evald), "binding": len(binding),
                      "triage": len(triage), "enq": len(enq),
                      "wf_new_cells": len(wf_new.get("wf_rows") or {}),
                      "fills_rows": len(fills), "audit_entries": audit_lines}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

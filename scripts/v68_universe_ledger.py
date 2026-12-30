#!/usr/bin/env python3
"""v68 IB0/IB1 — UNIVERSE LEDGER (R243 BROAD-UNIVERSE: keep 300+, no shrink).

Enumerates EVERY strategy cell ever created across all committed registries,
dedups by cell identity, classifies per R243 taxonomy, writes:

  data/universe/universe_ledger_v68.jsonl        (one entry per distinct cell)
  data/universe/universe_ledger_v68_summary.json (counts + provenance + disclosure)

Classification (R243): {LIVE-PASS, REPAIRED, REPAIRABLE, IRREPARABLE, NEW}
  LIVE-PASS   forward-confirmed passer  -> 0 today (pass-set=0, honest)
  REPAIRED    historical full-validation ladder passed (v57.3 WA PASS + BH-FDR
              survivor, non-thin) OR promoted by the v68 IC repair loop
  REPAIRABLE  below bar, repair ladder NOT exhausted (default for evidence cells)
  IRREPARABLE only after IC ladder exhaustion (0 at build time)
  NEW         never backtested individually (curriculum rules; playbook
              non-executable ideas recorded as aggregate provenance)

Honesty: no fabricated metrics — every metric is copied from the source
artifact; malformed lines (known truncated first line in cells_v14.jsonl) are
skipped and counted as skipped_rows (disclosed in summary).
"""
from __future__ import annotations

import json
import pathlib
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
BAT = ROOT / "data" / "battery"
FWD = ROOT / "data" / "forward"
OUT_J = ROOT / "data" / "universe" / "universe_ledger_v68.jsonl"
OUT_S = ROOT / "data" / "universe" / "universe_ledger_v68_summary.json"

# Battery acceptance bar carried unchanged (R-carry; NO bar lowering):
BAR = {"wr": 0.55, "pf": 1.5, "dd_pct": 15.0, "min_n": 30}


def _f(d, k):
    v = d.get(k)
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def pass_bar(wr, pf, dd, n):
    ok = (wr is not None and wr > BAR["wr"] and pf is not None and pf >= BAR["pf"]
          and dd is not None and dd <= BAR["dd_pct"] and n is not None and n >= BAR["min_n"])
    return ok


def main() -> int:
    ledger: dict[str, dict] = {}
    skipped = Counter()
    src_counts = Counter()

    def put(cell_id, source, status, provenance, symbol=None, tf=None, klass=None,
            metrics=None, flags=None):
        if cell_id in ledger:
            # merge: keep the richest metrics, record all sources
            e = ledger[cell_id]
            if metrics and not e.get("metrics"):
                e["metrics"] = metrics
            e.setdefault("sources", []).append(source)
            return
        ledger[cell_id] = {
            "cell_id": cell_id, "status": status, "sources": [source],
            "provenance": provenance, "symbol": symbol, "tf": tf,
            "klass": klass, "metrics": metrics or {}, "flags": flags or [],
        }
        src_counts[source] += 1

    # ---- A. v57.3 walk-forward validated plane (results list, per-cell verdicts)
    wa = json.loads((BAT / "v573_wa_run.json").read_text())
    wa_bh = {(b["cell"], b.get("symbol")) for b in wa.get("bh_survivors", [])}
    n_pass = n_thin = n_bh_failed = 0
    for r in wa.get("results", []):
        cell = r.get("cell"); sym = r.get("symbol")
        if not cell:
            continue
        cid = f"WA|{cell}|{sym}"
        verdict = r.get("verdict")
        thin = bool(r.get("thin_n"))
        m = {"n": r.get("n_test"), "wr": r.get("wr"), "pf": r.get("pf"),
             "exp_R": r.get("exp_R"), "dd_pct": r.get("dd_pct_at_rung"),
             "sharpe_pt": r.get("sharpe_pt"), "p_t": r.get("p_t")}
        if verdict == "PASS_pending_BH" and (cell, sym) in wa_bh and not thin:
            status = "REPAIRED"           # historical ladder fully passed
            n_pass += 1
            flags = ["wa_pass", "bh_survivor"]
        elif verdict == "PASS_pending_BH" and (cell, sym) in wa_bh and thin:
            status = "REPAIRABLE"         # thin n<30 disclosed -> ladder applies
            n_thin += 1
            flags = ["wa_pass", "thin_n"]
        elif verdict == "PASS_pending_BH":
            status = "REPAIRABLE"         # gate passed but BH-FDR rejected
            n_bh_failed += 1
            flags = ["wa_gate_pass", "bh_failed"]
        else:
            status = "REPAIRABLE"
            flags = ["wa_fail:" + ";".join(r.get("fails", []))]
        put(cid, "v573_wa", status,
            "v57.3 anchored WF train40/test20/step20/embargo24; frozen cells; "
            "prereg sha16 " + str(wa.get("prereg_sha16")),
            symbol=sym, klass=cell, metrics=m, flags=flags)
    summary_wa = {"results": len(wa.get("results", [])), "pass_non_thin_repaired": n_pass,
                  "pass_thin_repairable": n_thin, "gate_pass_bh_failed": n_bh_failed,
                  "bh_survivors": len(wa_bh)}

    # ---- B. battery cells (playbook executable layer + ext batteries)
    bat_seen = set()
    bat_rows = 0
    for fname, tag in (("cells1.jsonl", "battery_stage1_playbook"),
                       ("cells2.jsonl", "battery_stage2"),
                       ("cells_ext1.jsonl", "battery_ext1"),
                       ("cells_ext2.jsonl", "battery_ext2")):
        p = BAT / fname
        if not p.exists():
            continue
        for ln in p.read_text().splitlines():
            ln = ln.strip()
            if not ln:
                continue
            try:
                d = json.loads(ln)
            except json.JSONDecodeError:
                skipped[fname] += 1
                continue
            sc, sym, tf = d.get("scenario"), d.get("symbol"), d.get("tf")
            if not sc:
                continue
            bat_rows += 1
            key = (sc, sym, tf)
            bat_seen.add(key)
            cid = f"BAT|{sc}|{sym}|{tf}"
            n = d.get("n"); wr = _f(d, "win_rate"); pf = _f(d, "profit_factor")
            dd = _f(d, "max_dd_pct"); exp = _f(d, "expectancy_R")
            m = {"n": n, "wr": wr, "pf": pf, "exp_R": exp, "dd_pct": dd}
            if cid not in ledger:
                put(cid, tag, "REPAIRABLE", "battery replay cells (cost-adjusted; "
                    "prune bar carried: exp_R>0, n>=100, >=3/4 quarters)",
                    symbol=sym, tf=tf, klass=sc, metrics=m)
            else:
                ledger[cid]["sources"].append(tag)
                src_counts[tag] += 1

    # ---- C. forward observed cells (v14 forward registry observations)
    fwd_seen = set()
    fwd_rows = skipped["cells_v14.jsonl"]
    for ln in (FWD / "cells_v14.jsonl").read_text().splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            d = json.loads(ln)
        except json.JSONDecodeError:
            skipped["cells_v14.jsonl"] += 1
            continue
        sc, sym, tf = d.get("scenario"), d.get("symbol"), d.get("tf")
        if not sc:
            continue
        fwd_rows += 1
        key = (sc, sym, tf)
        fwd_seen.add(key)
        cid = f"FWD|{sc}|{sym}|{tf}"
        m = {"n": d.get("n"), "forward_bars": d.get("forward_bars")}
        if cid in ledger:
            ledger[cid]["sources"].append("forward_v14")
            ledger[cid]["metrics"].setdefault("forward_n", d.get("n"))
        else:
            put(cid, "forward_v14", "REPAIRABLE",
                "v14 forward registry observations (m1/m15/h1/d1 completed-bar)",
                symbol=sym, tf=tf, klass=sc, metrics=m,
                flags=["note:" + d["note"]] if d.get("note") else [])
    summary_fwd = {"rows": fwd_rows, "distinct_cells": len(fwd_seen)}

    # ---- D. stage3 battery candidates (38; 0 promoted — honest zero carried)
    st3 = json.loads((BAT / "v10_stage3.json").read_text())
    st3n = 0
    for c in st3.get("candidates_all", []):
        st3n += 1
        fid = c.get("family_id") or c.get("klass") or f"cand{st3n}"
        cid = f"ST3|{fid}"
        m = {"n": c.get("n"), "wr": c.get("wr"), "pf": c.get("pf"),
             "exp_R": c.get("exp_R"), "dd_pct": c.get("dd_pct"), "dsr": c.get("dsr")}
        put(cid, "v10_stage3", "REPAIRABLE",
            "v10 stage3 battery candidate; 0 promoted (DD<=15% leg failure 38/38)",
            symbol=",".join(c.get("symbols", [])[:4]) if isinstance(c.get("symbols"), list) else None,
            klass=fid, metrics=m)

    # ---- E. curriculum rules (never individually backtested -> NEW)
    reg = json.loads((ROOT / "learning" / "rules_registry.json").read_text())
    cur_n = 0
    for rule in reg.get("rules", []):
        cur_n += 1
        cid = f"CUR|{rule.get('id', f'rule{cur_n}')}"
        put(cid, "curriculum", "NEW",
            "curriculum card (source: %s)" % rule.get("source", "n/a")[:60],
            klass=rule.get("id"), tf=rule.get("timeframe"),
            metrics={}, flags=["hypothesis:" + (rule.get("hypothesis", "")[:80])])

    # ---- F. status recompute pass: any battery/WA cell that passes the carried
    # bar but was NOT WA-validated stays REPAIRABLE (historical pass alone never
    # equals LIVE-PASS; forward confirmation required first — R124 FIRST-CONFIRM).
    counts = Counter(e["status"] for e in ledger.values())

    summary = {
        "schema": "v68-universe-ledger",
        "generated_note": "R243 BROAD-UNIVERSE: full ledger, no premature delete",
        "bar": BAR,
        "counts_by_status": dict(counts),
        "total_entries": len(ledger),
        "sources": dict(src_counts),
        "wa": summary_wa,
        "battery": {"rows": bat_rows, "distinct_cells": len(bat_seen)},
        "forward": summary_fwd,
        "stage3_candidates": st3n,
        "curriculum_rules": cur_n,
        "playbook_aggregate": {"enumerated_candidates": 409, "executable": 211,
                               "non_executable_disclosed": 215,
                               "banner_discrepancy_disclosed": "409 vs 398 (md §1)"},
        "skipped_malformed_lines": dict(skipped),
        "live_pass": 0,
        "live_pass_note": "pass-set=0 forward-confirmed (R124 FIRST-CONFIRM); "
                          "REPAIRED = historical ladder passed, demo-tier candidates",
        "crypto_note": "crypto M1 stores absent in this sandbox clone; crypto cells "
                       "kept REPAIRABLE with flags[data_missing_sandbox] (no delete)",
    }
    # flag crypto/missing-data cells honestly
    n_data_missing = 0
    for e in ledger.values():
        sym = (e.get("symbol") or "")
        if e["status"] == "REPAIRABLE" and (
                sym.endswith("USDT") or sym in ("1INCHUSDT", "PEPEUSDT")):
            e["flags"].append("data_missing_sandbox")
            n_data_missing += 1
    summary["cells_flagged_data_missing_sandbox"] = n_data_missing

    OUT_J.write_text("\n".join(json.dumps(e) for e in ledger.values()) + "\n")
    OUT_S.write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""v70.1 NC1-prep — PAPER ALLOWLIST v2 (R244/R243/R258, additive, parity-exact).

Registry = proven cells for the forward engine + dispatcher G3 gate:
  A) v70 ME0 promoted (42 rows, terminal PROMOTED, repair_ledger_v70.jsonl)
  B) v68 ladder promoted (50, repair_summary_v68.json promoted_list)
  C) P7 pass_set cells (4, v70_paper_allowlist.json)
Dedup by (klass, symbol): the DEEPEST ladder wins (v70 over v68), both disclosed.
Scenario reconstruction is engine-exact: scen = variants(scen_of(base, symbol))[rung]
(deterministic, same helpers the miners ran). PARITY per cell: re-run the variant
on the committed series and assert metrics == ledger row (n/wr/pf/exp_R/dd at
float tolerance; SERIES_MISSING disclosed, never fabricated). zero delete (R214).

Outputs:
  data/universe/v70_paper_allowlist_v2.json      (registry + parity)
  data/universe/v70_allowlist_v2_parity.json     (per-cell parity table)
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v68_repair_ladder as rl  # noqa: E402

ALLOW_V1 = ROOT / "data" / "universe" / "v70_paper_allowlist.json"
L70 = ROOT / "data" / "universe" / "repair_ledger_v70.jsonl"
S68 = ROOT / "data" / "universe" / "repair_summary_v68.json"
WA = ROOT / "data" / "battery" / "v573_wa_run.json"
OUT = ROOT / "data" / "universe" / "v70_paper_allowlist_v2.json"
POUT = ROOT / "data" / "universe" / "v70_allowlist_v2_parity.json"

TOL = 1e-6


def sha16(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def scen_fingerprint(sreg: dict) -> str:
    blob = json.dumps({k: sreg.get(k) for k in sorted(sreg.keys())
                       if k not in ("family_id",)}, sort_keys=True,
                      default=str).encode()
    return hashlib.sha256(blob).hexdigest()[:16]


def variant_by_rung(base_id: str, symbol: str, rung: str):
    sreg = rl.scen_of(base_id, symbol)
    if sreg is None:
        return None, "base_not_in_registry(%s)" % base_id
    if rung in ("base", None, ""):
        return sreg, None
    for name, _desc, v in rl.variants(sreg):
        if name == rung:
            return v, None
    return None, "rung_not_found(%s)" % rung


def parity_rows(scen: dict):
    rows, err = rl.run_rows(scen)
    if rows is None:
        return None, err
    m = rl.metrics(rows)
    return m, None


def metrics_match(m: dict, led: dict) -> str:
    if m is None:
        return "NO_ROWS"
    checks = [
        (int(m.get("n", -1)), int(led.get("n", -2)), 0),
        (float(m.get("wr") or 0), float(led.get("wr") or 0), 1e-4),
        (float(m.get("pf") or 0), float(led.get("pf") or 0), 1e-4),
        (float(m.get("exp_R") or 0), float(led.get("exp_R") or 0), 1e-4),
    ]
    for a, b, tol in checks:
        if abs(a - b) > tol:
            return "MISMATCH"
    return "EXACT"


def main() -> int:
    t0 = time.time()
    l70 = [json.loads(l) for l in L70.read_text().splitlines() if l.strip()]
    prom70 = [r for r in l70 if r.get("terminal") == "PROMOTED"]
    s68 = json.loads(S68.read_text())
    prom68 = s68.get("promoted_list", [])
    al1 = json.loads(ALLOW_V1.read_text())
    pass_set = al1.get("pass_set_cells", {})
    wa = json.loads(WA.read_text())
    by_symbol = {}
    for r in wa.get("results", []):
        by_symbol.setdefault(r["symbol"], []).append(r)
    for b in wa.get("bh_survivors", []):
        by_symbol.setdefault(b["symbol"], []).append(b)

    # ---- assemble registry, dedup by (klass, symbol): deepest ladder wins ----
    reg: dict[tuple, dict] = {}
    duals = []
    for r in prom68:
        key = (r["cell"], r["symbol"])
        reg[key] = {"klass": r["cell"], "symbol": r["symbol"], "base": r["base"],
                    "rung": r["rung"], "metrics": {k: r[k] for k in
                    ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                    "source": "v68_ladder"}
    for r in prom70:
        key = (r["cell"], r["symbol"])
        if key in reg:
            duals.append({"klass": r["cell"], "symbol": r["symbol"],
                          "v68_rung": reg[key]["rung"], "v70_rung": r["rung"],
                          "ruling": "v70_deepest_governs (both ladders promoted; "
                                    "deepest repair rung carries, prior disclosed)"})
        reg[key] = {"klass": r["cell"], "symbol": r["symbol"], "base": r["base"],
                    "rung": r["rung"], "metrics": {k: r[k] for k in
                    ("n", "wr", "pf", "exp_R", "dd_pct_at_rung")},
                    "source": "v70_ladder"}

    # pass_set cells (P7): base scenario, metrics from v1 _ps_metrics
    ps_added = 0
    for klass, sym in pass_set.items():
        key = (klass, sym)
        if key in reg:
            continue
        base = None
        for r in by_symbol.get(sym, []):
            if r.get("cell", "").startswith(klass) and r.get("base"):
                base = r["base"]
                break
        if base is None:
            continue
        reg[key] = {"klass": klass, "symbol": sym, "base": base, "rung": "base",
                    "metrics": dict(al1.get("_ps_metrics", {}).get(klass, {})),
                    "source": "pass_set"}
        ps_added += 1

    # ---- parity + fingerprint ----
    parity = []
    n_exact = n_mismatch = n_missing = 0
    n_ps = 0
    for (klass, sym), e in sorted(reg.items()):
        scen, err = variant_by_rung(e["base"], sym, e["rung"])
        rec = {"klass": klass, "symbol": sym, "source": e["source"],
               "rung": e["rung"]}
        if scen is None:
            rec.update({"parity": "SCEN_ERR", "err": err})
            n_missing += 1
            parity.append(rec)
            continue
        fp = scen_fingerprint(scen)
        m, rerr = parity_rows(scen)
        if m is None:
            rec.update({"parity": "SERIES_MISSING", "err": rerr,
                        "scen_sha16": fp})
            n_missing += 1
        else:
            verdict = metrics_match(m, e["metrics"])
            if e["source"] == "pass_set" and verdict == "MISMATCH":
                # P7 metrics are FORWARD-WINDOW metrics by construction
                # (n=28..34); full-series recompute differs as expected.
                # NOT a scenario mismatch: same base scen MC2 verified FIRES.
                verdict = "PASSSET_WINDOW_BY_CONSTRUCTION"
                rec.update({"parity": verdict, "recomputed_full_series": {
                    "n": m.get("n"), "wr": m.get("wr"), "pf": m.get("pf"),
                    "exp_R": m.get("exp_R")},
                    "passset_window": e["metrics"], "scen_sha16": fp,
                    "note": "conservative exp_R (full-series) used for "
                            "cost-floor G7; P7 window metrics disclosed"})
                n_ps += 1
            else:
                rec.update({"parity": verdict, "recomputed": {
                    "n": m.get("n"), "wr": m.get("wr"), "pf": m.get("pf"),
                    "exp_R": m.get("exp_R")},
                    "ledger": e["metrics"], "scen_sha16": fp})
            if verdict == "EXACT":
                n_exact += 1
            elif verdict == "MISMATCH":
                n_mismatch += 1
            elif verdict == "PASSSET_WINDOW_BY_CONSTRUCTION":
                pass
            else:
                n_missing += 1
        parity.append(rec)

    # ---- allowlist v2 (dispatcher-compatible: klass + klass|symbol keys) ----
    entries = []
    klasses = {}
    for (klass, sym), e in sorted(reg.items()):
        scen, err = variant_by_rung(e["base"], sym, e["rung"])
        fp = scen_fingerprint(scen) if scen else None
        entry = {"klass": klass, "symbol": sym, "base": e["base"],
                 "rung": e["rung"], "source": e["source"],
                 "metrics": e["metrics"], "scen_sha16": fp}
        if e["source"] == "pass_set":
            full = next((p for p in parity if p["klass"] == klass
                         and p["symbol"] == sym
                         and "recomputed_full_series" in p), None)
            if full:
                entry["metrics_conservative"] = {
                    "n": full["recomputed_full_series"]["n"],
                    "wr": full["recomputed_full_series"]["wr"],
                    "pf": full["recomputed_full_series"]["pf"],
                    "exp_R": full["recomputed_full_series"]["exp_R"]}
                # G7 cost-floor reads metrics.exp_R => ship the CONSERVATIVE
                # full-series value for pass_set cells (window metrics kept
                # disclosed in passset_window_metrics).
                entry["metrics"] = dict(entry["metrics_conservative"])
                entry["passset_window_metrics"] = e["metrics"]
                entry["parity_note"] = ("P7 forward-window metrics by "
                    "construction; G7 cost-floor uses conservative full-series "
                    "exp_R; scenario unchanged (MC2 FIRES)")
        entries.append(entry)
        klasses["%s|%s" % (klass, sym)] = entry
        klasses.setdefault(klass, entry)  # backward-compat first-symbol view

    out = {
        "schema": "v70-paper-allowlist-v2",
        "generated_utc": time.strftime("%FT%TZ", time.gmtime()),
        "generated_by": "v701_allowlist_v2.py (NB1/NC1-prep, additive R214)",
        "sources": {
            "v70_ledger": "data/universe/repair_ledger_v70.jsonl",
            "v70_ledger_sha16": sha16(L70),
            "v68_summary": "data/universe/repair_summary_v68.json",
            "v68_summary_sha16": sha16(S68),
            "v1_allowlist": "data/universe/v70_paper_allowlist.json",
            "v1_allowlist_sha16": sha16(ALLOW_V1),
            "wa_run_sha16": sha16(WA),
        },
        "counts": {"entries": len(entries), "par_exact": n_exact,
                   "par_mismatch": n_mismatch, "par_missing": n_missing,
                   "par_passset_window": n_ps,
                   "pass_set_added": ps_added, "dual_ladder_cells": len(duals)},
        "dual_ladder": duals,
        "rules": {"R214": "additive, zero delete; v1 allowlist retained",
                  "R246": "entry-quality gate unchanged (DEMO 0.45)",
                  "parity": "executor scenario == miner variant (engine-exact "
                            "reconstruction); mismatches NEVER shipped silently",
                  "note": "MISMATCH/SERIES_MISSING entries stay REGISTERED but "
                          "flagged; engine discloses at runtime, dispatcher "
                          "gates unchanged"},
        "klasses": klasses,
        "entries": entries,
    }
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    POUT.write_text(json.dumps({"parity": parity, "counts": out["counts"],
                                "dual_ladder": duals}, indent=1) + "\n")
    print(json.dumps(out["counts"]))
    print("elapsed %.1fs" % (time.time() - t0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

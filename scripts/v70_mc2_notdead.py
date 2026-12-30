#!/usr/bin/env python3
"""v70 MC2 — HISTORICAL REPLAY SANITY: prove the paper-allowlist engines are
NOT dead (engine MUST fire on its own validated historical windows).

For every klass in v70_paper_allowlist.json: resolve base registry id, run the
engine-exact path (vb -> vg.run_rows), count signals on the FULL committed
series (the cell's own validated window). Verdict per cell:
  FIRES(n>0) | DEAD(n==0 -> repair/retire path disclosure).
Disclosed verbatim; no fabricated signals. Output:
  data/universe/v70_mc2_notdead.json
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v68_repair_ladder as rl  # noqa: E402

ALLOW = ROOT / "data" / "universe" / "v70_paper_allowlist.json"
WA = ROOT / "data/battery/v573_wa_run.json"
OUT = ROOT / "data" / "universe" / "v70_mc2_notdead.json"


def main() -> int:
    al = json.loads(ALLOW.read_text())
    wa = json.loads(WA.read_text())
    by_symbol = {}
    for r in wa.get("results", []):
        by_symbol.setdefault(r["symbol"], []).append(r)
    for b in wa.get("bh_survivors", []):
        by_symbol.setdefault(b["symbol"], []).append(b)

    cells = []
    for klass, info in sorted(al["klasses"].items()):
        sym = info["symbol"]
        base = None
        for r in by_symbol.get(sym, []):
            if r.get("cell", "").startswith(klass) and r.get("base"):
                base = r["base"]
                break
        if base is None:
            for b in by_symbol.get(sym, []):
                if b.get("cell", "").startswith(klass) and b.get("base"):
                    base = b["base"]
                    break
        cells.append((klass, sym, base))
    for klass, sym in al.get("pass_set_cells", {}).items():
        if not any(k == klass for k, _s, _b in cells):
            base = None
            for r in by_symbol.get(sym, []):
                if r.get("cell", "").startswith(klass) and r.get("base"):
                    base = r["base"]
                    break
            cells.append((klass, sym, base))

    out = {"schema": "v70-mc2-notdead", "utc": None, "cells": [], "summary": {}}
    fires = dead = no_base = 0
    for klass, sym, base in cells:
        rec = {"klass": klass, "symbol": sym, "base": base}
        if not base or base not in getattr(__import__("v35_ab1_walkforward"), "SCENS"):
            rec["verdict"] = "NO_BASE"
            no_base += 1
            out["cells"].append(rec)
            continue
        sreg = rl.scen_of(base, sym)
        rows, err = rl.run_rows(sreg)
        if rows is None:
            rec["verdict"] = "SERIES_MISSING"
            rec["err"] = err
            out["cells"].append(rec)
            continue
        n = len(rows)
        rec["signals_window"] = n
        rec["verdict"] = "FIRES" if n > 0 else "DEAD"
        fires += int(n > 0)
        dead += int(n == 0)
        out["cells"].append(rec)
    out["utc"] = __import__("time").strftime("%FT%TZ", __import__("time").gmtime())
    out["summary"] = {"cells": len(cells), "fires": fires, "dead": dead,
                      "no_base": no_base,
                      "note": "DEAD/NO_BASE/SERIES_MISSING cells take the "
                              "repair/retire path per MC2 spec (disclosed, never deleted)"}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["summary"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

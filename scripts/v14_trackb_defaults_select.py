#!/usr/bin/env python3
"""2I Track B DEFAULTS mechanical selector (owner word 'USE DEFAULTS').

Implements the owner pre-authorized rule VERBATIM (prereg_v14.json
track_b.owner_preauthorized_rule_verbatim, committed 2026-12-12T16:53:54Z
BEFORE any forward bar):
    "USE DEFAULTS = top-2 by PF among the 38 v11 candidates, disclosed"
and owner v15 §0.2 (effective 2026-12-13):
    "USE DEFAULTS => activate Track B mechanically = top-2 families by PF
     from the COMMITTED 38-row table (docs/reports/phase2f_sizing.md /
     v10_stage3.json), zero judgment, disclosed verbatim; registry
     trackb-2I-v14-defaults -> ACTIVE before any forward bar use."

ZERO JUDGMENT: the ranking is a deterministic sort of the COMMITTED
artifacts only — no metric is recomputed, no candidate is added, dropped
or re-weighted. Cross-checks the committed 38-row proposal table in
docs/reports/phase2f_sizing.md against data/battery/v10_stage3.json and
REFUSES (exit 2) on any mismatch, wrong row count or PF tie at the cut.

Owner honesty note: the v14 owner message cited 'v11_stage3.json'; no file
with that exact name exists in the repo. The committed sources of record
are data/battery/v10_stage3.json (candidates_all, 38 stage-3 cells) and
docs/reports/phase2f_sizing.md (38-row proposal table). Disclosed in the
activation record as well.

Usage: python3 scripts/v14_trackb_defaults_select.py   # JSON on stdout
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
STAGE3 = ROOT / "data" / "battery" / "v10_stage3.json"
SIZING_MD = ROOT / "docs" / "reports" / "phase2f_sizing.md"
RULE_VERBATIM = ("USE DEFAULTS => activate Track B mechanically = top-2 "
                 "families by PF from the COMMITTED 38-row table "
                 "(docs/reports/phase2f_sizing.md / v10_stage3.json), "
                 "zero judgment, disclosed verbatim; registry "
                 "trackb-2I-v14-defaults -> ACTIVE before any forward bar use")


def sha12(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12]


def parse_md_table(md: str) -> list[dict]:
    """Parse the '### 38 stage-3 candidates' proposal table rows ONLY
    (the separate '13 leftover families' table is NOT part of the rule)."""
    m = re.search(r"^### 38 stage-3 candidates.*?(?=^### |\Z)", md,
                  re.S | re.M)
    if not m:
        raise SystemExit("proposal table header not found in sizing md")
    rows = []
    for line in m.group(0).splitlines():
        line = line.strip()
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        fam = cells[0].strip("`")
        rows.append({"family": fam, "n": int(cells[1]),
                     "wr_md": float(cells[2]), "pf_md": float(cells[3]),
                     "dd_md": float(cells[4])})
    return rows


def main() -> int:
    j = json.loads(STAGE3.read_text())
    cands = j["candidates_all"]
    if len(cands) != 38:
        print("FAIL: v10_stage3.json candidates_all=%d != 38" % len(cands),
              file=sys.stderr)
        return 2
    md_rows = parse_md_table(SIZING_MD.read_text())
    if len(md_rows) != 38:
        print("FAIL: sizing md proposal rows=%d != 38" % len(md_rows),
              file=sys.stderr)
        return 2
    by_fam = {c["family_id"]: c for c in cands}
    if set(by_fam) != {r["family"] for r in md_rows}:
        print("FAIL: family sets differ between md table and stage3 json",
              file=sys.stderr)
        return 2
    for r in md_rows:
        c = by_fam[r["family"]]
        checks = [("n", c["n"], r["n"], 0),
                  ("pf", round(c["pf"], 3), r["pf_md"], 0.002),
                  ("wr", round(c["wr"], 3), r["wr_md"], 0.002),
                  ("dd", c["dd_pct"], r["dd_md"], 0.006)]
        for name, a, b, tol in checks:
            if abs(float(a) - float(b)) > max(tol, 1e-9):
                print("FAIL: %s %s json=%s md=%s exceeds tolerance"
                      % (r["family"], name, a, b), file=sys.stderr)
                return 2
    ranked = sorted(cands, key=lambda c: (-c["pf"], c["family_id"]))
    pfs = [c["pf"] for c in ranked]
    if len(set(pfs)) != len(pfs):
        print("FAIL: PF tie among the 38 candidates — mechanical cut "
              "ambiguous; owner clarification required", file=sys.stderr)
        return 2
    fields = ("family_id pf n wr dd_pct symbols regimes exp_R scen_ids "
              "min_btl ar1 pass_bar klass primitive exit_family").split()
    top2 = [{f: c[f] for f in fields} for c in ranked[:2]]
    out = {
        "rule_verbatim": RULE_VERBATIM,
        "selected_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                         time.gmtime()),
        "sources": {
            "stage3_json": {"path": str(STAGE3.relative_to(ROOT)),
                            "sha256_12": sha12(STAGE3), "rows": 38},
            "sizing_md": {"path": str(SIZING_MD.relative_to(ROOT)),
                          "sha256_12": sha12(SIZING_MD),
                          "proposal_table_rows": 38,
                          "leftover_table_excluded":
                              "13 pooled-n<200 families are NOT candidates "
                              "under the owner rule ('among the 38')"},
        },
        "crosscheck": "md-table n/pf/wr/dd vs stage3 json: 38/38 within "
                      "rounding tolerance (pf/wr round-3, dd json-2dp vs "
                      "md-4dp envelope +/-0.006)",
        "tie_note": "all 38 PF values distinct — cut is unambiguous",
        "next3_disclosed": [
            {"family_id": c["family_id"], "pf": c["pf"]} for c in ranked[2:5]],
        "top2_row_ranking": top2,
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

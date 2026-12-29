#!/usr/bin/env python3
"""v65 SB0 — inspect the chosen validated passer cell + its prereg rule chain.

Dumps verbatim (read-only, no side effects):
  1. registry_v10 scenario V10-000507 + family (primitive/params/exit/dir/bias)
  2. AS-track predicate source (v51_families_q.fam_cond for the cell tag/k)
  3. v573_wa_run.json grid rows for the 4 named passers (held-out exp_R/dd)
  4. pass_set.json content
Usage: python3 scripts/v65_sb0_inspect.py [symbol]
"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "scripts"))

REG = json.loads((ROOT / "data/scenarios/registry_v10.json").read_text())
FAMS = {f["family_id"]: f for f in REG["families"]}
SCENS = {s["id"]: s for s in REG["scenarios"]}

sid = "V10-000507"
s = SCENS[sid]
fam = FAMS[s["family_id"]]
print("=== scenario", sid, "===")
print(json.dumps(s, indent=1, sort_keys=True))
print("=== family", s["family_id"], "===")
print(json.dumps(fam, indent=1, sort_keys=True))

wa = ROOT / "data/battery/v573_wa_run.json"
if wa.exists():
    run = json.loads(wa.read_text())
    print("=== v573_wa_run.json top keys ===")
    print(sorted(run.keys())[:20])
    for key in ("grid", "rows", "results"):
        if key in run:
            rows = run[key]
            print("=== %s: %d rows; passers named by owner ===" % (key, len(rows)))
            want = [("TRACKAS-007", "XAGUSD"), ("TRACKAS-013", "USDJPY"),
                    ("AK-015", "XAUUSD"), ("AK-005", "XAUUSD"),
                    ("TRACKAS-007", None), ("TRACKAS-013", None)]
            for r in rows:
                cid = r.get("cell") or r.get("id") or ""
                sym = r.get("symbol") or ""
                if any((cid == a and (b is None or sym == b)) for a, b in want):
                    keep = {k: r[k] for k in ("cell", "id", "symbol", "n", "wr", "pf",
                                              "exp_R", "dd_pct_at_rung", "sharpe_pt",
                                              "p_t", "q_bh", "bar_tests", "per_fold_n",
                                              "thin_n", "cell_pass", "fold_tests") if k in r}
                    print(json.dumps(keep, sort_keys=True))
            break
else:
    print("v573_wa_run.json NOT in local clone (device-authoritative; fetch at SB0 runtime)")

ps = ROOT / "data/battery/pass_set.json"
if ps.exists():
    print("=== pass_set.json ===")
    print(ps.read_text()[:3000])
else:
    print("pass_set.json NOT in local clone")

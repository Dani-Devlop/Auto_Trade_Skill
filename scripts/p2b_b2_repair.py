#!/usr/bin/env python3
"""B2 repair: fill missing Binance cells sequentially (429 backoff), update manifest."""
import sys, time, json
sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

exp = [(s, tf) for s in U.CRYPTO for tf in U.BINANCE_TFS]
have = set()
for p in (U.UNI / "binance").glob("*.csv.gz"):
    sym, tf = p.stem.rsplit("_", 1)
    have.add((sym, tf))
missing = [(s, tf) for s, tf in exp if (s, tf) not in have]
print("missing cells:", missing, flush=True)
recs = []
for s, tf in missing:
    for attempt in range(4):
        r = U.fetch_binance_cell(s, tf, U.DAYS_BACK)
        if r["ok"]:
            recs.append(r["record"])
            print("OK", s, tf, r["record"]["rows"], flush=True)
            break
        print("retry", s, tf, attempt, flush=True)
        time.sleep(5 * (attempt + 1))
    else:
        print("STILL MISSING", s, tf, flush=True)
    time.sleep(1.5)
m = json.loads((U.UNI / "manifest.json").read_text())
have_paths = {f["path"] for f in m["files"]}
for rec in recs:
    if rec["path"] not in have_paths:
        m["files"].append(rec)
(U.UNI / "manifest.json").write_text(json.dumps(m, indent=1))
print("manifest files now", len(m["files"]), flush=True)

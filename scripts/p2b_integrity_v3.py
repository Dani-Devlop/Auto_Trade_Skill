#!/usr/bin/env python3
"""B2 integrity v3: listing-age validation for every Binance cell.

A cell is FULL when rows ≈ age_days x bars_per_day (within 10%).
Truncated cells are re-fetched via data-api.binance.vision mirror, 1 worker.
"""
import sys, time, json, gzip, datetime
sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

BARS_PER_DAY = {"1m": 1440, "5m": 288, "15m": 96, "1h": 24, "4h": 6, "1d": 1}
results = {"full": [], "truncated": [], "failed": []}


def rows_and_span(path):
    with gzip.open(path, "rt") as fh:
        lines = fh.readlines()
    first = int(lines[1].split(",")[0]); last = int(lines[-1].split(",")[0])
    return len(lines) - 1, (last - first) // 86400, first, last


bad = []
for s in U.CRYPTO:
    for tf in U.BINANCE_TFS:
        p = U.UNI / "binance" / ("%s_%s.csv.gz" % (s, tf))
        if not p.exists():
            bad.append((s, tf, 0, 0)); continue
        rows, span, first, last = rows_and_span(p)
        age = (time.time() - first) / 86400.0
        exp_rows = age * BARS_PER_DAY[tf]
        if rows >= 0.9 * exp_rows:
            results["full"].append({"symbol": s, "tf": tf, "rows": rows, "span_days": span})
        else:
            results["truncated"].append({"symbol": s, "tf": tf, "rows": rows,
                                         "age_days": int(age), "expected": int(exp_rows)})
            bad.append((s, tf, rows, int(exp_rows)))
print("full:", len(results["full"]), "truncated:", len(results["truncated"]))
for t in results["truncated"]:
    print("TRUNCATED", t["symbol"], t["tf"], "rows", t["rows"], "expected~", t["expected"])

# refetch truncated via mirror, 1 worker
orig_fetch = U._http
def vision_http(url, timeout=25):
    return orig_fetch(url.replace("https://api.binance.com", "https://data-api.binance.vision"), timeout)
U._http = vision_http

for s, tf, cur, exp in bad:
    okdone = False
    for attempt in range(5):
        r = U.fetch_binance_cell(s, tf, U.DAYS_BACK)
        if r["ok"]:
            p = U.UNI / "binance" / ("%s_%s.csv.gz" % (s, tf))
            rows, span, first, last = rows_and_span(p)
            age = (time.time() - first) / 86400.0
            if rows >= 0.9 * age * BARS_PER_DAY[tf]:
                print("REPAIRED", s, tf, rows, flush=True)
                okdone = True
                break
            print("still short", s, tf, rows, "age", int(age), flush=True)
        time.sleep(6 * (attempt + 1))
    if not okdone:
        results["failed"].append({"symbol": s, "tf": tf})
    time.sleep(1.0)

(U.UNI / "integrity_v3.json").write_text(json.dumps(results, indent=1))
print("final: failed cells =", len(results["failed"]), flush=True)

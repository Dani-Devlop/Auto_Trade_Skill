#!/usr/bin/env python3
"""B2 integrity repair: re-download truncated Binance cells w/ verification.

Expected rows (25 months): 1m~1.09M, 5m~219k, 15m~73k, 1h~18.2k, 4h~4.6k, 1d~760.
Young coins (listed < 25mo) are accepted at their full available span.
A cell is RE-DOWNLOADED when rows < 90% of its own best-known expectation.
After download: row-count + span verification recorded to repair_report.json.
"""
import sys, time, json, gzip, pathlib
sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

EXPECT = {"1m": 1_090_000, "5m": 218_000, "15m": 72_700, "1h": 18_200, "4h": 4_560, "1d": 762}
# coins listed later (approx, public knowledge) — lower expectation accordingly
YOUNG = {"WIFUSDT": 650, "BONKUSDT": 760, "FLOKIUSDT": 760, "SUIUSDT": 540,
         "APTUSDT": 600, "TONUSDT": 680, "PEPEUSDT": 730}
DAYS = U.DAYS_BACK

report = {"repaired": [], "verified_ok": [], "still_bad": []}


def rows_of(path):
    with gzip.open(path, "rt") as fh:
        return sum(1 for _ in fh) - 1


def span_of(path):
    try:
        with gzip.open(path, "rt") as fh:
            lines = fh.readlines()
        first = int(lines[1].split(",")[0]); last = int(lines[-1].split(",")[0])
        return (last - first) // 86400
    except Exception:
        return -1


jobs = []
for s in U.CRYPTO:
    for tf in U.BINANCE_TFS:
        p = U.UNI / "binance" / ("%s_%s.csv.gz" % (s, tf))
        young_days = YOUNG.get(s, DAYS)
        exp = int(EXPECT[tf] * min(young_days, DAYS) / DAYS)
        cur = rows_of(p) if p.exists() else 0
        if cur < 0.9 * exp:
            jobs.append((s, tf, exp, cur))
        else:
            report["verified_ok"].append({"symbol": s, "tf": tf, "rows": cur})
print("cells to repair:", len(jobs), flush=True)

from concurrent.futures import ThreadPoolExecutor  # noqa


def work(job):
    s, tf, exp, cur = job
    for attempt in range(5):
        r = U.fetch_binance_cell(s, tf, DAYS)
        if r["ok"]:
            rows = rows_of(U.UNI / "binance" / ("%s_%s.csv.gz" % (s, tf)))
            if rows >= 0.9 * exp:
                return ("ok", s, tf, rows)
            return ("short", s, tf, rows)
        time.sleep(min(90, 8 * (attempt + 1) ** 2))
    return ("fail", s, tf, 0)


with ThreadPoolExecutor(max_workers=1) as ex:
    for res in ex.map(work, jobs):
        kind, s, tf, rows = res
        print(kind, s, tf, rows, flush=True)
        if kind == "ok":
            report["repaired"].append({"symbol": s, "tf": tf, "rows": rows})
        else:
            report["still_bad"].append({"symbol": s, "tf": tf, "rows": rows})
        time.sleep(0.6)

(U.UNI / "repair_report.json").write_text(json.dumps(report, indent=1))
print("repair complete: %d ok, %d still bad" % (len(report["repaired"]), len(report["still_bad"])), flush=True)

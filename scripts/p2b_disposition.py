#!/usr/bin/env python3
"""Final B2 disposition: mark partial-history cells UNTESTED-partial in coverage,
purge battery cells that ran on partial series, rebuild manifest."""
import datetime
import gzip
import hashlib
import json
import pathlib
import sys
import time
import collections

sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

BARS_PER_DAY = {"1m": 1440, "5m": 288, "15m": 96, "1h": 24, "4h": 6, "1d": 1}
ROOT = pathlib.Path(__file__).resolve().parents[1]
UNI = U.UNI
BAT = ROOT / "data" / "battery"

partial_cells = []   # (symbol, tf) with <90% of age-implied rows
records = []
for path in sorted(UNI.rglob("*.csv.gz")):
    src = path.parent.name
    stem = path.stem.replace(".csv", "")
    sym, tf = stem.rsplit("_", 1)
    try:
        with gzip.open(path, "rt") as fh:
            lines = fh.readlines()
        rows = len(lines) - 1
        first = int(lines[1].split(",")[0]); last = int(lines[-1].split(",")[0])
        span = (last - first) // 86400
    except Exception:
        rows, span, first = -1, -1, 0
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    records.append({"source": src, "symbol": sym, "interval": tf, "rows": rows,
                    "first_ts": datetime.datetime.utcfromtimestamp(first).isoformat() if first else "",
                    "last_ts": datetime.datetime.utcfromtimestamp(last).isoformat() if first else "",
                    "sha256": h, "bytes": path.stat().st_size,
                    "fetched_utc": datetime.datetime.utcnow().isoformat() + "Z"})
    if src == "binance" and rows > 0 and tf in BARS_PER_DAY:
        age = (time.time() - first) / 86400.0
        if rows < 0.9 * age * BARS_PER_DAY[tf]:
            partial_cells.append((sym, tf))
        elif rows < 0 and False:
            pass
(UNI / "manifest.json").write_text(json.dumps(
    {"generated_utc": datetime.datetime.utcnow().isoformat() + "Z", "files": records}, indent=1))
print("partial-history cells:", partial_cells)

# coverage table with UNTESTED-partial statuses
cov = {}
for r in records:
    cov.setdefault(r["symbol"], {})[r["interval"]] = r
lines = ["symbol,section,tf,source,rows,first_ts,last_ts,span_days,ge_24mo,sha256_12,status"]
FX_SYMBOLS = U.FX_SYMBOLS


def section(sym):
    if sym in U.CRYPTO_T1: return "crypto_t1"
    if sym in U.CRYPTO_T2: return "crypto_t2"
    if sym in U.CRYPTO_T3: return "crypto_t3_high_risk"
    if sym in FX_SYMBOLS[:7]: return "fx_majors"
    if sym in FX_SYMBOLS[7:]: return "fx_crosses"
    if sym in U.METALS: return "metals"
    return "fx"


partial_set = set(partial_cells)
for sym in sorted(cov):
    for tf in sorted(cov[sym]):
        r = cov[sym][tf]
        try:
            d0 = datetime.datetime.fromisoformat(r["first_ts"])
            d1 = datetime.datetime.fromisoformat(r["last_ts"])
            span = (d1 - d0).days
        except Exception:
            span = -1
        status = "UNTESTED-partial-history" if (sym, tf) in partial_set else "OK"
        lines.append("%s,%s,%s,%s,%d,%s,%s,%d,%s,%s,%s" % (
            sym, section(sym), tf, r["source"], r["rows"], r["first_ts"][:16],
            r["last_ts"][:16], span, "yes" if span >= 730 else "no",
            r["sha256"][:12], status))
for sym in U.MT5_ONLY:
    for tf in ["m1", "m5", "m15", "m30", "h1", "h4", "d1", "w1"]:
        lines.append("%s,broker_dependent_mt5,%s,none,0,,,0,no,,UNTESTED-MT5-ONLY-until-2C" % (sym, tf))
(UNI / "coverage_table.csv").write_text("\n".join(lines) + "\n")

# purge battery cells for partial pairs (disk truth) + rebuild both cell files
def purge(path):
    if not path.exists():
        return 0
    kept, purged = [], 0
    for line in path.read_text().splitlines():
        try:
            r = json.loads(line)
        except Exception:
            continue
        if (r.get("symbol"), r.get("tf")) in partial_set:
            purged += 1
            npz = BAT / "trades" / ("%s__%s__%s.npy" % (r["scenario"], r["symbol"], r["tf"])).replace("/", "_")
            npz.unlink(missing_ok=True)
            continue
        kept.append(line)
    path.write_text("\n".join(kept) + ("\n" if kept else ""))
    return purged


p1 = purge(BAT / "cells1.jsonl")
p2 = purge(BAT / "cells2.jsonl")
print("purged battery cells on partial series: stage1=%d stage2=%d" % (p1, p2))

sec = collections.Counter(l.split(",")[1] for l in lines[1:])
tot_rows = sum(r["rows"] for r in records)
md = ["# B2 Universe Coverage (final %s)" % datetime.datetime.utcnow().isoformat() + "Z", "",
      "- files: **%d** · total rows: **%d**" % (len(records), tot_rows),
      "- sections: %s" % dict(sec),
      "- partial-history cells marked UNTESTED-partial-history: %s"
      % [f"{s}_{t}" for s, t in partial_cells],
      "- FX/metals: Yahoo (1d/1h/1wk + 60d 15m probe; metals via COMEX futures proxy)",
      "- crypto: Binance (data-api mirror used during 429 backoffs); blocked routes (stooq/"
      "dukascopy/histdata) recorded verbatim in fetch_failures.json",
      "- broker-dependent: UNTESTED-MT5-ONLY until 2C; missing cells UNTESTED, never retired-by-absence", "",
      "| symbol | section | tf | rows | first | last | span_days | >=24mo | status |", "|---|---|---|---|---|---|---|---|---|"]
for line in lines[1:]:
    p = line.split(",")
    if len(p) >= 10 and p[1] != "broker_dependent_mt5":
        md.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (p[0], p[1], p[2], p[4], p[5], p[6], p[7], p[8], p[10]))
(UNI / "coverage_table.md").write_text("\n".join(md) + "\n")
print("manifest files:", len(records), "| coverage rows:", len(lines) - 1, "| total rows:", tot_rows)

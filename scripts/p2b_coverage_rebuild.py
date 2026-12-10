#!/usr/bin/env python3
"""B2 finalize: rebuild manifest (repair records) + coverage table from disk."""
import datetime
import gzip
import hashlib
import json
import pathlib
import sys

sys.path.insert(0, "."); sys.path.insert(0, "scripts")
import bootstrap  # noqa
import p2b_universe as U

UNI = U.UNI


def _iso(ts):
    """csv rows carry unix-seconds; render ISO-like UTC for the table."""
    s = str(ts).strip()
    if not s:
        return ""
    if s.replace(".", "", 1).isdigit():
        v = float(s)
        if v > 1e12:
            v /= 1000.0
        return datetime.datetime.fromtimestamp(v, datetime.UTC).strftime("%Y-%m-%dT%H:%M")
    return s[:16]


def _span_days(first, last):
    """Days between first/last; accepts unix-seconds or ISO strings."""
    try:
        a, b = str(first).strip(), str(last).strip()
        if a.replace(".", "", 1).isdigit() and b.replace(".", "", 1).isdigit():
            va, vb = float(a), float(b)
            if va > 1e12:
                va /= 1000.0
            if vb > 1e12:
                vb /= 1000.0
            return int((vb - va) / 86400.0)
        d0 = datetime.datetime.fromisoformat(a)
        d1 = datetime.datetime.fromisoformat(b)
        return int((d1 - d0).total_seconds() / 86400.0)
    except Exception:
        return -1


records = []
for path in sorted(UNI.rglob("*.csv.gz")):
    src = path.parent.name
    stem = path.stem[:-4] if path.stem.endswith(".csv") else path.stem
    sym, tf = stem.rsplit("_", 1)
    try:
        with gzip.open(path, "rt") as fh:
            lines = fh.readlines()
        rows = max(len(lines) - 1, 0)
        first = lines[1].split(",")[0] if rows else ""
        last = lines[-1].split(",")[0] if rows else ""
    except Exception:
        rows, first, last = -1, "", ""
    h = hashlib.sha256(path.read_bytes()).hexdigest()
    records.append({"source": src, "symbol": sym, "interval": tf, "rows": rows,
                    "first_ts": _iso(first), "last_ts": _iso(last), "sha256": h,
                    "bytes": path.stat().st_size,
                    "fetched_utc": datetime.datetime.utcnow().isoformat() + "Z"})
(UNI / "manifest.json").write_text(json.dumps(
    {"generated_utc": datetime.datetime.utcnow().isoformat() + "Z", "files": records}, indent=1))

FX_SYMBOLS = U.FX_SYMBOLS
CRYPTO = U.CRYPTO
MT5_ONLY = U.MT5_ONLY
cov = {}
for r in records:
    cov.setdefault(r["symbol"], {})[r["interval"]] = r
lines = ["symbol,section,tf,source,rows,first_ts,last_ts,span_days,ge_24mo,sha256_12,status"]


def section(sym):
    if sym in U.CRYPTO_T1: return "crypto_t1"
    if sym in U.CRYPTO_T2: return "crypto_t2"
    if sym in U.CRYPTO_T3: return "crypto_t3_high_risk"
    if sym in FX_SYMBOLS[:7]: return "fx_majors"
    if sym in FX_SYMBOLS[7:]: return "fx_crosses"
    if sym in U.METALS: return "metals"
    return "fx"


for sym in sorted(cov):
    for tf in sorted(cov[sym]):
        r = cov[sym][tf]
        span = _span_days(r["first_ts"], r["last_ts"])
        lines.append("%s,%s,%s,%s,%d,%s,%s,%d,%s,%s,OK" % (
            sym, section(sym), tf, r["source"], r["rows"], r["first_ts"][:16],
            r["last_ts"][:16], span, "yes" if span >= 730 else "no", r["sha256"][:12]))
for sym in MT5_ONLY:
    for tf in ["m1", "m5", "m15", "m30", "h1", "h4", "d1", "w1"]:
        lines.append("%s,broker_dependent_mt5,%s,none,0,,,0,no,,UNTESTED-MT5-ONLY-until-2C" % (sym, tf))
(UNI / "coverage_table.csv").write_text("\n".join(lines) + "\n")
import collections
sec = collections.Counter(l.split(",")[1] for l in lines[1:])
tot_rows = sum(r["rows"] for r in records)
md = ["# B2 Universe Coverage (rebuilt %s)" % datetime.datetime.utcnow().isoformat() + "Z", "",
      "- files: **%d** · total rows: **%d**" % (len(records), tot_rows),
      "- sections: %s" % dict(sec),
      "- FX/metals: Yahoo (1d/1h/1wk + 60d 15m probe; metals via COMEX futures proxy)",
      "- crypto: Binance 1m..1d; blocked routes (stooq/dukascopy/histdata) recorded verbatim in fetch_failures.json",
      "- broker-dependent: UNTESTED-MT5-ONLY until 2C; missing cells UNTESTED, never retired-by-absence", "",
      "| symbol | section | tf | rows | first | last | span_days | >=24mo |", "|---|---|---|---|---|---|---|---|"]
for line in lines[1:]:
    p = line.split(",")
    if len(p) >= 9 and p[1] != "broker_dependent_mt5":
        md.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (p[0], p[1], p[2], p[4], p[5], p[6], p[7], p[8]))
(UNI / "coverage_table.md").write_text("\n".join(md) + "\n")
print("manifest files:", len(records), "| coverage rows:", len(lines) - 1, "| total rows:", tot_rows)

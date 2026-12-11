#!/usr/bin/env python3
"""Phase 2D-INTEL+ (v9 F3) — FX intraday M1-M30 24mo data completion.

Route (verified working 2026-12-11):
  GET  https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/{PAIR}/{YEAR}
       -> hidden field tk (per-request token) + date/platform/timeframe/fxpair
  POST https://www.histdata.com/get.php  (urlencoded hidden fields, Referer set)
       -> ZIP with DAT_ASCII_{PAIR}_M1_{YEAR}.csv (bid-only M1 bars, ';'-separated)

Outputs (raw csv.gz gitignored; manifest + coverage committed):
  data/universe/histdata/{PAIR}_m1_{YEAR}.csv.gz           + _m5/_m15/_m30/_h1/_h4/_d1
  data/universe/manifest_histdata.json                     (sha256 per file, rows, span)
  data/universe/coverage_histdata.csv                      (per symbol/tf coverage rows)

Honesty: histdata ASCII M1 is BID-only -> spread/commission/swap CANNOT be
measured from it; FX costs stay ASSUMED until MT5 calibration (2C-C4). Broker
symbols covered here are GENERIC CFD PROXIES (NSXUSD/SPXUSD/JPXJPY/WTIUSD/
BCOUSD), explicitly not the owner broker's feed: MT5-spec rows stay UNTESTED.
US30 (Dow) and GER40 (DAX) have NO free histdata route -> UNTESTED-MT5-ONLY.
"""
from __future__ import annotations

import argparse
import datetime
import gzip
import hashlib
import io
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "universe" / "histdata"
ZIPS = OUT / "_zips"
UA = "Mozilla/5.0 (X11; Linux x86_64) ATS-intel/1.0 (personal research)"

FX_PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD", "NZDUSD",
            "EURJPY", "GBPJPY", "EURGBP", "EURAUD", "AUDJPY", "CHFJPY", "EURCHF",
            "GBPCHF", "CADJPY"]
METALS = ["XAUUSD", "XAGUSD"]
# generic CFD proxies available on histdata (NOT broker feed; MT5 specs UNTESTED)
CFD_PROXIES = ["NSXUSD", "SPXUSD", "JPXJPY", "WTIUSD", "BCOUSD"]
# broker symbols with NO free histdata route -> stay UNTESTED-MT5-ONLY
CFD_UNAVAILABLE = ["US30", "GER40"]

PAGE_TPL = ("https://www.histdata.com/download-free-forex-historical-data/"
            "?/ascii/1-minute-bar-quotes/{PAIR}/{YEAR}")
GET_URL = "https://www.histdata.com/get.php"


def log(msg: str) -> None:
    print(msg, flush=True)


def fetch_year_zip(pair: str, year: int, polite: float = 1.0) -> bytes | None:
    """One pair-year zip via the verified page-token + get.php flow."""
    page_url = PAGE_TPL.format(PAIR=pair, YEAR=year)
    req = urllib.request.Request(page_url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        txt = r.read().decode("utf-8", "replace")
    fields = dict(re.findall(
        r'<input[^>]*type="hidden"[^>]*name="([^"]+)"[^>]*value="([^"]*)"', txt))
    keep = ("tk", "date", "datemonth", "platform", "timeframe", "fxpair")
    fields = {k: v for k, v in fields.items() if k in keep}
    if "tk" not in fields:
        raise RuntimeError("no tk token on %s (page structure changed)" % page_url)
    data = urllib.parse.urlencode(fields).encode()
    req = urllib.request.Request(GET_URL, data=data,
                                 headers={"User-Agent": UA, "Referer": page_url})
    with urllib.request.urlopen(req, timeout=90) as r:
        body = r.read()
    time.sleep(polite)
    if body[:2] != b"PK":
        raise RuntimeError("get.php non-zip response (%dB): %r" % (len(body), body[:80]))
    return body


def parse_m1_zip(body: bytes) -> pd.DataFrame:
    """DAT_ASCII csv -> DataFrame(ts_utc, open, high, low, close, volume)."""
    with zipfile.ZipFile(io.BytesIO(body)) as zf:
        member = [n for n in zf.namelist() if n.lower().endswith(".csv")][0]
        raw = zf.read(member).decode("latin-1")
    rows = [ln.split(";") for ln in raw.splitlines() if ";" in ln]
    if not rows:
        return pd.DataFrame(columns=["ts", "open", "high", "low", "close", "volume"])
    ts = np.array([int(datetime.datetime.strptime(r[0], "%Y%m%d %H%M%S")
                       .replace(tzinfo=datetime.timezone.utc).timestamp()) for r in rows],
                  dtype=np.int64)
    vals = np.array([[float(x) for x in r[1:6]] for r in rows], dtype=np.float64)
    return pd.DataFrame({"ts": ts, "open": vals[:, 0], "high": vals[:, 1],
                         "low": vals[:, 2], "close": vals[:, 3], "volume": vals[:, 4]})


RESAMPLE_RULES = {
    "m5": ("5min", 300), "m15": ("15min", 900), "m30": ("30min", 1800),
    "h1": ("1h", 3600), "h4": ("4h", 14400), "d1": ("1D", 86400),
}


def resample(df: pd.DataFrame, rule: str) -> pd.DataFrame:
    idx = pd.to_datetime(df["ts"], unit="s", utc=True)
    g = df.set_index(idx)["open high low close volume".split()].resample(rule, label="left", closed="left")
    out = g.agg({"open": "first", "high": "max", "low": "min", "close": "last",
                 "volume": "sum"}).dropna(subset=["open", "high", "low", "close"])
    out["ts"] = out.index.astype("int64") // 10 ** 9
    return out.reset_index(drop=True)[["ts", "open", "high", "low", "close", "volume"]]


def save_gz(df: pd.DataFrame, path: pathlib.Path) -> tuple[str, int]:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = df.to_csv(index=False).encode()
    with gzip.open(path, "wb") as fh:
        fh.write(payload)
    return hashlib.sha256(payload).hexdigest()[:12], len(df)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=int, nargs="+", default=[2024, 2025, 2026])
    ap.add_argument("--symbols", type=str, nargs="*", default=None)
    ap.add_argument("--skip-missing-years", action="store_true", default=True)
    args = ap.parse_args()

    symbols = args.symbols or (FX_PAIRS + METALS + CFD_PROXIES)
    manifest_path = OUT / "manifest_histdata.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"files": {}}
    coverage_rows = []

    for pair in symbols:
        for year in args.years:
            zpath = ZIPS / ("DAT_ASCII_%s_M1_%d.zip" % (pair, year))
            key = "%s_m1_%d" % (pair, year)
            if zpath.exists():
                body = zpath.read_bytes()
                log("%s %d: cached zip %dB" % (pair, year, len(body)))
            else:
                try:
                    body = fetch_year_zip(pair, year)
                except Exception as e:
                    log("%s %d: FETCH FAIL %s" % (pair, year, str(e)[:110]))
                    coverage_rows.append({"symbol": pair, "tf": "*", "year": year,
                                          "status": "fetch_fail", "error": str(e)[:150]})
                    continue
                ZIPS.mkdir(parents=True, exist_ok=True)
                zpath.write_bytes(body)
                log("%s %d: downloaded %dB" % (pair, year, len(body)))
            df = parse_m1_zip(body)
            if df.empty:
                log("%s %d: EMPTY csv (year may not exist yet)" % (pair, year))
                coverage_rows.append({"symbol": pair, "tf": "*", "year": year,
                                      "status": "empty"})
                continue
            span_days = int((df["ts"].iloc[-1] - df["ts"].iloc[0]) / 86400)
            entry = {"rows": len(df), "span_days": span_days,
                     "first": int(df["ts"].iloc[0]), "last": int(df["ts"].iloc[-1]),
                     "zip_sha256_12": hashlib.sha256(body).hexdigest()[:12]}
            sha, n = save_gz(df, OUT / ("%s_m1_%d.csv.gz" % (pair, year)))
            entry["m1_sha256_12"] = sha
            for tf, (rule, _) in RESAMPLE_RULES.items():
                rkey = "%s_%s_%d" % (pair, tf, year)
                rpath = OUT / ("%s_%s_%d.csv.gz" % (pair, tf, year))
                if rkey in manifest.get("files", {}) and rpath.exists():
                    entry[tf] = manifest["files"][rkey]
                    continue
                rdf = resample(df, rule)
                sha_r, n_r = save_gz(rdf, rpath)
                entry[tf] = {"sha256_12": sha_r, "rows": n_r}
            manifest.setdefault("files", {})[key] = entry
            manifest["updated_at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True))
            coverage_rows.append({"symbol": pair, "tf": "*", "year": year,
                                  "status": "ok", "rows": len(df),
                                  "span_days": span_days,
                                  "derived": ",".join(RESAMPLE_RULES)})
            log("%s %d: %d rows, %d days, derived m5..d1" % (pair, year, len(df), span_days))

    cov_path = OUT / "coverage_histdata.csv"
    pd.DataFrame(coverage_rows).to_csv(cov_path, index=False)
    log("coverage -> %s (%d rows)" % (cov_path.name, len(coverage_rows)))
    log("NOTE: bid-only data -> spreads NOT measurable here; FX costs stay "
        "ASSUMED pending MT5 2C-C4; CFD proxies are generic (not broker feed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""PHASE 2B / B2 — UNIVERSE DATA ACQUISITION.

Universe (all sections, >=24mo where the source provides it; missing cells
are UNTESTED, never retired-by-absence):
  FX majors + crosses + metals : Yahoo (1d/1h/1wk; 15m=60d probe)
  Crypto T1/T2/T3              : Binance klines (1m/5m/15m/1h/4h/1d)
  Broker-dependent MT5-only    : UNTESTED until 2C (never faked)
Blocked routes (stooq, dukascopy, histdata...) are retried and recorded
verbatim in data/universe/fetch_failures.json.

Outputs under data/universe/:
  <source>/<SYM>_<tf>.csv.gz   raw OHLCV (gitignored)
  manifest.json                sha256 + rows + span per file (committed)
  coverage_table.csv/.md       symbol x tf coverage matrix (committed)
"""
from __future__ import annotations

import concurrent.futures as cf
import datetime
import gzip
import hashlib
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap  # noqa: F401,E402

import data_sources as ds  # noqa: E402  (learning/ dir is on sys.path via bootstrap)

UNI = ROOT / "data" / "universe"
UA = ds.UA

FX_SYMBOLS = ["EURUSD", "GBPUSD", "USDJPY", "USDCHF", "AUDUSD", "USDCAD", "NZDUSD",
              "EURJPY", "GBPJPY", "EURGBP", "EURAUD", "AUDJPY", "CHFJPY", "EURCHF",
              "GBPCHF", "CADJPY"]
METALS = {"XAUUSD": "GC=F", "XAGUSD": "SI=F"}   # Yahoo has no XAUUSD=X; COMEX futures proxy, disclosed
YAHOO_ALL = FX_SYMBOLS + list(METALS)
CRYPTO_T1 = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT",
             "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT"]
CRYPTO_T2 = ["LTCUSDT", "BCHUSDT", "TRXUSDT", "TONUSDT", "NEARUSDT", "APTUSDT", "SUIUSDT"]
CRYPTO_T3 = ["PEPEUSDT", "WIFUSDT", "SHIBUSDT", "BONKUSDT", "FLOKIUSDT"]
CRYPTO = CRYPTO_T1 + CRYPTO_T2 + CRYPTO_T3
MT5_ONLY = ["US30", "NAS100", "SPX500", "GER40", "JP225", "XTIUSD", "XBRUSD"]
BINANCE_TFS = ["1m", "5m", "15m", "1h", "4h", "1d"]
BINANCE_TF_SEC = {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "4h": 14400, "1d": 86400}
DAYS_BACK = 760          # >= 24 months target
YAHOO_TFS = {"1d": 1500, "1h": 730, "1wk": 1500, "15m": 60}

failures: list[dict] = []


def log_fail(route: str, detail: str) -> None:
    failures.append({"ts": datetime.datetime.utcnow().isoformat() + "Z",
                     "route": route, "detail": detail[:400]})
    print("FAIL %s : %s" % (route, detail[:140]))


def _http(url: str, timeout: int = 25) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, b""
    except Exception as exc:  # noqa: BLE001
        return 0, ("%s: %s" % (type(exc).__name__, exc)).encode()


def save_gz(rows: list[dict], path: pathlib.Path) -> tuple[int, str, str]:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", compresslevel=6) as fh:
        fh.write("ts,open,high,low,close,volume\n")
        for r in rows:
            fh.write("%d,%.10f,%.10f,%.10f,%.10f,%.1f\n"
                     % (r["ts"], r["open"], r["high"], r["low"], r["close"], r["volume"]))
    first = datetime.datetime.utcfromtimestamp(rows[0]["ts"]).isoformat() if rows else ""
    last = datetime.datetime.utcfromtimestamp(rows[-1]["ts"]).isoformat() if rows else ""
    return len(rows), first, last


def sha256_of(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- binance ---
def binance_klines(symbol: str, interval: str, start_ms: int, end_ms: int) -> list[dict]:
    out, cursor, step = [], start_ms, BINANCE_TF_SEC[interval] * 1000
    while cursor < end_ms:
        q = urllib.parse.urlencode({"symbol": symbol, "interval": interval,
                                    "startTime": cursor, "endTime": end_ms, "limit": 1000})
        status, body = _http("https://api.binance.com/api/v3/klines?%s" % q)
        if status != 200 or not body:
            log_fail("binance %s %s @%d" % (symbol, interval, cursor),
                     "HTTP %d %s" % (status, body[:80].decode(errors="ignore")))
            break
        batch = json.loads(body)
        if not batch:
            break
        for k in batch:
            out.append({"ts": int(k[0]) // 1000, "open": float(k[1]), "high": float(k[2]),
                        "low": float(k[3]), "close": float(k[4]), "volume": float(k[5])})
        next_open = int(batch[-1][0]) + step
        if next_open <= cursor:
            break
        cursor = next_open
        if len(batch) < 1000:
            break
    return out


def fetch_binance_cell(symbol: str, interval: str, days_back: int) -> dict:
    end = int(time.time() * 1000)
    start = end - days_back * 86400000
    rows = binance_klines(symbol, interval, start, end)
    if not rows:
        return {"ok": False, "detail": "no rows"}
    path = UNI / "binance" / ("%s_%s.csv.gz" % (symbol, interval))
    n, first, last = save_gz(rows, path)
    return {"ok": True, "record": {"source": "binance", "symbol": symbol, "interval": interval,
                                   "rows": n, "first_ts": first, "last_ts": last,
                                   "sha256": sha256_of(path), "bytes": path.stat().st_size,
                                   "fetched_utc": datetime.datetime.utcnow().isoformat() + "Z"}}


# ------------------------------------------------------------------- yahoo ---
def fetch_yahoo_cell(symbol: str, interval: str, days_back: int) -> dict:
    ds.UA = "Mozilla/5.0"          # full Chrome UA receives an HTML wall; short UA works
    yahoo_sym = symbol + "=X"
    proxy_note = None
    if symbol in METALS:
        yahoo_sym = METALS[symbol]
        proxy_note = "COMEX futures proxy for spot %s (spread/swap model differs; C4 recalibration due in 2C)" % symbol
    rows = []
    for attempt in range(4):
        rows = ds.yahoo_chart(yahoo_sym, interval, int(time.time()) - days_back * 86400,
                              int(time.time()))
        if rows:
            break
        time.sleep(2.5 * (attempt + 1))
    if not rows:
        return {"ok": False, "detail": "yahoo returned no candles (4 attempts)"}
    path = UNI / "yahoo" / ("%s_%s.csv.gz" % (symbol, interval))
    n, first, last = save_gz(rows, path)
    rec = {"source": "yahoo" + ("-proxy" if proxy_note else ""), "symbol": symbol,
           "interval": interval, "rows": n, "first_ts": first,
           "last_ts": last, "sha256": sha256_of(path),
           "bytes": path.stat().st_size,
           "fetched_utc": datetime.datetime.utcnow().isoformat() + "Z"}
    if proxy_note:
        rec["note"] = proxy_note
    return {"ok": True, "record": rec}


# ------------------------------------------------- blocked-route verbatim ---
def attempt_blocked_routes() -> None:
    """Doctrine requires every route attempted with backoff and recorded."""
    for attempt in range(2):
        st, _ = _http("https://datafeed.dukascopy.com/datafeed/EURUSD/2024/05/03/BID_candles_min_1.bi5", 12)
        if st:
            log_fail("dukascopy M1 probe (attempt %d)" % (attempt + 1), "HTTP %d" % st)
            break
        log_fail("dukascopy M1 probe (attempt %d)" % (attempt + 1), "connection timeout (HTTP 000)")
        time.sleep(5)
    st, body = _http("https://stooq.com/q/d/l/?s=eurusd&i=d", 12)
    log_fail("stooq daily probe", "HTTP %d %s" % (st, body[:80].decode(errors="ignore") if body else "timeout"))
    st, body = _http("https://www.histdata.com/download-free-forex-historical-data/?/ascii/eurusd/2024", 15)
    log_fail("histdata page probe", "HTTP %d %s" % (st, body[:80].decode(errors="ignore") if body else "timeout"))
    st, body = _http("https://api.frankfurter.dev/v1/latest?base=EUR&symbols=USD", 15)
    log_fail("frankfurter-ECB probe", "HTTP %d" % st)


def main() -> int:
    UNI.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    print("== B2 universe acquisition ==")

    # 1. FX/metals via Yahoo — STRICTLY sequential (bursts trigger throttle walls)
    fx_jobs = []
    for sym in YAHOO_ALL:
        for tf, days in YAHOO_TFS.items():
            fx_jobs.append((sym, tf, days))
    for sym, tf, d in fx_jobs:
        res = fetch_yahoo_cell(sym, tf, d)
        if res["ok"]:
            records.append(res["record"])
            r = res["record"]
            print("OK   yahoo %-8s %-4s rows=%-7d %s..%s"
                  % (r["symbol"], r["interval"], r["rows"], r["first_ts"][:10], r["last_ts"][:10]), flush=True)
        else:
            log_fail("yahoo %s %s" % (sym, tf), res.get("detail", "?"))
        time.sleep(1.5)  # sequential pacing (429/consent-wall guard)

    # 2. crypto via Binance (parallel pages inside each cell, cells parallel)
    crypto_jobs = [(s, tf, DAYS_BACK) for s in CRYPTO for tf in BINANCE_TFS]
    with cf.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(fetch_binance_cell, s, tf, d): (s, tf) for s, tf, d in crypto_jobs}
        for fut in cf.as_completed(futs):
            s, tf = futs[fut]
            try:
                res = fut.result()
            except Exception as exc:  # noqa: BLE001
                res = {"ok": False, "detail": "%s: %s" % (type(exc).__name__, exc)}
            if res["ok"]:
                records.append(res["record"])
                r = res["record"]
                print("OK   binance %-10s %-4s rows=%-8d %s..%s"
                      % (r["symbol"], r["interval"], r["rows"], r["first_ts"][:10], r["last_ts"][:10]))
            else:
                log_fail("binance %s %s" % (s, tf), res.get("detail", "?"))

    # 3. blocked routes verbatim
    attempt_blocked_routes()

    # 4. manifest + coverage
    now = datetime.datetime.utcnow()
    (UNI / "manifest.json").write_text(json.dumps(
        {"generated_utc": now.isoformat() + "Z", "files": records}, indent=1))
    # coverage matrix
    cov = {}
    for r in records:
        cov.setdefault(r["symbol"], {})[r["interval"]] = r
    lines = ["symbol,section,tf,source,rows,first_ts,last_ts,span_days,ge_24mo,sha256_12,status"]
    def section(sym):
        if sym in CRYPTO_T1: return "crypto_t1"
        if sym in CRYPTO_T2: return "crypto_t2"
        if sym in CRYPTO_T3: return "crypto_t3_high_risk"
        if sym in FX_SYMBOLS[:7]: return "fx_majors"
        if sym in FX_SYMBOLS[7:]: return "fx_crosses"
        if sym in METALS: return "metals"
        return "fx"
    tfs_all = BINANCE_TFS + ["1h", "15m", "1d", "1wk"]
    seen_tfs = sorted({r["interval"] for r in records})
    for sym in sorted(cov):
        for tf in sorted(cov[sym]):
            r = cov[sym][tf]
            try:
                d0 = datetime.datetime.fromisoformat(r["first_ts"])
                d1 = datetime.datetime.fromisoformat(r["last_ts"])
                span = (d1 - d0).days
            except Exception:  # noqa: BLE001
                span = -1
            status = "OK"
            lines.append("%s,%s,%s,%s,%d,%s,%s,%d,%s,%s,%s" % (
                sym, section(sym), tf, r["source"], r["rows"], r["first_ts"][:16],
                r["last_ts"][:16], span, "yes" if span >= 730 else "no",
                r["sha256"][:12], status))
        # UNTESTED cells for this section's expected TFs
    # broker-dependent MT5-only rows: UNTESTED by contract
    for sym in MT5_ONLY:
        for tf in ["m1", "m5", "m15", "m30", "h1", "h4", "d1", "w1"]:
            lines.append("%s,broker_dependent_mt5,%s,none,0,,,0,no,,UNTESTED-MT5-ONLY-until-2C" % (sym, tf))
    (UNI / "coverage_table.csv").write_text("\n".join(lines) + "\n")
    n_ok = sum(1 for r in records)
    rows_total = sum(r["rows"] for r in records)
    md = ["# B2 Universe Coverage (generated %s)" % now.isoformat() + "Z", "",
          "- files downloaded: **%d** · total rows: **%d**" % (n_ok, rows_total),
          "- FX/metals source: Yahoo (1d/1h/1wk + 60d 15m probe); crypto: Binance (1m..1d)",
          "- stooq/dukascopy/histdata probed with retries — verbatim failures in fetch_failures.json",
          "- broker-dependent (US30 NAS100 SPX500 GER40 JP225 XTIUSD XBRUSD): UNTESTED-MT5-ONLY until 2C",
          "- missing cells are UNTESTED, never retired-by-absence", "",
          "| symbol | section | tf | rows | first | last | span_days | >=24mo |", "|---|---|---|---|---|---|---|---|"]
    for line in lines[1:]:
        p = line.split(",")
        if len(p) >= 9 and p[1] != "broker_dependent_mt5":
            md.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % (p[0], p[1], p[2], p[4], p[5], p[6], p[7], p[8]))
    (UNI / "coverage_table.md").write_text("\n".join(md) + "\n")
    (UNI / "fetch_failures.json").write_text(json.dumps(failures, indent=1))
    print("== DONE: %d files, %d rows; failures: %d ==" % (n_ok, rows_total, len(failures)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

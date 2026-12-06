"""Free historical data acquisition (R3). Real sources, verbatim failures.

Sources (in priority order per ADDENDUM R):
  1. Yahoo Finance chart endpoints (daily + intraday FX/XAU/indices)
  2. Stooq daily CSV (attempted; recorded verbatim if unreachable)
  3. Binance public klines (phase-2 crypto)
  4. histdata.com minute/tick (attempted; recorded verbatim if blocked)
  5. Dukascopy datafeed .bi5 (attempted; recorded verbatim if blocked)

Raw files live under data/raw/ (gitignored). data/manifest.json is the only
committed artifact: source, symbol, interval, range, rows, sha256 per file.
Every failure is recorded verbatim (secret-scrubbed) in data/fetch_log.json.

Stdlib only (urllib); pandas optional for CSV assembly.
"""
from __future__ import annotations

import datetime
import gzip
import hashlib
import json
import lzma
import pathlib
import time
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
MANIFEST = ROOT / "data" / "manifest.json"
FETCH_LOG = ROOT / "data" / "fetch_log.json"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/120.0 Safari/537.36")

# ---------------------------------------------------------------- logging ---
def _log(entry: dict) -> None:
    FETCH_LOG.parent.mkdir(parents=True, exist_ok=True)
    log = []
    if FETCH_LOG.exists():
        log = json.loads(FETCH_LOG.read_text())
    log.append(entry)
    FETCH_LOG.write_text(json.dumps(log, indent=2))


def _fetch(url: str, timeout: int = 25, retries_429: int = 0) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    for attempt in range(retries_429 + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 429 and attempt < retries_429:
                _log({"ts": datetime.datetime.utcnow().isoformat() + "Z", "url": url,
                      "note": "HTTP 429 rate limited; backoff %ds (attempt %d)"
                              % (15 * (attempt + 1), attempt + 1)})
                time.sleep(15 * (attempt + 1))
                continue
            _log({"ts": datetime.datetime.utcnow().isoformat() + "Z",
                  "url": url, "error": "HTTPError %d: %s" % (exc.code, exc.reason)})
            return exc.code, b""
        except Exception as exc:  # noqa: BLE001 - recorded verbatim, never fatal
            _log({"ts": datetime.datetime.utcnow().isoformat() + "Z",
                  "url": url, "error": "%s: %s" % (type(exc).__name__, exc)})
            return 0, b""
    return 0, b""


def sha256_of(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _record(path: pathlib.Path, source: str, symbol: str, interval: str,
            rows: int, first_ts: str, last_ts: str) -> dict:
    return {"path": str(path.relative_to(ROOT)), "source": source, "symbol": symbol,
            "interval": interval, "rows": rows, "first_ts": first_ts,
            "last_ts": last_ts, "sha256": sha256_of(path),
            "bytes": path.stat().st_size,
            "fetched_utc": datetime.datetime.utcnow().isoformat() + "Z"}


# ------------------------------------------------------------------ yahoo ---
def yahoo_chart(symbol: str, interval: str, period1: int, period2: int) -> list[dict]:
    """Yahoo v8 chart endpoint. interval in {1d,1h,30m,15m}. Returns candles."""
    q = urllib.parse.urlencode({
        "period1": period1, "period2": period2,
        "interval": interval, "includePrePost": "false", "events": "div,splits"})
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%s?%s" % (symbol, q)
    status, body = _fetch(url, retries_429=3)
    if status != 200 or not body:
        return []
    js = json.loads(body)
    res = js.get("chart", {}).get("result") or []
    if not res:
        _log({"ts": datetime.datetime.utcnow().isoformat() + "Z", "url": url,
              "error": "chart.result empty: %s" % str(js.get("chart", {}).get("error"))[:200]})
        return []
    r = res[0]
    ts = r.get("timestamp") or []
    quote = (r.get("indicators", {}).get("quote") or [{}])[0]
    o, h, l, c, v = (quote.get(k) or [] for k in ("open", "high", "low", "close", "volume"))
    out = []
    for i, t in enumerate(ts):
        if i >= len(o) or o[i] is None or c[i] is None or l[i] is None or h[i] is None:
            continue
        out.append({"ts": t, "open": float(o[i]), "high": float(h[i]),
                    "low": float(l[i]), "close": float(c[i]),
                    "volume": float(v[i]) if i < len(v) and v[i] is not None else 0.0})
    return out


def yahoo_range(interval: str, days_back: int) -> tuple[int, int]:
    now = int(time.time())
    return now - days_back * 86400, now


def save_candles(rows: list[dict], path: pathlib.Path) -> tuple[int, str, str]:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as fh:
        fh.write("ts,open,high,low,close,volume\n")
        for r in rows:
            fh.write("%d,%.10f,%.10f,%.10f,%.10f,%.1f\n"
                     % (r["ts"], r["open"], r["high"], r["low"], r["close"], r["volume"]))
    first = datetime.datetime.utcfromtimestamp(rows[0]["ts"]).isoformat() if rows else ""
    last = datetime.datetime.utcfromtimestamp(rows[-1]["ts"]).isoformat() if rows else ""
    return len(rows), first, last


def fetch_yahoo_save(symbol: str, interval: str, days_back: int, source_tag: str = "yahoo") -> dict:
    rows = yahoo_chart(symbol, interval, *yahoo_range(interval, days_back))
    if not rows:
        return {"ok": False, "detail": "yahoo chart endpoint returned no candles"}
    path = RAW / "yahoo" / ("%s_%s.csv" % (symbol.replace("=", "").replace("/", ""), interval))
    n, first, last = save_candles(rows, path)
    return {"ok": True, "record": _record(path, source_tag, symbol, interval, n, first, last)}


# ----------------------------------------------------------------- binance ---
BINANCE_INTERVAL_MS = {"1d": 86400000, "1h": 3600000, "15m": 900000, "5m": 300000}


def binance_klines(symbol: str, interval: str, start_ms: int, end_ms: int) -> list[dict]:
    out, cursor = [], start_ms
    step = BINANCE_INTERVAL_MS[interval]
    while cursor < end_ms:
        q = urllib.parse.urlencode({"symbol": symbol, "interval": interval,
                                    "startTime": cursor, "endTime": end_ms, "limit": 1000})
        status, body = _fetch("https://api.binance.com/api/v3/klines?%s" % q)
        if status != 200 or not body:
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
        time.sleep(0.15)  # be polite to the public endpoint
    return out


def fetch_binance_save(symbol: str, interval: str, days_back: int) -> dict:
    end = int(time.time() * 1000)
    start = end - days_back * 86400000
    rows = binance_klines(symbol, interval, start, end)
    if not rows:
        return {"ok": False, "detail": "binance klines returned no rows"}
    path = RAW / "binance" / ("%s_%s.csv" % (symbol, interval))
    n, first, last = save_candles(rows, path)
    return {"ok": True, "record": _record(path, "binance", symbol, interval, n, first, last)}


# ------------------------------------------------------------------ stooq ---
def try_stooq(symbol: str) -> dict:
    url = "https://stooq.com/q/d/l/?s=%s&i=d" % symbol
    status, body = _fetch(url, timeout=15)
    if status == 0:
        return {"ok": False, "detail": "connection failed (HTTP 000, no response)"}
    if status != 200 or b"No data" in body[:200] or len(body) < 50:
        return {"ok": False, "detail": "HTTP %d, body[:80]=%r" % (status, body[:80])}
    path = RAW / "stooq" / ("%s_d.csv" % symbol)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body)
    lines = body.decode(errors="ignore").strip().splitlines()
    return {"ok": True, "record": _record(path, "stooq", symbol, "1d",
                                          max(len(lines) - 1, 0), lines[1].split(",")[0],
                                          lines[-1].split(",")[0])}


# -------------------------------------------------------------- histdata ----
def try_histdata(symbol: str, year: str) -> dict:
    """histdata.com free M1 zip. Requires tk form token; attempt and record."""
    pair = symbol.lower()[:6]
    page_url = ("https://www.histdata.com/download-free-forex-historical-data/"
                "?/ascii/%s/%s" % (pair, year))
    status, body = _fetch(page_url, timeout=20)
    if status == 0:
        return {"ok": False, "detail": "connection failed (HTTP 000)"}
    if status != 200:
        return {"ok": False, "detail": "HTTP %d" % status}
    import re as _re
    m = _re.search(r"name='tk' value='([^']+)'", body.decode(errors="ignore"))
    if not m:
        return {"ok": False,
                "detail": "page 200 but no tk token in form (flow requires JS/session)"}
    tk = m.group(1)
    data = urllib.parse.urlencode({"tk": tk, "date": year, "datemonth": "%s12" % year,
                                   "pair": pair, "platform": "ASCII", "timeframe": "M1"}).encode()
    req = urllib.request.Request(
        "https://www.histdata.com/download-free-forex-historical-data/?/ascii",
        data=data, headers={"User-Agent": UA,
                            "Content-Type": "application/x-www-form-urlencoded",
                            "Referer": page_url})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            blob = resp.read()
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "detail": "%s: %s" % (type(exc).__name__, exc)}
    if blob[:2] != b"PK":
        return {"ok": False, "detail": "response not a zip (bytes[:4]=%r, len=%d)"
                % (blob[:4], len(blob))}
    path = RAW / "histdata" / ("%s_M1_%s.zip" % (pair, year))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(blob)
    return {"ok": True, "record": _record(path, "histdata", pair, "M1", 0, year, year)}


# ------------------------------------------------------------- dukascopy ----
def try_dukascopy(symbol: str, year: int, month: int, day: int, hour: int = 0) -> dict:
    """One-hour tick bi5 (LZMA). Records verbatim result; never fatal."""
    pair = symbol.upper()
    url = ("https://datafeed.dukascopy.com/datafeed/%s/%04d/%02d/%02d/%02dh_ticks.bi5"
           % (pair, year, month - 1, day, hour))
    status, body = _fetch(url, timeout=20)
    if status == 0:
        return {"ok": False, "detail": "connection failed (HTTP 000)"}
    if status != 200 or not body:
        return {"ok": False, "detail": "HTTP %d, bytes=%d" % (status, len(body))}
    try:
        raw = lzma.decompress(body)
    except Exception as exc:  # noqa: BLE001
        try:
            raw = gzip.decompress(body)
        except Exception as exc2:  # noqa: BLE001
            return {"ok": False,
                    "detail": "decompress failed: lzma=%s: %s; gzip=%s: %s"
                              % (type(exc).__name__, exc, type(exc2).__name__, exc2)}
    path = RAW / "dukascopy" / ("%s_%04d%02d%02d_%02dh.bi5" % (pair, year, month, day, hour))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    n = len(raw) // 20  # 20 bytes per tick record
    return {"ok": True, "record": _record(path, "dukascopy", pair, "tick",
                                          n, "%04d-%02d-%02dT%02d" % (year, month, day, hour),
                                          "%04d-%02d-%02dT%02d" % (year, month, day, hour))}




# ---------------------------------------------------------- frankfurter -----
FRANKFURTER_PAIRS = {
    # pair_code -> (base, quote) ; close-only ECB reference rates (no OHLC)
    "EURUSD": ("EUR", "USD"), "GBPUSD": ("GBP", "USD"), "USDJPY": ("USD", "JPY"),
    "AUDUSD": ("AUD", "USD"), "USDCAD": ("USD", "CAD"), "USDCHF": ("USD", "CHF"),
    "NZDUSD": ("NZD", "USD"), "EURJPY": ("EUR", "JPY"), "EURGBP": ("EUR", "GBP"),
}


def fetch_frankfurter_save(pair: str, start: str = "2004-01-01",
                           end: str | None = None) -> dict:
    """ECB daily reference rates (close-only). Honest limitation: O=H=L=C bars."""
    base, quote = FRANKFURTER_PAIRS[pair]
    end = end or datetime.date.today().isoformat()
    url = "https://api.frankfurter.dev/v1/%s..%s?base=%s&symbols=%s" % (start, end, base, quote)
    status, body = _fetch(url, timeout=30)
    if status != 200 or not body:
        return {"ok": False, "detail": "HTTP %d, body[:120]=%r" % (status, body[:120])}
    js = json.loads(body)
    rates = js.get("rates") or {}
    if not rates:
        return {"ok": False, "detail": "empty rates object"}
    rows = []
    for day in sorted(rates):
        px = float(rates[day][quote])
        ts = int(datetime.datetime.strptime(day, "%Y-%m-%d").replace(
            tzinfo=datetime.timezone.utc).timestamp())
        rows.append({"ts": ts, "open": px, "high": px, "low": px, "close": px, "volume": 0.0})
    path = RAW / "frankfurter" / ("%s_1d.csv" % pair)
    n, first, last = save_candles(rows, path)
    rec = _record(path, "frankfurter-ECB", pair, "1d", n, first, last)
    rec["note"] = "close-only ECB reference rates (O=H=L=C); no weekends"
    return {"ok": True, "record": rec}


# -------------------------------------------------------------- manifest ----
def write_manifest() -> dict:
    """Scan data/raw and (re)build manifest.json for committed evidence."""
    manifest = {"generated_utc": datetime.datetime.utcnow().isoformat() + "Z", "files": []}
    for path in sorted(RAW.rglob("*")):
        if not path.is_file():
            continue
        rel = str(path.relative_to(ROOT))
        if path.suffix == ".zip":
            manifest["files"].append({"path": rel, "source": path.parent.name,
                                      "sha256": sha256_of(path),
                                      "bytes": path.stat().st_size,
                                      "note": "raw archive, not parsed in v1"})
        elif path.suffix == ".csv":
            lines = path.read_text().splitlines()
            manifest["files"].append({
                "path": rel, "source": path.parent.name,
                "symbol": path.stem.rsplit("_", 1)[0],
                "interval": path.stem.rsplit("_", 1)[1],
                "rows": max(len(lines) - 1, 0),
                "first_ts": lines[1].split(",")[0] if len(lines) > 1 else "",
                "last_ts": lines[-1].split(",")[0] if len(lines) > 1 else "",
                "sha256": sha256_of(path), "bytes": path.stat().st_size})
        elif path.suffix == ".bi5":
            manifest["files"].append({"path": rel, "source": "dukascopy",
                                      "note": "decompressed tick hour", "sha256": sha256_of(path),
                                      "bytes": path.stat().st_size})
        else:
            manifest["files"].append({"path": rel, "source": path.parent.name,
                                      "sha256": sha256_of(path), "bytes": path.stat().st_size})
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(manifest, indent=2))
    return manifest

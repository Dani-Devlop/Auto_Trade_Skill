#!/usr/bin/env python3
"""PHASE 2P Z2 — HISTORICAL BACKFILL (pre-forward_start bars into data/historical/).

SEPARATE namespace from data/forward/ (no touching forward stores). Sources:
  - Binance klines API (paginated, 1000/req): crypto T1+T2+PEPE  m5/m15/h1
  - Yahoo chart API: GC=F(XAUUSD) SI=F(XAGUSD) CHFJPY=X EURUSD=X  15m/1h/1d
All bars strictly ts < forward_start (2026-12-12T16:53:54Z). Bounded request
budget, checkpoint per symbol/tf (resume-safe: completed targets skipped),
polite rate limiting (inter-call sleep, Retry-After honored, backoff x2 cap
15min), gaps logged verbatim into backfill_log.jsonl. Output: csv.gz stores
(columns ts,o,h,l,c,v — same contract as forward stores) + manifest.json
(sha256 per file) + coverage.csv.

NEVER fabricates bars: failed fetches are logged and left as gaps.
"""
from __future__ import annotations
import argparse, gzip, hashlib, json, pathlib, sys, time
import urllib.error, urllib.request

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST = ROOT / "data" / "historical"
FWD_START = 1797094434  # 2026-12-12T16:53:54Z
DAY = 86400
UA = "Mozilla/5.0 (ats-v25-histbackfill; research)"

CRYPTO = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "ADAUSDT",
          "DOGEUSDT", "LINKUSDT", "AVAXUSDT", "DOTUSDT",
          "LTCUSDT", "BCHUSDT", "TRXUSDT", "TONUSDT", "NEARUSDT", "APTUSDT",
          "SUIUSDT", "PEPEUSDT"]  # T1+T2 + forward-admitted T3 (PEPE), disclosed
YAHOO = {"GC=F": "XAUUSD", "SI=F": "XAGUSD", "CHFJPY=X": "CHFJPY", "EURUSD=X": "EURUSD"}

# per-tf historical depth (days back from forward_start) — bounded budget
PLAN = {
    "binance": {"m5": 195, "m15": 715, "h1": 715},   # days
    "yahoo":  {"15m": 58, "1h": 700, "1d": 1100},
}
BN_TF_SEC = {"m5": 300, "m15": 900, "h1": 3600}
BN_API_TF = {"m5": "5m", "m15": "15m", "h1": "1h"}  # Binance API interval names (fix: m5->5m)
YH_TF_SEC = {"15m": 900, "1h": 3600, "1d": 86400}

log_lines = []


def log(msg):
    line = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) + " " + msg
    print(line, flush=True)
    log_lines.append(line)


def http_json(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    backoff = 15
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (429, 418):
                ra = e.headers.get("Retry-After")
                wait = int(ra) if ra and ra.isdigit() else backoff
                log("RATE-LIMIT %s url=%s Retry-After=%s (attempt %d)" % (e.code, url.split("?")[0], ra, attempt + 1))
                time.sleep(min(wait, 900))
                backoff = min(backoff * 2, 900)
                continue
            log("HTTP %s url=%s (verbatim)" % (e.code, url.split("?")[0]))
            return None
        except Exception as e:  # noqa: BLE001
            log("FETCH FAIL %s: %s (attempt %d)" % (type(e).__name__, e, attempt + 1))
            time.sleep(min(backoff, 60))
            backoff = min(backoff * 2, 900)
    return None


def fetch_binance(sym, tf, days, budget):
    """Return rows [[ts,o,h,l,c,v]] strictly < FWD_START, or None on hard fail."""
    step_ms = BN_TF_SEC[tf] * 1000
    end_ms = FWD_START * 1000 - 1
    start_ms = (FWD_START - days * DAY) * 1000
    rows, cursor, reqs, gaps = [], start_ms, 0, []
    while cursor < end_ms:
        if reqs >= budget:
            log("BUDGET-STOP %s %s after %d reqs (disclosed)" % (sym, tf, reqs))
            break
        url = ("https://api.binance.com/api/v3/klines?symbol=%s&interval=%s"
               "&startTime=%d&endTime=%d&limit=1000" % (sym, BN_API_TF[tf], cursor, end_ms))
        data = http_json(url)
        reqs += 1
        time.sleep(0.12)
        if not isinstance(data, list) or not data:
            gaps.append(cursor)
            log("EMPTY/FAIL klines %s %s cursor=%d (gap logged)" % (sym, tf, cursor))
            cursor += 1000 * step_ms
            continue
        last_open = cursor
        for k in data:
            ts = int(k[0] // 1000)
            if ts >= FWD_START:
                continue
            rows.append([ts, float(k[1]), float(k[2]), float(k[3]), float(k[4]), float(k[5])])
            last_open = ts
        cursor = int(data[-1][0]) + step_ms
    rows.sort(key=lambda r: r[0])
    ded = []
    seen = set()
    for r in rows:
        if r[0] not in seen:
            seen.add(r[0]); ded.append(r)
    return ded, reqs, gaps


def fetch_yahoo(sym, tf, days):
    """Yahoo chart rows strictly < FWD_START; chunked range calls (Yahoo caps
    per-request range: 15m ~14d chunks, 1h/1d ~200d chunks; gaps logged)."""
    p2 = FWD_START - 60
    p1 = FWD_START - days * DAY
    chunk = 14 * DAY if tf == "15m" else 200 * DAY
    rows, reqs, gaps = [], 0, []
    cur = p1
    while cur < p2:
        nxt = min(cur + chunk, p2)
        url = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(sym)
               + "?interval=" + tf
               + "&period1=%d&period2=%d&includePrePost=false" % (cur, nxt))
        data = http_json(url)
        reqs += 1
        time.sleep(0.3)
        res = (data or {}).get("chart", {}).get("result") or []
        if not res:
            gaps.append(cur)
            log("YAHOO chunk fail %s %s cur=%d err=%s (gap logged)"
                % (sym, tf, cur, ((data or {}).get("chart") or {}).get("error")))
        else:
            r0 = res[0]
            ts = r0.get("timestamp") or []
            q = ((r0.get("indicators") or {}).get("quote") or [{}])[0]
            o, h, l, c, v = q.get("open") or [], q.get("high") or [], q.get("low") or [], q.get("close") or [], q.get("volume") or []
            for i, t in enumerate(ts):
                if t >= FWD_START or i >= len(o):
                    continue
                vals = (o[i], h[i], l[i], c[i], v[i] or 0)
                if any(x is None for x in vals) or c[i] is None:
                    continue
                rows.append([t, float(o[i]), float(h[i]), float(l[i]), float(c[i]), float(v[i] or 0)])
        cur = nxt
    rows.sort(key=lambda r: r[0])
    ded, seen = [], set()
    for r in rows:
        if r[0] not in seen:
            seen.add(r[0]); ded.append(r)
    return ded, reqs, gaps


def save_store(name, rows):
    out = HIST / (name + ".csv.gz")
    with gzip.open(out, "wt") as fh:
        fh.write("ts,o,h,l,c,v\n")
        for r in rows:
            fh.write("%d,%s,%s,%s,%s,%s\n" % (r[0], repr(r[1]), repr(r[2]), repr(r[3]), repr(r[4]), repr(r[5])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-requests", type=int, default=2600)
    args = ap.parse_args()
    HIST.mkdir(parents=True, exist_ok=True)
    ckpt_p = HIST / "checkpoint.json"
    ckpt = json.loads(ckpt_p.read_text()) if ckpt_p.exists() else {"done": {}}
    manifest = json.loads((HIST / "manifest.json").read_text()) if (HIST / "manifest.json").exists() else {"files": {}, "log": []}
    budget_left = args.max_requests
    coverage = []

    targets = []
    for sym in CRYPTO:
        for tf, days in PLAN["binance"].items():
            targets.append(("binance", sym, tf, days, "%s_%s" % (sym, tf)))
    for ys, es in YAHOO.items():
        for tf, days in PLAN["yahoo"].items():
            targets.append(("yahoo", ys, tf, days, "%s_%s" % (es, tf)))

    for src, sym, tf, days, name in targets:
        if ckpt["done"].get(name):
            log("SKIP done %s (resume)" % name)
            continue
        if budget_left <= 0:
            log("GLOBAL BUDGET exhausted — stopping (resume-safe)")
            break
        t0 = time.time()
        if src == "binance":
            rows, reqs, gaps = fetch_binance(sym, tf, days, budget_left)
        else:
            rows, reqs, gaps = fetch_yahoo(sym, tf, days)
        budget_left -= reqs
        if rows is None:
            log("HARD-FAIL %s (no store written; gap disclosed)" % name)
            manifest["log"].append("%s %s %s HARD-FAIL reqs=%d" % (src, sym, tf, reqs))
            ckpt["done"][name] = {"status": "fail", "reqs": reqs}
            ckpt_p.write_text(json.dumps(ckpt, indent=1))
            continue
        n_reqs = reqs
        if rows:
            out = save_store(name, rows)
            sha = hashlib.sha256(out.read_bytes()).hexdigest()
            manifest["files"][name] = {
                "source": src, "symbol": sym, "tf": tf, "rows": len(rows),
                "first_ts": rows[0][0], "last_ts": rows[-1][0],
                "last_ts_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(rows[-1][0])),
                "sha256": sha, "bytes": out.stat().st_size,
                "requests": n_reqs, "gap_cursors": gaps[:20],
                "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
            coverage.append((name, src, len(rows), rows[0][0], rows[-1][0], n_reqs, len(gaps)))
            log("OK %s rows=%d span=%dd reqs=%d gaps=%d %.1fs"
                % (name, len(rows), (rows[-1][0] - rows[0][0]) / DAY, n_reqs, len(gaps), time.time() - t0))
        else:
            log("OK %s rows=0 (empty — disclosed)" % name)
            manifest["files"][name] = {"source": src, "symbol": sym, "tf": tf, "rows": 0,
                                       "requests": n_reqs, "gap_cursors": gaps[:20],
                                       "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        ckpt["done"][name] = {"status": "ok", "rows": len(rows), "reqs": n_reqs}
        ckpt_p.write_text(json.dumps(ckpt, indent=1))
        (HIST / "backfill_log.txt").write_text("\n".join(log_lines) + "\n")
        manifest["log"] = log_lines[-400:]
        (HIST / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")

    with open(HIST / "coverage.csv", "w") as fh:
        fh.write("name,source,rows,first_ts,last_ts,requests,gaps\n")
        for c in coverage:
            fh.write("%s,%s,%d,%d,%d,%d,%d\n" % c)
    (HIST / "backfill_log.txt").write_text("\n".join(log_lines) + "\n")
    (HIST / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n")
    log("BACKFILL COMPLETE: %d stores, budget_left=%d" % (len(coverage), budget_left))


if __name__ == "__main__":
    main()

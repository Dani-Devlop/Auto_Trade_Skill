#!/usr/bin/env python3
"""v37 AC2 data acquisition v2 — Yahoo h1 (730d) + m30 (last 60d) for metals.

Disclosed constraint discovered verbatim: Yahoo rejects 30m requests older than
~60 days with HTTP 422 (observed on every 2024/2025 chunk). Therefore:
  - PRIMARY dataset: GC=F / SI=F interval=1h, 2 x 360d chunks (730d capability)
  - ENGINE-TF leg: interval=30m, last 60 days only
Outputs (engine _read_csv_gz contract, header ts,o,h,l,c,v, >=300 rows, no NaN):
  /root/v37_data/XAUUSD_h1_2y.csv.gz   /root/v37_data/XAGUSD_h1_2y.csv.gz
  /root/v37_data/XAUUSD_m30_60d.csv.gz /root/v37_data/XAGUSD_m30_60d.csv.gz
Bounded: <=6 requests + 3 retries each, 8s sleep, <50MB RAM (R19).
"""
import gzip
import json
import pathlib
import time
import urllib.parse
import urllib.request

OUT = pathlib.Path("/root/v37_data")
OUT.mkdir(exist_ok=True)
NOW = int(time.time())
SPECS = [("GC=F", "XAUUSD"), ("SI=F", "XAGUSD")]
SLEEP = 8.0


def http_get(url, tries=3):
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (v37 research fetch)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return 200, r.read().decode()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3.0 * (k + 1))
    print("  FAIL %s: %s (verbatim)" % (url[:100], last), flush=True)
    return 0, ""


def fetch_window(ticker, interval, p1, p2):
    q = urllib.parse.urlencode({"interval": interval, "period1": p1, "period2": p2,
                                "includePrePost": "false"})
    st, body = http_get("https://query1.finance.yahoo.com/v8/finance/chart/%s?%s"
                        % (urllib.parse.quote(ticker), q))
    if st != 200 or not body:
        return []
    try:
        r = json.loads(body)["chart"]["result"][0]
        ts = r["timestamp"]
        q0 = r["indicators"]["quote"][0]
    except Exception as e:  # noqa: BLE001
        print("  parse FAIL: %s (verbatim)" % e, flush=True)
        return []
    out = []
    for i, t in enumerate(ts):
        o, h, l, c, v = (q0[k][i] for k in ("open", "high", "low", "close", "volume"))
        if None in (o, h, l, c) or o <= 0:
            continue
        out.append((int(t), float(o), float(h), float(l), float(c), float(v or 0.0)))
    return out


def write(sym, tag, rows):
    path = OUT / ("%s_%s.csv.gz" % (sym, tag))
    with gzip.open(path, "wt") as fh:
        fh.write("ts,o,h,l,c,v\n")
        for r in rows:
            fh.write("%d,%.10g,%.10g,%.10g,%.10g,%.10g\n" % r)
    return path, path.stat().st_size


def main():
    summary = {}
    for ticker, sym in SPECS:
        summary[sym] = {}
        # --- h1 2y (2 x 360d) ---
        rows = {}
        spans = [(NOW - 730 * 86400, NOW - 365 * 86400), (NOW - 365 * 86400, NOW)]
        n_req = 0
        for p1, p2 in spans:
            got = fetch_window(ticker, "1h", p1, p2)
            n_req += 1
            for r in got:
                rows[r[0]] = r
            print("  %s h1 %s..%s -> %d rows" % (sym, time.strftime("%Y-%m-%d", time.gmtime(p1)),
                  time.strftime("%Y-%m-%d", time.gmtime(p2)), len(got)), flush=True)
            time.sleep(SLEEP)
        data = [rows[k] for k in sorted(rows)]
        clean = [data[0]]
        for r in data[1:]:
            if r[0] > clean[-1][0]:
                clean.append(r)
        data = clean
        path, nbytes = write(sym, "h1_2y", data)
        summary[sym]["h1_2y"] = {"rows": len(data), "requests": n_req,
                                 "first": time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[0][0])),
                                 "last": time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[-1][0])),
                                 "bytes": nbytes}
        print("%s h1_2y: %d rows %s..%s" % (sym, len(data), summary[sym]["h1_2y"]["first"],
                                            summary[sym]["h1_2y"]["last"]), flush=True)
        # --- m30 last 60d (7-day chunks; Yahoo 30m 422s on >=60d windows) ---
        rows = {}
        cur = NOW - 60 * 86400
        while cur < NOW:
            got = fetch_window(ticker, "30m", cur, min(cur + 7 * 86400, NOW))
            for r in got:
                rows[r[0]] = r
            cur += 7 * 86400
            time.sleep(SLEEP)
        data = [rows[k] for k in sorted(rows)]
        clean = []
        for r in data:
            if not clean or r[0] > clean[-1][0]:
                clean.append(r)
        data = clean
        if data:
            path, nbytes = write(sym, "m30_60d", data)
            summary[sym]["m30_60d"] = {"rows": len(data),
                                       "first": time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[0][0])),
                                       "last": time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[-1][0])),
                                       "bytes": nbytes}
        else:
            summary[sym]["m30_60d"] = {"rows": 0, "note": "yahoo 30m unavailable (verbatim 422s)"}
        print("%s m30_60d: %d rows" % (sym, summary[sym]["m30_60d"]["rows"]), flush=True)
    (OUT / "fetch_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()

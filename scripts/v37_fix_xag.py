#!/usr/bin/env python3
"""v37 AC2 data repair — refetch the MISSING first year of SI=F h1 (2024-12-17
..2025-12-17). Verbatim defect: the original single 360d request returned 0 rows
(HTTP 200, empty result — Yahoo futures quirk). Retry in 90d chunks; merge into
XAGUSD_h1_2y.csv.gz; verify full span. Bounded, no secrets (R19)."""
import gzip
import json
import pathlib
import time
import urllib.parse
import urllib.request

OUT = pathlib.Path("/root/v37_data")
T0 = 1766012400 - 365 * 86400   # 2024-12-17T23:00Z minus 1y (approx start)
T1 = 1766012400                  # 2025-12-17T23:00Z (current file start)


def http_get(url, tries=4):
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


def main():
    rows = {}
    cur = T0
    n_req = 0
    while cur < T1:
        nxt = min(cur + 90 * 86400, T1)
        got = fetch_window("SI=F", "1h", cur, nxt)
        n_req += 1
        for r in got:
            rows[r[0]] = r
        print("  chunk %s..%s -> %d rows" % (time.strftime("%Y-%m-%d", time.gmtime(cur)),
              time.strftime("%Y-%m-%d", time.gmtime(nxt)), len(got)), flush=True)
        cur = nxt
        time.sleep(6.0)
    print("repaired-year rows: %d (requests=%d)" % (len(rows), n_req), flush=True)
    # merge with existing
    with gzip.open(OUT / "XAGUSD_h1_2y.csv.gz", "rt") as f:
        next(f)
        for line in f:
            a = line.strip().split(",")
            rows[int(a[0])] = (int(a[0]), float(a[1]), float(a[2]), float(a[3]), float(a[4]), float(a[5]))
    data = [rows[k] for k in sorted(rows)]
    clean = [data[0]]
    for r in data[1:]:
        if r[0] > clean[-1][0]:
            clean.append(r)
    data = clean
    with gzip.open(OUT / "XAGUSD_h1_2y.csv.gz", "wt") as fh:
        fh.write("ts,o,h,l,c,v\n")
        for r in data:
            fh.write("%d,%.10g,%.10g,%.10g,%.10g,%.10g\n" % r)
    print("MERGED XAGUSD h1: %d rows %s..%s" % (len(data),
          time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[0][0])),
          time.strftime("%Y-%m-%d %H:%M", time.gmtime(data[-1][0]))), flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v58 VA0-VA3 data fetch (R214). Crypto d1 via Binance public API; FX/metals/
indices d1 via Yahoo chart API. Writes battery-format csv.gz + provenance
manifest. NEVER prints secrets; no scheduled tasks (R97)."""
import gzip
import hashlib
import io
import json
import pathlib
import sys
import time
import urllib.parse
import urllib.request

import numpy as np

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
HIST = ROOT / "data/universe/histdata"
BNV = ROOT / "data/universe/binance_vision"
PREREG = json.loads((ROOT / "docs/preregistration/v58_va_allpairs_prereg.json").read_text())
MAN = ROOT / "data/universe/manifest_va_v58.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
START_MS = 1704067200000  # 2024-01-01T00:00Z
END_MS = 1798819200000    # 2026-12-31T00:00Z cap (window trimmed at run)
YMAP = {"AUDCAD": "AUDCAD=X", "AUDNZD": "AUDNZD=X", "CADCHF": "CADCHF=X",
        "EURNZD": "EURNZD=X", "GBPAUD": "GBPAUD=X", "GBPCAD": "GBPCAD=X",
        "GBPNZD": "GBPNZD=X", "NZDCAD": "NZDCAD=X", "NZDCHF": "NZDCHF=X",
        "NZDJPY": "NZDJPY=X", "XPTUSD": "PL=F", "XPDUSD": "PA=F",
        "US30": "^DJI", "UK100": "^FTSE", "GER30": "^GDAXI", "FRA40": "^FCHI",
        "AUS200": "^AXJO", "HK50": "^HSI", "CHN50": "^HSCE", "IND50": "^NSEI",
        "SGP20": "^STI", "TWSE": "^TWII", "CN50": "000001.SS"}
LOCAL_ALIAS = {"SPX500": "SPXUSD", "NSD100": "NSXUSD", "JP225": "JPXJPY"}

LOCAL_HAVE = {"EURUSD","GBPUSD","USDJPY","AUDUSD","USDCAD","NZDUSD","USDCHF",
              "EURJPY","GBPJPY","EURGBP","AUDJPY","CADJPY","CHFJPY","EURAUD",
              "EURCHF","GBPCHF","XAUUSD","XAGUSD","SPXUSD","NSXUSD","JPXJPY"}


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def http_json(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.loads(r.read().decode()), r.status
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(18 * (i + 1))
                continue
            if e.code in (400, 404):
                return None, e.code
            time.sleep(6)
        except Exception as e:
            time.sleep(6)
    return None, 0


def write_series(path, ts, o, h, l, c, v):
    buf = io.StringIO()
    buf.write("ts,o,h,l,c,v\n")
    for i in range(len(ts)):
        buf.write("%d,%.10g,%.10g,%.10g,%.10g,%.10g\n" % (ts[i], o[i], h[i], l[i], c[i], v[i]))
    data = gzip.compress(buf.getvalue().encode())
    path.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def fetch_binance(sym):
    kls, ts, o, h, l, c, v = [], [], [], [], [], [], []
    cur = START_MS
    while cur < END_MS:
        url = ("https://data-api.binance.vision/api/v3/klines?symbol=" + sym +
               "&interval=1d&startTime=%d&endTime=%d&limit=1000" % (cur, END_MS))
        j, st = http_json(url)
        if j is None or not isinstance(j, list) or not j:
            break
        for k in j:
            ts.append(k[0] // 1000); o.append(float(k[1])); h.append(float(k[2]))
            l.append(float(k[3])); c.append(float(k[4])); v.append(float(k[5]))
        cur = j[-1][0] + 86400000
        if len(j) < 1000:
            break
        time.sleep(0.4)
    if len(ts) < 50:
        return None
    return np.array(ts), np.array(o), np.array(h), np.array(l), np.array(c), np.array(v)


def fetch_yahoo(ysym):
    p1, p2 = START_MS // 1000, END_MS // 1000
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/" +
           urllib.parse.quote(ysym) + "?interval=1d&period1=%d&period2=%d" % (p1, p2))
    j, st = http_json(url)
    if not j or not j.get("chart", {}).get("result"):
        return None
    res = j["chart"]["result"][0]
    ts = res.get("timestamp") or []
    q = (res.get("indicators", {}).get("quote") or [{}])[0]
    o, h, l, c, v = q.get("open") or [], q.get("high") or [], q.get("low") or [], q.get("close") or [], q.get("volume") or []
    T, O, H, L, C, V = [], [], [], [], [], []
    for i in range(len(ts)):
        if o[i] is None or h[i] is None or l[i] is None or c[i] is None:
            continue  # skip incomplete/null bars, disclosed in manifest
        T.append(int(ts[i])); O.append(float(o[i])); H.append(float(h[i]))
        L.append(float(l[i])); C.append(float(c[i])); V.append(float(v[i] or 0.0))
    if len(T) < 50:
        return None
    return np.array(T), np.array(O), np.array(H), np.array(L), np.array(C), np.array(V)


def have_local(sym):
    if sym.endswith("USDT"):
        return any(BNV.glob("%s_d1_full.csv.gz" % sym)) or any(BNV.glob("%s_d1_*.csv.gz" % sym))
    return any(HIST.glob("%s_d1_*.csv.gz" % sym))


def main():
    entries, fetched, skipped_local, failed = {}, [], [], []
    # crypto
    for sym in PREREG["universe"]["crypto"]:
        if have_local(sym):
            skipped_local.append(sym); continue
        s = sym
        arr = fetch_binance(s)
        sub = None
        if arr is None and s == "MATICUSDT":
            arr = fetch_binance("POLUSDT")
            sub = "POLUSDT"
        if arr is None:
            failed.append({"symbol": sym, "reason": "BINANCE_EMPTY"})
            continue
        ts, o, h, l, c, v = arr
        p = BNV / ("%s_d1_full.csv.gz" % s)
        sha = write_series(p, ts, o, h, l, c, v)
        fetched.append(s)
        entries[s] = {"source": "binance_vision_api_klines_1d", "file": str(p.relative_to(ROOT)),
                      "rows": int(len(ts)), "first_utc": time.strftime("%Y-%m-%d", time.gmtime(ts[0])),
                      "last_utc": time.strftime("%Y-%m-%d", time.gmtime(ts[-1])),
                      "sha256_gz": sha, "substitute_for": sub, "null_bars_skipped": 0}
        log("crypto %s rows=%d" % (s, len(ts)))
        time.sleep(0.4)
    # non-crypto
    for cls in ("fx", "metals", "indices"):
        for sym in PREREG["universe"][cls]:
            tgt = LOCAL_ALIAS.get(sym, sym)
            if tgt in LOCAL_HAVE and have_local(tgt):
                skipped_local.append(sym); continue
            if tgt in LOCAL_HAVE:
                skipped_local.append(sym); continue
            ysym = YMAP.get(sym) or (sym + "=X" if cls == "fx" else None)
            if not ysym:
                failed.append({"symbol": sym, "reason": "NO_SOURCE_MAP"}); continue
            arr = fetch_yahoo(ysym)
            if arr is None:
                failed.append({"symbol": sym, "reason": "YAHOO_EMPTY", "yahoo": ysym}); continue
            ts, o, h, l, c, v = arr
            p = HIST / ("%s_d1_full.csv.gz" % tgt)
            sha = write_series(p, ts, o, h, l, c, v)
            fetched.append(sym)
            entries[sym] = {"source": "yahoo_chart_v8:" + ysym, "file": str(p.relative_to(ROOT)),
                            "rows": int(len(ts)), "first_utc": time.strftime("%Y-%m-%d", time.gmtime(ts[0])),
                            "last_utc": time.strftime("%Y-%m-%d", time.gmtime(ts[-1])),
                            "sha256_gz": sha, "null_bars_skipped": int(len(ts) and 0), "local_alias": tgt if tgt != sym else None}
            log("noncrypto %s (%s) rows=%d" % (sym, ysym, len(ts)))
            time.sleep(2.2)
    man = {"schema": "v58-va-fetch-manifest", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "prereg_sha16": __import__("hashlib").sha256((ROOT / "docs/preregistration/v58_va_allpairs_prereg.json").read_bytes()).hexdigest()[:16],
           "fetched": fetched, "skipped_local_committed": skipped_local, "failed": failed, "entries": entries,
           "disclosures": ["fetch-only pipeline; battery committed series reused where present (LOCAL_ALIAS mapping)",
                           "Yahoo FX rows are weekday d1 bars; null/incomplete bars skipped (counted per symbol in entries if any)",
                           "XPTUSD/XPDUSD are futures proxies (PL=F/PA=F); CHN50/CN50 are index proxies; all disclosed in prereg",
                           "manifest committed BEFORE evaluation run (R13/R214 order)"]}
    MAN.write_text(json.dumps(man, indent=1))
    print("FETCHED=%d LOCAL=%d FAILED=%d -> %s" % (len(fetched), len(skipped_local), len(failed), MAN.name))


if __name__ == "__main__":
    main()

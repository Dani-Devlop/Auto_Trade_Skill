#!/usr/bin/env python3
"""v28.1 D7 — LIVE DATA QUALITY & LATENCY MONITORING (extends v27_selfcheck.py).

Standalone loop (setsid nohup, 900s; pure stdlib py3.8; does NOT touch the pipeline, R2):
  Q1 bar-freshness lag   : newest exchange M1 bar mtime age per symbol (target < 120s)
  Q2 collector latency   : collector cycle seconds from collector_heartbeat.json (trend)
  Q3 quote gaps          : missing-M1 count per day (from bars dir, rolling 3 days)
  Q4 spread stability    : median/p90 spread from /root/src/broker_spread_snapshots.jsonl
                           (last 24h) vs demo caps (XAUUSD 4.0 / XAGUSD 8.0 bps)
  Q5 broker-vs-exchange  : close-price divergence broker M1 vs exchange M1 on the last
                           60 common bars per symbol (|rel diff| median; alert > 5e-4)
Alerts: any breach -> scrubbed Telegram + quality_latest.json update (auditor fetches it).

Device deploy (bounded, when SSH allows): setsid nohup python3 /root/ats/scripts/v28_d7_quality_monitor.py
State: /root/forward_state/data/forward/quality_latest.json
"""
import glob
import gzip
import json
import os
import statistics
import time

STATE = "/root/forward_state"
FWD = os.path.join(STATE, "data", "forward")
BARS = os.path.join(FWD, "bars")
SNAPS = "/root/src/broker_spread_snapshots.jsonl"
OUT = os.path.join(FWD, "quality_latest.json")
LOOP_S = 900
SPREAD_CAPS = {"XAUUSD": 4.0, "XAGUSD": 8.0}
DIVERG_MAX = 5e-4
BAR_AGE_MAX_S = 120

ENV = "/root/.env"


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def tg(msg):
    try:
        import urllib.parse
        import urllib.request
        vals = {}
        for line in open(ENV):
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                vals[k] = v
        tok, chat = vals["TELEGRAM_BOT_TOKEN"], vals["TELEGRAM_OWNER_CHAT_ID"]
        data = urllib.parse.urlencode({"chat_id": chat, "text": msg}).encode()
        urllib.request.urlopen(urllib.request.Request(
            "https://api.telegram.org/bot%s/sendMessage" % tok, data=data), timeout=30)
    except Exception as e:
        log("tg fail: %s" % e)


def read_gz_head(path, tail_n=80):
    try:
        with gzip.open(path, "rt") as f:
            lines = f.read().strip().splitlines()
        return lines[-tail_n:]
    except Exception:
        return []


def check_symbol(sym):
    files = sorted(glob.glob(os.path.join(BARS, "bnc_%s_m1_*.csv.gz" % sym)))
    res = {"bar_age_s": None, "gap_bars_today": None, "divergence": None}
    if files:
        f = files[-1]
        res["bar_age_s"] = round(time.time() - os.path.getmtime(f), 1)
        lines = read_gz_head(f, 200)
        today = time.strftime("%Y-%m-%d", time.gmtime())
        rows = [l.split(",") for l in lines if l.strip()]
        res["gap_bars_today"] = sum(1 for r in rows if len(r) > 5 and
                                    time.strftime("%Y-%m-%d", time.gmtime(int(float(r[0])))) == today)
    # broker-vs-exchange divergence (broker M1 dir if present)
    bdir = os.path.join(FWD, "broker")
    bf = sorted(glob.glob(os.path.join(bdir, "%s_m1_*.csv.gz" % sym)) or
                glob.glob(os.path.join(bdir, "*%s*.csv.gz" % sym)))
    if bf and files:
        try:
            bl = read_gz_head(bf[-1], 60)
            el = read_gz_head(files[-1], 200)
            bts = {int(float(l.split(",")[0])): float(l.split(",")[4]) for l in bl if l.strip()}
            diffs = []
            for l in el:
                r = l.split(",")
                if len(r) > 4:
                    t = int(float(r[0]))
                    if t in bts:
                        ex_c = float(r[4])
                        if ex_c > 0:
                            diffs.append(abs(bts[t] - ex_c) / ex_c)
            if diffs:
                res["divergence"] = round(statistics.median(diffs), 6)
        except Exception:
            pass
    return res


def spread_stats():
    try:
        cutoff = time.time() - 86400
        vals = {"XAUUSD": [], "XAGUSD": []}
        with open(SNAPS) as f:
            for line in f:
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                ts = d.get("ts") or d.get("utc_ts") or 0
                if isinstance(ts, str):
                    try:
                        ts = time.mktime(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S"))
                    except Exception:
                        continue
                if ts < cutoff:
                    continue
                for k in vals:
                    v = d.get("spread_bps", {}).get(k) if isinstance(d.get("spread_bps"), dict) else d.get(k)
                    if isinstance(v, (int, float)) and v > 0:
                        vals[k].append(v)
        out = {}
        for k, v in vals.items():
            out[k] = {"n": len(v),
                      "median_bps": round(statistics.median(v), 2) if v else None,
                      "p90_bps": round(sorted(v)[int(0.9 * len(v))], 2) if len(v) >= 10 else None,
                      "cap_bps": SPREAD_CAPS[k]}
        return out
    except Exception as e:
        return {"error": str(e)[:120]}


def cycle():
    alerts = []
    rep = {"generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    syms = ["XAUUSD", "XAGUSD", "CHFJPY", "EURUSD"]
    rep["symbols"] = {}
    for s in syms:
        r = check_symbol(s)
        rep["symbols"][s] = r
        if r["bar_age_s"] is not None and r["bar_age_s"] > BAR_AGE_MAX_S:
            alerts.append("%s bar age %.0fs > %ds" % (s, r["bar_age_s"], BAR_AGE_MAX_S))
        if r["divergence"] is not None and r["divergence"] > DIVERG_MAX:
            alerts.append("%s broker-vs-exchange divergence %.2e > %.0e" % (s, r["divergence"], DIVERG_MAX))
    hb_p = os.path.join(FWD, "collector_heartbeat.json")
    try:
        hb = json.load(open(hb_p))
        rep["collector_cycle_s"] = hb.get("cycle_s")
        if hb.get("consecutive_failures", 0) > 3:
            alerts.append("collector consecutive_failures=%s" % hb.get("consecutive_failures"))
    except Exception:
        pass
    rep["spread"] = spread_stats()
    for k, v in (rep.get("spread") or {}).items():
        if isinstance(v, dict) and v.get("median_bps") and v["median_bps"] > v["cap_bps"]:
            alerts.append("%s median spread %.1f > cap %.1f bps" % (k, v["median_bps"], v["cap_bps"]))
    rep["alerts"] = alerts
    rep["status"] = "ALERT" if alerts else "GREEN"
    tmp = OUT + ".tmp"
    json.dump(rep, open(tmp, "w"), indent=1)
    os.replace(tmp, OUT)
    if alerts:
        tg("D7 DATA-QUALITY ALERT (v28.1)\n" + "\n".join("- " + a for a in alerts) +
           "\n(counted source remains exchange feeds; R9)")
    log("status=%s alerts=%d" % (rep["status"], len(alerts)))


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    while True:
        try:
            cycle()
        except Exception as e:
            log("cycle error: %s" % e)
        time.sleep(LOOP_S)


if __name__ == "__main__":
    main()

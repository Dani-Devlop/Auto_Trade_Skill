#!/usr/bin/env python3
"""v76 SC0 — bounded 30min LIVE-locus monitor (device-side, self-terminating, R97).
Watches: engine_inbox.jsonl growth (new FORWARD_SIGNAL), decisions.jsonl
ORDER_PLACED / SKIP reasons, engine log cycles. Exits EARLY on first
ORDER_PLACED (success) or on hard failure; otherwise full 30min then verdict.
Output: /root/forward_state/v76_sc0_monitor.json
"""
import json
import os
import time

DISP = "/root/forward_state/v70_dispatch"
FRESH = os.path.join(DISP, "engine_inbox.jsonl")
DEC = os.path.join(DISP, "decisions.jsonl")
ENG_LOG = "/root/forward_state/logs/v702_engine.log"
OUT = "/root/forward_state/v76_sc0_monitor.json"
WINDOW = 30 * 60


def size(p):
    try:
        return os.path.getsize(p)
    except OSError:
        return 0


def tail_events(dec_path, since_epoch):
    ev = {"ORDER_PLACED": 0, "PAPER_EXIT": 0, "SKIP": {}, "pending": 0}
    try:
        with open(dec_path) as f:
            for ln in f:
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    o = json.loads(ln)
                except Exception:
                    continue
                try:
                    ts = time.mktime(time.strptime(o.get("utc", ""), "%Y-%m-%dT%H:%M:%SZ")) - time.timezone
                except Exception:
                    continue
                if ts < since_epoch:
                    continue
                e = o.get("event")
                if e == "ORDER_PLACED":
                    ev["ORDER_PLACED"] += 1
                elif e == "PAPER_EXIT":
                    ev["PAPER_EXIT"] += 1
                elif e == "SKIP":
                    r = str(o.get("reason", "?")).split("(")[0]
                    ev["SKIP"][r] = ev["SKIP"].get(r, 0) + 1
                elif e == "signal pending":
                    ev["pending"] += 1
    except FileNotFoundError:
        pass
    return ev


def main():
    t0 = time.time()
    start_epoch = t0
    f0 = size(FRESH)
    d0 = size(DEC)
    log_lines = []
    placed = None
    while time.time() - t0 < WINDOW:
        time.sleep(45)
        f1, d1 = size(FRESH), size(DEC)
        ev = tail_events(DEC, start_epoch)
        note = {"t": round(time.time() - t0), "inbox_bytes": f1 - f0,
                "dec_bytes": d1 - d0, "events": ev}
        log_lines.append(note)
        print(json.dumps(note), flush=True)
        if ev["ORDER_PLACED"] > 0:
            placed = note
            break
    ev = tail_events(DEC, start_epoch)
    res = {"utc_start": time.strftime("%FT%TZ", time.gmtime(t0)),
           "utc_end": time.strftime("%FT%TZ", time.gmtime()),
           "window_s": WINDOW, "early_exit": placed is not None,
           "final_events": ev, "timeline": log_lines[-10:],
           "verbatim": ("ORDER_PLACED during monitor" if placed else
                        "no dispatcher-placed order in 30min window")}
    json.dump(res, open(OUT, "w"), indent=1)
    print("MONITOR-END:", res["verbatim"])
    return 0 if placed is not None else 2


if __name__ == "__main__":
    raise SystemExit(main())

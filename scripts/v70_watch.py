#!/usr/bin/env python3
"""v70 MA2 — 16H LONG WATCH (owner word LONG-WATCH; bounded, self-terminating).

Runs the v70 dispatcher once per minute under supervision; flushes its TG queue
(per-fill / per-failure immediate); writes a 15-minute bucket checkpoint per
bucket; sends an hourly TG digest (4 buckets, batching disclosed); on deadline
writes the final bucket + final TG and exits. Crash-safe: all counters are
derived from decisions.jsonl on restart.

Usage:
  nohup python3 scripts/v70_watch.py --hours 16 >> /root/forward_state/logs/v70_watch.log 2>&1 &
Exit: 0 at deadline; never re-locks anything; no scheduled tasks (R97).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time
import urllib.parse
import urllib.request

CODE_ROOT = pathlib.Path("/root/ats")
FWD = pathlib.Path("/root/forward_state")
DISP = FWD / "v70_dispatch"
WATCH = FWD / "v70_watch"
DECISIONS = DISP / "decisions.jsonl"
TGQ = DISP / "tg_queue.jsonl"
BUCKETS = WATCH / "buckets"
BUCKET_S = 900
DIGEST_EVERY_BUCKETS = 4


def env_creds() -> tuple[str, str]:
    env = {}
    for line in (CODE_ROOT / ".env").read_text().splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env[k] = v
    return env.get("TELEGRAM_BOT_TOKEN", ""), env.get("TELEGRAM_OWNER_CHAT_ID", "")


def tg_send(text: str) -> str:
    tok, chat = env_creds()
    if not tok or not chat:
        return "NO_CREDS"
    data = urllib.parse.urlencode({
        "chat_id": chat, "text": text[:3800], "disable_web_page_preview": "true"
    }).encode()
    try:
        req = urllib.request.Request(
            "https://api.telegram.org/bot" + tok + "/sendMessage", data=data)
        with urllib.request.urlopen(req, timeout=15) as r:
            return "OK" if json.loads(r.read().decode()).get("ok") else "ERR_API"
    except Exception as e:
        return "ERR " + type(e).__name__


def flush_tg_queue() -> int:
    if not TGQ.exists():
        return 0
    lines = TGQ.read_text().splitlines()
    sent = 0
    keep = []
    for ln in lines:
        try:
            obj = json.loads(ln)
        except Exception:
            continue
        res = tg_send(obj.get("text", "")[:3800])
        if res == "OK":
            sent += 1
        else:
            obj["retry"] = obj.get("retry", 0) + 1
            if obj["retry"] <= 3:
                keep.append(json.dumps(obj, sort_keys=True))
    TGQ.write_text("\n".join(keep) + ("\n" if keep else ""))
    return sent


def count_since(path: pathlib.Path, since_iso_day: str) -> dict:
    out = {"order_placed": 0, "skips": {}, "pending": 0, "exits": 0, "fatal": 0}
    if not path.exists():
        return out
    for ln in path.read_text(errors="replace").splitlines():
        try:
            o = json.loads(ln)
        except Exception:
            continue
        u = o.get("utc", "")
        if not u.startswith(since_iso_day):
            continue
        ev = o.get("event", "")
        if ev == "ORDER_PLACED":
            out["order_placed"] += 1
        elif ev == "PAPER_EXIT":
            out["exits"] += 1
        elif ev == "signal pending":
            out["pending"] += 1
        elif ev == "FATAL_CYCLE":
            out["fatal"] += 1
        elif ev == "SKIP":
            r = o.get("reason", "?").split("(")[0]
            out["skips"][r] = out["skips"].get(r, 0) + 1
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=16.0)
    a = ap.parse_args()
    start = time.time()
    deadline = start + a.hours * 3600.0
    WATCH.mkdir(parents=True, exist_ok=True)
    BUCKETS.mkdir(parents=True, exist_ok=True)
    (WATCH / "watch_state.json").write_text(json.dumps({
        "start_utc": time.strftime("%FT%TZ", time.gmtime(start)),
        "deadline_epoch": deadline,
        "deadline_utc": time.strftime("%FT%TZ", time.gmtime(deadline)),
        "bucket_s": BUCKET_S, "digest_every": DIGEST_EVERY_BUCKETS}, indent=1))
    tg_send("v70 MA2 LONG-WATCH started %s UTC, deadline %s UTC (16h). "
            "Dispatcher active, demo-only 0.01, gates armed. LIVE rc=7 unchanged." %
            (time.strftime("%FT%TZ", time.gmtime(start)),
             time.strftime("%FT%TZ", time.gmtime(deadline))))
    bucket_idx = 0
    last_digest_bucket = 0
    while time.time() < deadline:
        t0 = time.time()
        # 1) dispatcher once (subprocess isolation)
        try:
            p = subprocess.run(
                [sys.executable, str(CODE_ROOT / "scripts" / "v70_dispatcher.py"), "--once"],
                capture_output=True, text=True, timeout=240)
            disp_rc = p.returncode
            disp_out = (p.stdout or "").strip()[-200:]
        except Exception as e:
            disp_rc, disp_out = -1, "%s: %s" % (type(e).__name__, e)
        # 2) TG queue flush (per-fill / per-failure)
        sent = flush_tg_queue()
        # 3) bucket checkpoints every BUCKET_S
        if t0 - start >= bucket_idx * BUCKET_S:
            day = time.strftime("%F", time.gmtime())
            counts = count_since(DECISIONS, day)
            b = {"bucket": bucket_idx, "utc": time.strftime("%FT%TZ", time.gmtime()),
                 "disp_rc": disp_rc, "tg_sent": sent, "counts_today": counts,
                 "verbatim": ("signal pending" if counts["order_placed"] == 0
                              and counts["exits"] == 0 else "bucket activity")}
            (BUCKETS / ("bucket_%04d.json" % bucket_idx)).write_text(
                json.dumps(b, indent=1, sort_keys=True))
            bucket_idx += 1
            if bucket_idx - last_digest_bucket >= DIGEST_EVERY_BUCKETS:
                last_digest_bucket = bucket_idx
                tg_send("v70 bucket digest #%d @%sZ: today orders=%d exits=%d "
                        "pending=%d fatal=%d skips=%s"
                        % (bucket_idx, time.strftime("%H:%M", time.gmtime()),
                           counts["order_placed"], counts["exits"], counts["pending"],
                           counts["fatal"], json.dumps(counts["skips"])[:220]))
        # sleep till next minute (align)
        time.sleep(max(60.0 - (time.time() - t0), 5.0))
    # final bucket + final TG
    day = time.strftime("%F", time.gmtime())
    counts = count_since(DECISIONS, day)
    (BUCKETS / ("bucket_%04d.json" % bucket_idx)).write_text(json.dumps({
        "bucket": bucket_idx, "utc": time.strftime("%FT%TZ", time.gmtime()),
        "final": True, "counts_today": counts}, indent=1, sort_keys=True))
    tg_send("v70 FINAL (watch self-terminated at deadline): today orders=%d "
            "exits=%d pending=%d fatal=%d skips=%s — 16h cycle complete; "
            "awaiting owner words." %
            (counts["order_placed"], counts["exits"], counts["pending"],
             counts["fatal"], json.dumps(counts["skips"])[:220]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

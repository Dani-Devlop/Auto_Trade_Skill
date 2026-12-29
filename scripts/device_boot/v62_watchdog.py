#!/usr/bin/env python3
"""v62 RB3 WATCHDOG — 15557 dark >5min => TG alert + bounded re-attach attempt.

R227/RB3 contract (fail-closed, DATA-ONLY):
  * every 60s: parse `ss -ltn` for :15557 and :15558 LISTEN (fresh subprocess,
    no long-lived state); also probe supervisord via `supervisorctl status`.
  * if 15557 has been dark for >300s continuously => ONE TG alert per episode
    (dedup; re-alert at most every 1800s while still dark) + AT MOST ONE
    `supervisorctl restart metatrader` per episode (the mt5-run.sh wrapper
    retries chart+template attach; supervisor restarts are the ONLY recovery
    action this watchdog may take).
  * supervisord unreachable => TG alert, no restart attempts (fail-closed:
    without a supervisor there is nothing safe to restart from inside).
  * NO order code of any kind (V8/rc=7 lineage); reads only: ss, supervisorctl,
    /root/.env (Telegram credentials, never printed/logged).
  * verdicts appended verbatim to
    /root/forward_state/data/forward/reports/v62_watchdog_log.jsonl
    (data/forward/reports/ is pusher-whitelisted => reaches origin).

Usage: python3 v62_watchdog.py [--every 60] [--once] [--down-limit 300]
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import subprocess
import time

LOG = pathlib.Path("/root/forward_state/data/forward/reports/v62_watchdog_log.jsonl")
ENV_PATH = "/root/.env"
RESTART_CAP_PER_EPISODE = 1
REALERT_S = 1800


def log_event(rec: dict) -> None:
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as fh:
            fh.write(json.dumps(rec, sort_keys=True, separators=(",", ":")) + "\n")
    except OSError:
        pass  # never crash the watchdog over logging


def load_env() -> dict:
    env = {}
    try:
        for line in open(ENV_PATH):
            k, _, v = line.strip().partition("=")
            if k and v and not k.startswith("#"):
                env[k] = v
    except OSError:
        pass
    return env


def tg_send(text: str, env: dict) -> bool:
    token = env.get("TELEGRAM_BOT_TOKEN", "")
    chat = env.get("TELEGRAM_OWNER_CHAT_ID", "")
    if not token or not chat:
        log_event({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "event": "TG_SKIP_NO_CREDS"})
        return False
    import urllib.parse
    import urllib.request
    data = urllib.parse.urlencode({"chat_id": chat, "text": text[:3500]}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(
                "https://api.telegram.org/bot%s/sendMessage" % token, data=data),
                timeout=15) as r:
            return b'"ok":true' in r.read(256)
    except Exception as exc:  # never raise from alerting
        log_event({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "event": "TG_FAIL", "err": type(exc).__name__})
        return False


def ports_listening() -> dict:
    out = {"15557": False, "15558": False}
    lines: list[str] = []
    try:
        p = subprocess.run(["ss", "-ltn"], capture_output=True, text=True, timeout=10)
        lines = p.stdout.splitlines()
    except FileNotFoundError:
        # v64 RA1 FIX: device (busybox/Alpine) has no iproute2 `ss`; fall back to
        # busybox `netstat -tln`. Without this the listener check always failed
        # (FileNotFoundError -> both ports "dark"), causing false dark episodes.
        try:
            p = subprocess.run(["netstat", "-tln"], capture_output=True, text=True,
                               timeout=10)
            lines = p.stdout.splitlines()
        except Exception as exc:
            out["error"] = type(exc).__name__
            return out
    except Exception as exc:
        out["error"] = type(exc).__name__
        return out
    for ln in lines:
        if ":15557 " in ln or ln.endswith(":15557"):
            out["15557"] = True
        if ":15558 " in ln or ln.endswith(":15558"):
            out["15558"] = True
    return out


def supervisor_ok() -> bool:
    try:
        p = subprocess.run(["supervisorctl", "status"], capture_output=True,
                           text=True, timeout=15)
        return p.returncode == 0 and "RUNNING" in p.stdout + p.stderr
    except Exception:
        return False


def restart_metatrader() -> str:
    try:
        p = subprocess.run(["supervisorctl", "restart", "metatrader"],
                           capture_output=True, text=True, timeout=120)
        return (p.stdout + p.stderr).strip()[:200]
    except Exception as exc:
        return "EXC %s" % type(exc).__name__


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--every", type=int, default=60)
    ap.add_argument("--down-limit", type=int, default=300)
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args()

    env = load_env()
    dark_since: float | None = None
    restarted_this_episode = 0
    last_alert = 0.0
    while True:
        now = time.time()
        ports = ports_listening()
        up = ports.get("15557", False)
        sup = supervisor_ok()
        if not sup:
            if now - last_alert > REALERT_S:
                tg_send("v62 WATCHDOG: supervisord UNREACHABLE on device — "
                        "15557 state %s; NO restart attempted (fail-closed). "
                        "Owner action required." % ports, env)
                last_alert = now
            dark_since = dark_since or now
        elif up:
            if dark_since is not None:
                log_event({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                           "event": "RECOVERED", "dark_s": round(now - dark_since, 1),
                           "ports": ports})
            dark_since = None
            restarted_this_episode = 0
        else:
            dark_since = dark_since or now
            down_for = now - dark_since
            if down_for > a.down_limit:
                if now - last_alert > REALERT_S:
                    tg_send("v62 WATCHDOG: 15557 DARK %.0fs (ports=%s) — "
                            "re-attach attempt %d/%d this episode "
                            "(supervisorctl restart metatrader)." %
                            (down_for, ports, min(restarted_this_episode + 1,
                                                  RESTART_CAP_PER_EPISODE),
                             RESTART_CAP_PER_EPISODE), env)
                    last_alert = now
                if restarted_this_episode < RESTART_CAP_PER_EPISODE:
                    out = restart_metatrader()
                    restarted_this_episode += 1
                    log_event({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                               "event": "REATTACH_ATTEMPT", "out": out,
                               "down_for_s": round(down_for, 1), "ports": ports})
        if a.once:
            return 0
        time.sleep(max(5, a.every))


if __name__ == "__main__":
    raise SystemExit(main())

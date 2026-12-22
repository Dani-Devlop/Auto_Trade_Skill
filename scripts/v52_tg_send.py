#!/usr/bin/env python3
"""PHASE 3P (v42) TG milestone sender (canonical path; scrubbed; R94).

Usage: python3 scripts/v52_tg_send.py "<message text>"
Reads TELEGRAM_BOT_TOKEN / TELEGRAM_OWNER_CHAT_ID from ROOT/.env,
/home/z/my-project/.env, /home/z/my-project/.tg.creds. Never prints secrets.
"""
from __future__ import annotations

import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_env():
    env = {}
    for ep in (ROOT / ".env", pathlib.Path("/home/z/my-project/.env"),
               pathlib.Path("/home/z/my-project/.tg.creds")):
        if not ep.exists():
            continue
        for line in ep.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, _, val = line.partition("=")
                env.setdefault(k.strip(), val.strip())
    return env


def main() -> int:
    text = sys.argv[1] if len(sys.argv) > 1 else ""
    if not text.strip():
        print("no message")
        return 1
    env = load_env()
    tok, chat = env.get("TELEGRAM_BOT_TOKEN"), env.get("TELEGRAM_OWNER_CHAT_ID")
    if not (tok and chat):
        print("tg SKIPPED (env keys missing)")
        return 1
    data = json.dumps({"chat_id": chat, "text": text,
                       "disable_web_page_preview": True}).encode("utf8")
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % tok,
                                 data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        ok = bool(json.load(r).get("ok"))
    print("tg sent:", ok)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""v68 Telegram reporter (device-side). Reads TELEGRAM_BOT_TOKEN and
TELEGRAM_OWNER_CHAT_ID from /root/.env (0600). Values are NEVER printed,
never logged, never committed. Usage: python3 v68_tg.py MESSAGE_TEXT"""
import json
import sys
import urllib.request
import urllib.parse

env = {}
for ln in open("/root/.env"):
    ln = ln.strip()
    if "=" in ln and not ln.startswith("#"):
        k, v = ln.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")

TOK = env.get("TELEGRAM_BOT_TOKEN", "")
CHAT = env.get("TELEGRAM_OWNER_CHAT_ID", "")
if not TOK or not CHAT:
    print("TG_SKIP: credentials missing in /root/.env (fail-closed, nothing sent)")
    sys.exit(1)

msg = sys.argv[1] if len(sys.argv) > 1 else "v68 empty message"
# PLAIN TEXT mode: parse_mode omitted — angle brackets in engineering notes
# (e.g. "<=120s") would make Telegram's HTML parser 400. Nothing is lost.
data = urllib.parse.urlencode({"chat_id": CHAT, "text": msg[:3800]}).encode()
req = urllib.request.Request(
    "https://api.telegram.org/bot%s/sendMessage" % TOK, data=data)
try:
    with urllib.request.urlopen(req, timeout=20) as r:
        out = json.loads(r.read().decode())
    print("TG_SENT ok=%s message_id=%s" % (out.get("ok"), out.get("result", {}).get("message_id")))
except Exception as e:  # noqa: BLE001
    print("TG_FAIL: %s" % type(e).__name__)
    sys.exit(2)

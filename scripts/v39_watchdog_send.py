#!/usr/bin/env python3
"""AG1 watchdog TG sender (reads the message file; routes via device reporter; no secrets)."""
import sys
sys.path.insert(0, "/home/z/my-project/scripts")
import v39_cli
body = open("/tmp/v39_watchdog_msg.txt").read()
cmd = ('. /root/.env 2>/dev/null; export TELEGRAM_BOT_TOKEN TELEGRAM_OWNER_CHAT_ID; '
       '/usr/bin/python3 -c "import sys; sys.path.insert(0, \'/root/ats\'); '
       'from alerts.reporter import send_telegram; '
       'import json; body=open(\'/root/v39_watchdog_msg.txt\').read(); '
       'r=send_telegram(body); print(json.dumps({\'ok\': r.get(\'ok\')}))"')
v39_cli.req("put", local="/tmp/v39_watchdog_msg.txt", remote="/root/v39_watchdog_msg.txt", timeout=60)
r = v39_cli.req("run", cmd=cmd, timeout=90)
print(r)

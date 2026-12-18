#!/usr/bin/env python3
"""v39.1 AF8 — CREDS RESTORE HELPER (sandbox-recycle-safe; NEVER prints secrets).

After a sandbox recycle the local .env / channel password are lost; /root/.env on
the device persists. This helper restores the local secrets file from the device
over the R19 one-channel daemon, chmods 600, and verifies usability WITHOUT
printing any value:
  1. pull /root/.env -> <local>/.env (0600)
  2. verify GH_TOKEN works via an authenticated API call (prints only ok/fail)
  3. verify TELEGRAM_* keys exist (no value printed)
Usage: python3 scripts/v39_creds_restore.py [--local /home/z/my-project/.env]
"""
import argparse
import json
import os
import pathlib
import stat
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
SOCK = "/home/z/my-project/scripts/.v31_channel.sock"


def channel_get(remote, local):
    import socket
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(120)
    s.connect(SOCK)
    s.sendall((json.dumps({"op": "get", "remote": remote, "local": local}) + "\n").encode())
    line = s.makefile("rb").readline()
    s.close()
    return json.loads(line.decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", default="/home/z/my-project/.env")
    a = ap.parse_args()
    local = pathlib.Path(a.local)
    r = channel_get("/root/.env", str(local))
    if r.get("rc") != 0:
        print("RESTORE FAIL (channel get):", r.get("err", "?")[:120])
        sys.exit(2)
    os.chmod(local, stat.S_IRUSR | stat.S_IWUSR)
    env = {}
    for line in local.read_text().splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    checks = {"gh_token_present": bool(env.get("GH_TOKEN")),
              "tg_bot_token_present": bool(env.get("TELEGRAM_BOT_TOKEN")),
              "tg_chat_present": bool(env.get("TELEGRAM_OWNER_CHAT_ID")),
              "mode_0600": oct(stat.S_IMODE(local.stat().st_mode)) == "0o600"}
    if env.get("GH_TOKEN"):
        import urllib.request
        try:
            req = urllib.request.Request("https://api.github.com/user")
            req.add_header("Authorization", "token %s" % env["GH_TOKEN"])
            with urllib.request.urlopen(req, timeout=30) as resp:
                checks["gh_token_valid"] = resp.status == 200
        except Exception:
            checks["gh_token_valid"] = False
    print(json.dumps(checks))
    ok = all(checks.values())
    print("RESTORE %s (secrets never printed)" % ("OK" if ok else "INCOMPLETE"))
    sys.exit(0 if ok else 3)


if __name__ == "__main__":
    main()

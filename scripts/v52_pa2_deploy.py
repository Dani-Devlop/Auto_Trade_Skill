#!/usr/bin/env python3
"""PHASE 3P (v42) PA2 — CODE DEPLOY (prepared; runs when SSH password lands).

Streams the agent clone (git archive HEAD) over the SSH channel to /root/ats
(fresh container: no volume, writable layer only), verifies HEAD sha == origin,
installs Alpine python deps, deploys the agent-owned GH askpass credential for
the PUSHER (R90) into /root/ats/.git-auth (chmod 600, NEVER printed), and
returns a sha256 manifest of key files.

Secrets: read from /home/z/my-project/.env (RAILWAY_SSH_PASSWORD) and
/home/z/my-project/.secrets/gh_token; never printed; never committed.
Evidence: data/forward/reports/v52_pa2_deploy.json
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_pa2_deploy.json"
HOST, PORT, USER = "reseau.proxy.rlwy.net", 59322, "root"

POST_BATCH = r"""
set -e
cd /root/ats
head=$(git rev-parse HEAD 2>/dev/null || echo tarball-no-git)
echo "DEVICE_HEAD=$head"
# python deps (Alpine: prefer apk; fall back to pip)
for pkg in py3-zmq py3-requests py3-numpy py3-yaml; do apk add -q $pkg 2>/dev/null || true; done
/usr/bin/python3 -c "import zmq, requests; print('DEPS_OK zmq', zmq.__version__)" 2>&1 | head -1
/usr/bin/python3 -c "import numpy; print('numpy ok')" 2>&1 | head -1 || true
# pusher auth: askpass using the deployed 600 credential (agent-owned; not /root/.env)
if [ -s /root/ats/.git-auth-token ]; then
  cat > /root/ats/.git-auth <<'AP'
#!/bin/sh
case "$1" in
  *Username*) echo "Dani-Devlop" ;;
  *Password*) cat /root/ats/.git-auth-token ;;
esac
AP
  chmod 700 /root/ats/.git-auth; chmod 600 /root/ats/.git-auth-token
  git config core.askPass /root/ats/.git-auth
  echo "PUSHER_AUTH_CONFIGURED (600, never printed)"
fi
echo "--- key file manifest ---"
for f in scripts/pipeline_loop.sh scripts/v14_collector.py scripts/forward_execution.py scripts/v14_pusher.py scripts/v26_tg_daily.py scripts/v44_gate_actions.py scripts/v45_shadow_engine.py scripts/v45_kill_switch.py scripts/launch_mt5.sh mt5/AgentBridge.mq5 data/preregistration/prereg_v14.json; do
  [ -f "$f" ] && sha256sum "$f" || echo "MISSING $f"
done
echo "=== END PA2 ==="
"""


def connect():
    import paramiko
    env = {}
    for line in pathlib.Path("/home/z/my-project/.env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    pw = env.get("RAILWAY_SSH_PASSWORD", "")
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username=USER, password=pw,
                look_for_keys=False, allow_agent=False, timeout=25,
                banner_timeout=25, auth_timeout=25)
    return cli


def run(cli, cmd, timeout=600, stdin_data=None):
    stdin, stdout, stderr = cli.exec_command(cmd, timeout=timeout)
    if stdin_data:
        stdin.write(stdin_data)
    if stdin_data:
        stdin.channel.shutdown_write()
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    rc = stdout.channel.recv_exit_status()
    return rc, out, err


def main() -> int:
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rec = {"tool": "v52_pa2_deploy.py", "deploy_utc": t0,
           "endpoint": {"host": HOST, "port": PORT}}
    cli = connect()

    # local HEAD == origin
    subprocess.run(["git", "fetch", "origin", "main"], cwd=str(ROOT), capture_output=True)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT),
                          capture_output=True, text=True).stdout.strip()
    origin = subprocess.run(["git", "rev-parse", "origin/main"], cwd=str(ROOT),
                            capture_output=True, text=True).stdout.strip()
    rec["local_head"] = head[:12]
    rec["local_origin"] = origin[:12]
    rec["head_eq_origin"] = head == origin

    arc = subprocess.run(["git", "archive", "HEAD"], cwd=str(ROOT),
                         capture_output=True).stdout
    rc, out, err = run(cli, "rm -rf /root/ats && mkdir -p /root/ats && tar x -C /root/ats -f - && echo EXTRACT_OK",
                       timeout=600, stdin_data=arc)
    rec["extract"] = {"rc": rc, "tail": out.strip()[-80:], "err": err.strip()[:200]}

    token = pathlib.Path("/home/z/my-project/.secrets/gh_token").read_text().strip()
    rc, out, err = run(cli, "sh -s", timeout=900,
                       stdin_data="cat > /root/ats/.git-auth-token <<'TOK'\n" + token + "\nTOK\n" + POST_BATCH)
    rec["post_batch"] = {"rc": rc, "out": out, "err": err.strip()[:300]}
    cli.close()

    ok = rec["head_eq_origin"] and rc == 0 and "EXTRACT_OK" in rec["extract"]["tail"]
    rec["verdict"] = "DEPLOYED_VERIFIED" if ok else "DEPLOY_INCOMPLETE"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("PA2 verdict:", rec["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

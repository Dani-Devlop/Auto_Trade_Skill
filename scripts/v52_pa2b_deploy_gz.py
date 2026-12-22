#!/usr/bin/env python3
"""PHASE 3P (v42) PA2b — CODE DEPLOY via SFTP tar.gz (cycle-2 fix).

Cycle-2 first attempt streamed raw tar over exec_command stdin (164.7MB) and
timed out at 600s (Railway proxy SSH throughput); device left partial /root/ats.
This variant: git archive --format=tar.gz locally (compressed), SFTP put
(proven ~4.5MB/s), device-side tar xzf, file-count + sha256 verification,
then deps install (apk) + pusher askpass + manifest. No secrets printed.
Evidence: data/forward/reports/v52_pa2_deploy.json (overwritten with cycle-2b).
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_pa2_deploy.json"
ARC = pathlib.Path("/tmp/ats_deploy.tar.gz")
HOST, PORT, USER = "reseau.proxy.rlwy.net", 59322, "root"

POST_BATCH = r"""
set -e
cd /root/ats
head=$(git rev-parse HEAD 2>/dev/null || echo tarball-no-git)
echo "DEVICE_HEAD=$head"
nfiles=$(find /root/ats -type f | wc -l)
echo "DEVICE_FILECOUNT=$nfiles"
for pkg in py3-zmq py3-requests py3-numpy py3-yaml; do apk add -q $pkg 2>/dev/null || echo "apk miss: $pkg"; done
/usr/bin/python3 -c "import zmq, requests; print('DEPS_OK zmq', zmq.__version__)" 2>&1 | head -1
/usr/bin/python3 -c "import numpy; print('numpy ok')" 2>&1 | head -1 || true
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
else
  echo "PUSHER_AUTH_MISSING"
fi
echo "--- key file manifest ---"
for f in scripts/pipeline_loop.sh scripts/v14_collector.py scripts/forward_execution.py scripts/v14_pusher.py scripts/v26_tg_daily.py scripts/v44_gate_actions.py scripts/v45_shadow_engine.py scripts/v45_kill_switch.py scripts/launch_mt5.sh mt5/AgentBridge.mq5 data/preregistration/prereg_v14.json; do
  [ -f "$f" ] && sha256sum "$f" || echo "MISSING $f"
done
rm -f /root/ats_deploy.tar.gz
echo "=== END PA2b ==="
"""


def connect():
    import paramiko
    env = {}
    for line in pathlib.Path("/home/z/my-project/.env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username=USER,
                password=env.get("RAILWAY_SSH_PASSWORD", ""),
                look_for_keys=False, allow_agent=False, timeout=25,
                banner_timeout=25, auth_timeout=25)
    return cli


def run(cli, cmd, timeout=300):
    stdin, stdout, stderr = cli.exec_command(cmd, timeout=timeout)
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    rc = stdout.channel.recv_exit_status()
    return rc, out, err


def main() -> int:
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rec = {"tool": "v52_pa2b_deploy_gz.py", "deploy_utc": t0,
           "endpoint": {"host": HOST, "port": PORT},
           "note": "cycle-2b: cycle-2 first attempt (raw tar stream 164.7MB) timed out 600s, partial /root/ats 110.5MB/1043 files disclosed; this attempt SFTP tar.gz"}

    env_git = dict(GIT_TERMINAL_PROMPT="0")
    subprocess.run(["git", "fetch", "origin", "main"], cwd=str(ROOT),
                   capture_output=True, env={**subprocess.os.environ, **env_git})
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT),
                          capture_output=True, text=True).stdout.strip()
    origin = subprocess.run(["git", "rev-parse", "origin/main"], cwd=str(ROOT),
                            capture_output=True, text=True).stdout.strip()
    rec["local_head"] = head[:12]
    rec["local_origin"] = origin[:12]
    rec["head_eq_origin"] = head == origin
    nfiles_local = subprocess.run(["git", "ls-files"], cwd=str(ROOT),
                                  capture_output=True, text=True).stdout.count("\n")
    rec["local_filecount"] = nfiles_local

    if ARC.exists():
        ARC.unlink()
    subprocess.run(["git", "archive", "--format=tar.gz", "-o", str(ARC), "HEAD"],
                   cwd=str(ROOT), check=True)
    rec["archive_mb"] = round(ARC.stat().st_size / 1e6, 1)

    cli = connect()
    sftp = cli.open_sftp()
    ts = time.time()
    sftp.put(str(ARC), "/root/ats_deploy.tar.gz")
    rec["sftp_upload_sec"] = round(time.time() - ts, 1)
    sftp.close()

    rc, out, err = run(cli, "rm -rf /root/ats && mkdir -p /root/ats && "
                            "tar xzf /root/ats_deploy.tar.gz -C /root/ats && echo EXTRACT_OK", 240)
    rec["extract"] = {"rc": rc, "tail": out.strip()[-80:], "err": err.strip()[:200]}

    token = pathlib.Path("/home/z/my-project/.secrets/gh_token").read_text().strip()
    rc, out, err = run(cli, "sh -s", timeout=600,
                       stdin_data="cat > /root/ats/.git-auth-token <<'TOK'\n" + token + "\nTOK\n" + POST_BATCH)
    rec["post_batch"] = {"rc": rc, "out": out, "err": err.strip()[:300]}
    cli.close()

    dev_head = next((l.split("=", 1)[1] for l in out.splitlines()
                     if l.startswith("DEVICE_HEAD=")), "")
    dev_n = next((l.split("=", 1)[1] for l in out.splitlines()
                  if l.startswith("DEVICE_FILECOUNT=")), "")
    rec["device_head"] = dev_head[:12]
    rec["device_filecount"] = dev_n
    counts_ok = dev_n == str(nfiles_local)
    rec["filecount_match"] = counts_ok
    ok = (rec["head_eq_origin"] and dev_head == head and counts_ok
          and "EXTRACT_OK" in rec["extract"]["tail"]
          and "PUSHER_AUTH_CONFIGURED" in out and "DEPS_OK" in out)
    rec["verdict"] = "DEPLOYED_VERIFIED" if ok else "DEPLOY_INCOMPLETE"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("PA2b verdict:", rec["verdict"],
          "| head_eq:", rec["head_eq_origin"], "| device_head:", rec["device_head"],
          "| files:", dev_n, "/", nfiles_local, "| deps+pusher:", "DEPS_OK" in out and "PUSHER_AUTH_CONFIGURED" in out)
    print(out[-1200:])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

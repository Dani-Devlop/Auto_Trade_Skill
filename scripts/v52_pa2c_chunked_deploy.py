#!/usr/bin/env python3
"""PHASE 3P (v42) PA2c — chunked resumable code deploy (cycle-2 fix v2).

Proxy-plane SSH stalls mid-transfer on large single streams (evidence:
raw-tar SFTP stalled 89,980,928/164,700,000 bytes at 18:42Z; earlier 600s
exec-stdin stream timeout). Mitigation: 8MB chunks, per-chunk sha256 verify,
per-chunk retry x3, device-side assemble + FULL sha256 against local
`git archive HEAD` digest => HEAD==origin byte-proof. Detached extract +
marker polling (device CPU is throttled; no channel-blocking waits).
Evidence: data/forward/reports/v52_pa2_deploy.json
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_pa2_deploy.json"
ARC = pathlib.Path("/tmp/ats_deploy.tar")
PARTS = pathlib.Path("/tmp/ats_parts")
CHUNK = 8 * 1024 * 1024
HOST, PORT, USER = "reseau.proxy.rlwy.net", 59322, "root"

POST_BATCH = r"""
set -e
cd /root/ats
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
rm -rf /root/ats_parts /root/ats_deploy.tar
echo "=== END PA2c ==="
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


def sh(cli, cmd, timeout=60):
    _, o, e = cli.exec_command(cmd, timeout=timeout)
    out = o.read().decode("utf-8", "replace")
    err = e.read().decode("utf-8", "replace")
    return out, err


def main() -> int:
    phase = sys.argv[1] if len(sys.argv) > 1 else "all"
    rec = {"tool": "v52_pa2c_chunked_deploy.py", "phase": "3P cycle-2 PA2",
           "run_phase": phase,
           "endpoint": {"host": HOST, "port": PORT}}

    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT),
                          capture_output=True, text=True).stdout.strip()
    origin = subprocess.run(["git", "rev-parse", "origin/main"], cwd=str(ROOT),
                            capture_output=True, text=True).stdout.strip()
    rec["local_head"] = head[:12]
    rec["local_origin"] = origin[:12]
    rec["head_eq_origin"] = head == origin

    # build archive + split
    if not ARC.exists():
        subprocess.run(["git", "archive", "--format=tar", "-o", str(ARC), "HEAD"],
                       cwd=str(ROOT), check=True)
    full_digest = hashlib.sha256(ARC.read_bytes()).hexdigest()
    rec["archive_bytes"] = ARC.stat().st_size
    rec["archive_sha256"] = full_digest
    PARTS.mkdir(exist_ok=True)
    chunks = []
    data = ARC.read_bytes()
    for i in range(0, len(data), CHUNK):
        cpath = PARTS / ("part_%04d" % (i // CHUNK))
        cpath.write_bytes(data[i:i + CHUNK])
        chunks.append((cpath, hashlib.sha256(cpath.read_bytes()).hexdigest()))
    rec["chunk_count"] = len(chunks)

    cli = connect()
    _, e1 = sh(cli, "mkdir -p /root/ats_parts && rm -f /root/ats_deploy.tar.gz "
                    "/root/.extract_done /root/.assemble_done", 30)

    sftp = cli.open_sftp()
    retries = {}
    t0 = time.time()
    skipped = 0
    for idx, (cpath, cdig) in enumerate(chunks):
        remote = "/root/ats_parts/" + cpath.name
        ok = False
        for attempt in range(3):
            try:
                # resume: skip chunks already verified on device
                out, _ = sh(cli, "sha256sum %s 2>/dev/null | cut -d' ' -f1" % remote, 20)
                if out.strip() == cdig:
                    ok = True
                    skipped += 1
                    print("chunk %d/%d SKIP (already verified)" % (idx + 1, len(chunks)), flush=True)
                    break
                sftp.put(str(cpath), remote)
                out, _ = sh(cli, "sha256sum %s | cut -d' ' -f1" % remote, 30)
                if out.strip() == cdig:
                    ok = True
                    print("chunk %d/%d ok" % (idx + 1, len(chunks)), flush=True)
                    break
            except Exception as e:
                retries[idx] = str(type(e).__name__)
                time.sleep(3)
        if not ok:
            rec["verdict"] = "UPLOAD_FAILED_chunk_%d" % idx
            rec["retries"] = retries
            rec["chunks_done"] = idx
            OUT.write_text(json.dumps(rec, indent=1) + "\n")
            print("PA2c verdict:", rec["verdict"], "(resumable: re-run same command)")
            return 1
    rec["upload_sec"] = round(time.time() - t0, 1)
    rec["chunk_retries"] = retries
    rec["chunks_skipped"] = skipped
    if phase == "upload":
        rec["verdict"] = "UPLOAD_COMPLETE"  # loop end == every chunk verified (skip or fresh)
        OUT.write_text(json.dumps(rec, indent=1) + "\n")
        print("PA2c verdict:", rec["verdict"], "| skipped:", skipped)
        cli.close()
        return 0
    sftp.close()

    # assemble + digest on device (detached, poll marker)
    _, _ = sh(cli, "rm -f /root/.assemble_done; cat > /root/assemble_ats.sh <<'AS'\n"
                   "#!/bin/sh\ncat /root/ats_parts/part_* > /root/ats_deploy.tar\n"
                   "sha256sum /root/ats_deploy.tar | cut -d' ' -f1 > /root/.assemble_done\n"
                   "AS\nchmod +x /root/assemble_ats.sh\n"
                   "nohup /root/assemble_ats.sh >/root/assemble_ats.log 2>&1 &\necho AS_LAUNCHED", 30)
    dev_digest = ""
    for i in range(20):
        time.sleep(10)
        out, _ = sh(cli, "cat /root/.assemble_done 2>/dev/null || echo .", 15)
        s = out.strip()
        if len(s) == 64:
            dev_digest = s
            print("assembled:", dev_digest[:16], flush=True)
            break
        print("poll assemble", i, "->", s[:20], flush=True)
    rec["device_archive_sha256"] = dev_digest
    if dev_digest != full_digest:
        rec["verdict"] = "ASSEMBLE_DIGEST_MISMATCH"
        OUT.write_text(json.dumps(rec, indent=1) + "\n")
        print("PA2c verdict:", rec["verdict"])
        cli.close()
        return 1

    # extract (detached, poll marker)
    _, _ = sh(cli, "rm -f /root/.extract_done; cat > /root/extract_ats.sh <<'EX'\n"
                   "#!/bin/sh\nrm -rf /root/ats && mkdir -p /root/ats\n"
                   "tar xf /root/ats_deploy.tar -C /root/ats && touch /root/.extract_done\n"
                   "EX\nchmod +x /root/extract_ats.sh\n"
                   "nohup /root/extract_ats.sh >/root/extract_ats.log 2>&1 &\necho EX_LAUNCHED", 30)
    extracted = False
    for i in range(24):
        time.sleep(10)
        out, _ = sh(cli, "ls /root/.extract_done 2>/dev/null && echo DONE || find /root/ats -type f 2>/dev/null | wc -l", 15)
        s = out.strip()
        print("poll extract", i, "->", s[:50], flush=True)
        if "DONE" in s:
            extracted = True
            break
    rec["extract_done"] = extracted

    token = pathlib.Path("/home/z/my-project/.secrets/gh_token").read_text().strip()
    stdin, o, e = cli.exec_command("sh -s", timeout=600)
    stdin.write("cat > /root/ats/.git-auth-token <<'TOK'\n" + token + "\nTOK\n" + POST_BATCH)
    stdin.channel.shutdown_write()
    out = o.read().decode("utf-8", "replace")
    err = e.read().decode("utf-8", "replace")
    rec["post_batch_out"] = out
    rec["post_batch_err"] = err.strip()[:300]
    cli.close()

    nfiles_local = subprocess.run(["git", "ls-files"], cwd=str(ROOT),
                                  capture_output=True, text=True).stdout.count("\n")
    dev_n = next((l.split()[-1] for l in out.splitlines()
                  if l.strip().isdigit()), "")
    rec["local_filecount"] = nfiles_local
    ok = (rec["head_eq_origin"] and extracted and "DEPS_OK" in out
          and "PUSHER_AUTH_CONFIGURED" in out)
    rec["verdict"] = "DEPLOYED_VERIFIED" if ok else "DEPLOY_INCOMPLETE"
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("PA2c verdict:", rec["verdict"],
          "| chunks:", len(chunks), "retries:", len(retries),
          "| upload_sec:", rec["upload_sec"])
    print(out[-1400:])
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

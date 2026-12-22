#!/usr/bin/env python3
"""PHASE 3P (v42) PA0 — NEW-RAILWAY SSH TAKEOVER PROBE (reseau:59322).

Distinguishes: dns_fail / tcp_fail / auth_fail / auth_ok(+health batch).
Secrets are read from the standing credential files, never printed, and the
health batch output is scrubbed of anything secret-shaped before printing.
Evidence: data/forward/reports/v52_pa0_probe.json
"""
from __future__ import annotations

import json
import pathlib
import re
import socket
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "forward" / "reports" / "v52_pa0_probe.json"

HOST = "reseau.proxy.rlwy.net"
PORT = 59322
USER = "root"
PW_FILES = [pathlib.Path("/home/z/my-project/.sshpw"),
            pathlib.Path("/home/z/my-project/.env")]

HEALTH_BATCH = r"""
echo "=== MARKER v42_pa0_health v1 ==="
date -u '+DEVICE_UTC %Y-%m-%dT%H:%M:%SZ'
uname -a
cat /etc/os-release 2>/dev/null | head -3
echo "--- supervisorctl status ---"
supervisorctl status 2>&1 | head -20
echo "--- ps (supervisor/wine/sshd/Xvfb/xorg) ---"
ps aux 2>/dev/null | grep -E 'supervis|wine|sshd|Xvfb|xorg|slim|python|metatrader|terminal' | grep -v grep | head -25
echo "--- listeners ---"
netstat -tln 2>/dev/null || ss -tln
echo "--- volume/mount check (R92 no-volume) ---"
df -h / /root 2>/dev/null | head -5
mount | grep -Ev 'proc|sys|dev|tmpfs|cgroup|mqueue|shm' | head -12
echo "--- /root layout ---"
ls -la /root 2>/dev/null | head -25
echo "--- /root/ats? ---"
ls /root/ats 2>/dev/null | head -8 || echo "/root/ats MISSING (fresh container as expected)"
echo "--- /root/forward_state? ---"
ls /root/forward_state 2>/dev/null | head -8 || echo "/root/forward_state MISSING (fresh container as expected)"
echo "--- supervisord.conf program list ---"
grep -E '^\[program' /etc/supervisord.conf 2>/dev/null || echo "no /etc/supervisord.conf"
echo "--- metatrader program stanza ---"
sed -n '/program:metatrader/,/^\[/p' /etc/supervisord.conf 2>/dev/null | head -15
echo "--- supervisor log dir ---"
grep -E '^logfile|^stdout_logfile|^directory' /etc/supervisord.conf 2>/dev/null | head -10
ls /var/log/supervisor* 2>/dev/null | head -8
echo "--- wine/mt5 files ---"
ls /root/Metatrader/terminal64.exe 2>/dev/null || echo "terminal64.exe MISSING"
ls -d /root/.wine 2>/dev/null || echo "/root/.wine MISSING"
which wine 2>/dev/null || echo "wine not in PATH"
echo "--- python ---"
/usr/bin/python3 -V 2>&1; /usr/bin/python3 -c "import zmq, requests, numpy; print('zmq', zmq.__version__, 'requests', requests.__version__, 'numpy ok')" 2>&1 | head -2
which rsync scp git 2>/dev/null
echo "--- web vnc 6900 diag ---"
netstat -tln 2>/dev/null | grep -E ':6900|:5900|:22 ' || true
ls /usr/share/novnc 2>/dev/null | head -3 || echo "no novnc dir"
echo "=== END v42_pa0_health v1 ==="
"""

SECRET_RX = re.compile(
    r"(ghp_[A-Za-z0-9]{10,}|github_pat_[A-Za-z0-9_]{10,}|xox[baprs]-[A-Za-z0-9-]{8,}|"
    r"\b\d{8,10}:AA[A-Za-z0-9_-]{20,}|BEGIN [A-Z ]*PRIVATE KEY|Password: *\S+)")


def scrub(text: str) -> str:
    return SECRET_RX.sub("[SCRUBBED]", text or "")


def load_pw() -> str:
    for p in PW_FILES:
        if p.exists():
            for line in p.read_text().splitlines():
                if line.startswith("RAILWAY_SSH_PASSWORD="):
                    return line.split("=", 1)[1].strip()
            if p.suffix == "" and p.stat().st_size < 200:
                pw = p.read_text().strip()
                if pw:
                    return pw
    return ""


def main() -> int:
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    rec = {"tool": "v52_pa0_probe.py", "probe_utc": now,
           "endpoint": {"host": HOST, "port": PORT, "user": USER}}

    try:
        ip = socket.gethostbyname(HOST)
        rec["dns"] = ip
    except Exception as e:
        rec["verdict"] = "DNS_FAIL_%s" % type(e).__name__
        OUT.write_text(json.dumps(rec, indent=1) + "\n")
        print("PA0 verdict:", rec["verdict"])
        return 0

    tcp = None
    for i in range(2):
        try:
            s = socket.create_connection((HOST, PORT), timeout=20)
            s.close()
            tcp = "open"
            break
        except Exception as e:
            tcp = "%s: %s" % (type(e).__name__, str(e)[:120])
            time.sleep(4)
    rec["tcp_59322"] = tcp
    if tcp != "open":
        rec["verdict"] = "TCP_FAIL"
        OUT.write_text(json.dumps(rec, indent=1) + "\n")
        print("PA0 verdict:", rec["verdict"], "| tcp:", tcp)
        return 0

    import paramiko
    pw = load_pw()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    for i in range(2):
        try:
            cli.connect(HOST, port=PORT, username=USER, password=pw,
                        look_for_keys=False, allow_agent=False,
                        timeout=25, banner_timeout=25, auth_timeout=25)
            rec["auth"] = "ok"
            break
        except paramiko.AuthenticationException:
            rec["auth"] = "fail (password rejected; never printed)"
            rec["verdict"] = "AUTH_FAIL_PENDING_OWNER"
            break
        except Exception as e:
            rec["auth"] = "transport: %s" % type(e).__name__
            rec["verdict"] = "SSH_TRANSPORT_FAIL"
            time.sleep(4)
    if rec.get("auth") != "ok":
        OUT.write_text(json.dumps(rec, indent=1) + "\n")
        print("PA0 verdict:", rec["verdict"], "| auth:", rec.get("auth"))
        return 0

    stdin, stdout, stderr = cli.exec_command("sh -s", timeout=90)
    stdin.write(HEALTH_BATCH)
    stdin.channel.shutdown_write()
    out = scrub(stdout.read().decode("utf-8", "replace"))
    err = scrub(stderr.read().decode("utf-8", "replace"))
    cli.close()
    rec["verdict"] = "AUTH_OK_HEALTH_COLLECTED"
    rec["health_stdout"] = out
    if err.strip():
        rec["health_stderr"] = err.strip()[:400]
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("PA0 verdict:", rec["verdict"])
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

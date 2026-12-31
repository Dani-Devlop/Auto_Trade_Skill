#!/usr/bin/env python3
"""v76 post-restore driver: deploy pack to device + run orchestrator + pull artifacts.
Usage: v76_deploy_run.py
Steps:
 1) connect (retry wrapper, long backoff)
 2) sftp put: recon/relaunch/harness/monitor/tradelog/orchestrator -> /root/ats/scripts/
    + 3 tests -> /root/ats/tests/
 3) run orchestrator (single channel, long timeout) streaming output
 4) sftp get artifacts: v76_signal_scan.json / v76_force_order.json / v76_sc0_monitor.json
    / v76_trade_log.jsonl + recon/scan/monitor/force logs -> local tool-results dir
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paramiko

PW = open("/home/z/my-project/.sshpw").read().strip()
# v60-redelivery adjudication: BOTH planes probed; live container answers VNC on
# turntable:28066; sshd plane historically reseau:36034, message-CFG yamabiko:57900.
# Try reseau first, then yamabiko, every round (banner appears wherever sshd is restored).
HOSTS = [("reseau.proxy.rlwy.net", 36034), ("yamabiko.proxy.rlwy.net", 57900)]
USER = "root"
LOCAL = "/home/z/my-project/scripts"
TRES = "/home/z/my-project/tool-results"

FILES = [
    ("v76_sa_recon.sh", "/root/ats/scripts/v76_sa_recon.sh"),
    ("v76_sa5_relaunch.sh", "/root/ats/scripts/v76_sa5_relaunch.sh"),
    ("v76_force_harness.py", "/root/ats/scripts/v76_force_harness.py"),
    ("v76_sc0_monitor.py", "/root/ats/scripts/v76_sc0_monitor.py"),
    ("v76_sd0_trade_log.py", "/root/ats/scripts/v76_sd0_trade_log.py"),
    ("v76_execute.sh", "/root/ats/scripts/v76_execute.sh"),
    ("v76_tests/test_v76_signal_pipeline.py", "/root/ats/tests/test_v76_signal_pipeline.py"),
    ("v76_tests/test_v76_dispatcher_active.py", "/root/ats/tests/test_v76_dispatcher_active.py"),
    ("v76_tests/test_v76_force_first_order.py", "/root/ats/tests/test_v76_force_first_order.py"),
]


def connect(max_attempts=10, wait=75):
    last = None
    for attempt in range(1, max_attempts + 1):
        for HOST, PORT in HOSTS:
            cli = paramiko.SSHClient()
            cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                cli.connect(HOST, port=PORT, username=USER, password=PW,
                            look_for_keys=False, allow_agent=False, timeout=25,
                            banner_timeout=25, auth_timeout=25)
                print("[connected attempt %d via %s:%s]" % (attempt, HOST, PORT))
                return cli
            except Exception as e:
                last = e
                print("[attempt %d/%d %s:%s fail: %s]" %
                      (attempt, max_attempts, HOST, PORT, type(e).__name__), flush=True)
                cli.close()
        if attempt < max_attempts:
            time.sleep(wait)
    raise last


def run(cli, cmd, timeout):
    chan = cli.get_transport().open_session()
    chan.settimeout(timeout)
    chan.exec_command(cmd)
    start = time.time()
    while True:
        if chan.recv_ready():
            d = chan.recv(65536)
            if not d:
                break
            sys.stdout.write(d.decode(errors="replace"))
            sys.stdout.flush()
        elif chan.exit_status_ready():
            while chan.recv_ready():
                sys.stdout.write(chan.recv(65536).decode(errors="replace"))
            break
        elif time.time() - start > timeout:
            print("\n[TIMEOUT %ss]" % timeout)
            break
        else:
            time.sleep(0.2)
    return chan.recv_exit_status() if chan.exit_status_ready() else -1


def main():
    os.makedirs(TRES, exist_ok=True)
    cli = connect()
    try:
        sftp = cli.open_sftp()
        for lf, rf in FILES:
            sftp.put(os.path.join(LOCAL, lf), rf)
            print("PUT %s -> %s" % (lf, rf))
        sftp.chmod("/root/ats/scripts/v76_sa_recon.sh", 0o755)
        sftp.chmod("/root/ats/scripts/v76_sa5_relaunch.sh", 0o755)
        sftp.chmod("/root/ats/scripts/v76_execute.sh", 0o755)
        print("DEPLOY OK")
        # launch orchestrator (30min monitor inside => up to ~40min)
        rc = run(cli, "sh /root/ats/scripts/v76_execute.sh 2>&1", 2600)
        print("[orchestrator rc=%s]" % rc)
        # pull artifacts
        for rf, lf in [
            ("/root/forward_state/v76_signal_scan.json", TRES + "/v76_signal_scan.json"),
            ("/root/forward_state/v76_force_order.json", TRES + "/v76_force_order.json"),
            ("/root/forward_state/v76_sc0_monitor.json", TRES + "/v76_sc0_monitor.json"),
            ("/root/forward_state/v76_trade_log.jsonl", TRES + "/v76_trade_log.jsonl"),
            ("/root/forward_state/logs/v76_sa_recon.log", TRES + "/v76_sa_recon.log"),
            ("/root/forward_state/logs/v76_sb_scan.log", TRES + "/v76_sb_scan.log"),
            ("/root/forward_state/logs/v76_sc0_monitor.log", TRES + "/v76_sc0_monitor.log"),
            ("/root/forward_state/logs/v76_sc_force.log", TRES + "/v76_sc_force.log"),
        ]:
            try:
                sftp.get(rf, lf)
                print("GET %s OK" % rf)
            except Exception as e:
                print("GET %s FAIL %s" % (rf, type(e).__name__))
    finally:
        cli.close()


if __name__ == "__main__":
    main()

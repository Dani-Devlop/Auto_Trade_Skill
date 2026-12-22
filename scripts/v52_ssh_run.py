#!/usr/bin/env python3
"""Generic SSH runner for PHASE 3P: pipe a local script file to remote `sh -s`.
Password from /home/z/my-project/.env (RAILWAY_SSH_PASSWORD); never printed."""
import pathlib
import sys

import paramiko

HOST, PORT, USER = "reseau.proxy.rlwy.net", 59322, "root"


def connect():
    env = {}
    for line in pathlib.Path("/home/z/my-project/.env").read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username=USER,
                password=env.get("RAILWAY_SSH_PASSWORD", ""),
                look_for_keys=False, allow_agent=False,
                timeout=25, banner_timeout=25, auth_timeout=25)
    return cli


def run(cli, script, timeout=300):
    stdin, stdout, stderr = cli.exec_command("sh -s", timeout=timeout)
    stdin.write(script)
    stdin.channel.shutdown_write()
    out = stdout.read().decode("utf-8", "replace")
    err = stderr.read().decode("utf-8", "replace")
    rc = stdout.channel.recv_exit_status()
    return rc, out, err


if __name__ == "__main__":
    script_path = sys.argv[1]
    timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    cli = connect()
    rc, out, err = run(cli, pathlib.Path(script_path).read_text(), timeout)
    cli.close()
    print(out)
    if err.strip():
        print("[STDERR]", err.strip()[:600])
    print("[rc]", rc)

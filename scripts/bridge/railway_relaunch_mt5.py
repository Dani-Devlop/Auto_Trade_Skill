#!/usr/bin/env python3
"""Relaunch MT5 instance 2 (/root/Metatrader2) with a given [StartUp] Expert variant.
Usage: python3 relaunch2.py <variant> <wait_sec>
  variant: V3 = Experts\\ejtraderMT   V4 = ejtraderMT.ex5   V2 = ejtraderMT   V1 = Experts\\ejtraderMT.ex5
Values for login come from /root/.env; never printed."""
import glob
import os
import subprocess
import sys
import time

BS = chr(92)


def find_inst2_pid():
    out = subprocess.check_output(["ps", "aux"]).decode("utf-8", "replace")
    for line in out.splitlines():
        low = line.lower()
        if "terminal64" not in low:
            continue
        if "config:mt5_login.ini" not in low:
            continue
        if "ash -c" in low or "relaunch2" in low:
            continue
        parts = line.split(None, 1)
        if parts and parts[0].isdigit():
            return int(parts[0])
    return None


def get_env_vals():
    vals = {}
    for line in open("/root/.env"):
        k, _, v = line.strip().partition("=")
        if k in ("MT5_LOGIN", "MT5_PASSWORD", "MT5_SERVER"):
            vals[k] = v
    return vals


def write_ini(expert):
    vals = get_env_vals()
    ini = chr(10).join([
        "[Common]",
        "Login=" + vals["MT5_LOGIN"],
        "Password=" + vals["MT5_PASSWORD"],
        "Server=" + vals["MT5_SERVER"],
        "NewsEnable=0",
        "[StartUp]",
        "Expert=" + expert,
        "ExpertSymbol=EURUSD",
        "ExpertPeriod=M1",
        "",
    ])
    with open("/root/Metatrader2/mt5_login.ini", "w") as f:
        f.write(ini)
    os.chmod("/root/Metatrader2/mt5_login.ini", 0o600)
    return ini


def ea_log_tail():
    p = sorted(glob.glob("/root/Metatrader2/MQL5/Logs/*.log"), key=os.path.getmtime)
    if not p:
        return ["NO EA LOG"]
    return open(p[-1], "rb").read().decode("utf-16-le", "replace").splitlines()[-12:]


def main():
    variant = sys.argv[1] if len(sys.argv) > 1 else "V2"
    wait_s = int(sys.argv[2]) if len(sys.argv) > 2 else 75
    experts = {
        "V1": "Experts" + BS + "ejtraderMT.ex5",
        "V2": "ejtraderMT",
        "V3": "Experts" + BS + "ejtraderMT",
        "V4": "ejtraderMT.ex5",
    }
    expert = experts[variant]
    pid = find_inst2_pid()
    print("inst2 pid:", pid)
    if pid:
        os.kill(pid, 15)
        time.sleep(5)
    ini = write_ini(expert)
    print("wrote ini with Expert=" + expert)
    env = dict(os.environ)
    env["DISPLAY"] = ":0"
    logf = open("/root/src/mt5_inst2.log", "ab")
    subprocess.Popen(
        ["wine", "terminal64.exe", "/portable", "/config:mt5_login.ini"],
        cwd="/root/Metatrader2",
        env=env,
        stdout=logf,
        stderr=logf,
        start_new_session=True,
    )
    print("launched; waiting", wait_s, "s")
    time.sleep(wait_s)
    out = subprocess.check_output(["ps", "aux"]).decode("utf-8", "replace")
    for line in out.splitlines():
        if "terminal64" in line.lower() and "ash -c" not in line.lower() and "relaunch2" not in line.lower():
            print("PS:", line.strip())
    print("--- EA LOG TAIL ---")
    print(chr(10).join(ea_log_tail()))
    ports = subprocess.run("netstat -tlnp 2>/dev/null | grep 1555 || echo NO_1555X",
                           shell=True, capture_output=True, text=True)
    print("--- PORTS ---")
    print(ports.stdout)


if __name__ == "__main__":
    main()

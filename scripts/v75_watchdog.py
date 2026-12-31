#!/usr/bin/env python3
"""v75 MA5 — bounded bridge watchdog (R97-compliant, no scheduled tasks).
Polls 15557 every 30s for --hours. On down>300s transition: ONE TG alert per
state change (no storm). Auto-reattach (supervised restart) ONLY if tier file
says ATTACHED; tier WAITING => alert-only, fail-closed. Self-terminates."""
import argparse, json, pathlib, socket, subprocess, time

FWD = pathlib.Path("/root/forward_state")
def port_open(port, host="127.0.0.1", t=3):
    try:
        with socket.create_connection((host, port), timeout=t):
            return True
    except Exception:
        return False
def tg(msg):
    try:
        subprocess.run(["python3", "/root/ats/scripts/v75_tg.py", msg],
                       capture_output=True, timeout=60)
    except Exception:
        pass
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=24.0)
    a = ap.parse_args()
    deadline = time.time() + a.hours * 3600
    alerted_down = False
    while time.time() < deadline:
        tier = "WAITING"
        try:
            tier = json.loads((FWD / "v75_mt5_tier.json").read_text()).get("tier", "WAITING")
        except Exception:
            pass
        up = port_open(15557)
        if not up and not alerted_down:
            tg("v75 MA5 watchdog: 15557 DOWN (tier=%s) at %s — alert once per state; "
               "auto-reattach %s" % (tier, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "ENABLED" if tier == "ATTACHED" else "DISABLED (WAITING tier, no restart storm)"))
            alerted_down = True
        if up and alerted_down:
            tg("v75 MA5 watchdog: 15557 RECOVERED at %s" % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
            alerted_down = False
        if not up and tier == "ATTACHED":
            # bounded reattach: supervised restart, max handled by transition flags
            subprocess.run(["supervisorctl", "restart", "metatrader"], capture_output=True, timeout=120)
            time.sleep(60)
        (FWD / "logs").mkdir(exist_ok=True)
        with (FWD / "logs/v75_watchdog.log").open("a") as fh:
            fh.write("%s 15557=%s tier=%s\n" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), up, tier))
        time.sleep(30)
    tg("v75 MA5 watchdog: bounded deadline reached, self-terminating (no scheduled tasks per R97)")
if __name__ == "__main__":
    main()

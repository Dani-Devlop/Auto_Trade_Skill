#!/usr/bin/env python3
"""v36 DEVICE REFRESH (AC1 L2 enqueue + carry v34.1 Z2/Z6/Z8) — bounded /root/ats
tarball refresh + pipeline restart. Runs ON DEVICE. Never prints secrets (R3).
Does NOT touch supervisord / wine / MT5 instances / resub loop / AgentBridge (R2).
Preserves /root/forward_state volume (R2) including /root/forward_state/alerts.

R19 KILL DISCIPLINE: exact-argv matching over /proc, supervisor first; discovered PIDs
snapshot to /root/forward_state/pids/pre_refresh_snapshot.json; SIGTERM then SIGKILL for
verified survivors only; abort on any survivor or respawn. No pkill/pgrep -f (v28.1 ban).

Marker verification BEFORE swap (all required): v34.1 set carried (K cells + model,
H34 cell, binds, alerts/z8loop children, v34 scripts, PY pin, risk doc) PLUS new v36
AC1 Track L2 markers (cell id, overlay helper, counters, log token, tg line, bind
set-or-unbound, integrity script v36, z7 L2 prefix).
"""
import hashlib, json, os, pathlib, signal, subprocess, sys, tarfile, time, urllib.request

ATS = "/root/ats"
NEW = "/root/ats_new"
PREV = "/root/ats_prev_v36"
TGZ = "/root/ats_v36.tar.gz"
URL = "https://codeload.github.com/Dani-Devlop/Auto_Trade_Skill/tar.gz/refs/heads/main"
ENV = "/root/.env"
PIDDIR = pathlib.Path("/root/forward_state/pids")
PY3 = "/usr/bin/python3"


def log(msg):
    print("[%s] %s" % (time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), msg), flush=True)


def load_token():
    try:
        for line in open(ENV):
            if line.strip().startswith("GH_TOKEN="):
                return line.strip().split("=", 1)[1]
    except Exception:
        pass
    return ""


def exact_pids(argv_match):
    out = []
    for d in pathlib.Path("/proc").iterdir():
        if not d.name.isdigit():
            continue
        try:
            raw = (d / "cmdline").read_bytes()
        except Exception:
            continue
        argv = [a.decode("utf-8", "replace") for a in raw.split(b"\x00") if a]
        if argv == argv_match:
            out.append(int(d.name))
    return sorted(out)


def target_sets():
    return {
        "pipeline_supervisor_and_child_shells": ["sh", "/root/ats/scripts/pipeline_loop.sh"],
        "collector_python": ["/usr/bin/python3", "/root/ats/scripts/v14_collector.py",
                             "--resume", "--root", "/root/forward_state"],
        "executor_service_python": ["/usr/bin/python3", "/root/ats/scripts/forward_execution.py",
                                    "--cycle-seconds", "60", "--no-collector",
                                    "--root", "/root/forward_state"],
        "tg_daily_python": ["/usr/bin/python3", "/root/ats/scripts/v26_tg_daily.py",
                            "--state-root", "/root/forward_state"],
        "selfcheck_daemon": ["/usr/bin/python3", "/root/ats/scripts/v27_selfcheck.py",
                             "--interval", "900"],
        "alerts_child": ["/usr/bin/python3", "/root/ats/scripts/v34_alerts.py"],
    }


def main():
    log("downloading tarball ...")
    req = urllib.request.Request(URL)
    tok = load_token()
    if tok:
        req.add_header("Authorization", "token %s" % tok)
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
    with open(TGZ, "wb") as f:
        f.write(data)
    log("tarball bytes=%d sha256=%s" % (len(data), hashlib.sha256(data).hexdigest()))
    if os.path.exists(NEW):
        subprocess.run(["rm", "-rf", NEW], check=True)
    with tarfile.open(TGZ, "r:gz") as tf:
        tf.extractall("/root/.ats_extract_tmp_v36")
    src = "/root/.ats_extract_tmp_v36/Auto_Trade_Skill-main"
    if not os.path.isdir(src):
        log("FATAL: unexpected tarball layout")
        sys.exit(2)
    os.rename(src, NEW)
    subprocess.run(["rm", "-rf", "/root/.ats_extract_tmp_v36"], check=True)
    log("extracted to %s" % NEW)

    ex = open(os.path.join(NEW, "scripts", "v14_executor.py")).read()
    loop = open(os.path.join(NEW, "scripts", "pipeline_loop.sh")).read()
    tgd = open(os.path.join(NEW, "scripts", "v26_tg_daily.py")).read()
    alr = open(os.path.join(NEW, "scripts", "v34_alerts.py")).read()
    checks = {
        # carried v34.1 markers
        "track_k_cells": "TRACKK-001-ML-SHORT-XAUUSD" in ex and "TRACKK-002-ML-XAUUSD" in ex,
        "track_k_model_pinned": "TRACK_K_MODEL" in ex and "theta" in ex,
        "track_h34_cell": "TRACKH34-001-REGDIV-XAGUSD" in ex and "TRACK_H34_KEEP_REGS" in ex,
        "k_h34_counters": '"track_k_trades_forward"' in ex and '"track_h34_trades_forward"' in ex,
        "k_h34_bind_set_or_unbound": ('TRACK_K_FORWARD_START_UTC = None' in ex and 'TRACK_H34_FORWARD_START_UTC = None' in ex) or ('TRACK_K_FORWARD_START_UTC = "2026-12-17T20:15:24Z"' in ex and 'TRACK_H34_FORWARD_START_UTC = "2026-12-17T20:15:24Z"' in ex),
        "log_line_ABECFKH": "K %d / H34 %d" in ex,
        "alerts_script": os.path.exists(os.path.join(NEW, "scripts", "v34_alerts.py")),
        "z8_script": os.path.exists(os.path.join(NEW, "scripts", "v34_z8_closed_loop.py")),
        "z4_rehearsal": os.path.exists(os.path.join(NEW, "scripts", "v34_z4_demo_rehearsal.py")),
        "pipeline_alerts_child": "child alerts" in loop and "v34_alerts.py" in loop,
        "pipeline_z8_child": "child z8loop" in loop and "v34_z8_closed_loop.py" in loop,
        "pipeline_py_hardcoded": "PY=/usr/bin/python3" in loop,
        "tg_daily_k_h34_lines": "Track K cells n=%d" in tgd,
        "risk_framework_doc": os.path.exists(os.path.join(NEW, "docs", "risk_framework_v34.md")),
        "selfcheck_v27_present": os.path.exists(os.path.join(NEW, "scripts", "v27_selfcheck.py")),
        "forward_execution_present": os.path.exists(os.path.join(NEW, "scripts", "forward_execution.py")),
        # v36 AC1 Track L2 markers
        "l2_cell_id": "TRACKL2-001-HTF-XAUUSD" in ex and 'TRACK_L2_BASE_ID = "V10-017853"' in ex,
        "l2_overlay_helper": "_track_l2_h1_slope_ok" in ex and "_track_l2_scenarios" in ex,
        "l2_counters": '"track_l2_trades_forward"' in ex and '"track_l2_cells_forward"' in ex
                       and '"track_l2_bound_utc"' in ex and '"track_l2_note"' in ex,
        "l2_log_token": "L2 %d" in ex and "l2_bound=%s" in ex,
        "l2_bind_set_or_unbound": 'TRACK_L2_FORWARD_START_UTC = None' in ex or 'TRACK_L2_FORWARD_START_UTC = "' in ex,
        "l2_pools_meta": '"track_l2": []' in ex and 'meta["track_l2"]' in ex,
        "l2_tg_line": "Track L2 cells n=%d" in tgd,
        "l2_alerts_membership": '"track_l2"' in alr and "TRACKL2-001-HTF-XAUUSD" in alr,
        "mn_cell_ids": "TRACKM-001-RNG2-XAUUSD" in ex and "TRACKN-001-COT-XAGUSD" in ex,
        "mn_counters": '"track_m_trades_forward"' in ex and '"track_n_trades_forward"' in ex
                       and '"track_m_bound_utc"' in ex and '"track_n_bound_utc"' in ex,
        "mn_log_token": "M %d" in ex and "N %d" in ex and "m_bound=%s" in ex and "n_bound=%s" in ex,
        "mn_bind_set_or_unbound": ('TRACK_M_FORWARD_START_UTC = None' in ex and 'TRACK_N_FORWARD_START_UTC = None' in ex) or ('TRACK_M_FORWARD_START_UTC = "' in ex and 'TRACK_N_FORWARD_START_UTC = "' in ex),
        "mn_cgate_semantics": 'intel_gate"] = "CGATE"' in ex and '_track_m_scenarios' in ex,
        "mn_tg_line": "Track M cells n=%d" in tgd,
        "mn_alerts_membership": '"track_m"' in alr and '"track_n"' in alr,
        "integrity_v36_present": os.path.exists(os.path.join(NEW, "scripts", "v36_integrity.py")),
        "z7_l2_mn_prefix": all(p in open(os.path.join(NEW, "scripts", "v34_z7_n30_readiness.py")).read() for p in ("TRACKL2-", "TRACKM-", "TRACKN-")),
    }
    for k, v in checks.items():
        log("verify %-28s %s" % (k, "OK" if v else "FAIL"))
    if not all(checks.values()):
        log("FATAL: verification failed - NO swap performed, NO processes touched")
        sys.exit(3)

    PIDDIR.mkdir(parents=True, exist_ok=True)
    snapshot = {}
    for name, argv in target_sets().items():
        pids = exact_pids(argv)
        snapshot[name] = pids
        log("discovered %-40s pids=%s" % (name, pids or "none"))
    (PIDDIR / "pre_refresh_snapshot.json").write_text(
        json.dumps({"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                    "targets": snapshot}, indent=1, sort_keys=True) + "\n")
    kill_order = ["pipeline_supervisor_and_child_shells", "executor_service_python",
                  "collector_python", "tg_daily_python", "selfcheck_daemon", "alerts_child"]
    all_pids = []
    for name in kill_order:
        for pid in snapshot[name]:
            all_pids.append(pid)
            try:
                os.kill(pid, signal.SIGTERM)
                log("SIGTERM exact pid=%d (%s)" % (pid, name))
            except ProcessLookupError:
                log("pid=%d already gone (%s)" % (pid, name))
    time.sleep(3)
    for pid in all_pids:
        if pathlib.Path("/proc/%d" % pid).exists():
            try:
                os.kill(pid, signal.SIGKILL)
                log("SIGKILL exact surviving pid=%d" % pid)
            except ProcessLookupError:
                pass
    time.sleep(2)
    still = [p for p in all_pids if pathlib.Path("/proc/%d" % p).exists()]
    log("post-kill remaining of killed set: %s" % (still or "none"))
    if still:
        log("FATAL: processes survived exact-PID kill; aborting swap")
        sys.exit(4)
    respawn = {n: exact_pids(a) for n, a in target_sets().items()}
    if any(respawn.values()):
        log("FATAL: respawn detected after supervisor kill; aborting swap")
        sys.exit(5)

    if os.path.exists(PREV):
        subprocess.run(["rm", "-rf", PREV], check=True)
    os.rename(ATS, PREV)
    os.rename(NEW, ATS)
    log("swap done: /root/ats = v36 HEAD (prev preserved at %s)" % PREV)

    subprocess.Popen(["setsid", "nohup", "sh", "/root/ats/scripts/pipeline_loop.sh"],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
    log("pipeline_loop.sh relaunched (v36: +Track L2 cell)")
    subprocess.Popen(["setsid", "nohup", PY3, "/root/ats/scripts/v27_selfcheck.py",
                      "--interval", "900"],
                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
    log("selfcheck daemon relaunched")
    r = subprocess.run(["ls", ATS + "/scripts"], capture_output=True, text=True)
    log("new /root/ats/scripts: %s" % " ".join(r.stdout.split()))
    log("REFRESH-COMPLETE")


if __name__ == "__main__":
    main()

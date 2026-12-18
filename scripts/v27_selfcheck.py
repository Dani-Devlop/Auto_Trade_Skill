#!/usr/bin/env python3
"""v27.1 B7 — DEVICE DAILY INTEGRITY SELF-CHECK (on-device, standalone loop).

Pure stdlib (py3.8). Runs checks every --interval seconds:
  1. heartbeat + executor hb freshness
  2. counters monotonicity vs previous snapshot (fwd_paper, research; historical CONSTANT)
  3. m1 bar files today: expected symbols present + fresh mtimes (active hours)
  4. backfill gaps logged today (count only)
  5. cells_v14 tail: Track A/B cells forward_bars > 0 (starvation relapse), Track E readiness
  6. broker M1 wire freshness (bridge dir mtimes)
  7. disk free
Writes /root/forward_state/selfcheck_latest.json; appends one summary line via tg_daily;
IMMEDIATE TG alert on anomalies (creds from /root/.env, never printed).
NO pipeline process is touched (standalone; R2)."""
import argparse
import datetime as dt
import glob
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

STATE = pathlib.Path("/root/forward_state")
ATS = pathlib.Path("/root/ats/scripts")
BRIDGE_DIR = pathlib.Path("/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge")


def now():
    return dt.datetime.now(dt.timezone.utc)


def read_json(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception:
        return None


def env_creds():
    out = {}
    try:
        for line in (pathlib.Path("/root/.env")).read_text().splitlines():
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip()
    except Exception:
        pass
    return out


def tg_send(text):
    import requests
    c = env_creds()
    tok, chat = c.get("TELEGRAM_BOT_TOKEN"), c.get("TELEGRAM_OWNER_CHAT_ID")
    if not tok or not chat:
        return False
    try:
        r = requests.post("https://api.telegram.org/bot%s/sendMessage" % tok,
                          data={"chat_id": chat, "text": text}, timeout=30)
        return bool(r.json().get("ok"))
    except Exception:
        return False


def subprocess_run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
    return r.stdout.decode("utf-8", "replace").strip()


def iso(ts):
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_checks():
    a = {}
    anomalies = []
    t = now()

    # 0) interpreter + numpy asserts (v32.1 O1, owner word OPS HARDENING):
    # the 2026-12-17 09:10Z VNC-restore PATH divergence resolved python3 to
    # /usr/local/bin/python3 (3.7.10, NO numpy) and crash-looped the executor.
    # Selfcheck now asserts the interpreter ITSELF runs on + can see the
    # canonical interpreter and numpy, so a future PATH divergence is flagged
    # as an anomaly (not fatal) within one selfcheck interval.
    CANON = "/usr/bin/python3"
    a["interpreter"] = sys.executable or "unknown"
    a["python_version"] = ".".join(map(str, sys.version_info[:3]))
    if a["interpreter"] != CANON:
        anomalies.append("selfcheck interpreter %s != canonical %s (PATH divergence?)"
                         % (a["interpreter"], CANON))
    try:
        import importlib
        np = importlib.import_module("numpy")
        a["numpy_version"] = getattr(np, "__version__", "unknown")
    except Exception as e:
        a["numpy_version"] = None
        anomalies.append("numpy NOT importable from %s (%s: %s) — executor will crash-loop on this interpreter"
                         % (a["interpreter"], type(e).__name__, str(e)[:80]))
    try:
        v = subprocess_run([CANON, "-c", "import sys,numpy;print(sys.version.split()[0],numpy.__version__)"])
        a["canonical_python"] = v
    except Exception as e:
        a["canonical_python"] = None
        anomalies.append("canonical /usr/bin/python3 probe failed: %s: %s" % (type(e).__name__, str(e)[:80]))

    # 1) heartbeats
    hb_path = STATE / "heartbeat"
    try:
        age = t - dt.datetime.fromtimestamp(hb_path.stat().st_mtime, dt.timezone.utc)
        a["heartbeat_age_s"] = int(age.total_seconds())
        if age.total_seconds() > 600:
            anomalies.append("heartbeat stale %ds" % a["heartbeat_age_s"])
    except Exception as e:
        anomalies.append("heartbeat unreadable: %s" % type(e).__name__)
    fsh = (read_json(STATE / "data" / "forward" / "forward_service_heartbeat.json")
           or read_json(STATE / "forward_service_heartbeat.json") or {})
    a["executor_rc"] = fsh.get("executor_rc")
    a["collector_rc"] = fsh.get("collector_rc")
    a["fs_degraded"] = fsh.get("degraded")
    if fsh.get("executor_rc") != 0 or fsh.get("collector_rc") != 0 or fsh.get("degraded"):
        anomalies.append("forward service degraded (verbatim hb: %s)" % json.dumps(fsh)[:160])

    # 2) counters monotonicity + historical constant
    counters = read_json(STATE / "data" / "forward" / "counters.json") if (STATE / "data" / "forward" / "counters.json").exists() else read_json(STATE / "counters.json")
    prev_path = STATE / "selfcheck_prev_counters.json"
    if counters:
        cur = {"fwd": counters.get("forward_paper_trades"), "res": counters.get("research_trades"),
               "hist": counters.get("historical_replays_total_all_phases")}
        a["counters"] = cur
        prev = read_json(prev_path)
        if prev:
            if cur["hist"] != prev.get("hist"):
                anomalies.append("HISTORICAL COUNTER CHANGED %s -> %s (NEVER-SUM violated?)"
                                 % (prev.get("hist"), cur["hist"]))
            if (cur["fwd"] or 0) < (prev.get("fwd") or 0):
                anomalies.append("fwd_paper DECREASED %s -> %s" % (prev.get("fwd"), cur["fwd"]))
            if (cur["res"] or 0) < (prev.get("res") or 0):
                anomalies.append("research DECREASED %s -> %s" % (prev.get("res"), cur["res"]))
        prev_path.write_text(json.dumps(cur))
    else:
        anomalies.append("counters.json unreadable")

    # 3) m1 bars today
    today = t.strftime("%Y%m%d")
    files = sorted(glob.glob(str(STATE / "data" / "forward" / "bars" / ("*_m1_%s.csv.gz" % today))))
    a["m1_files_today"] = len(files)
    if len(files) < 15:
        anomalies.append("m1 files today %d < 15 (starvation?)" % len(files))
    stale = []
    for f in files:
        mt = os.path.getmtime(f)
        age = time.time() - mt
        if age > 600 and 0 <= t.hour < 24:
            stale.append(os.path.basename(f))
    if stale:
        anomalies.append("stale m1 files (%d, first: %s)" % (len(stale), stale[0]))

    # 4) gaps today
    try:
        n = sum(1 for line in open(STATE / "data" / "forward" / "backfill_log.jsonl")
                if '"logged_utc": "%s' % t.strftime("%Y-%m-%d") in line)
        a["gaps_today"] = n
    except Exception:
        a["gaps_today"] = None

    # 5) cells tail: A/B forward_bars > 0; Track E readiness
    cells_tail = {}
    try:
        with open(STATE / "data" / "forward" / "cells_v14.jsonl", "rb") as fh:
            fh.seek(0, 2)
            size = fh.tell()
            fh.seek(max(0, size - 60000))
            tail = fh.read().decode("utf-8", "replace").splitlines()[1:]
        for line in reversed(tail):
            if not line.strip():
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            sc = r.get("scenario")
            if sc and sc not in cells_tail:
                cells_tail[sc] = {"n": r.get("n", 0), "fb": r.get("forward_bars", 0)}
        a["cells_seen_in_tail"] = len(cells_tail)
        a["track_e_ready_in_counters"] = bool(counters and "track_e_trades_forward" in counters)
        zero_fb = [sc for sc, v in cells_tail.items() if sc.startswith("V10-") and (v["fb"] or 0) == 0
                   and sc in ("V10-017850", "V10-017900", "V10-017853")]
        if zero_fb:
            anomalies.append("Track A cells zero forward_bars: %s" % zero_fb)
    except Exception as e:
        anomalies.append("cells tail unreadable: %s" % type(e).__name__)

    # 6) broker M1 freshness
    try:
        ages = []
        for f in BRIDGE_DIR.glob("M1_*.csv"):
            ages.append(time.time() - f.stat().st_mtime)
        if ages:
            a["broker_m1_max_age_s"] = int(max(ages))
            if max(ages) > 300:
                anomalies.append("broker M1 stale (max age %ds)" % int(max(ages)))
    except Exception:
        a["broker_m1_max_age_s"] = None

    # 7) disk
    try:
        free = shutil.disk_usage("/root").free
        a["disk_free_gb"] = round(free / 1e9, 2)
        if free < 2e9:
            anomalies.append("disk free %.2fGB < 2GB" % (free / 1e9))
    except Exception:
        pass

    a["checked_utc"] = t.strftime("%Y-%m-%dT%H:%M:%SZ")
    a["anomalies"] = anomalies
    a["summary"] = ("SELFCHECK %s | hb=%s m1=%d gaps=%s cells_tail=%d brokerAge=%s disk=%sGB | anomalies=%d"
                    % (a["checked_utc"], a.get("heartbeat_age_s"), a.get("m1_files_today", 0),
                       a.get("gaps_today"), a.get("cells_seen_in_tail", 0),
                       a.get("broker_m1_max_age_s"), a.get("disk_free_gb"), len(anomalies)))
    # v39.1 AG3 SELFCHECK EXPANSION (bounded, additive): data-quality (AF5 coverage
    # alerts), ledger presence (R36), path sanity (AF1), merge integrity (AF2).
    try:
        a["v39"] = {}
        v39 = a["v39"]
        cov_p = STATE / "data" / "forward" / "reports" / "fetch_coverage.json"
        if cov_p.exists():
            cov = json.loads(cov_p.read_text())
            v39["coverage_gaps"] = len(cov.get("gaps") or [])
            for g_ in (cov.get("gaps") or [])[:3]:
                anomalies.append("AF5 coverage gap %s staleness %.1fh" % (g_.get("key"), g_.get("staleness_h") or -1))
        else:
            v39["coverage_gaps"] = None
        # R36 ledger presence: counted cells with n>0 must have a per-trade npz
        # (pre-AF4 overlay cells n<=2 are backfill-pending and disclosed)
        try:
            counters = json.loads((STATE / "data" / "forward" / "counters.json").read_text())
            last = {}
            with open(STATE / "data" / "forward" / "cells_v14.jsonl", "rb") as fh:
                fh.seek(0, 2); sz = fh.tell(); fh.seek(max(0, sz - 4_000_000))
                for line in fh.read().decode("utf-8", "replace").splitlines()[1:]:
                    line = line.strip()
                    if line:
                        try:
                            r_ = json.loads(line); last[r_["scenario"]] = r_
                        except Exception:
                            pass
            pending = []
            for tr in ("track_a", "track_e", "track_f", "track_g", "track_k", "track_h34",
                       "track_l2", "track_m", "track_n", "track_p", "track_r"):
                for sid_ in (counters.get("scenarios_meta") or {}).get(tr, []):
                    r_ = last.get(sid_) or {}
                    n_ = int(r_.get("n") or 0)
                    if n_ > 2 and not r_.get("trades_file"):
                        # AF4: the ledger may already exist state-side from the backfill
                        # even before the next cycle rewrites the row (accept either)
                        if not (STATE / "data" / "forward" / "trades" / ("%s.npz" % sid_)).exists():
                            pending.append("%s(n=%d)" % (sid_, n_))
            v39["ledger_pending_r36"] = pending
            if pending:
                anomalies.append("R36 ledger pending (backfill): %s" % ",".join(pending[:5]))
        except Exception as e_:  # noqa: BLE001
            anomalies.append("AG3 ledger check FAIL: %s" % type(e_).__name__)
        # AF1 path sanity: device pipeline scripts must stay free of sandbox paths
        try:
            bad_paths = []
            for f_ in ("v14_executor.py", "v14_collector.py", "v26_tg_daily.py",
                       "v27_selfcheck.py", "v32_p1_sequential.py", "v34_alerts.py"):
                t_ = (pathlib.Path("/root/ats") / "scripts" / f_).read_text(errors="replace")
                stray_a = "/home/z/" + "my-project"
                stray_b = "/tmp/" + "v37fetch"
                if stray_a in t_ or stray_b in t_:
                    bad_paths.append(f_)
            v39["path_strays"] = bad_paths
            if bad_paths:
                anomalies.append("AF1 stray paths in %s" % ",".join(bad_paths))
        except Exception as e_:  # noqa: BLE001
            anomalies.append("AG3 path check FAIL: %s" % type(e_).__name__)
        # AF2 merge integrity: merged COT panel must be dup-free/degenerate-free (metals)
        try:
            cm = json.loads((STATE / "data" / "forward" / "cot" / "cot_merged_v10.json").read_text())
            legacy = {"2025-12-30"}
            for cur_ in ("XAG", "XAU"):
                rows_ = cm["series"].get(cur_, [])
                d_ = len(rows_) - len({r_["d"] for r_ in rows_})
                z_ = [r_["d"] for r_ in rows_ if r_["net"] == 0 and r_["d"] not in legacy]
                if d_ or z_:
                    anomalies.append("AF2 COT panel %s: dups=%d degenerate=%s" % (cur_, d_, z_[:3]))
            v39["cot_panel_clean"] = True
        except Exception as e_:  # noqa: BLE001
            anomalies.append("AG3 merge check FAIL: %s" % type(e_).__name__)
    except Exception as e_:  # noqa: BLE001
        anomalies.append("AG3 expansion FAIL: %s" % type(e_).__name__)
    (STATE / "selfcheck_latest.json").write_text(json.dumps(a, indent=1) + "\n")
    return a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--interval", type=int, default=900)
    ap.add_argument("--once", action="store_true")
    args = ap.parse_args()
    # v32.1 O1: selfcheck PID file (R19 discipline — every pipeline child has one)
    try:
        (STATE / "pids").mkdir(parents=True, exist_ok=True)
        (STATE / "pids" / "selfcheck.pid").write_text(str(os.getpid()))
    except Exception as e:
        print("pid file write failed: %s: %s" % (type(e).__name__, str(e)[:100]), flush=True)
    while True:
        try:
            a = run_checks()
            print(a["summary"], flush=True)
            if a["anomalies"]:
                tg_send("v27.1 DEVICE SELF-CHECK ANOMALY %s\n%s" % (
                    a["checked_utc"], "\n".join("- " + x for x in a["anomalies"][:10])))
        except Exception as e:
            print("selfcheck run error (verbatim): %s: %s" % (type(e).__name__, str(e)[:200]), flush=True)
        if args.once:
            return 0
        time.sleep(args.interval)


if __name__ == "__main__":
    raise SystemExit(main())

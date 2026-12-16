#!/usr/bin/env python3
"""PHASE 2P Z1 — UNDER-POWER DIAGNOSIS (honest, artifact-traced).

For every Track A/B/C scenario: latest forward row from cells_v14.jsonl
(last row per scenario = latest executor cycle), TF, forward bars, forward
signal counts (trades_forward), plus portfolio gate rejections from
portfolio_v14.json. Computes observed accrual rates and honest
time-to-200-forward-trades estimates at current rates.

NO strategy change, NO bar change: diagnosis only.
"""
import json, pathlib, collections, sys

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
FWD = ROOT / "data" / "forward"

TRACK_A = ["V10-017850", "V10-017900", "V10-017853"]
TRACK_B = ["V10-022206", "V10-022208", "V10-022211", "V10-022212", "V10-022223",
           "V10-022226", "V10-022227", "V10-026129", "V10-026130", "V10-026133",
           "V10-026134", "V10-026168", "V10-026169", "V10-026179"]
TRACK_C = ["V10-022762", "V10-022771", "V10-022775", "V10-022785", "V10-022786",
           "V10-022790", "V10-022791", "V10-017311", "V10-017315", "V10-017316",
           "V10-017320", "V10-017321", "V10-019282", "V10-019283", "V10-019296",
           "V10-019305", "V10-019306", "V10-019311"]

fwd_start_epoch = 1797094434  # 2026-12-12T16:53:54Z (prereg_v14)
now_epoch = json.loads((FWD / "collector_heartbeat.json").read_text())
hb = json.loads((FWD / "collector_heartbeat.json").read_text())
now_epoch = hb["utc"]

# latest row per scenario from cells_v14.jsonl (executor appends every cycle)
latest = {}
with open(FWD / "cells_v14.jsonl") as fh:
    for line in fh:
        try:
            r = json.loads(line)
        except Exception:
            continue
        sid = r.get("scenario")
        if sid:
            latest[sid] = r  # later lines overwrite => latest

pf = json.loads((FWD / "counters.json").read_text()).get("forward_execution", {})

def tf_minutes(tf):
    return {"m1": 1, "m5": 5, "m15": 15, "m30": 30, "h1": 60, "h4": 240, "d1": 1440}[tf]

# forward elapsed hours (from heartbeat utc)
import datetime as dt
now_dt = dt.datetime.strptime(now_epoch, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
elapsed_h = (now_dt - dt.datetime.fromtimestamp(fwd_start_epoch, dt.timezone.utc)).total_seconds() / 3600.0

out = {"generated_utc": now_epoch, "forward_elapsed_hours": round(elapsed_h, 2),
       "forward_start_utc": "2026-12-12T16:53:54Z", "tracks": {}, "portfolio": {}}

print("forward elapsed: %.1f hours (%.2f days)" % (elapsed_h, elapsed_h / 24.0))
print()
rows_out = []
for track, ids in (("track_a", TRACK_A), ("track_b", TRACK_B), ("track_c", TRACK_C)):
    print("=== %s ===" % track)
    tt = []
    for sid in ids:
        r = latest.get(sid, {})
        tf = r.get("tf", "?")
        fb = r.get("forward_bars", 0)
        n = r.get("trades_forward", r.get("n", 0))
        # accrual rate: signals per day observed in forward window
        rate_per_day = n / max(elapsed_h / 24.0, 1e-9)
        t200_days = (200 / rate_per_day) if n > 0 and rate_per_day > 0 else None
        row = {"scenario": sid, "symbol": r.get("symbol"), "tf": tf,
               "forward_bars": fb, "forward_trades": n,
               "wr": r.get("win_rate"), "pf": r.get("profit_factor"),
               "exp_R": r.get("expectancy_R"),
               "rate_per_day": round(rate_per_day, 3) if n else 0.0,
               "days_to_200_at_rate": round(t200_days, 1) if t200_days else None}
        tt.append(row)
        print("  %s %-8s %-4s bars=%-5d fwd_trades=%-3d rate=%.2f/day %s"
              % (sid, row["symbol"] or "?", tf, fb, n, row["rate_per_day"],
                 ("t200=%.0fd" % t200_days) if t200_days else "t200=NEVER-AT-0"))
    out["tracks"][track] = tt

# portfolio gate rejections (latest)
pm = pf.get("portfolio", {})
out["portfolio"] = {"n": pm.get("n"), "rejected": pm.get("rejected"),
                    "rejection_reasons": pm.get("rejection_reasons"),
                    "kill_switch": pm.get("kill_switch"), "limits": pm.get("limits")}
out["portfolio"]["forward_execution_block"] = pf
print("pooled A+B exec: n=%s rejected=%s reasons=%s kill=%s"
      % (pf.get("n"), pf.get("rejected"), pf.get("rejection_reasons"), pf.get("kill_switch")))
out["pool_note"] = ("counters.json forward_execution = POOLED Track A+B sim; "
                    "per-cell raw forward signals live in cells_v14.jsonl; "
                    "metrics_and_save(save_trades=n>=30) means cells with <30 forward "
                    "signals carry no trades_file and contribute 0 rows to the pooled "
                    "sim (mechanic disclosed verbatim in Z1; NOT silently changed)")

# raw-signal vs accepted gap for Track A (why forward_paper=0 despite m15 cell signals)
out["diagnosis_verbatim"] = {}
for track in ("track_a", "track_b", "track_c"):
    sigs = sum(r["forward_trades"] for r in out["tracks"][track])
    acc = out["portfolio"].get(track, {}).get("n", 0)
    out["diagnosis_verbatim"][track] = {
        "raw_forward_signals_all_cells": sigs,
        "portfolio_accepted_after_gates": acc,
        "gate_rejections": out["portfolio"].get(track, {}).get("rejection_reasons", {})}

dest = FWD / "reports"
dest.mkdir(exist_ok=True)
p = dest / "v25_z1_underpower_diagnosis.json"
p.write_text(json.dumps(out, indent=1) + "\n")
print("\nwrote", p)

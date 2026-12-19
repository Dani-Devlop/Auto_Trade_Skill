#!/usr/bin/env python3
"""PHASE 3L (v31) IC1/IC4 — GATE-FIRE MONITORING + GATE DISTANCES DAILY (R50/R44).

Reads committed forward state ONLY (data/forward/counters.json, cells_v14.jsonl,
heartbeats) and emits per-cell distances to the n>=30 verdict gate + honest ETA in
DEVICE-ACTIVE days (no accrual while device dark, so ETA date = resume date + days).
NEVER pre-applies a verdict (R50: pre-staged gates fire ONLY on live cross; this
monitor reports distances, it does not judge). Scrubbed output (TG-safe).

Rate method (pre-declared here, no post-hoc freedom):
  rate = n_cell / active_days(track window)   [active window = track bound/forward_start
  -> last device data ts]; dist = 30 - n; days_needed = dist / rate (rate<=0 -> None);
  ETA_date = RESUME_DATE + days_needed (day-for-day slip per dark day, disclosed).

Usage: python3 scripts/v313l_gate_monitor.py [--resume 2026-12-19]
Writes: data/forward/reports/v313l_gate_distances.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
FWD = ROOT / "data" / "forward"
MIN_N = 30  # per-cell verdict gate (R10 unchanged)

# Track window anchors: (track, bound_iso, cells_key, label)
TRACKS = [
    ("track_a", "2026-12-12T16:53:54Z", "track_a_cells_forward",
     "A (campaign forward_start; counted under forward_start 2026-12-12)"),
    ("track_e", "2026-12-12T16:53:54Z", "track_e_cells_forward",
     "E (own forward_start=first post-refresh cycle; window conservatively=forward_start)"),
    ("track_f", "2026-12-17T09:32:37Z", "track_f_cells_forward", "F"),
    ("track_h34", "2026-12-17T20:15:24Z", "track_h34_cells_forward", "H34"),
    ("track_k", "2026-12-17T20:15:24Z", "track_k_cells_forward", "K"),
]

PRESTAGED = {
    "V10-017853": "A-017853 auto-REJECT pre-declared v39.1 (DD-breach, checkpoint 03); "
                  "fires ONLY at first live n>=30 checkpoint (R50) — monitor does NOT apply it",
}


def parse_iso(s: str) -> dt.datetime:
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)


def last_device_utc() -> tuple[str, str]:
    """Last device data timestamp = max(commit touching cells_v14, heartbeats)."""
    best = None
    src = ""
    for name, key in (("collector_heartbeat.json", "utc"),
                      ("forward_service_heartbeat.json", "utc")):
        p = FWD / name
        if p.exists():
            try:
                u = json.loads(p.read_text()).get(key)
                if u:
                    t = parse_iso(u)
                    if best is None or t > best:
                        best, src = t, name
            except Exception:
                pass
    # last commit touching cells_v14.jsonl (device checkpoint cadence)
    import subprocess
    out = subprocess.run(
        ["git", "log", "-1", "--format=%cI", "--", "data/forward/cells_v14.jsonl"],
        cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if out:
        t = dt.datetime.fromisoformat(out.replace("Z", "+00:00"))
        if best is None or t > best:
            best, src = t, "git(cells_v14.jsonl)"
    return best.strftime("%Y-%m-%dT%H:%M:%SZ") if best else "UNKNOWN", src


def latest_cells() -> dict:
    last = {}
    p = FWD / "cells_v14.jsonl"
    if not p.exists():
        return last
    with open(p, "r", errors="replace") as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            sid = r.get("scenario")
            if sid:
                last[sid] = r
    return last


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resume", default=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
                    help="assumed device resume date for ETA (default: today)")
    args = ap.parse_args()
    counters = json.loads((FWD / "counters.json").read_text())
    cells = latest_cells()
    last_utc, last_src = last_device_utc()
    last_dt = parse_iso(last_utc)
    resume = dt.datetime.strptime(args.resume, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
    rows, now = [], dt.datetime.now(dt.timezone.utc)

    for track, bound_iso, key, label in TRACKS:
        bound = parse_iso(bound_iso)
        active_d = (last_dt - bound).total_seconds() / 86400.0
        if active_d <= 0:
            active_d = 0.0
        ccells = counters.get(key, {})
        n_track = counters.get(track.replace("track_", "track_") + "_trades_forward",
                               sum(ccells.values()))
        for sid, n in sorted(ccells.items()):
            dist = max(0, MIN_N - n)
            rate = (n / active_d) if active_d > 0 else 0.0
            days = (dist / rate) if rate > 0 and dist > 0 else (0.0 if dist == 0 else None)
            eta = (resume + dt.timedelta(days=days)).strftime("%Y-%m-%d") if days is not None else None
            cell = cells.get(sid, {})
            rows.append({
                "track": track, "scenario": sid, "n": n, "dist_to_30": dist,
                "rate_per_active_day": round(rate, 4) if rate else 0.0,
                "days_needed_active": round(days, 2) if days is not None else None,
                "eta_date_if_resume": eta,
                "prestaged": PRESTAGED.get(sid, ""),
                "forward_bars": cell.get("forward_bars"), "wr": cell.get("win_rate"),
                "pf": cell.get("profit_factor"), "exp_R": cell.get("expectancy_R"),
            })

    out = {
        "generated_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "phase": "3L IC1/IC4 gate-fire monitoring + gate distances daily",
        "last_device_data_utc": last_utc,
        "last_device_data_source": last_src,
        "device_silence_hours": round((now - last_dt).total_seconds() / 3600.0, 2),
        "device_dark_note": "no accrual while device dark; ETA date = resume date + "
                            "days_needed (DEVICE-ACTIVE days); day-for-day slip per dark day",
        "min_n_gate": MIN_N,
        "r50_note": "pre-staged gates fire ONLY on live cross; this monitor NEVER "
                    "pre-applies a verdict (R50); no promotion; no orders",
        "resume_assumed": args.resume,
        "counters_invariants": {
            "historical_replays_total_all_phases": counters.get("historical_replays_total_all_phases"),
            "forward_demo_trades": counters.get("forward_demo_trades"),
            "never_summed": counters.get("forward_and_historical_never_summed"),
        },
        "cells": rows,
    }
    dest = FWD / "reports" / "v313l_gate_distances.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")

    # TG-ready scrubbed summary (numbers trace to counters.json + cells_v14.jsonl)
    lines = ["3L IC4 GATE DISTANCES (device dark %.1fh; last data %s)"
             % (out["device_silence_hours"], last_utc)]
    for r in rows:
        eta = r["eta_date_if_resume"] or "n/a(rate0)"
        lines.append("  %s n=%d dist=%d rate=%.2f/d eta≈%s%s"
                     % (r["scenario"], r["n"], r["dist_to_30"], r["rate_per_active_day"],
                        eta, " [PRESTAGED-REJECT armed]" if r["prestaged"] else ""))
    lines.append("R50: fire-on-live-cross only; no verdicts pre-applied; no orders")
    print("\n".join(lines))
    print("\nwrote %s" % dest.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

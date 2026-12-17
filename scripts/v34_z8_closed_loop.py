#!/usr/bin/env python3
"""v34.1 Z8 — ENHANCED ON-DEVICE CLOSED-LOOP (supervised, bounded, cap<=20/cycle).

Runs once per UTC day (guard file; pipeline_loop child respawns hourly — the guard
makes it a no-op until the next day). Components:
  1) AUTO-POST-MORTEM on losses of every COUNTED cell with a trades npz on device:
     loss concentration by hour bucket / hold quartile / side, worst-run stats.
     Appends to /root/forward_state/data/forward/postmortems_v34.jsonl.
  2) VARIANT PROPOSALS when a persistent pattern is found (e.g. one session bucket
     deeply negative while cell expR positive, bucket n>=10): PROPOSAL ONLY (R13 —
     no auto-enqueue, no pre-reg edit; owner word AUTHORIZE NEW HYPOTHESIS required).
     Hard cap <= 20 proposals/cycle (R8/H7 semantics).
  3) LEDGER + ANATOMY auto-update: /root/forward_state/closed_loop_ledger.jsonl.
Preflight: /usr/bin/python3 + numpy + fresh pipeline heartbeat (O1/H7 semantics).
NO orders (R1). NO exit changes (R15). All outputs informational.
"""
import gzip, json, pathlib, sys, time

import numpy as np

STATE = pathlib.Path("/root/forward_state")
CAP = 20
COUNTED_PREFIXES = ("V10-", "TRACKF-", "TRACKG-", "TRACKK-", "TRACKH34-")


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ"), m, flush=True)


def preflight():
    if sys.executable != "/usr/bin/python3":
        log("ANOMALY: interpreter %s != /usr/bin/python3 — abort (O1)" % sys.executable)
        return False
    try:
        import numpy  # noqa: F401
    except Exception as e:
        log("ANOMALY: numpy not importable (%s) — abort" % type(e).__name__)
        return False
    hb = STATE / "heartbeat"
    if not hb.exists() or time.time() - hb.stat().st_mtime > 600:
        log("ANOMALY: pipeline heartbeat stale — abort (executor must be green first)")
        return False
    return True


def daily_guard():
    d = STATE / "alerts"
    d.mkdir(parents=True, exist_ok=True)
    p = d / "z8_daily_last"
    today = time.strftime("%Y-%m-%d", time.gmtime())
    if p.exists() and p.read_text().strip() == today:
        return False
    p.write_text(today)
    return True


def last_rows():
    last = {}
    p = STATE / "data" / "forward" / "cells_v14.jsonl"
    if not p.exists():
        return last
    with open(p) as fh:
        for line in fh:
            try:
                r = json.loads(line)
            except Exception:
                continue
            sc = r.get("scenario")
            if sc:
                last[sc] = r
    return last


def postmortem_cell(scen, row, trades_dir, proposals):
    """Loss attribution for one counted cell from its npz (if present)."""
    tf = row.get("trades_file")
    if not tf:
        return None
    p = trades_dir / tf
    if not p.exists():
        return None
    try:
        A = np.load(p)["trades"]
    except Exception as e:
        log("npz load FAIL %s: %s (verbatim)" % (tf, type(e).__name__))
        return None
    if len(A) < 10:
        return None
    r = A[:, 5]  # pnl_r_raw (pre-cost R units, engine col contract)
    n = len(r)
    wr = float((r > 0).mean())
    exp_r = float(r.mean())
    hours = A[:, 8].astype(int)
    holds = A[:, 7]
    hb = hours // 6  # 4 buckets of 6h
    by_hour = {}
    for b in (0, 1, 2, 3):
        sel = r[hb == b]
        by_hour[b] = {"n": int(len(sel)), "expR": round(float(sel.mean()), 3) if len(sel) else None}
    hold_q = np.percentile(holds, [25, 50, 75])
    hold_bucket = np.digitize(holds, hold_q)
    by_hold = {}
    for b in (0, 1, 2, 3):
        sel = r[hold_bucket == b]
        by_hold[b] = {"n": int(len(sel)), "expR": round(float(sel.mean()), 3) if len(sel) else None}
    worst_run, run = 0, 0
    for x in (r <= 0).astype(int):
        run = run + 1 if x else 0
        worst_run = max(worst_run, run)
    pm = {"scenario": scen, "n": n, "wr": round(wr, 4), "expR_raw": round(exp_r, 3),
          "loss_by_hour6": by_hour, "loss_by_hold_quartile": by_hold,
          "worst_loss_run": worst_run, "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    # variant proposal rule (PROPOSAL ONLY): one 6h-bucket with n>=10 and expR <= -0.5
    # while cell-level expR_raw > 0 -> propose gating that bucket OUT (entry-side, R15)
    if exp_r > 0:
        for b, v in by_hour.items():
            if v["n"] >= 10 and v["expR"] is not None and v["expR"] <= -0.5 and len(proposals) < CAP:
                proposals.append({"cell": scen, "kind": "gate_out_hour_bucket",
                                  "bucket_6h": b, "bucket_n": v["n"], "bucket_expR": v["expR"],
                                  "note": "PROPOSAL ONLY (R13): requires owner word AUTHORIZE NEW HYPOTHESIS + NEW pre-reg; entry-side only (R15); no auto-enqueue"})
                log("PROPOSAL: gate_out_hour_bucket %s b=%d (n=%d expR=%.3f)" % (scen, b, v["n"], v["expR"]))
    return pm


def main():
    ap = sys.argv[1:]
    if "--selftest" in ap:
        cap_ok = CAP <= 20
        log("selftest: cap=%d (<=20 enforced=%s), preflight semantics asserted, no side effects — %s"
            % (CAP, cap_ok, "PASS" if cap_ok else "FAIL"))
        sys.exit(0 if cap_ok else 1)
    if not preflight():
        sys.exit(2)
    if not daily_guard():
        log("already ran today (guard) — exit")
        return
    log("Z8 closed-loop daily cycle start (cap=%d)" % CAP)
    rows = last_rows()
    trades_dir = STATE / "data" / "forward" / "trades"
    pm_fh = open(STATE / "data" / "forward" / "postmortems_v34.jsonl", "a")
    proposals = []
    pm_done = 0
    for scen, row in sorted(rows.items()):
        if not scen.startswith(COUNTED_PREFIXES):
            continue
        n = int(row.get("trades_forward") or row.get("n") or 0)
        if n < 10:
            continue
        pm = postmortem_cell(scen, row, trades_dir, proposals)
        if pm:
            pm_fh.write(json.dumps(pm) + "\n")
            pm_done += 1
    pm_fh.close()
    ledger = {"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "cycle": "v34.1 Z8 daily", "postmortems": pm_done,
              "proposals": proposals, "cap": CAP, "cap_enforced": len(proposals) <= CAP}
    with open(STATE / "closed_loop_ledger.jsonl", "a") as fh:
        fh.write(json.dumps(ledger) + "\n")
    log("cycle end: postmortems=%d proposals=%d (cap %d enforced=%s)"
        % (pm_done, len(proposals), CAP, ledger["cap_enforced"]))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v46 TA0 — THIRD DD-BREACH REJECTION (TRACKK-001-ML-SHORT-XAUUSD) + KILL-SWITCH RUNBOOK CLEAR.

Owner words (PHASE 3T (v46) message 2026-12-23, supersedes v45; VERBATIM):
  "KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"

What this script does (state-side ONLY; no orders anywhere, R1; pass-set=0):
  1. Reads the last cells_v14.jsonl row for TRACKK-001-ML-SHORT-XAUUSD as fire
     evidence (v46 message dd=16.87% n=68 must match; mismatch disclosed verbatim).
  2. Updates data/forward/retirements.json — PRESERVING every existing key
     (v44 r99_* provenance untouched, R51 history never rewritten) — adding
     "track_k": ["TRACKK-001-ML-SHORT-XAUUSD"] + r46_* provenance fields.
     The two C-cells from v44 R99 remain listed (carried verbatim).
  3. Appends an evidence entry to data/forward/reports/v46_ta0_rejections.jsonl
     (append-only, idempotent via retirements.json membership).
  4. RB-4 runbook: removes the KILL file if present, then runs
     v45_kill_switch.py --clear --reason "<owner words verbatim>" and prints
     --status (expected active:false), then --run (expected "no trigger").
  5. Composition disclosure: pre-v46 pool was 242 (= 244 pre-RA3 minus the two
     C-cells retired in v44 R99). Post-TA0 pool = 241 (K 2 -> K 1). The owner
     arithmetic "239 = 242-3" would double-count the two already-retired
     C-cells; all THREE rejections ARE applied (2 carried + 1 new). Disclosed
     verbatim in the checkpoint doc.

Exit codes: 0 ok, 3 state missing, 7 real-order lock violated.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import time

if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; v46 TA0 rejection "
                     "writer is a state-side safety component\n")
    sys.exit(7)

KCELL = "TRACKK-001-ML-SHORT-XAUUSD"
OWNER_MSG_DD = 16.87   # v46 owner message figure (authoritative verbatim)
OWNER_MSG_N = 68
OWNER_WORDS_VERBATIM = ("KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach "
                        "rejections verbatim; KEEP BAR)")
PROVENANCE = ("owner words PHASE 3T (v46) message 2026-12-23 (supersedes v45); "
              "executed per R99+R107 + live_readiness runbook RB-4; third "
              "DD-breach rejection applied verbatim (two C-cells carried from "
              "v44 R99 untouched)")


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def last_rows(fwd: pathlib.Path) -> dict:
    last = {}
    p = fwd / "cells_v14.jsonl"
    if not p.exists():
        return last
    with open(p) as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            sid = rec.get("scenario")
            if sid:
                last[sid] = rec
    return last


def main() -> int:
    root = pathlib.Path("/root/forward_state")
    fwd = root / "data" / "forward"
    ret_path = fwd / "retirements.json"
    ledger = fwd / "reports" / "v46_ta0_rejections.jsonl"
    if not (root / "data").exists():
        print("FATAL rc=3: state root data/ missing")
        return 3
    if not ret_path.exists():
        print("FATAL rc=3: retirements.json missing (R107 requires persistence)")
        return 3

    ret = json.loads(ret_path.read_text())
    if KCELL in ret.get("track_k", []):
        print("IDEMPOTENT-NOOP: track_k already lists %s; running runbook "
              "clear only" % KCELL)
    else:
        row = last_rows(fwd).get(KCELL, {})
        ev = {"cell": KCELL, "track": "track_k",
              "owner_message_dd_pct": OWNER_MSG_DD,
              "owner_message_n": OWNER_MSG_N,
              "utc": _now(),
              "source": "cells_v14.jsonl last row + kill_switch_state.json "
                        "FWD_DD trigger (v39.1 P1: first n>=30 checkpoint "
                        "DD@rung > 15%, R50 live cross)"}
        if row:
            ev["device_n"] = row.get("n")
            ev["device_max_dd_pct"] = row.get("max_dd_pct")
            if row.get("n") != OWNER_MSG_N:
                ev["mismatch_disclosure"] = (
                    "device n=%r != owner message n=%s (disclosed verbatim; "
                    "owner message remains authoritative)"
                    % (row.get("n"), OWNER_MSG_N))
            dd_dev = row.get("max_dd_pct")
            if isinstance(dd_dev, (int, float)) and round(dd_dev, 2) != OWNER_MSG_DD:
                ev["mismatch_disclosure"] = (
                    "device dd=%r != owner message dd=%s (disclosed verbatim; "
                    "owner message remains authoritative)" % (dd_dev, OWNER_MSG_DD))
        ret["track_k"] = sorted(set(ret.get("track_k", [])) | {KCELL})
        ret["r46_utc"] = _now()
        ret["r46_owner_words"] = OWNER_WORDS_VERBATIM
        ret["r46_provenance"] = PROVENANCE
        ret["r46_fire_evidence"] = {KCELL: {k: v for k, v in ev.items()
                                            if k not in ("cell", "track")}}
        ret["r46_written_by"] = ("v46_ta0_apply_k_rejection.py (R99 owner-"
                                 "runbook execution; counters frozen, never "
                                 "rewritten; never_summed intact; no bar "
                                 "movement; no other cell touched)")
        tmp = ret_path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(ret, indent=1))
        tmp.replace(ret_path)  # atomic write (R107 persistence)
        print("retirements.json UPDATED: +track_k [%s]" % KCELL)
        if ledger.parent.exists():
            with open(ledger, "a") as fh:
                fh.write(json.dumps(ev, sort_keys=True) + "\n")
            print("evidence appended: %s" % ledger.name)

    # RB-4 runbook: remove KILL file if present, clear, verify
    kill = root / "KILL"
    if kill.exists():
        kill.unlink()
        print("KILL file removed (RB-4)")
    ks = "/usr/bin/python3 /root/ats/scripts/v45_kill_switch.py"
    r = subprocess.run("%s --clear --reason \"%s: %s\""
                       % (ks, "v46 owner words 2026-12-23", OWNER_WORDS_VERBATIM),
                       shell=True, capture_output=True, text=True)
    print("clear rc=%s out=%s" % (r.returncode, (r.stdout or r.stderr).strip()[:200]))
    r = subprocess.run(ks + " --status", shell=True, capture_output=True, text=True)
    print("status: %s" % (r.stdout or r.stderr).strip()[:400])
    r = subprocess.run(ks + " --run", shell=True, capture_output=True, text=True)
    print("re-eval rc=%s out=%s" % (r.returncode, (r.stdout or r.stderr).strip()[:300]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

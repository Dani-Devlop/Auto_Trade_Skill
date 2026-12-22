#!/usr/bin/env python3
"""v44 R99 — OWNER-WORD DD-BREACH REJECTIONS + KILL-SWITCH RUNBOOK CLEAR.

Owner words (PHASE 3R (v44) message 2026-12-22, supersedes v43; VERBATIM):
  "KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"

What this script does (state-side ONLY; no orders anywhere, R1; pass-set=0):
  1. Reads the last cells_v14.jsonl row per rejected scenario as fire evidence
     (if present; absence is disclosed, the owner message dd figures remain
     authoritative verbatim).
  2. Updates data/forward/retirements.json — PRESERVING every existing key —
     adding the two owner-rejected cells under "track_c" (counters FROZEN,
     never rewritten; never_summed intact; no bar movement; no other cell
     touched; R99).
  3. Appends an evidence entry to data/forward/reports/v44_r99_rejections.jsonl
     (append-only, idempotent via retirements.json membership).
  4. RB-4 runbook: removes the KILL file if present, then runs
     v45_kill_switch.py --clear --reason "<owner words verbatim>" and prints
     --status (expected active:false).

The executor + kill-switch evaluator honor retirements.json via the v44 R99
patches (select_scenarios retired_all + FWD_DD retirement skip), so the clear
STICKS while the 15% DD bar stays UNCHANGED on every non-retired cell.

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
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; R99 rejection "
                     "writer is a state-side safety component\n")
    sys.exit(7)

REJECTED_CELLS = ["V10-019296", "V10-022762"]
OWNER_WORDS_VERBATIM = ("KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach "
                        "rejections verbatim; KEEP BAR)")
PROVENANCE = ("owner words PHASE 3R (v44) message 2026-12-22 (supersedes v43); "
              "executed per R99 + live_readiness runbook RB-4")
TRACK = "track_c"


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


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    root = pathlib.Path(argv[argv.index("--root") + 1]) if "--root" in argv \
        else pathlib.Path("/root/forward_state")
    fwd = root / "data" / "forward"
    ret_path = fwd / "retirements.json"
    ledger = fwd / "reports" / "v44_r99_rejections.jsonl"
    if not (root / "data").exists():
        print("state missing: %s (no-op, rc=3)" % root)
        return 3

    rows = last_rows(fwd)
    evidence = {}
    for sid in REJECTED_CELLS:
        r = rows.get(sid)
        evidence[sid] = ({"n": r.get("n"), "dd_pct": r.get("max_dd_pct"),
                          "source": "cells_v14.jsonl last row"} if r else
                         {"n": None, "dd_pct": None,
                          "source": "not-in-current-ledger; owner message "
                                    "verbatim dd: V10-019296 34.22%, "
                                    "V10-022762 72.38% (> 15% bar)"})

    cfg = {}
    if ret_path.exists():
        try:
            cfg = json.loads(ret_path.read_text())
        except ValueError:
            cfg = {}
    existing = list(cfg.get(TRACK, []))
    newly = [s for s in REJECTED_CELLS if s not in existing]
    if newly:
        existing.extend(newly)
    cfg.update({
        TRACK: existing,
        "r99_frozen_utc": _now(),
        "r99_owner_words": OWNER_WORDS_VERBATIM,
        "r99_provenance": PROVENANCE,
        "r99_fire_evidence": evidence,
        "r99_written_by": "v44_r99_apply_rejections.py (R99 owner-runbook "
                          "execution; counters frozen, never rewritten; "
                          "never_summed intact; no bar movement)",
    })
    fwd.mkdir(parents=True, exist_ok=True)
    ret_path.write_text(json.dumps(cfg, indent=1) + "\n")
    print("retirements.json updated: %s=%s (newly added: %s)"
          % (TRACK, existing, newly or "none (idempotent)"))

    if newly or not ledger.exists():
        ledger.parent.mkdir(parents=True, exist_ok=True)
        entry = {"action": "R99_REJECT", "track": TRACK,
                 "scenarios": REJECTED_CELLS, "utc": _now(),
                 "owner_words": OWNER_WORDS_VERBATIM, "provenance": PROVENANCE,
                 "evidence": evidence, "bar_unchanged_pct": 15.0,
                 "written_by": "v44_r99_apply_rejections.py"}
        with open(ledger, "a") as fh:
            fh.write(json.dumps(entry, sort_keys=True) + "\n")
        print("ledger appended: %s" % ledger.name)
    else:
        print("ledger unchanged (idempotent re-run)")

    # RB-4 step 1: KILL file, if present, is removed per runbook.
    kill = root / "KILL"
    if kill.exists():
        kill.unlink()
        print("RB-4 step 1: KILL file removed (was present)")

    # RB-4 step 2: runbook clear with owner words verbatim.
    ks = pathlib.Path(__file__).resolve().parent / "v45_kill_switch.py"
    cmd = [sys.executable, str(ks), "--root", str(root),
           "--clear", "--reason", OWNER_WORDS_VERBATIM]
    rc = subprocess.run(cmd).returncode
    print("RB-4 step 2: v45_kill_switch --clear rc=%d" % rc)

    # RB-4 step 3: status proof.
    st = fwd / "kill_switch_state.json"
    try:
        cur = json.loads(st.read_text())
        print("RB-4 step 3: kill_switch_state active=%s utc=%s reasons=%s"
              % (cur.get("active"), cur.get("utc"), cur.get("reasons")))
    except Exception as exc:  # noqa: BLE001
        print("RB-4 step 3: status unreadable (%r)" % (exc,))
    return 0


if __name__ == "__main__":
    sys.exit(main())

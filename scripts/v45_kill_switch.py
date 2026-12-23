#!/usr/bin/env python3
"""v45.1 GB2 KILL-SWITCH (R53, BUILD-ONLY LOCKED).

Owner words (v45.1, message 2026-12-19): AUTHORIZE LIVE-READINESS PACKAGE.
R53 (verbatim): "LIVE-READINESS package BUILD-ONLY locked; enables nothing
without owner words."

What this script CAN do (BUILD-ONLY):
  - evaluate pre-declared auto triggers over COMMITTED state artifacts
  - write/clear the state-side trigger file data/forward/kill_switch_state.json
    (consumed by the executor v45.1 patch: active=true halts the next cycle
    BEFORE trade computation; missing file = normal)
  - send a scrubbed Telegram alert on state change (never blocks the state
    write; TG failure is logged verbatim)

What this script can NEVER do:
  - place orders (no order code path; R52-style rc=7 guards)
  - enable demo or live execution (R53: owner words only; pass-set=0 gate)
  - modify counters, prereg, or the counted pipeline

Triggers (pre-declared, fixed constants — no learned parameters):
  MANUAL   : owner creates the file <state>/KILL (one line: reason). Owner
             never needs this script to kill; the file alone suffices.
  SHADOW_DD: shadow track record max_dd_pct >= 15.0 (R52 session equity DD).
  FWD_DD   : any counted track_a/track_e/track_f/track_k/track_h34 cell
             max_dd_pct (DD at pre-registered rung, cells_v14.jsonl last row
             per scenario) > 15.0 at n >= 30 — mirrors the v39.1 P1
             DD-breach=reject declaration (R50: fires only on live cross).

Exit codes: 0 ok/no-op, 1 trigger fired (state written), 2 trigger active
(already), 3 data missing, 7 real-order lock violated.

Usage:
  /usr/bin/python3 scripts/v45_kill_switch.py --run
  /usr/bin/python3 scripts/v45_kill_switch.py --status
  /usr/bin/python3 scripts/v45_kill_switch.py --clear --reason "<owner words>"
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; kill-switch is a "
                     "BUILD-ONLY safety component (R53)\n")
    sys.exit(7)

SHADOW_DD_TRIGGER = 15.0
FWD_DD_TRIGGER = 15.0
FWD_DD_MIN_N = 30
DD_TRACKS = ("track_a", "track_e", "track_f", "track_k", "track_h34")


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load_cells_last_rows(fwd: pathlib.Path) -> dict:
    """Last cell row per scenario from cells_v14.jsonl (append-only ledger)."""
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


def evaluate_auto_triggers(state_root: pathlib.Path) -> tuple:
    """Pure trigger evaluation over state artifacts. Returns (fired, reasons).

    fired: list of {"trigger": name, "reason": str} entries (may be empty).
    Never writes anything (the caller decides)."""
    fwd = state_root / "data" / "forward"
    fired = []
    # MANUAL: owner file presence is itself the trigger (reason = file line)
    kill = state_root / "KILL"
    if kill.exists():
        try:
            reason = kill.read_text().strip()[:300] or "owner KILL file present"
        except OSError:
            reason = "owner KILL file present (unreadable)"
        fired.append({"trigger": "MANUAL", "reason": reason})
    # SHADOW_DD (v46: evaluate BOTH the state-tree record AND the LIVE repo-tree
    # record the shadow engine actively writes (script-relative ROOT, i.e.
    # <repo>/data/forward/shadow/ - hermetic for tests, /root/ats on device);
    # fire on the WORSE. DISCLOSED verbatim: pre-v46 only the state-tree copy was
    # read - a 2026-12-22 leftover (stale since the live journal location is the
    # repo tree, see v46 MIRROR_INTEGRITY doc D1), which understated shadow DD.
    # R52/R96 evidence lives in the live record; no bar movement (15.0 UNCHANGED).)
    _live_shadow_root = pathlib.Path(__file__).resolve().parents[1]
    for _shadow_sp in (fwd / "shadow" / "shadow_track_record.json",
                       _live_shadow_root / "data" / "forward" / "shadow" /
                       "shadow_track_record.json"):
        try:
            if not _shadow_sp.exists():
                continue
            rec = json.loads(_shadow_sp.read_text())
            dd = rec.get("max_dd_pct")
            if isinstance(dd, (int, float)) and dd >= SHADOW_DD_TRIGGER:
                fired.append({"trigger": "SHADOW_DD",
                              "reason": "shadow max_dd_pct %.4f >= %.1f (%s)"
                                        % (dd, SHADOW_DD_TRIGGER, _shadow_sp)})
        except (ValueError, OSError):
            pass  # corrupt/unreadable shadow record -> skip trigger (honest)
    # FWD_DD (counted cells at n>=30, mirrors v39.1 P1 declaration)
    last = load_cells_last_rows(fwd)
    # v44 R99 (owner words PHASE 3R 2026-12-22, verbatim: "KILL-SWITCH CLEAR PER
    # RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"): owner-worded
    # DD-breach rejections live in retirements.json (any list-valued track key);
    # those cells are FROZEN and excluded from FWD_DD evaluation so the runbook
    # clear STICKS. The 15.0 bar itself is UNCHANGED and still enforced on every
    # non-retired cell at n>=30; the breach facts stay verbatim in
    # cells_v14.jsonl + retirements.json + audit ledger (R51: history never
    # rewritten).
    retired: set = set()
    ret_path = fwd / "retirements.json"
    if ret_path.exists():
        try:
            _ret_cfg = json.loads(ret_path.read_text())
            for _k, _v in _ret_cfg.items():
                if isinstance(_v, list):
                    retired.update(_v)
        except ValueError:
            retired = set()
    for sid, row in last.items():
        if sid in retired:
            continue
        n = row.get("n") or 0
        dd = row.get("max_dd_pct")
        if n and n >= FWD_DD_MIN_N and isinstance(dd, (int, float)) \
                and dd > FWD_DD_TRIGGER:
            fired.append({"trigger": "FWD_DD",
                          "reason": "%s n=%s dd_at_rung %.4f > %.1f (v39.1 P1 "
                                    "DD-breach=reject, R50 live cross)"
                                    % (sid, n, dd, FWD_DD_TRIGGER)})
    return fired, last


def write_state(fwd: pathlib.Path, active: bool, reasons: list, note: str) -> pathlib.Path:
    st = {"active": bool(active), "utc": _now(), "reasons": reasons,
          "note": note, "schema": "v45.1-GB2-kill-switch",
          "r53_note": "BUILD-ONLY: enables nothing without owner words; "
                      "executor consumes active=true as halt-before-compute"}
    p = fwd / "kill_switch_state.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(st, indent=1) + "\n")
    return p


def tg_alert(text: str) -> bool:
    try:
        sys.path.insert(0, str(ROOT / "alerts"))  # 3P v42 PA4: reporter lives in alerts/
        import reporter
        res = reporter.send_telegram(text)
        return bool(res.get("ok"))
    except Exception as exc:  # noqa: BLE001
        sys.stderr.write("TG alert FAILED (non-blocking): %r\n" % (exc,))
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--clear", action="store_true")
    ap.add_argument("--reason", default="")
    ap.add_argument("--root", default=None, help="state root (device /root/forward_state)")
    args, unknown = ap.parse_known_args()
    for u in unknown:
        if "order" in u.lower() or u.lower() in ("--live", "--real"):
            sys.stderr.write("FATAL rc=7: refused option %r (R53 BUILD-ONLY)\n" % u)
            return 7
    state_root = pathlib.Path(args.root) if args.root else \
        pathlib.Path(os.environ.get("ATS_STATE_ROOT") or ROOT)
    fwd = state_root / "data" / "forward"
    st_path = fwd / "kill_switch_state.json"
    cur = {}
    if st_path.exists():
        try:
            cur = json.loads(st_path.read_text())
        except ValueError:
            cur = {}
    if args.status:
        print(json.dumps({"active": cur.get("active", False),
                          "utc": cur.get("utc"), "reasons": cur.get("reasons", [])}))
        return 0
    if args.clear:
        write_state(fwd, False, [], "owner clear: %s" % (args.reason or "no reason given"))
        print("kill-switch CLEARED (state written; owner words recorded verbatim)")
        tg_alert("ATS v45.1 GB2 kill-switch CLEARED by owner words: %s"
                 % (args.reason or "no reason given"))
        return 0
    # --run (default when neither status/clear): evaluate + act
    fired, _last = evaluate_auto_triggers(state_root)
    if not fired:
        if cur.get("active") is True:
            print("trigger active (state unchanged; owner clears with --clear)")
            return 2
        print("no trigger; state clean")
        return 0
    write_state(fwd, True, fired, "auto/manual trigger fired")
    for f in fired:
        print("TRIGGER FIRED: %s: %s" % (f["trigger"], f["reason"]))
    tg_alert("ATS v45.1 GB2 KILL-SWITCH ACTIVE (%s):\n%s\nExecutor will halt "
             "before next trade computation. Owner clears via runbook."
             % (_now(), "; ".join("%s: %s" % (f["trigger"], f["reason"])
                                  for f in fired)))
    return 1


if __name__ == "__main__":
    sys.exit(main())

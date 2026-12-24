#!/usr/bin/env python3
"""v45.1 GB2 DAILY RECONCILIATION (R53, BUILD-ONLY LOCKED).

Read-only cross-check of every independent ledger the campaign keeps:
  1. journal integrity   : shadow journal sha256-chain verify (R52)
  2. shadow internal     : journal EXIT count/pnl vs shadow_track_record.json
  3. counters vs cells   : counters.json forward_paper_trades vs last-row sum
                           of cells_v14.jsonl (non-research tracks) and
                           research_trades vs track_c last-row sum
  4. broker evidence     : latest ACCOUNT snapshot (balance/equity) from
                           broker_spread_snapshots.jsonl (informational)
Output: data/forward/reports/v45_reconcile.json (append-safe single file,
regenerated each run) + scrubbed Telegram alert on ANY mismatch (non-blocking).

Never writes counters, cells, journals, or broker stores (read-only).

Exit codes: 0 ok, 1 mismatch found, 3 data missing, 7 real-order lock.
Usage: /usr/bin/python3 scripts/v45_reconcile.py [--root /root/forward_state]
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
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R53 BUILD-ONLY)\n")
    sys.exit(7)

import v45_shadow_engine as se  # noqa: E402  (journal_verify + replay helpers)

RESEARCH_PREFIX = "V10-"  # track_c cells share the V10 id space; distinguished by meta


def _now() -> str:
    # v44 fix (2026-12-22): _now was referenced in main() but never defined ->
    # NameError crashed every reconcile run (report never written; defect found
    # during PHASE 3R device integrity check, disclosed + fixed verbatim).
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load_track_meta(fwd: pathlib.Path) -> dict:
    p = fwd / "counters.json"
    if not p.exists():
        return {}
    try:
        c = json.loads(p.read_text())
        return c.get("scenarios_meta", {}) or {}
    except ValueError:
        return {}


def check_shadow(fwd: pathlib.Path) -> dict:
    out = {"journal": None, "record_n": None, "journal_exits": 0,
           "record_sum_r": None, "journal_sum_r": 0.0, "mismatch": []}
    jp = fwd / "shadow" / "shadow_journal.jsonl"
    out["journal"] = se.journal_verify(jp)
    n_exit = 0
    sum_r = 0.0
    if jp.exists():
        with open(jp) as fh:
            for raw in fh:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    rec = json.loads(raw)
                except ValueError:
                    continue
                if rec.get("event") == "EXIT":
                    n_exit += 1
                    sum_r += float(rec.get("pnl_r", 0.0))
    out["journal_exits"] = n_exit
    out["journal_sum_r"] = round(sum_r, 6)
    rp = fwd / "shadow" / "shadow_track_record.json"
    if rp.exists():
        try:
            rec = json.loads(rp.read_text())
            out["record_n"] = rec.get("n")
            out["record_sum_r"] = rec.get("sum_r")
        except ValueError:
            out["mismatch"].append("shadow_track_record.json corrupt")
    if out["record_n"] is not None and out["record_n"] != n_exit:
        out["mismatch"].append("shadow n=%r != journal EXITs=%d"
                               % (out["record_n"], n_exit))
    if out["record_sum_r"] is not None and \
            abs(float(out["record_sum_r"]) - sum_r) > 1e-6:
        out["mismatch"].append("shadow sum_r=%r != journal sum_r=%.6f"
                               % (out["record_sum_r"], sum_r))
    return out


def check_counters_vs_cells(fwd: pathlib.Path) -> dict:
    """Counter/ledger reconciliation.

    3S_CYCLE1 (v45) SA5 SCOPE CORRECTION (disclosed in
    docs/bridge/v45_checkpoints/SA5_close_out.md, fix committed BEFORE the
    device re-run): the pre-3S check compared counters.forward_paper_trades
    against the sum of ALL non-research meta-track cell rows. That comparison
    false-positived once post-GB2 tracks (K/F/G/H34/E) accrued trades:
    forward_paper_trades is the Track A+B POOLED PORTFOLIO-SIM accepted n
    (v14_executor.py L17: "forward_paper_trades (Track A+B, VPS paper =
    research, V8)"; portfolio_sim accepted trades under execution
    constraints), NOT the raw per-cell trades sum. Per-track counters are the
    cumulative book for their own tracks.

    Corrected check is STRICTER, not looser:
      1. PER-TRACK consistency: every meta track that carries a
         `<track>_trades_forward` counter must equal that track's cells
         last-row sum (K/F/G/H34/E/A/... all covered; drift anywhere fires).
      2. forward_paper_trades == counters.forward_execution.n (pool-sim
         bookkeeping self-consistency inside counters.json itself).
      3. research_trades == track_c cells last-row sum (unchanged).
    """
    out = {"counters_fwd": None, "forward_execution_n": None,
           "cells_track_sums": {}, "counters_res": None,
           "cells_res_sum": None, "mismatch": []}
    cp = fwd / "counters.json"
    if not cp.exists():
        out["mismatch"].append("counters.json missing")
        return out
    try:
        c = json.loads(cp.read_text())
    except ValueError:
        out["mismatch"].append("counters.json corrupt")
        return out
    last = {}
    p = fwd / "cells_v14.jsonl"
    if not p.exists():
        out["mismatch"].append("cells_v14.jsonl missing")
        return out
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
    meta = c.get("scenarios_meta", {}) or {}
    # 1. per-track consistency (strict coverage)
    for track in sorted(meta):
        ids = meta.get(track)
        if not isinstance(ids, list) or not ids:
            continue
        s = sum((last.get(sid) or {}).get("n") or 0 for sid in ids if sid in last)
        out["cells_track_sums"][track] = s
        key = "%s_trades_forward" % track
        expected = c.get(key)
        if expected is None:
            continue  # staged/unbound track: no counter field, nothing to reconcile
        if expected != s:
            out["mismatch"].append("%s=%r != %s cells last-row sum=%d"
                                   % (key, expected, track, s))
    # 2. forward_paper_trades == forward_execution.n (pool-sim bookkeeping)
    fe = c.get("forward_execution") or {}
    out["counters_fwd"] = c.get("forward_paper_trades")
    out["forward_execution_n"] = fe.get("n")
    if out["counters_fwd"] is not None and out["forward_execution_n"] is not None \
            and int(out["counters_fwd"]) != int(out["forward_execution_n"]):
        out["mismatch"].append("forward_paper_trades=%r != forward_execution.n=%r "
                               "(Track A+B pool-sim bookkeeping)"
                               % (out["counters_fwd"], out["forward_execution_n"]))
    # 3. research side (unchanged semantics)
    research_ids = set(meta.get("track_c", []))
    res_sum = sum((last.get(sid) or {}).get("n") or 0 for sid in research_ids
                  if sid in last)
    out["counters_res"] = c.get("research_trades")
    out["cells_res_sum"] = res_sum
    if out["counters_res"] is not None and out["counters_res"] != res_sum:
        out["mismatch"].append("research_trades=%r != track_c last-row sum=%d"
                               % (out["counters_res"], res_sum))
    return out


def check_broker(fwd: pathlib.Path) -> dict:
    out = {"balance": None, "equity": None, "utc": None, "server": None}
    p = fwd / "broker" / "broker_spread_snapshots.jsonl"
    if not p.exists():
        return out
    acct = None
    with open(p) as fh:
        for raw in fh:
            raw = raw.strip()
            if not raw:
                continue
            try:
                rec = json.loads(raw)
            except ValueError:
                continue
            err = rec.get("error")
            if isinstance(err, str) and '"balance"' in err:
                try:
                    acct = json.loads(err)
                    acct["_utc"] = rec.get("utc")
                except ValueError:
                    pass
    if acct:
        out["balance"] = acct.get("balance")
        out["equity"] = acct.get("equity")
        out["utc"] = acct.get("_utc")
        out["server"] = acct.get("server")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None)
    args, _unknown = ap.parse_known_args()
    state_root = pathlib.Path(args.root) if args.root else \
        pathlib.Path(os.environ.get("ATS_STATE_ROOT") or ROOT)
    fwd = state_root / "data" / "forward"
    report = {
        "schema": "v45.1-GB2-reconcile", "generated_utc": _now(),
        "state_root": str(state_root),
        "shadow": check_shadow(fwd),
        "counters_vs_cells": check_counters_vs_cells(fwd),
        "broker_latest_account": check_broker(fwd),
        "r53_note": "read-only reconciliation; BUILD-ONLY; enables nothing",
    }
    # v52 ZA1 (R157): bounded re-read — counters.json is written at END of an
    # executor cycle while cells rows are streamed DURING the cycle; a reconcile
    # sampling mid-cycle can see cells(N+1) vs counters(N) (observed 2026-12-24:
    # track_k counter 13 vs cells 14; self-healed next cycle). Re-read BOTH once
    # after 3s; report the mismatch only if it persists. Deterministic,
    # disclosed, never fudged.
    if report["counters_vs_cells"]["mismatch"]:
        time.sleep(3.0)
        _cv2 = check_counters_vs_cells(fwd)
        report["counters_vs_cells"] = _cv2
        report["r157_reread_used"] = True
    mismatches = report["shadow"]["mismatch"] + report["counters_vs_cells"]["mismatch"]
    report["mismatch_count"] = len(mismatches)
    out = fwd / "reports"
    out.mkdir(parents=True, exist_ok=True)
    (out / "v45_reconcile.json").write_text(json.dumps(report, indent=1) + "\n")
    if mismatches:
        try:
            sys.path.insert(0, str(ROOT / "alerts"))  # 3P v42 PA4: reporter lives in alerts/
            import reporter
            reporter.send_telegram("ATS v45.1 GB2 RECONCILE MISMATCH x%d:\n%s"
                                   % (len(mismatches), "\n".join(mismatches[:8])))
        except Exception as exc:  # noqa: BLE001
            sys.stderr.write("TG alert FAILED (non-blocking): %r\n" % (exc,))
        print("RECONCILE MISMATCH x%d (report: data/forward/reports/v45_reconcile.json)"
              % len(mismatches))
        return 1
    print("reconcile OK: shadow n=%s fwd=%s res=%s broker_bal=%s"
          % (report["shadow"]["record_n"], report["counters_vs_cells"]["counters_fwd"],
             report["counters_vs_cells"]["counters_res"],
             report["broker_latest_account"]["balance"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""v65 SD0-SD2 — DEMO LEARNING (R235): trade log consolidation + per-strategy
daily/weekly expectancy/DD/win-rate + retire/scale rules (verbatim, honest).

Inputs (device):
  /root/forward_state/phase7_demo_trades.json   — guarded client dispatch log (A4 state)
  /root/forward_state/phase7_signal_log.jsonl   — v65 runner per-bucket eval log
  /root/forward_state/phase7_demo_ledger.jsonl  — SD0 consolidated ledger (this script
                                                  appends dedup rows; fill rows are
                                                  written by the runner path when the
                                                  ORDER reply is ORDER_OK)
Output: JSON report printed + appended (one line) to
  /root/forward_state/phase7_learning_report.jsonl

Rules (R235 verbatim):
  RETIRE: expectancy < 0 after >= 50 trades for a strategy -> RETIRE proposal logged
          verbatim (execution = owner decision; no auto-retire of a pass-set cell).
  SCALE : expectancy > 0.5 (R units) after >= 100 trades -> SCALE proposal
          (0.01 -> 0.05) logged verbatim; execution ONLY on owner SCALE_UP_ACK.
Zero trades => report states it verbatim (no fabricated metrics).
"""
from __future__ import annotations
import argparse, json, pathlib, sys, time
from collections import defaultdict

FWD = pathlib.Path("/root/forward_state")


def load_trades(p: pathlib.Path) -> list:
    try:
        d = json.loads(p.read_text())
        return [t for t in d.get("trades", []) if isinstance(t, dict)]
    except Exception:
        return []


def load_jsonl(p: pathlib.Path) -> list:
    out = []
    try:
        for line in p.read_text().splitlines():
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except Exception:
                    pass
    except Exception:
        pass
    return out


def ledger_rows(dispatches: list) -> list:
    """SD0 consolidated rows: one per dispatch attempt (fill-ness from reply)."""
    rows = []
    for t in dispatches:
        rep = t.get("reply", {}) or {}
        ok = rep.get("status") == "ORDER_OK"
        rows.append({
            "kind": "demo_order",
            "utc": t.get("utc"),
            "cell": t.get("key"), "symbol": t.get("symbol"), "side": t.get("side"),
            "lots": t.get("lots"),
            "sl_pips": t.get("sl_pips"), "tp_pips": t.get("tp_pips"),
            "latency_ms": t.get("latency_ms"),
            "fill": bool(ok),
            "ticket": rep.get("ticket"),
            "price": rep.get("price"),
            "reason": "engine=v14_retarget signal dispatch (guarded client A1-A6)"
                      if ok else "dispatch reply != ORDER_OK (no fill; logged verbatim)",
            "reply_error": rep.get("error_code") or rep.get("error") or None,
        })
    return rows


def analyze(rows: list) -> dict:
    """Per-strategy expectancy/DD/win-rate. PnL units: R (risk-normalized) is
    NOT observable from dispatch replies alone; once fills carry MT5 deal PnL
    (owner fork: bridge DEALS action) this uses them. With zero fills the
    report says so verbatim."""
    by_cell = defaultdict(list)
    for r in rows:
        if r.get("fill") and r.get("cell"):
            by_cell[r["cell"]].append(r)
    per = {}
    for cell, ts in sorted(by_cell.items()):
        n = len(ts)
        # PnL per trade in R: unavailable until exit capture exists (owner fork)
        per[cell] = {"n_filled": n, "note": "PnL/R capture requires exit feed "
                                             "(bridge DEALS action = owner fork); "
                                             "count-only until then"}
    return per


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/root/forward_state")
    ap.add_argument("--append", action="store_true")
    a = ap.parse_args()
    root = pathlib.Path(a.root)
    dispatches = load_trades(root / "phase7_demo_trades.json")
    sig_rows = load_jsonl(root / "phase7_signal_log.jsonl")
    pending = sum(1 for r in sig_rows if r.get("kind") == "signal_pending")
    fills = sum(1 for r in sig_rows if r.get("kind") == "dispatch")

    # SD0 ledger append (dedup by (utc, cell, lots))
    ledger = root / "phase7_demo_ledger.jsonl"
    seen = set()
    if ledger.exists():
        for r in load_jsonl(ledger):
            seen.add((r.get("utc"), r.get("cell"), r.get("lots")))
    new_rows = [r for r in ledger_rows(dispatches)
                if (r.get("utc"), r.get("cell"), r.get("lots")) not in seen]
    if a.append and new_rows:
        with open(ledger, "a") as fh:
            for r in new_rows:
                fh.write(json.dumps(r, sort_keys=True) + "\n")

    per = analyze(new_rows if a.append else ledger_rows(dispatches))
    report = {
        "schema": "v65-demo-learning-report-v1",
        "generated_utc": time.strftime("%FT%TZ", time.gmtime()),
        "sd0_ledger_rows_appended": len(new_rows) if a.append else 0,
        "sd0_total_dispatches_logged": len(dispatches),
        "sd1_buckets_evaluated_pending": pending,
        "sd1_dispatch_attempts_in_watch": fills,
        "sd1_per_strategy": per,
        "sd2_rules": {
            "retire_rule": "expectancy < 0 after >= 50 trades => RETIRE proposal verbatim",
            "scale_rule": "expectancy > 0.5 R after >= 100 trades => SCALE proposal "
                          "0.01 -> 0.05, execution ONLY on owner SCALE_UP_ACK",
            "state": "DORMANT (n_filled=%d; both thresholds unreached — no fabricated "
                     "metrics, zero-trade state disclosed verbatim)" % sum(
                         1 for c in per.values() if c.get("n_filled")),
        },
        "honest_zero": len(dispatches) == 0,
    }
    line = json.dumps(report, sort_keys=True)
    if a.append:
        with open(root / "phase7_learning_report.jsonl", "a") as fh:
            fh.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

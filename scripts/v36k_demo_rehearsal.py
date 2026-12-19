#!/usr/bin/env python3
"""PHASE 3K (v36) HB5 DEMO PIPELINE END-TO-END — MOCK REHEARSAL (R59).

Proves the full pipeline on deterministic MOCK signals:
  SIGNAL -> RISK -> ORDER(mock) -> JOURNAL(sha256 chain) -> KILL-SWITCH HALT
  -> RECONCILE (invariants + chain verify).

HARD RULES honored:
  - rc=7 LOCKED: refuses ATS_ALLOW_REAL_ORDERS; order module is MOCK-ONLY
    with a structural RefusalError path; no broker transport exists anywhere.
  - R49 demo-activation LOCKED: this rehearsal does NOT enable demo trading.
  - R52: signals labeled MOCK; forward counters untouched; never_summed.

DD plan (pre-declared arithmetic, not market data): at RISK_FRAC 0.25%,
lots_mult=1 trades move equity ±0.25%; lots_mult=20 losers move -5% each.
Path: +1R,+1R,-1R,-1R (mult 1, day 1) then 4x -1R (mult 20, day 2) ->
equity 10000.0 -> 10025.0 -> 10050.06 -> 10024.94 -> 9999.88 -> 9499.88 ->
9024.88 -> 8573.64 -> 8144.96 -> session DD from peak 10050.06 = 18.96% >= 15%
-> kill-switch HALTs at signal i8, flattens the open position, and blocks the
final signal (1 entry blocked after halt). Entries respect MAX_ENTRIES_PER_DAY
= 7 (signals spread over two UTC days).

Exit codes: 0 rehearsal passed; 7 refusal path; 1 reconcile/assert failure.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import time

if os.environ.get("ATS_ALLOW_REAL_ORDERS"):
    sys.stderr.write("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set (R59 rehearsal is "
                     "MOCK-ONLY)\n")
    sys.exit(7)

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v45_shadow_engine as se          # journal chain primitives + risk limits
import v36k_order_module as om          # MOCK order module (rc=7 structural)

OUTDIR = ROOT / "data" / "forward" / "demo_rehearsal_v36k"
DAY = 86400

RISK_FRAC = se.RISK_FRAC
MAX_CONCURRENT_SYMBOLS = se.MAX_CONCURRENT_SYMBOLS
MAX_ENTRIES_PER_DAY = se.MAX_ENTRIES_PER_DAY
KILL_DD_PCT = 15.0

PLAN = [  # (key, symbol, side, price, lots_mult)
    ("MOCK|XAUUSD|R1", "XAUUSD", +1, 2400.0, 1.0),
    ("MOCK|XAGUSD|R1", "XAGUSD", +1, 30.0, 1.0),
    ("MOCK|EURUSD|R1", "EURUSD", -1, 1.0400, 1.0),
    ("MOCK|XAUUSD|R2", "XAUUSD", -1, 2400.0, 1.0),
    ("MOCK|SPXUSD|R1", "SPXUSD", +1, 5000.0, 20.0),
    ("MOCK|SPXUSD|R2", "SPXUSD", -1, 5000.0, 20.0),
    ("MOCK|SPXUSD|R3", "SPXUSD", +1, 5000.0, 20.0),
    ("MOCK|SPXUSD|R4", "SPXUSD", -1, 5000.0, 20.0),
    ("MOCK|XAUUSD|R3", "XAUUSD", +1, 2400.0, 1.0),
    ("MOCK|XAGUSD|R2", "XAGUSD", -1, 30.0, 1.0),
]
OUTCOMES = {0: +1.0, 1: +1.0, 2: -1.0, 3: -1.0, 4: -1.0, 5: -1.0, 6: -1.0, 7: -1.0}
STAYS_OPEN = 7  # last oversized loser remains open until the kill-switch flatten


def main() -> int:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    jpath = OUTDIR / "rehearsal_journal.jsonl"
    jpath.write_text("")
    jf = open(jpath, "a", encoding="utf8")
    state = {"seq": 0, "prev": se.GENESIS}

    def append(body: dict) -> dict:
        rec = se.journal_append(jf, {"_seq": state["seq"], "_prev": state["prev"], **body})
        state["seq"] += 1
        state["prev"] = rec["sha"]
        return rec

    t0 = int(time.time()) - 7200
    equity = 10000.0
    peak = equity
    positions = []
    day = t0 // DAY
    entries_today = 0
    halted = False
    halt_event = None
    stages = []

    # ---------- phase 1: SIGNAL ----------
    ts_of = lambda i: t0 + i * 60 if i < 4 else t0 + DAY + (i - 4) * 60
    for i, (key, sym, side, px, lm) in enumerate(PLAN):
        append({"event": "SIGNAL_SEEN", "key": key, "symbol": sym,
                "mode": "MOCK", "side": "buy" if side > 0 else "sell",
                "ts": ts_of(i)})
    stages.append({"stage": "SIGNAL", "n": len(PLAN)})

    # ---------- phases 2-4: RISK -> ORDER -> JOURNAL ----------
    for i, (key, sym, side, px, lots_mult) in enumerate(PLAN):
        d = ts_of(i) // DAY
        if d != day:
            day, entries_today = d, 0
        dd_pct = (peak - equity) / peak * 100.0
        if halted:
            append({"event": "ENTRY_BLOCKED", "key": key,
                    "reason": "kill_switch_halt", "mode": "MOCK"})
            stages.append({"stage": "RISK", "key": key, "blocked": "kill_switch_halt"})
            continue
        if dd_pct >= KILL_DD_PCT:
            halted = True
            halt_event = append({"event": "HALT", "reason": "kill_switch_dd_pct",
                                 "dd_pct": round(dd_pct, 4), "mode": "MOCK"})
            closes = om.close_all(append, positions=positions,
                                  reason="kill_switch_dd_pct")
            positions = []
            stages.append({"stage": "KILL_SWITCH", "fired": True,
                           "dd_pct": round(dd_pct, 4), "flattened": len(closes)})
            continue
        if len(positions) >= MAX_CONCURRENT_SYMBOLS:
            append({"event": "ENTRY_BLOCKED", "key": key, "reason": "max_concurrent",
                    "mode": "MOCK"})
            stages.append({"stage": "RISK", "key": key, "blocked": "max_concurrent"})
            continue
        if entries_today >= MAX_ENTRIES_PER_DAY:
            append({"event": "ENTRY_BLOCKED", "key": key, "reason": "max_entries_day",
                    "mode": "MOCK"})
            stages.append({"stage": "RISK", "key": key, "blocked": "max_entries_day"})
            continue
        append({"event": "RISK_APPROVED", "key": key, "risk_frac": RISK_FRAC,
                "dd_pct": round(dd_pct, 4), "mode": "MOCK"})
        lots = round(0.01 * lots_mult, 4)
        om.place_order(append, signal_key=key, symbol=sym,
                       side="buy" if side > 0 else "sell", lots=lots, price=px,
                       sl=px * (1 - 0.001 * side), tp=px, equity=equity,
                       risk_frac=RISK_FRAC)
        positions.append({"key": key, "symbol": sym, "side": side, "entry": px,
                          "lots": lots})
        entries_today += 1
        stages.append({"stage": "ORDER", "key": key})
        r = OUTCOMES.get(i)
        if r is not None:
            pnl = equity * RISK_FRAC * r * lots_mult
            equity += pnl
            peak = max(peak, equity)
            append({"event": "EXIT", "key": key, "pnl": round(pnl, 4), "r": r,
                    "mode": "MOCK", "equity": round(equity, 4)})
            if i != STAYS_OPEN:
                positions = [p for p in positions if p["key"] != key]
            stages.append({"stage": "EXIT", "key": key, "r": r,
                           "equity": round(equity, 4)})

    jf.close()

    # ---------- phase 5: KILL-SWITCH assertion ----------
    dd_final = (peak - equity) / peak * 100.0
    kill_ok = halt_event is not None and dd_final >= KILL_DD_PCT
    blocked_after = sum(1 for s in stages if s.get("blocked") == "kill_switch_halt")

    # ---------- phase 6: RECONCILE ----------
    jv = se.journal_verify(jpath)
    lines = [json.loads(l) for l in jpath.read_text().splitlines() if l.strip()]
    ev = [l["event"] for l in lines]
    seen_ok, ok_inv, no_order_after_halt, seen_halt = set(), True, True, False
    for l in lines:
        if l["event"] == "RISK_APPROVED":
            seen_ok.add(l["key"])
        if l["event"] == "ORDER_PLACE" and l.get("key") not in seen_ok:
            ok_inv = False
        if l["event"] == "HALT":
            seen_halt = True
        if seen_halt and l["event"] == "ORDER_PLACE":
            no_order_after_halt = False
    recon = {
        "journal_chain_verified": bool(jv.get("ok")),
        "journal_lines": jv.get("lines"),
        "n_orders": ev.count("ORDER_PLACE"),
        "n_order_close": ev.count("ORDER_CLOSE"),
        "n_exits": ev.count("EXIT"),
        "n_halt": ev.count("HALT"),
        "invariant_no_order_after_halt": no_order_after_halt,
        "invariant_every_order_has_risk_approval": ok_inv,
        "mode_all_mock": all(l.get("mode") == "MOCK" for l in lines),
        "forward_counters_touched": False,
    }

    passed = (kill_ok and blocked_after == 1 and recon["journal_chain_verified"]
              and ok_inv and no_order_after_halt and recon["mode_all_mock"]
              and recon["n_halt"] == 1 and recon["n_order_close"] == 1)

    summary = {
        "schema": "v36k-HB5-demo-rehearsal",
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "mode": "MOCK_REHEARSAL_R59",
        "rc": 0 if passed else 1,
        "passed": bool(passed),
        "equity_start": 10000.0, "equity_end": round(equity, 4),
        "peak_equity": round(peak, 4), "dd_final_pct": round(dd_final, 4),
        "kill_switch": {"fired": halt_event is not None,
                        "dd_at_fire": (halt_event or {}).get("dd_pct"),
                        "entries_blocked_after_halt": blocked_after,
                        "flatten_after_halt": "ORDER_CLOSE in journal"},
        "reconcile": recon,
        "limits_used": {"risk_frac": RISK_FRAC,
                        "max_concurrent_symbols": MAX_CONCURRENT_SYMBOLS,
                        "max_entries_per_day": MAX_ENTRIES_PER_DAY,
                        "kill_dd_pct": KILL_DD_PCT},
        "honesty": {"no_orders": "MOCK-only, structural rc=7; no broker transport "
                    "exists in the order module",
                    "demo_activation": "STILL LOCKED (R49) — this rehearsal "
                    "enables nothing",
                    "counters": "forward counters untouched; never_summed",
                    "outcomes": "deterministic pre-declared arithmetic outcomes "
                    "(OUTCOMES dict in script header), not market data"},
        "stages": stages,
    }
    (OUTDIR / "rehearsal_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps({"passed": summary["passed"], "dd_final_pct": summary["dd_final_pct"],
                      "kill_switch": summary["kill_switch"], "reconcile": recon}, indent=1))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RF2 NEWS-VETO on-device runner (journal-only).

ADDITIVE-ONLY (R214). NO order APIs. Places no orders; rc=7-compatible
(NV8 layer_invariants). Supervised by [program:news_veto] every 900s.

HONEST ENFORCEMENT STATE (R222 DEFENSE PROOF):
  - vol-spike / regime-shift veto legs: OFF on device. Evidence:
    data/forward/reports/v541_nv7_veto_validation.json (2026-12-26) — veto ON
    made OOS expectancy AND max DD WORSE on the replayable legs (BTCUSDT
    exp_R -0.0313 -> -0.0519, ddR 91 -> 125), so per the pre-declared pass
    rule those legs stay OFF pending owner words.
  - calendar/fake-news legs: unit-pinned + fail-closed; NO OOS claim (feed has
    no history — scope disclosure verbatim in the same artifact). This runner
    therefore JOURNALS the calendar state + per-symbol verdicts so downstream
    consumers (confluence journaler, gate monitor, owner briefs) see the
    stricter-only fail-closed state. It does NOT block trades by itself.

Writes /root/forward_state/news_veto_state.json (atomic tmp->rename) and a
one-line summary to stdout (supervisord captures). Never secrets.

Output schema (fail-closed):
{
  "utc": ..., "calendar_status": "OK|FETCH_FAIL|PARSE_FAIL",
  "calendar_sha16": ..., "n_events": N, "n_high_impact": N,
  "per_symbol": {"EURUSD": {"veto": bool, "reason": "...", "event": {...}|null}},
  "enforcement": "JOURNAL_ONLY (R222: veto legs OFF, evidence v541_nv7)",
  "layer_invariants": {...}
}
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys
import time

sys.path.insert(0, "/root/ats/scripts")

import v541_news_veto as nv  # noqa: E402

STATE = pathlib.Path("/root/forward_state/news_veto_state.json")
WATCHLIST_FALLBACK = ["EURUSD", "XAUUSD", "XAGUSD", "BTCUSDT", "ETHUSDT"]


def bound_symbols(root: pathlib.Path, cap: int = 24) -> list:
    """Symbols of bound cells with forward activity (n>0), registry order."""
    syms: list = []
    cells = root / "cells_v14.jsonl"
    mirror = pathlib.Path("/root/ats/data/forward/cells_v14.jsonl")
    src = cells if cells.exists() else mirror
    if src.exists():
        with src.open() as fh:
            for line in fh:
                try:
                    e = json.loads(line)
                except Exception:
                    continue
                if e.get("n", 0) > 0:
                    s = e.get("symbol")
                    if s and s not in syms:
                        syms.append(s)
                        if len(syms) >= cap:
                            break
    return syms or WATCHLIST_FALLBACK


def main() -> int:
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    try:
        calendar, status = nv.fetch_calendar(timeout=15)
        status = status or "OK"
    except Exception as e:  # fail-closed (R209)
        calendar, status = [], f"FETCH_FAIL:{type(e).__name__}"
    try:
        cal_sha = hashlib.sha256(json.dumps(calendar, sort_keys=True).encode()
                                 ).hexdigest()[:16]
    except Exception:
        cal_sha = "NA"

    out = {
        "utc": t0,
        "calendar_status": status,
        "calendar_sha16": cal_sha,
        "n_events": len(calendar),
        "n_high_impact": sum(1 for ev in calendar if ev.get("high_impact")),
        "per_symbol": {},
        "enforcement": "JOURNAL_ONLY (R222: vol/regime veto legs OFF per "
                       "v541_nv7 verdict; calendar/fake-news fail-closed "
                       "monitoring, stricter-only)",
        "layer_invariants": nv.layer_invariants(),
    }
    now = int(time.time())
    for sym in bound_symbols(pathlib.Path("/root/forward_state")):
        try:
            verdict = nv.news_veto(sym, now, calendar,
                                   calendar_status="OK" if status == "OK"
                                   else "UNKNOWN")
            out["per_symbol"][sym] = {
                "veto": bool(verdict.get("veto")),
                "reason": verdict.get("reason", ""),
                "event": verdict.get("event"),
            }
        except Exception as e:
            out["per_symbol"][sym] = {"veto": True, "reason":
                                      f"RUNNER_ERR:{type(e).__name__} (fail-closed)",
                                      "event": None}
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(out, indent=1))
    tmp.replace(STATE)
    blocked = sum(1 for v in out["per_symbol"].values() if v["veto"])
    print(f"news_veto run {t0} status={status} events={out['n_events']} "
          f"high={out['n_high_impact']} symbols={len(out['per_symbol'])} "
          f"blocked={blocked} enforcement=JOURNAL_ONLY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

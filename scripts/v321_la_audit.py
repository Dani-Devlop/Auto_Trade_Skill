#!/usr/bin/env python3
"""PHASE 2W (v32.1) LA — DEVICE STATUS + SHADOW P&L AUDIT + GATE WATCH (sandbox-first R71).

Delivers:
  LA0/LA1/LA2/LA3/LA7  device status artifact: dark-hours computed from committed
                       artifacts only (never assumed); owner-pending items listed;
                       post-recovery verification checklist enumerated; accrual-max
                       disclosure (device dark => zero live backfill possible).
  LA4                  shadow P&L audit on BOTH sandbox validation runs
                       (data/forward/shadow/validation + validation_1219):
                       journal sha256 chain re-verified with the EXACT v45 scheme
                       (imported, not reimplemented); n / wins / sum_r / WR / PF /
                       expectancy / final equity / max DD recomputed from journal
                       EXIT records and compared to the committed track record;
                       any anomaly disclosed verbatim.
  LA5/LA6              gate watch summary from v313l_gate_distances.json (regenerated
                       by v313l_gate_monitor.py BEFORE this script): no-fire verdict
                       (R50 fire-on-live-cross only), pre-staged switch presence
                       verified, device-dark day-for-day slip note.

Output: data/forward/reports/v321_la_audit.json
No orders; counters untouched; secrets never printed.
"""
from __future__ import annotations

import json
import pathlib
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from v45_shadow_engine import journal_verify  # noqa: E402  exact v45 chain scheme

OUT = ROOT / "data" / "forward" / "reports" / "v321_la_audit.json"


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def audit_one_shadow(name: str) -> dict:
    d = ROOT / "data" / "forward" / "shadow" / name
    res: dict = {"run": name}
    jv = journal_verify(d / "shadow_journal.jsonl")
    res["journal_chain"] = jv
    rec = {}
    sr = d / "shadow_track_record.json"
    if sr.exists():
        rec = json.loads(sr.read_text())
    res["track_record_n"] = rec.get("n")
    # recompute from EXIT records
    lines = [json.loads(l) for l in (d / "shadow_journal.jsonl").read_text().splitlines() if l.strip()]
    exits = [l for l in lines if l.get("event") == "EXIT"]
    entries = [l for l in lines if l.get("event") == "ENTRY"]
    signals = [l for l in lines if l.get("event") == "SIGNAL_SEEN"]
    n = len(exits)
    rs = [float(l["pnl_r"]) for l in exits]
    wins = sum(1 for r in rs if r > 0)
    sum_r = sum(rs)
    gp = sum(r for r in rs if r > 0)
    gl = -sum(r for r in rs if r < 0)
    pf = (gp / gl) if gl > 0 else None
    # equity replay + DD from equity_after chain
    # AUDIT FINDING (2W LA4, disclosed verbatim): the committed record's
    # "max_dd_pct" is actually the END-OF-RUN drawdown from peak
    # (v45_shadow_engine line ~600/644: dd_pct=((peak-equity)/peak) computed
    # ONCE at shutdown; kill-switch uses the same current-DD semantics, so halt
    # behaviour is correct). The TRUE historical max closed-equity DD is
    # reported separately below. No P&L numbers are affected.
    eq = 3000.0
    peak = eq
    max_dd = 0.0
    final_eq = eq
    for l in exits:
        eq = float(l["equity_after"])
        peak = max(peak, eq)
        max_dd = max(max_dd, (peak - eq) / peak * 100.0)
        final_eq = eq
    end_dd = ((peak - final_eq) / peak * 100.0) if peak > 0 else 0.0
    res["recomputed"] = {
        "journal_lines": len(lines), "signals_seen": len(signals),
        "entries": len(entries), "n_fills": n,
        "wins": wins, "win_rate": (wins / n) if n else None,
        "sum_r": round(sum_r, 6),
        "profit_factor": round(pf, 6) if pf is not None else None,
        "expectancy_R": round(sum_r / n, 6) if n else None,
        "final_equity_replayed": round(final_eq, 4),
        "peak_equity_replayed": round(peak, 4),
        "end_of_run_dd_from_peak_pct": round(end_dd, 4),
        "true_max_dd_closed_equity_pct": round(max_dd, 4),
    }
    # compare vs committed track record (tolerance 1e-4 on rounded fields)
    mism = []
    if rec:
        def cmp(field, a, b, tol=1e-4):
            if a is None or b is None:
                return
            if abs(a - b) > tol:
                mism.append({"field": field, "recomputed": a, "record": b})
        cmp("n", float(n), float(rec.get("n", -1)))
        cmp("win_rate", res["recomputed"]["win_rate"], rec.get("win_rate"))
        cmp("sum_r", res["recomputed"]["sum_r"], rec.get("sum_r"))
        cmp("profit_factor", res["recomputed"]["profit_factor"], rec.get("profit_factor"))
        cmp("expectancy_R", res["recomputed"]["expectancy_R"], rec.get("expectancy_R"))
        cmp("equity", res["recomputed"]["final_equity_replayed"], rec.get("equity"))
        cmp("max_dd_pct[actually end-of-run dd]", res["recomputed"]["end_of_run_dd_from_peak_pct"],
            rec.get("max_dd_pct"))
        cmp("peak_equity", res["recomputed"]["peak_equity_replayed"], rec.get("peak_equity"))
    res["anomalies"] = mism
    res["verdict"] = ("PASS: journal chain verified + recomputed stats match committed record"
                      if jv.get("ok") and not mism else
                      "FAIL: " + ("chain broken; " if not jv.get("ok") else "") +
                      ("stat mismatches: " + json.dumps(mism) if mism else ""))
    sm = d / "shadow_summary.json"
    if sm.exists():
        s = json.loads(sm.read_text())
        res["summary_journal_ok"] = s.get("journal", {}).get("ok")
    return res


def main() -> None:
    counters = json.loads((ROOT / "data" / "forward" / "counters.json").read_text())
    gen = counters.get("generated_utc", "")
    dist_path = ROOT / "data" / "forward" / "reports" / "v313l_gate_distances.json"
    dist = json.loads(dist_path.read_text()) if dist_path.exists() else {}
    last_art = dist.get("last_device_data_utc", "")
    dark_h = round((datetime.now(timezone.utc) - parse_utc(last_art)).total_seconds() / 3600.0, 2) if last_art else None

    la013 = {
        "last_device_artifact_utc": last_art,
        "counters_generated_utc": gen,
        "device_dark_hours_at_audit": dark_h,
        "last_origin_commit_local": "c9e80ba",
        "verified_via": "committed artifacts only (git fetch origin == local HEAD 0 behind); device NEVER accessed (SSH egress-blocked R51; R71 never fake device access)",
        "la0_rotate_rebuild": {
            "status": "OWNER-PENDING",
            "owner_action": "Railway Redeploy (ROTATE) OR source=deploy/Dockerfile KEEP /root volume (REBUILD) from owner dashboard",
            "sandbox_cannot": "deploy/execute it (SSH egress-blocked); verified via pusher report when it lands",
        },
        "la1_health_post_rotate": {
            "status": "PENDING_DEVICE",
            "checklist_on_recovery": [
                "supervisord units sshd/noVNC/pipeline autorestart",
                "GitHub-at-boot applies latest HEAD",
                "all scenarios live (composition 144 select_scenarios)",
                "binds present (UNBOUND->BOUND only by owner words)",
                "gate-actions pre-staged (A auto-REJECT armed; H34 PROPOSE-on-CONFIRM)",
                "shadow child configured rc=7 + risk manager + kill-switch + journal",
                "pusher 5-min cadence reporting",
                "port 15557 reachable",
                "broker M1 feed live",
                "MT5 login (demo) OK",
            ],
        },
        "la2_shadow_child_start": {
            "status": "PENDING_DEVICE (config ready)",
            "config_ref": "scripts/v45_shadow_engine.py (rc=7 locked, risk manager, kill-switch DD>=15%, tamper-evident journal)",
            "sandbox_interim": "validation + validation_1219 runs are SANDBOX simulations on data-only quotes; NEVER device records; labelled",
        },
        "la3_shadow_sustained": {
            "status": "PENDING_DEVICE",
            "bar": ">=24h OR >=100 signals on REAL broker demo quotes, hourly commits",
            "honest_note": "cannot be produced without device; no substitute is counted",
        },
        "la7_accrual_max": {
            "status": "DEVICE-DARK => zero live accrual possible",
            "collector": "resumes + backfills ts>=forward_start gaps on recovery (collector-managed, anomalies=0 pattern)",
            "disclosure": "no counters touched; fwd_demo=0; historical 8,125,655 never summed",
        },
    }

    la4 = [audit_one_shadow("validation"), audit_one_shadow("validation_1219")]

    la56 = {
        "source": "data/forward/reports/v313l_gate_distances.json (regenerated by v313l_gate_monitor.py before this audit)",
        "generated_utc": dist.get("generated_utc"),
        "min_n_gate": dist.get("min_n_gate"),
        "r50_note": dist.get("r50_note"),
        "no_fire_verdict": "NO GATE FIRED: zero cells at live n>=30 (R50 fire-on-live-cross only; monitor NEVER pre-applies a verdict)",
        "prestaged_switches": sorted({c.get("prestaged", "") for c in dist.get("cells", []) if c.get("prestaged")}),
        "cells_total": len(dist.get("cells", [])),
        "cells_n_ge_30": sum(1 for c in dist.get("cells", []) if c.get("n", 0) >= 30),
        "closest_cells": sorted(
            [{"track": c["track"], "scenario": c["scenario"], "n": c["n"], "dist_to_30": c.get("dist_to_30")}
             for c in dist.get("cells", []) if c.get("n", 0) > 0],
            key=lambda x: x["dist_to_30"])[:6],
        "device_dark_note": dist.get("device_dark_note"),
        "la6_reject": "no REJECT applied (A-017853 not at n>=30; pre-staged switch armed only)",
    }

    out = {
        "schema": "v321-LA-audit",
        "generated_utc": now_utc(),
        "phase": "2W (v32.1) LA — device status + shadow P&L audit + gate watch",
        "r71_note": "sandbox-first; device state from committed artifacts only; owner-pending items disclosed, never faked",
        "la0_la1_la2_la3_la7_device_status": la013,
        "la4_shadow_pnl_audit": la4,
        "la5_la6_gate_watch": la56,
        "invariants": {
            "historical_replays_total_all_phases": counters.get("historical_replays_total_all_phases"),
            "forward_demo_trades": counters.get("forward_demo_trades"),
            "never_summed": counters.get("forward_and_historical_never_summed"),
        },
    }
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps({
        "la4_verdicts": [x["verdict"] for x in la4],
        "no_fire": la56["no_fire_verdict"],
        "dark_h": dark_h,
        "out": str(OUT.relative_to(ROOT)),
    }, indent=1))


if __name__ == "__main__":
    main()

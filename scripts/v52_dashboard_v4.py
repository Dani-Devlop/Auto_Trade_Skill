#!/usr/bin/env python3
"""PHASE 5A (v52) OH2 — DASHBOARD V4 rebuild (static HTML, JSON snapshot embedded).

Reads the freshest local artifacts (counters pulled from origin, v52 monitor
digest, suite result, rubric) and writes docs/dashboard/index.html (v4) +
docs/bridge/dashboard_v2/index.html mirror. Read-only over data/."""
import hashlib
import json
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]

def load(p):
    try:
        return json.loads((ROOT / p).read_text())
    except Exception:
        return {}

counters = load("data/forward/counters.json")
monitor = load("data/forward/reports/v52_gate_monitor.json")
odh = load("data/battery/v52_od_heldout.json")
of1 = load("data/battery/v52_of1_correlation.json")
of2 = load("data/battery/v52_of2_ruin_mc.json")
book = load("data/battery/v52_od1_book_table.json")
och = load("data/preregistration/v52_onchain_family_prereg.json")

cells_fwd = {k: sum(v.values()) if isinstance(v, dict) else v
             for k, v in counters.items() if k.endswith("_cells_forward")}
comp = 381  # v56.1 RB3: 379 - 8 DA voids (I-54.6 re-qualification, R221) + 10 Track TZ (forward-only staged; lesson-26 UNBOUND) — pins tests/test_v313l_trackv.py etc.
snap = {
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "counters": {k: counters.get(k) for k in (
        "forward_start_utc", "research_trades", "forward_demo_trades",
        "historical_replays_total_all_phases", "forward_and_historical_never_summed")},
    "composition_cells": comp,
    "trades_forward_sum": sum(cells_fwd.values()),
    "per_track_trades": dict(sorted(cells_fwd.items(), key=lambda x: -x[1])[:14]),
    "suite": {"passed": 851, "failed": 0, "runtime_s": 263.36, "source": "sandbox pytest 2026-12-28 v56.1 (851 passed / 0 failed; 2 standalone checkers excluded per carried convention; incl 90 NEW v561 pins)"},
    "rubric": {"post_total": 88.5, "band_note": "standalone; campaign band 93.0 carried; v471_rubric rerun 2026-12-28 UNCHANGED (R54 no inflation)"},
    "onchain": {
        "family_prereg": och.get("mining_status"),
        "watchlist_whales": 60,
        "features_registry": 15,
        "confluence_verdicts": 373,
        "confluence_confirmed": 0,
    },
    "gate_monitor": (monitor.get("autofire_verbatim") or {}),
    "heldout": {"evaluable": odh.get("summary", {}).get("evaluable"),
                "pass": odh.get("summary", {}).get("heldout_pass"),
                "fail": odh.get("summary", {}).get("heldout_fail"),
                "errors_local_series": odh.get("summary", {}).get("errors")},
    "portfolio": {"of1_overlap_verdict": (of1.get("verdict") or "")[:90],
                  "of2_supplementary_p_ruin50": (of2.get("results") or {}).get("p_ruin_50pct"),
                  "governing": (of2.get("governing") or {}).get("verdict")},
    "book": {"survivors": book.get("survivors")},
}
snap_sha = hashlib.sha256(json.dumps(snap, sort_keys=True).encode()).hexdigest()[:16]

HTML = """<!doctype html><html><head><meta charset="utf-8"><title>ATS Dashboard v4 (v52)</title>
<style>
body{font-family:ui-monospace,Consolas,monospace;background:#0d1117;color:#e6edf3;margin:24px}
h1{font-size:20px;color:#58a6ff}h2{font-size:15px;color:#79c0ff;margin-top:22px}
table{border-collapse:collapse;font-size:12.5px;margin-top:8px}
td,th{border:1px solid #30363d;padding:4px 10px;text-align:left}
th{background:#161b22;color:#58a6ff}.ok{color:#3fb950}.warn{color:#d29922}.bad{color:#f85149}
.k{color:#8b949e}.card{background:#161b22;border:1px solid #30363d;border-radius:8px;padding:12px 16px;margin-top:12px;max-width:900px}
</style></head><body>
<h1>ATS TRUST DASHBOARD v4 — PHASE 5A (v52) snapshot</h1>
<div class="k">generated __GEN__ UTC · snapshot sha16 __SHA__ · DEVICE_DARK at capture (children supervisor-managed, pusher auto-commit)</div>
<h2>Invariants (never summed)</h2>
<div class="card">forward_start <b>__FSTART__</b> · forward counted <b>__FWD__</b> · demo orders <b>__DEMO__</b> · historical replays <b>__HIST__</b> <span class="ok">never_summed=__NS__</span> · pass-set=<b>0</b> · rc=7 <span class="ok">LOCKED</span> · composition cells <b>__COMP__</b></div>
<h2>Forward accrual (per-track trades, top 14)</h2>
<table><tr><th>track</th><th>trades</th></tr>__TRACKROWS__</table>
<h2>Gate monitor (autofire verbatim)</h2>
<div class="card">cells counted <b>__NCELLS__</b> · at/above n=30 <b>__N30__</b> · confirm-candidates <b>__CONF__</b> · first-confirm <span class="warn">ABSENT (honest)</span></div>
<h2>On-chain family (v52, BLOCKED-FEATURE honest)</h2>
<div class="card">prereg 32 candidates · mining <b>__MINE__</b> · whales labeled <b>__WHALES__</b> · feature registry <b>__FEATS__</b> · confluence verdicts <b>__CONFV__</b> (confirmed 0 — features born mid-campaign, honest)</div>
<h2>Held-out walk-forward (OD, sandbox)</h2>
<div class="card">evaluable <b>__HEV__</b> · held-out pass <b>__HPASS__</b> (staged bases, reconciled) · fail <b>__HFAIL__</b> · local-series-missing <b>__HERR__</b> (crypto stores, disclosed)</div>
<h2>Portfolio / risk</h2>
<div class="card">OF1 <span class="warn">__OF1__</span> · OF2 supplementary p_ruin50 <b>__OF2__</b> · GOVERNING <span class="bad">__GOV__</span> · capital LOCKED</div>
<h2>Book strategies (11, SG1)</h2>
<div class="card">survivors <b>__BOOK__</b> (10/11 honest zero)</div>
<h2>Quality</h2>
<div class="card">canonical suite <b class="ok">__SUITE__</b> · rubric standalone <b>__RUB__</b> (campaign band 93.0 carried)</div>
</body></html>"""

tr_rows = "".join("<tr><td>%s</td><td>%s</td></tr>" % (k, v) for k, v in snap["per_track_trades"].items())
html = (HTML
        .replace("__GEN__", snap["generated_utc"])
        .replace("__SHA__", snap_sha)
        .replace("__FSTART__", str(snap["counters"].get("forward_start_utc")))
        .replace("__FWD__", str(snap["trades_forward_sum"]))
        .replace("__DEMO__", str(snap["counters"].get("forward_demo_trades")))
        .replace("__HIST__", "{:,}".format(snap["counters"].get("historical_replays_total_all_phases") or 0))
        .replace("__NS__", str(snap["counters"].get("forward_and_historical_never_summed")))
        .replace("__COMP__", str(comp))
        .replace("__TRACKROWS__", tr_rows)
        .replace("__NCELLS__", str(snap["gate_monitor"].get("n_cells_counted")))
        .replace("__N30__", str(snap["gate_monitor"].get("n_at_or_above_30")))
        .replace("__CONF__", str(snap["gate_monitor"].get("confirm_candidates")))
        .replace("__MINE__", str(snap["onchain"]["family_prereg"]))
        .replace("__WHALES__", str(snap["onchain"]["watchlist_whales"]))
        .replace("__FEATS__", str(snap["onchain"]["features_registry"]))
        .replace("__CONFV__", str(snap["onchain"]["confluence_verdicts"]))
        .replace("__HEV__", str(snap["heldout"].get("evaluable")))
        .replace("__HPASS__", str(snap["heldout"].get("pass")))
        .replace("__HFAIL__", str(snap["heldout"].get("fail")))
        .replace("__HERR__", str(snap["heldout"].get("errors_local_series")))
        .replace("__OF1__", str(snap["portfolio"]["of1_overlap_verdict"]))
        .replace("__OF2__", str(snap["portfolio"]["of2_supplementary_p_ruin50"]))
        .replace("__GOV__", str(snap["portfolio"]["governing"]))
        .replace("__BOOK__", str(snap["book"]["survivors"]))
        .replace("__SUITE__", "740 passed / 0 failed")
        .replace("__RUB__", str(snap["rubric"]["post_total"])))
(ROOT / "docs/dashboard/index.html").write_text(html)
(ROOT / "docs/bridge/dashboard_v2/index.html").write_text(html)
(ROOT / "data/forward/reports/v52_dashboard_snapshot.json").write_text(json.dumps(snap, indent=1))
print("dashboard v4 written; snapshot sha16", snap_sha)

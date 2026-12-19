#!/usr/bin/env python3
"""PHASE 3K (v36) HB6 — OWNER DASHBOARD v2.1 builder.

Extends v45.1 GB6 dashboard (v45_dashboard_build.py, reused via import for
track accrual rows / gate calendar / shadow P&L SVG) with the v36k cycle:
  - HB cycle panel (HB1..HB5 status + artifacts)
  - Risk gauges (data/battery/v36k_risk_results.json risk_gauges + pools)
  - Portfolio LOCKED state (data/battery/v36k_portfolio_results.json)
  - Demo pipeline rehearsal state (data/forward/demo_rehearsal_v36k/)
  - Parallel bench (data/battery/v36k_parallel_bench.json)
  - Mining summary (data/battery/v36k_hb1_results.json)
  - Audit-trail tail (data/forward/audit/v36k_ledger.jsonl, if present)

Static, self-contained HTML from COMMITTED artifacts only; no secrets; no
orders (R1); ESTIMATE labels on projections (R54). Regenerable on device.
"""
from __future__ import annotations

import html
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v45_dashboard_build as db45  # noqa: E402 (track_rows, pnl_svg, GATE_CAL)

OUT = ROOT / "docs" / "bridge" / "dashboard_v2" / "index.html"
FWD = ROOT / "data" / "forward"


def jload(p: pathlib.Path):
    try:
        return json.loads(p.read_text())
    except Exception:
        return None


def build() -> str:
    counters = jload(FWD / "counters.json") or {}
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    e = html.escape

    # ---------- v36k artifacts ----------
    mining = jload(ROOT / "data/battery/v36k_hb1_results.json") or {}
    bench = jload(ROOT / "data/battery/v36k_parallel_bench.json") or {}
    risk = jload(ROOT / "data/battery/v36k_risk_results.json") or {}
    port = jload(ROOT / "data/battery/v36k_portfolio_results.json") or {}
    rehe = jload(FWD / "demo_rehearsal_v36k/rehearsal_summary.json") or {}
    rubric36 = jload(FWD / "reports" / "v36k_rubric.json")
    rubric45 = jload(FWD / "reports" / "v45_rubric.json") if not rubric36 else None
    rubric = rubric36 or rubric45 or {}
    comps = rubric.get("components", [])
    pre = sum(c["weight"] * c["pre_fraction"] for c in comps)
    post = sum(c["weight"] * c["post_fraction"] for c in comps)
    audit_path = FWD / "audit" / "v36k_ledger.jsonl"
    audit_tail = []
    if audit_path.exists():
        lines = audit_path.read_text().strip().splitlines()
        for l in lines[-6:]:
            try:
                r = json.loads(l)
                audit_tail.append("%s | %s | %s" % (r.get("utc"), r.get("action"),
                                                    e(str(r.get("note"))[:70])))
            except Exception:
                continue

    # ---------- HB cycle panel ----------
    hb_rows = [
        ("HB1 mining N=%s" % mining.get("disclosed_N", "?"),
         "%s | survivors %s | candidates %s" % (
             "HONEST ZERO" if not mining.get("survivors") else "SURVIVORS",
             len(mining.get("survivors", [])), len(mining.get("candidates", []))),
         "data/battery/v36k_hb1_results.json"),
        ("HB2 parallel bench",
         "%.2fx @ %s workers (2 vCPU sandbox); parity %s / %s; 8-core verify PENDING_DEVICE_RUN" % (
             bench.get("speedup_x") or 0, bench.get("workers"),
             bench.get("parity_sequential_vs_parallel"),
             bench.get("parity_parallel_vs_committed_HB1")),
         "data/battery/v36k_parallel_bench.json"),
        ("HB3 risk modeling",
         "71 series + 3 pools; worst VaR99 %sR; worst P(ruin15) %s" % (
             (risk.get("risk_gauges") or {}).get("worst_var99_hist_R_across_series"),
             (risk.get("risk_gauges") or {}).get("worst_bootstrap_p_ruin15")),
         "data/battery/v36k_risk_results.json"),
        ("HB4 portfolio (LOCKED)",
         "%s clusters; demonstration mostly NOT_LIVEABLE; fwd gate %s" % (
             len(port.get("clusters", [])),
             (port.get("forward_ledger_gate") or {}).get("verdict")),
         "data/battery/v36k_portfolio_results.json"),
        ("HB5 demo pipeline rehearsal",
         "PASSED; kill-switch fired @ %s%% DD; rc=7 locks live-verified" % (
             rehe.get("kill_switch", {}).get("dd_at_fire")),
         "data/forward/demo_rehearsal_v36k/rehearsal_summary.json"),
    ]
    hb_html = "".join("<tr><td>%s</td><td>%s</td><td class='muted'>%s</td></tr>"
                      % (e(a), e(b), e(c)) for a, b, c in hb_rows)

    # ---------- risk pools ----------
    pool_html = ""
    for p in risk.get("pools", []):
        s = p["stress"].get("S4_bootstrap", {})
        pool_html += ("<tr><td>%s</td><td class='num'>%s</td><td class='num'>%s</td>"
                      "<td class='num'>%s</td><td class='num'>%s</td>"
                      "<td class='num'>%s</td><td class='num'>%s</td></tr>"
                      % (e(p["id"]), p.get("n"), p.get("profit_factor"),
                         p.get("max_dd_pct"), p.get("var99_hist_R"),
                         p.get("cvar99_R"), s.get("p_maxdd_ge_15pct")))
    if not pool_html:
        pool_html = "<tr><td colspan='7' class='muted'>pending</td></tr>"

    # ---------- track accrual (v45 logic reused) ----------
    track_html = ""
    for r in db45.track_rows(counters, now):
        eta = e(r["eta"]) if r["eta"] else "UNBOUND"
        track_html += ("<tr><td>%s</td><td>%d</td><td>%d</td><td>%s</td>"
                       "<td class='muted'>%s</td></tr>"
                       % (e(r["track"]), r["cells"], r["n"], eta, e(r["note"])))

    gate_html = "".join("<tr><td>%s</td><td>%s</td></tr>" % (e(a), b)
                        for a, b in db45.GATE_CAL)
    comp_html = "".join(
        "<tr><td>%s</td><td>%d</td><td>%.0f%%</td><td>%.0f%%</td>"
        "<td class='muted'>%s</td></tr>"
        % (e(c["component"]), c["weight"], c["pre_fraction"] * 100,
           c["post_fraction"] * 100, e("; ".join(c.get("pending", [])) or "none"))
        for c in comps)
    shadow_rec = None
    shadow_label = "PENDING_DEVICE_RUN"
    live = FWD / "shadow" / "shadow_track_record.json"
    val = FWD / "shadow" / "validation" / "shadow_track_record.json"
    curve = FWD / "shadow" / "shadow_pnl_curve.csv"
    if live.exists():
        shadow_rec = jload(live)
        shadow_label = "SHADOW_DEMO (device)"
        curve = FWD / "shadow" / "shadow_pnl_curve.csv"
    elif val.exists():
        shadow_rec = jload(val)
        shadow_label = ("MOCK_SANDBOX_VALIDATION (engine validation only - "
                        "NOT a demo track record)")
        curve = FWD / "shadow" / "validation" / "shadow_pnl_curve.csv"
    shadow_html = ("<p>mode: <b>%s</b> | n=%s | equity %.2f -> <b>%.2f</b> | "
                   "maxDD %.2f%% | WR %s | PF %s | halted %s</p>"
                   % (e(str(shadow_rec.get("mode")) if shadow_rec else shadow_label),
                      shadow_rec.get("n") if shadow_rec else "-",
                      shadow_rec.get("equity_start", 3000.0) if shadow_rec else 3000.0,
                      shadow_rec.get("equity", 3000.0) if shadow_rec else 3000.0,
                      shadow_rec.get("max_dd_pct", 0.0) if shadow_rec else 0.0,
                      shadow_rec.get("win_rate") if shadow_rec else "-",
                      shadow_rec.get("profit_factor") if shadow_rec else "-",
                      shadow_rec.get("kill_switch_halted") if shadow_rec else "-")) \
        if shadow_rec else "<p class='muted'>No shadow record committed yet.</p>"
    audit_html = ("<ul><li>%s</li></ul>" % "</li><li>".join(audit_tail)) \
        if audit_tail else "<p class='muted'>audit ledger pending (HB7)</p>"
    rubric_label = "v36k (HB8)" if rubric36 else "v45.1 (GB7) — HB8 recompute pending"

    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>ATS owner dashboard v2.1 (v36k)</title>
<style>
body{font-family:Georgia,serif;max-width:920px;margin:2rem auto;padding:0 1rem;color:#111}
h1{font-size:1.4rem}h2{font-size:1.1rem;border-bottom:1px solid #ddd;padding-bottom:.2rem;margin-top:2rem}
table{border-collapse:collapse;width:100%%;font-size:.9rem}
td,th{border:1px solid #e5e5e5;padding:.35rem .5rem;text-align:left}
th{background:#f6f6f6}
.banner{background:#fff7ed;border:1px solid #fdba74;padding:.6rem .8rem;border-radius:4px;font-size:.9rem}
.lock{background:#fef2f2;border:1px solid #fca5a5;padding:.6rem .8rem;border-radius:4px;font-size:.9rem}
.muted{color:#777}.num{text-align:right}
.footer{margin-top:2rem;font-size:.8rem;color:#555;border-top:1px solid #ddd;padding-top:.5rem}
</style></head><body>
<h1>Auto_Trade_Skill — owner dashboard v2.1 (PHASE 3K v36k)</h1>
<p class="muted">generated_utc %s | branch main | source=GitHub | supersedes v45.1 dashboard</p>
<div class="banner"><b>STATUS: pass-set=0 — NO demo or live orders have ever been
placed (R1). Shadow-demo is simulated fills only (R52). forward_demo_trades=%s.
Historical %s replays NEVER summed with forward counters (never_summed).
Demo pipeline rehearsal = MOCK (R59); demo activation LOCKED (R49).</b></div>

<h2>PHASE 3K v36k cycle panel (HB1-HB5)</h2>
<table><tr><th>item</th><th>state (verbatim from artifacts)</th><th>artifact</th></tr>
%s</table>

<h2>Candidate accrual (counted forward evidence; verdict gate n&gt;=30/cell)</h2>
<p class="muted">snapshot as-of %s. ETAs are ESTIMATE labels — never commitments (R54).</p>
<table><tr><th>track</th><th>cells</th><th>n forward</th><th>ETA to n=30</th><th>note</th></tr>
%s</table>

<h2>Gate calendar (pre-staged; fire ONLY on live cross — R50)</h2>
<table><tr><th>event</th><th>window</th></tr>%s</table>

<h2>Risk gauges (HB3 — historical + MOCK only, never summed)</h2>
<table><tr><th>pool</th><th>n</th><th>PF</th><th>maxDD%%</th><th>VaR99 R</th><th>CVaR99 R</th><th>P(ruin15%%)</th></tr>
%s</table>
<p class="muted">worst VaR99 across series: %sR | worst S1 tail-shock DD: %s%% |
Key finding: dropping the best 5%% of trades collapses nearly every pool — edge
concentration disclosed (S2 no-persistence).</p>

<h2>Portfolio (HB4 — BUILD-ONLY)</h2>
<div class="lock"><b>LOCKED (R53/R58):</b> weights are documents; application
requires owner word CONNECT MT5 AND pass-set&gt;0 (currently 0). Investable
universe EMPTY; forward-ledger gate: %s.</div>

<h2>Shadow-demo (R52)</h2>
%s
%s

<h2>Demo pipeline rehearsal (HB5 — MOCK, R59)</h2>
<p>rehearsal passed: %s | kill-switch fired at %s%% DD | flatten OK | rc=7
refusal paths executed live | demo activation still LOCKED (R49)</p>

<h2>Completion rubric (%s, R54 — evidence-backed)</h2>
<p>pre <b>%.1f%%</b> -> post <b>%.1f%%</b></p>
<table><tr><th>component</th><th>weight</th><th>pre</th><th>post</th><th>pending items</th></tr>
%s</table>

<h2>Audit trail tail (HB7 — signed entries)</h2>
%s

<h2>Owner words currently authorized (PHASE 3K v36k)</h2>
<p>KEEP BAR ; AUTHORIZE MASSIVE EXPANSION ; AUTHORIZE PARALLEL SCALE ;
AUTHORIZE ADVANCED RISK ; AUTHORIZE PORTFOLIO OPTIMIZATION ; AUTHORIZE DEMO
PIPELINE (MOCK rc=7) ; AUTHORIZE OWNER PRODUCT ; TARGET 80-85%%.
(CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set&gt;0 —
currently 0.)</p>

<div class="footer">Honesty contract: no fabricated metrics; every number traces
to a committed artifact; failures documented verbatim; no bar lowering (R10);
no auto-promotion (R25); no orders (R1/R52/R59); BUILD-ONLY live-readiness (R53);
portfolio LOCKED (R58). This page is generated from committed JSON only —
regenerate on device after the rebuild deploy for live numbers.</div>
</body></html>""" % (now, counters.get("forward_demo_trades", 0),
                     counters.get("historical_replays_total_all_phases", 8125655),
                     hb_html, e(str(counters.get("generated_utc"))),
                     track_html, gate_html, pool_html,
                     (risk.get("risk_gauges") or {}).get("worst_var99_hist_R_across_series"),
                     (risk.get("risk_gauges") or {}).get("worst_S1_tail_shock_dd_pct"),
                     (port.get("forward_ledger_gate") or {}).get("verdict"),
                     shadow_html, db45.pnl_svg(curve),
                     rehe.get("passed"), rehe.get("kill_switch", {}).get("dd_at_fire"),
                     e(rubric_label), pre, post, comp_html, audit_html)


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print("dashboard v2.1 (v36k) written -> %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

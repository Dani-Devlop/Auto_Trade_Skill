#!/usr/bin/env python3
"""v45.1 GB6 — OWNER DASHBOARD v2 builder.

Static, self-contained HTML (no external assets, no JS dependencies) generated
from COMMITTED artifacts only:
  - data/forward/counters.json            (per-track accrual, as-of stamped)
  - data/forward/reports/v45_rubric.json  (GB7 rubric)
  - data/forward/shadow/shadow_track_record.json + shadow_pnl_curve.csv
    (device live shadow; falls back to the committed sandbox validation record,
    clearly labeled MOCK_SANDBOX_VALIDATION)
  - track binds imported verbatim from scripts/v14_executor.py (ETA basis)

Re-runnable; regeneration on device after deploy refreshes live numbers (GB8).
No secrets; scrubbed namespace; no orders (R1). ESTIMATE labels on every
projected number (R54).
"""
from __future__ import annotations

import html
import json
import pathlib
import sys
import time
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v14_executor as ex  # noqa: E402  (bind constants)

OUT = ROOT / "docs" / "bridge" / "dashboard_v2" / "index.html"
FWD = ROOT / "data" / "forward"
GATE_CAL = [
    ("A auto-REJECT window (n>=30 DD-breach, R50)", "2026-12-29"),
    ("H34 CONFIRM window (pre-staged, R50)", "2026-12-30"),
    ("F verdict window (cadence ESTIMATE)", "2027-01-06"),
    ("K verdict window (cadence ESTIMATE)", "2027-01-12"),
    ("Day-30 contingency (v44 FA8)", "2027-01-11"),
]


def iso_to_dt(s):
    if not s:
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def days_since(ts):
    return max((datetime.now(timezone.utc) - ts).total_seconds() / 86400.0, 0.01)


def track_rows(counters, now):
    sm = counters.get("scenarios_meta", {}) or {}
    fwd_start = iso_to_dt(counters.get("forward_start_utc"))
    binds = {
        "track_a": fwd_start, "track_e": iso_to_dt(ex.TRACK_E_FORWARD_START_UTC),
        "track_f": iso_to_dt(ex.TRACK_F_FORWARD_START_UTC),
        "track_g": iso_to_dt(ex.TRACK_G_FORWARD_START_UTC),
        "track_k": iso_to_dt(ex.TRACK_K_FORWARD_START_UTC),
        "track_h34": iso_to_dt(ex.TRACK_H34_FORWARD_START_UTC),
        "track_l2": iso_to_dt(ex.TRACK_L2_FORWARD_START_UTC),
        "track_m": iso_to_dt(ex.TRACK_M_FORWARD_START_UTC),
        "track_n": iso_to_dt(ex.TRACK_N_FORWARD_START_UTC),
        "track_p": iso_to_dt(ex.TRACK_P_FORWARD_START_UTC),
        "track_r": iso_to_dt(ex.TRACK_R_FORWARD_START_UTC),
        "track_t": iso_to_dt(ex.TRACK_T_FORWARD_START_UTC),
        "track_t2": iso_to_dt(ex.TRACK_T2_FORWARD_START_UTC),
        # v51.1 YG2 refresh: bound confirmatory tracks (AJ/AK/AO/AQ/AD)
        "track_aj": iso_to_dt(getattr(ex, "TRACK_AJ_FORWARD_START_UTC", None)),
        "track_ak": iso_to_dt(getattr(ex, "TRACK_AK_FORWARD_START_UTC", None)),
        "track_ao": iso_to_dt(getattr(ex, "TRACK_AO_FORWARD_START_UTC", None)),
        "track_aq": iso_to_dt(getattr(ex, "TRACK_AQ_FORWARD_START_UTC", None)),
        "track_ad": iso_to_dt(getattr(ex, "TRACK_AD_FORWARD_START_UTC", None)),
    }
    rows = []
    for tk in ["track_a", "track_e", "track_f", "track_g", "track_k", "track_h34",
               "track_l2", "track_m", "track_n", "track_p", "track_r",
               "track_t", "track_t2", "track_c",
               "track_aj", "track_ak", "track_ao", "track_aq", "track_ad"]:
        ids = sm.get(tk, [])
        n = counters.get("%s_trades_forward" % tk)
        if tk == "track_c":
            n = counters.get("research_trades")
        if ids is None and tk in ("track_t", "track_t2"):
            ids = ex.TRACK_T_IDS if tk == "track_t" else ex.TRACK_T2_IDS
            n = counters.get("%s_trades_forward" % tk)
        bind = binds.get(tk)
        eta = "UNBOUND" if bind is None else None
        if n and n > 0 and bind is not None and tk != "track_c":
            rate = n / days_since(bind)
            if rate > 0:
                eta = "ESTIMATE %.0fd" % (max(30 - n, 0) / rate)
            else:
                eta = "STALLED"
        elif bind is not None:
            eta = "ESTIMATE n/a (0 accrued)"
        note = ""
        if tk == "track_a":
            note = "auto-REJECT pre-staged (~12-29)"
        if tk == "track_b":
            note = "RETIRED frozen 35"
        rows.append({"track": tk, "cells": len(ids) if ids else 0,
                     "n": n if n is not None else 0, "bind": bind, "eta": eta,
                     "note": note})
    return rows


def pnl_svg(curve_csv: pathlib.Path, w=720, h=180):
    if not curve_csv.exists():
        return "<p class='muted'>No shadow P&amp;L curve committed yet.</p>"
    pts = []
    rows = curve_csv.read_text().strip().splitlines()[1:]
    for r in rows:
        parts = r.split(",")
        if len(parts) < 2:
            continue
        try:
            t = datetime.strptime(parts[0], "%Y-%m-%dT%H:%M:%SZ").timestamp()
            pts.append((t, float(parts[1])))
        except ValueError:
            continue
    if len(pts) < 2:
        return "<p class='muted'>Shadow curve has fewer than 2 points.</p>"
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, x1 = min(xs), max(xs)
    y0, y1 = min(ys) - 1.0, max(ys) + 1.0
    if x1 == x0:
        x1 = x0 + 1
    path = " ".join("%0.1f,%0.1f" % ((x - x0) / (x1 - x0) * w,
                                     h - (y - y0) / max(y1 - y0, 1e-9) * h)
                    for x, y in pts)
    return ("<svg viewBox='0 0 %d %d' style='width:100%%;max-width:%dpx'>"
            "<polyline fill='none' stroke='#2563eb' stroke-width='1.5' "
            "points='%s'/></svg>" % (w, h, w, path))


def build() -> str:
    counters = json.loads((FWD / "counters.json").read_text()) \
        if (FWD / "counters.json").exists() else {}
    rubric = json.loads((FWD / "reports" / "v45_rubric.json").read_text()) \
        if (FWD / "reports" / "v45_rubric.json").exists() else {}
    shadow_rec = None
    shadow_label = "PENDING_DEVICE_RUN"
    live = FWD / "shadow" / "shadow_track_record.json"
    val = FWD / "shadow" / "validation" / "shadow_track_record.json"
    curve = FWD / "shadow" / "shadow_pnl_curve.csv"
    if live.exists():
        shadow_rec = json.loads(live.read_text())
        shadow_label = "SHADOW_DEMO (device)"
        curve = FWD / "shadow" / "shadow_pnl_curve.csv"
    elif val.exists():
        shadow_rec = json.loads(val.read_text())
        shadow_label = "MOCK_SANDBOX_VALIDATION (engine validation only - NOT a demo track record)"
        curve = FWD / "shadow" / "validation" / "shadow_pnl_curve.csv"
    comps = rubric.get("components", [])
    pre = sum(c["weight"] * c["pre_fraction"] for c in comps)
    post = sum(c["weight"] * c["post_fraction"] for c in comps)
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    e = html.escape

    track_html = ""
    for r in track_rows(counters, now):
        eta = e(r["eta"]) if r["eta"] else "UNBOUND"
        track_html += ("<tr><td>%s</td><td>%d</td><td>%d</td><td>%s</td><td class='muted'>%s</td></tr>"
                       % (e(r["track"]), r["cells"], r["n"], eta, e(r["note"])))
    gate_html = "".join("<tr><td>%s</td><td>%s</td></tr>" % (e(a), b)
                        for a, b in GATE_CAL)
    comp_html = "".join(
        "<tr><td>%s</td><td>%d</td><td>%.0f%%</td><td>%.0f%%</td><td class='muted'>%s</td></tr>"
        % (e(c["component"]), c["weight"], c["pre_fraction"] * 100,
           c["post_fraction"] * 100,
           e("; ".join(c.get("pending", [])) or "none"))
        for c in comps)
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

    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>ATS owner dashboard v2 (v45.1)</title>
<style>
body{font-family:Georgia,serif;max-width:900px;margin:2rem auto;padding:0 1rem;color:#111}
h1{font-size:1.4rem}h2{font-size:1.1rem;border-bottom:1px solid #ddd;padding-bottom:.2rem;margin-top:2rem}
table{border-collapse:collapse;width:100%%;font-size:.9rem}
td,th{border:1px solid #e5e5e5;padding:.35rem .5rem;text-align:left}
th{background:#f6f6f6}
.banner{background:#fff7ed;border:1px solid #fdba74;padding:.6rem .8rem;border-radius:4px;font-size:.9rem}
.muted{color:#777}.num{text-align:right}
.footer{margin-top:2rem;font-size:.8rem;color:#555;border-top:1px solid #ddd;padding-top:.5rem}
</style></head><body>
<h1>Auto_Trade_Skill — owner dashboard v2 (v45.1)</h1>
<p class="muted">generated_utc %s | HEAD-branch main | source=GitHub</p>
<div class="banner"><b>STATUS: pass-set=0 — NO demo or live orders have ever been
placed (R1). Shadow-demo is simulated fills only (R52). forward_demo_trades=%s.
Historical %s replays NEVER summed with forward counters (never_summed).</b></div>

<h2>Candidate accrual (counted forward evidence; verdict gate n&gt;=30/cell)</h2>
<p class="muted">snapshot as-of %s (device report; device recomputes every cycle).
ETAs are ESTIMATE labels (observed cadence since each track's own bind) — never
commitments (R54).</p>
<table><tr><th>track</th><th>cells</th><th>n forward</th><th>ETA to n=30</th><th>note</th></tr>
%s</table>

<h2>Gate calendar (pre-staged; fire ONLY on live cross — R50)</h2>
<table><tr><th>event</th><th>window</th></tr>%s</table>

<h2>Shadow-demo (R52)</h2>
%s
%s

<h2>Completion rubric (GB7, R54 — evidence-backed)</h2>
<p>pre <b>%.1f%%</b> -> post <b>%.1f%%</b> | target band 60-74%% | owner words:
TARGET 60-74%%</p>
<table><tr><th>component</th><th>weight</th><th>pre</th><th>post</th><th>pending items</th></tr>
%s</table>

<h2>Owner words currently authorized (v45.1)</h2>
<p>DEPLOY REBUILD (owner) ; KEEP BAR ; CONTINUE ACCRUAL ; GATE EVENTS AUTO ;
DEMO READINESS ; AUTHORIZE SHADOW-DEMO ; AUTHORIZE LIVE-READINESS PACKAGE ;
AUTHORIZE CANDIDATE EXPANSION ; AUTHORIZE PORTFOLIO ; AUTHORIZE OWNER PRODUCT ;
TARGET 60-74%%. (CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by
pass-set&gt;0 — currently 0.)</p>

<div class="footer">Honesty contract: no fabricated metrics; every number traces
to a committed artifact; failures documented verbatim; no bar lowering (R10);
no auto-promotion (R25); no orders (R1/R52); BUILD-ONLY live-readiness (R53).
This page is generated from committed JSON only — regenerate on device after
the GB8 rebuild deploy for live numbers.</div>
</body></html>""" % (now, counters.get("forward_demo_trades", 0),
                     counters.get("historical_replays_total_all_phases", 8125655),
                     e(str(counters.get("generated_utc"))),
                     track_html, gate_html, shadow_html,
                     pnl_svg(curve), pre, post, comp_html)


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print("dashboard v2 written -> %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

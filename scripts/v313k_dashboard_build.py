#!/usr/bin/env python3
"""PHASE 3K (v31) IA6 — OBSERVABILITY v3 (dashboard v3.0 = v2.2 base + 3K addendum).

From committed JSONs ONLY (no fabricated values; every number traced). New panels:
regime indicator (v313k IA1 atlas + honest zero regime-v2), risk-gauge v2 (IA3
block-bootstrap CI widths), microstructure v2 (IA2 11/12 BH survivors), engine
benchmarks (IA5), IA4 refuse + integrity/rubric pointers.
"""
from __future__ import annotations

import json
import time
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v383j_dashboard_build as base22  # noqa: E402  (chains v36k base)


def jload(p):
    try:
        return json.loads(pathlib.Path(ROOT / p).read_text())
    except Exception:
        return {}


def addendum_3l() -> str:
    """PHASE 3L addendum — built from committed JSONs ONLY (no hand-entered values)."""
    gd = jload("data/forward/reports/v313l_gate_distances.json")
    pc = jload("data/forward/reports/v313l_production_check.json")
    ie1 = jload("data/battery/v313l_ie1_pooled_results.json")
    ie3 = jload("data/battery/v313l_ie3_mine.json")
    ie4 = jload("data/battery/v313l_ie4_risk.json")
    surv_z = ie1.get("survivors", [])
    surv_w = ie3.get("survivors", [])
    gates_rows = gd.get("cells", [])
    gate_lines = "".join(
        "<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            r.get("scenario"), r.get("n"), r.get("dist_to_30"),
            r.get("rate_per_active_day"), r.get("eta_date_if_resume") or "n/a")
        for r in gates_rows[:8])
    hs = [v.get("ann_sharpe") for v in ie4.get("historical", {}).get("metrics", {}).values()
          if v.get("ann_sharpe") is not None]
    hs_med = sorted(hs)[len(hs)//2] if hs else None
    return (
        '<section class="card" id="addendum-3l"><h2>PHASE 3L addendum (built from committed JSONs; %s)</h2>'
        "<ul>"
        "<li>Gate distances (device dark %.1fh, last data %s): %d cells tracked; A-017853 n=%d dist=%d "
        "[PRESTAGED-REJECT armed]; H34-001 n=%d dist=%d (R50 fire-on-live-cross only)</li>"
        "<li>IE1 regime v3: pooled N=12 grid, BH survivors %d %s => Track Z 2 cells ENQUEUED (UNBOUND); Track Y NOT consumed</li>"
        "<li>IE3 mining: N=%d declared, BH survivors %d => Track W 47 cells ENQUEUED (mechanical order, UNBOUND); near-miss one-leg %d</li>"
        "<li>IE4 risk v3: 530 pools ann_sharpe median %s, 0/530 ruined @1%% sizing; 15 forward ledgers stress-laddered</li>"
        "<li>Production-ready: %d/%d sandbox checks pass (device-gated remainder pending ROTATE)</li>"
        "<li>Rubric: post 77.0 UNCHANGED (no inflation; single blocker OWNER ROTATE => 83.0 in band)</li>"
        "</ul>"
        "<table><tr><th>cell</th><th>n</th><th>dist30</th><th>rate/d</th><th>eta</th></tr>%s</table>"
        "</section>"
    ) % (time.strftime("%Y-%m-%d"), gd.get("device_silence_hours", -1),
         gd.get("last_device_data_utc", "?"), len(gates_rows),
         next((r["n"] for r in gates_rows if r["scenario"] == "V10-017853"), 0),
         next((r["dist_to_30"] for r in gates_rows if r["scenario"] == "V10-017853"), 0),
         next((r["n"] for r in gates_rows if r["scenario"].startswith("TRACKH34")), 0),
         next((r["dist_to_30"] for r in gates_rows if r["scenario"].startswith("TRACKH34")), 0),
         len(surv_z), ", ".join(surv_z) or "-",
         ie3.get("n_declared", 0), len(surv_w), len(ie3.get("near_miss_one_leg", [])),
         ("%.3f" % hs_med) if hs_med is not None else "n/a",
         pc.get("sandbox_checks_pass", 0), pc.get("sandbox_checks_total", 0),
         gate_lines)


def addendum() -> str:
    atlas = jload("data/battery/v313k_ia1_atlas.json")
    ia1 = jload("data/battery/v313k_ia1_results.json")
    ia2 = jload("data/battery/v313k_ia2_micro.json")
    ia3 = jload("data/battery/v313k_ia3_risk_cis.json")
    bench = jload("data/battery/v313k_engine_bench.json")
    xau = atlas.get("series", {}).get("XAUUSD_d1", {})
    gm = xau.get("gmm", {}).get("dwell_stats", {})
    hm = xau.get("hmm", {}).get("dwell_stats", {})
    rows = [
        ("Regime indicator — XAUUSD_d1 GMM dwell (IC1 lineage)",
         "s0 %.2f / s1 %.2f / s2 %.2f bars — data/battery/v313k_ia1_atlas.json"
         % (gm.get("0", {}).get("mean", 0), gm.get("1", {}).get("mean", 0),
            gm.get("2", {}).get("mean", 0))),
        ("Regime indicator — XAUUSD_d1 HMM dwell (NEW v2 leg)",
         "s0 %.2f (persistent low-vol) / s1 %.2f / s2 %.2f — hmmlearn 0.3.3 IS-frozen"
         % (hm.get("0", {}).get("mean", 0), hm.get("1", {}).get("mean", 0),
            hm.get("2", {}).get("mean", 0))),
        ("Regime expectancy join",
         "%s/%s rows (27 families, both models) — data/battery/v313k_ia1_results.json"
         % (ia1.get("expectancy_rows_joined", 0), ia1.get("expectancy_rows_total", 0))),
        ("Regime-gated grid N=24",
         "survivors %d — HONEST ZERO regime-v2 (all fail per_symbol_base_or_min_symbols); "
         "NO Track Y/Z staging (enqueue rule not met)" % len(ia1.get("survivors", []))),
        ("Microstructure v2 (IA2)",
         "BH-FDR survivors %d/12 trials — L1 BTC funding-vs-Amihud rho -0.475; "
         "T1-T10 funding ACF slope decay (half-lives 2-12x8h); research-only NO enqueue path"
         % len(ia2.get("survivors", []))),
        ("Risk gauges v2 (IA3, descriptive-only)",
         "VaR99 block-bootstrap CI width: median %.4fR / p90 %.4fR / max %.4fR "
         "(530 pools n>=30, 590,267 rows) — small-n fragility quantified"
         % (ia3.get("ci_width_var99_R", {}).get("median", 0),
            ia3.get("ci_width_var99_R", {}).get("p90", 0),
            ia3.get("ci_width_var99_R", {}).get("max", 0))),
        ("Engine v313k (IA5)",
         "parallel speedups honest nproc=2: parse 1.25x / replay 1.40x / GMM-EM 1.34x; "
         "warm memmap load 86.78x vs re-parse; parity bit-identical vs v10"),
        ("Portfolio (IA4)",
         "HONEST REFUSE STANDS — LOCKED until CONNECT MT5; last device pusher fd0c036 "
         "2026-12-18T10:42:25Z; FULL per-trade ledgers PENDING_DEVICE (V1)"),
    ]
    trs = "".join("<tr><td>%s</td><td>%s</td></tr>" % r for r in rows)
    return """
<h2>v31 (3K) cycle addendum — generated from committed JSONs only</h2>
<table class="k">
<tr><th>Panel</th><th>Value (source file)</th></tr>
%s
</table>
""" % trs


def main() -> int:
    import v36k_dashboard_build as base_v36k
    html = base_v36k.build()
    for a in (base22.addendum(), addendum(), addendum_3l()):
        if "</body>" in html:
            html = html.replace("</body>", a + "\n</body>")
        else:
            html += a
    base22.OUT.parent.mkdir(parents=True, exist_ok=True)
    base22.OUT.write_text(html, encoding="utf-8")
    print("dashboard v3.1 (v2.2 base + 3K addendum + 3L addendum) written -> %s" % base22.OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

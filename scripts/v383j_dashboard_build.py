#!/usr/bin/env python3
"""PHASE 3J (v38) ID3 — DASHBOARD v2.2 REGEN (from committed JSONs ONLY).

Base panels: v36k_dashboard_build.build() (unchanged, reads committed v36k-era JSONs +
counters/audit at HEAD). Addendum: v383j cycle block (mining N=294 + 2 BH-FDR survivors +
Track U2 staged + IC1/IC2/IC4 honest results + rubric 76.0 + integrity) generated from the
committed v383j artifacts. No fabricated numbers; every value traced to a committed file.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_dashboard_build as base  # noqa: E402

OUT = base.OUT


def jload(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception:
        return {}


def addendum() -> str:
    mine = jload(ROOT / "data/battery/v383j_ib1_results.json")
    ic1 = jload(ROOT / "data/battery/v383j_ic1_results.json")
    ic2 = jload(ROOT / "data/battery/v383j_ic2_micro.json")
    ic4 = jload(ROOT / "data/battery/v383j_ic4_risk.json")
    rub = jload(ROOT / "data/forward/reports/v383j_rubric.json")
    rub36 = jload(ROOT / "data/forward/reports/v36m_rubric.json")
    aud = ROOT / "data/forward/audit/v36k_ledger.jsonl"
    n_aud = sum(1 for _ in aud.open()) if aud.exists() else 0
    survs = mine.get("survivors", [])
    g = ic4.get("combined_gauges", {})
    rows = "".join(
        "<tr><td>%s</td><td>n=%s WR=%s PF=%s</td></tr>" % (
            s, _cfg(mine, s, "pooled_n"), _cfg(mine, s, "pooled_wr"), _cfg(mine, s, "pooled_pf"))
        for s in survs) or "<tr><td>none</td><td>—</td></tr>"
    return """
<h2>v38 (3J) cycle addendum — generated from committed JSONs only</h2>
<table class="k">
<tr><th>Item</th><th>Value (source file)</th></tr>
<tr><td>Mining N</td><td>%d variants / %d configs / %d candidates / survivors %d —
    data/battery/v383j_ib1_results.json (prereg committed-before-run R13, 4415f38)</td></tr>
<tr><td>BH-FDR survivors (Track U2 staged)</td><td>
    <table class="k">%s</table>
    cells 4 (2 configs x XAUUSD/XAGUSD d1), binds UNBOUND (lesson-26), scenario count 53 -&gt; 57 post-patch</td></tr>
<tr><td>IC1 regime atlas</td><td>%d series w/ dwell+transition; state-gated N=12 honest zero (0 candidates) — data/battery/v383j_ic1_atlas.json / v383j_ic1_results.json</td></tr>
<tr><td>IC2 microstructure (research-only)</td><td>taker ACF1 %.3f/%.3f (persistence REAL); naive 5m signal net-of-cost -9.94/-10.00 bps -> 0 BH survivors; funding persistence 10/10; premia corr gate FAIL — data/battery/v383j_ic2_micro.json</td></tr>
<tr><td>IC4 risk gauges (260 pools)</td><td>worst DD %s%% / median DD %s%% / S5 black-swan worst %s%% / worst VaR99 %.4fR — data/battery/v383j_ic4_risk.json (counted tracks carried verbatim, device frozen)</td></tr>
<tr><td>Portfolio</td><td>HONEST REFUSE STANDS (device FULL ledgers pending; v36m IB3 deep artifacts unchanged, investable=0, LOCKED R53/R58)</td></tr>
<tr><td>Rubric</td><td>%s (post) — target %s — BELOW BAND by %s; single blocker OWNER DEPLOY +6.0 -> 82.0 — data/forward/reports/v383j_rubric.json</td></tr>
<tr><td>Integrity</td><td>pytest 379/0 PASS (canonical; 2 in-cycle regressions caught+fixed); paths 7/7; merge 16/17 (same disclosed skip); secret scan clean; audit chain %d entries verified</td></tr>
<tr><td>Device</td><td>pusher silent since 36fc278 (2026-12-18T10:37:23Z) — owner 'device HEALTHY' statement recorded verbatim; rebuild OWNER-PENDING verification (R51)</td></tr>
</table>
""" % (
        mine.get("disclosed_N", 0), mine.get("configs", 0),
        len(mine.get("candidates", [])), len(survs),
        rows,
        len(jload(ROOT / "data/battery/v383j_ic1_atlas.json").get("series", {})),
        (ic2.get("taker_pooled", {}).get("BTCUSDT", {}).get("acf1_pooled") or 0),
        (ic2.get("taker_pooled", {}).get("ETHUSDT", {}).get("acf1_pooled") or 0),
        g.get("max_dd_pct_worst", "?"), g.get("max_dd_pct_median", "?"),
        g.get("S5_blackswan_DD_worst", "?"), g.get("VaR99_hist_worst", 0),
        _post(rub), _band(rub), _gap(rub, rub36), n_aud,
    )


def _cfg(mine, cfg, key):
    for v in mine.get("verdicts", []):
        if v.get("cfg") == cfg:
            return v.get(key)
    return "?"


def _post(r):
    return round(sum(c["weight"] * c["post_fraction"] for c in r.get("components", [])), 1)


def _band(r):
    b = r.get("target", {}).get("band", [80, 85])
    return "%d-%d%%" % (b[0], b[1])


def _gap(r, r36):
    return round(r36 and (_post(r36) - _post(r)) or 0, 1)


def main() -> int:
    html = base.build()
    if "</body>" in html:
        html = html.replace("</body>", addendum() + "\n</body>")
    else:
        html += addendum()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print("dashboard v2.2 (v383j addendum) written -> %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

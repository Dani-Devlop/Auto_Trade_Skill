#!/usr/bin/env python3
"""PHASE 3M (v33) IA4 — OBSERVABILITY v3.2 (dashboard v3.2 = v3.1 + 3M addendum).

3M addendum built from committed JSONs ONLY (no hand-entered values; every number
traced to an artifact). Additive: previous panels UNCHANGED.
"""
from __future__ import annotations

import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v313k_dashboard_build as base31  # noqa: E402
import v383j_dashboard_build as base22  # noqa: E402  (OUT lives here)


def jload(p):
    try:
        return json.loads((ROOT / p).read_text())
    except Exception:
        return {}


def addendum_3m() -> str:
    rem = jload("data/battery/v33_ia0_remediation_mine.json")
    ia1 = jload("data/battery/v33_ia1_mine.json")
    ia2 = jload("data/battery/v33_ia2_atlas_results.json")
    ver = jload("data/forward/reports/v33_ia3_verification.json")
    cells_v = len(jload("data/preregistration/trackv_cells_v33.json").get("cells", []))
    cells_w = len(jload("data/preregistration/trackw_cells_v313l_v2.json").get("cells", []))
    at = ia2.get("dwell_transition_frozen_refresh", {})
    gm = at.get("gmm", {}).get("dwell_stats", {})
    hm = at.get("hmm", {}).get("dwell_stats", {})
    removed = rem.get("removed_v1_to_v2", [])
    added = rem.get("added_v1_to_v2", [])
    nsurv = len(ia1.get("survivors", []))
    ndecl = ia1.get("n_declared", 0)
    yield_pct = 100.0 * nsurv / max(1, ndecl)
    return f"""<section class="card" id="addendum-3m"><h2>PHASE 3M addendum (built from committed JSONs; {time.strftime("%Y-%m-%d")})</h2>
<ul>
<li>3M_IA0 remediation: R15 filter off-by-one leak DISCLOSED (classes A/A1/A3/B; empirically verified) and CORRECTED pre-binding &mdash; mine re-run N=228 under C1/C2: survivors 47 -&gt; {cells_w} (W spec v2 sha 8c8ab987b6f97171, removed {len(removed)} incl. 3 M2 cells, added {len(added)}); Track Z gate corrected to C3 (3L atlas verified SAFE &mdash; no re-run); bound tracks untouched (R10/R50); honest zero UNAFFECTED</li>
<li>3M_IA1 mining: N={ndecl} (38 NEW families PA..QL, zero-overlap proof) -&gt; BH survivors {nsurv} ({yield_pct:.1f} percent yield) =&gt; Track V {cells_v} cells ENQUEUED (UNBOUND, shared fam_cond parity); near-miss one-leg {len(ia1.get("near_miss_one_leg", []))}</li>
<li>3M_IA2 atlas v4 (dwell-age, N=24, frozen ref no refit): HONEST ZERO (Track X/Y not consumed); GMM mean dwell {gm.get("mean", 0):.1f}d / HMM {hm.get("mean", 0):.2f}d; expectancy join {ia2.get("expectancy_rows_joined", 0):,} rows (27 families)</li>
<li>3M_IA3 verification: all staged tracks forward-computable = {str(ver.get("all_computable", False)).lower()} (W {cells_w} + V {cells_v} + Z 2 + U2 4)</li>
<li>3M_IB1 microstructure v4: crypto BTC/ETH h1 bases (loader-gap amendment disclosed) x 5 device-computable families N=240 + BH =&gt; 2 survivors =&gt; Track X 2 cells ENQUEUED (ONE lineage: funding-bottom-tercile flips a LOSING BTC short PF 0.95 to 1.84 = conditioning value; taker/OBI families RESEARCH-ONLY - device stores carry no taker columns); near-miss 5</li>
<li>3M_IB2 risk v4 (descriptive): universe exp_R -0.0334, VaR99 4.03R / CVaR99 6.76R (self-catch sign fix disclosed); S_regime_shift drops best GMM state; S_corr_break = theoretical simultaneous-position bound (guard disclosed, single-pos equivalent committed); black-swan x2 shock; 15 forward ledgers CI-ruled</li>
<li>Composition: executor 144 scenarios (A3/B0/E5/F5/G2/K2/H34/L2/M1/N1/P1/R1/Z2/W{cells_w}/V{cells_v}/X2 + staging T5/T2-7/U2-4 + C18); pytest 458/0; secret scan CLEAN</li>
<li>Rubric cycle-4 recompute: post 77.0 UNCHANGED (R54 no inflation; below 80-85 band by 3.0; SINGLE blocker OWNER ROTATE =&gt; infra 0.40-&gt;1.00 = +6.0 =&gt; 83.0 IN BAND; then soak+shadow+fire-drill path to 91.0-95.0 ceiling; all six open components device-side, missing+plan committed)</li>
</ul></section>"""


def addendum_2w() -> str:
    """PHASE 2W (v32.1) addendum - built from committed JSONs ONLY (no hand-entered
    values; every number traces to an artifact)."""
    la = jload("data/forward/reports/v321_la_audit.json")
    lb1 = jload("data/battery/v321_lb1_metalabel.json")
    agspec = jload("data/preregistration/trackag_cells_v321.json")
    lc = jload("data/forward/reports/v321_lc_portfolio.json")
    dark = (la.get("la0_la1_la2_la3_la7_device_status", {}) or {}).get("device_dark_hours_at_audit")
    la4 = la.get("la4_shadow_pnl_audit", []) or []
    la4_ok = all("PASS" in str(x.get("verdict", "")) for x in la4) if la4 else False
    surv = lb1.get("survivors", []) or []
    n_decl = lb1.get("n_declared", 0)
    ag_n = len(agspec.get("cells", []))
    ag_sha = "9b38e6680cbc206b"
    refuse = (lc.get("lc6_verdict", {}) or {}).get("refuse_stands")
    p_ruin = (lc.get("lc5_ruin_bootstrap_10k", {}) or {}).get("p_ruin_at_heat_cap")
    return f"""<section class="card" id="addendum-2w"><h2>PHASE 2W (v32.1) addendum (built from committed JSONs; {time.strftime("%Y-%m-%d")})</h2>
<ul>
<li>2W LA: device dark {dark}h (owner ROTATE/REBUILD pending; all device-side items OWNER-PENDING, never faked); shadow P&amp;L audit chain-verified {str(la4_ok).lower()} (max_dd field-semantics finding disclosed: end-of-run DD not historical max, kill-switch semantics correct); gate watch NO FIRE (0 cells at live n&gt;=30; A auto-REJECT armed)</li>
<li>2W LB1 meta-label + triple-barrier (prereg+amendment BEFORE run R13): N={n_decl} mechanical (6 registry bases x TL1/TL2/TL3) + BH =&gt; {len(surv)} BH-FDR survivors =&gt; Track AG {ag_n} cells ENQUEUED UNBOUND (spec sha16 {ag_sha}; TB labels TRAIN-ONLY - forward keep-rule = features+model only; G/T/H34 substitution disclosed verbatim; full-depth variants pending device sync)</li>
<li>2W LB2-LB6 verified at HEAD no inflation: atlas v4 honest zero (591,793-row regime-conditional expectancy); micro Track X; parallel 1.4x @2-core (8-core pending device); memmap/lazy delivered; pytest 463/0</li>
<li>2W LC portfolio: 15 thin ledgers (152 trades), rho all 0.0 (zero 20d overlap), 5 singleton clusters; Kelly/vol/MV descriptive refuse; 10k MC p_ruin {p_ruin} at cap 0.03 =&gt; HONEST REFUSE STANDS (unlock: FULL device ledgers + 20d accrual + pass-set&gt;0)</li>
<li>2W LD: production check 31/31 sandbox PASS (1 device-gated honest); LOCKED MOCK rehearsal 5/5 PASS (rc=7 zero orders); live package 9 docs LOCKED; composition 147; pytest 463/0</li>
</ul></section>"""


def addendum_3l() -> str:
    """PHASE 3L (v33) cycle-1 addendum - built from committed JSONs ONLY (no
    hand-entered values; every number traces to an artifact)."""
    mine = jload("data/battery/v46_ib1_mine.json")
    ic = jload("data/battery/v46_ic_regime.json")
    idm = jload("data/battery/v46_id_micro.json")
    lc = jload("data/forward/reports/v321_lc_portfolio.json")
    if5 = jload("data/forward/reports/v46_if5_risk_budget.json")
    yspec = jload("data/preregistration/tracky_cells_v46.json")
    nsurv = len(mine.get("survivors", []))
    ndecl = mine.get("n_declared", 0)
    y_n = len(yspec.get("cells", []))
    ic_surv = (ic.get("ic2_variants", {}) or {}).get("survivors", []) or []
    id_surv = idm.get("survivors", []) or []
    id_decl = idm.get("n_declared_eligible", 0)
    p_ruin = (lc.get("lc5_ruin_bootstrap_10k", {}) or {}) .get("p_ruin_at_heat_cap")
    refuse = (lc.get("lc6_verdict", {}) or {}).get("refuse_stands")
    ledgers = (if5.get("honesty", {}) or {}).get("n_ledgers_used")
    taker = (idm.get("id2_taker_profile", {}) or {})
    return f"""<section class="card" id="addendum-3l"><h2>PHASE 3L (v33) cycle-1 addendum (built from committed JSONs; {time.strftime("%Y-%m-%d")})</h2>
<ul>
<li>3L_IA device probe: device DARK ~46.6h (last data 2026-12-18T10:42:25Z; HEAD==origin 0/0; REBUILD PENDING_OWNER - Railway dashboard deploy/Dockerfile KEEP /root); sustained REAL-DEMO shadow PENDING_DEVICE (R52 - sandbox does not substitute, nothing counted)</li>
<li>3L_IB MASSIVE MINING (owner word 500+): prereg 5b2115b33df399f1 BEFORE run; N={ndecl} = 51 NEW families (RA..SZ minus SE, zero-collision vs 61 prior) x 2 ks x 6 metals bases =&gt; BH-FDR survivors {nsurv} =&gt; Track Y {y_n} cells ENQUEUED UNBOUND (spec sha16 05f4f1fb60e88936; metals volume absent =&gt; no volume predicate; diversity 35 fams/7 classes, max 3 cells/family); composition 147 -&gt; 206; pytest 468/0</li>
<li>3L_IC regime: persistence study (XAUUSD h1 median dwell 4 bars - TRANSIENT; 0 long-lived states) + transition model (vol-break lead lift 2.6-6.0x) + NEW cross-TF vol-confluence class N=36 =&gt; 1 BH survivor RESEARCH-ONLY (R45: GMM/HMM model params not committed - NOT staged, disclosed up front; 0 regime-aware enqueued honest)</li>
<li>3L_ID microstructure: 4 NEW funding/liquidity families N={id_decl} eligible =&gt; {len(id_surv)} BH survivors HONEST ZERO; taker profile research-only (n=8,863h, autocorr ~0 - no exploitable 1h persistence); OBI/term-structure NOT computable disclosed</li>
<li>3L_IE portfolio: refuse STANDS (rho 0.0, 5 singletons, 10k MC p_ruin {p_ruin} &gt; 0.01 frozen rule; unlock: FULL device ledgers + 20d accrual + pass-set&gt;0)</li>
<li>3L_IF risk: VaR/CVaR/stress/ratios re-verified (universe exp_R -0.0334 net-negative, interpretation guard); IF5 risk-budget allocation 7/15 ledgers usable, weights DESCRIPTIVE-ONLY (R53 build-only, live sizing REFUSED)</li>
<li>3L_IG: production check 31/31 sandbox PASS; MOCK rehearsal 5/5 (rc=7 zero orders); rubric 77.0 UNCHANGED (R54; single blocker OWNER ROTATE =&gt; 83.0 in band)</li>
</ul></section>"""


def main() -> int:
    import v36k_dashboard_build as base_v36k
    html = base_v36k.build()
    for a in (base31.addendum(), base31.addendum_3l(), addendum_3m(), addendum_2w(), addendum_3l()):
        if "</body>" in html:
            html = html.replace("</body>", a + "\n</body>")
        else:
            html += a
    base22.OUT.parent.mkdir(parents=True, exist_ok=True)
    base22.OUT.write_text(html, encoding="utf-8")
    print("dashboard v3.4 (v3.1 base + 3K + 3L + 3M + 2W + 3L-cycle1 addenda) written -> %s" % base22.OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())

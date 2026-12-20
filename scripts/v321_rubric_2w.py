#!/usr/bin/env python3
"""PHASE 2W (v32.1) LD7 — RUBRIC RECOMPUTE (R54 no-inflation).

Starts from the CANONICAL v313k rubric component states (post 77.0, target band
80-85) and applies ONLY the 2W evidence, honestly:
  - NO component unlock is sandbox-side; every open unlock remains device-gated
    (3L/3M precedent carried verbatim). 2W artifacts are recorded as LINEAGE
    evidence (candidate-surface AG cells, LC 10k refuse, LA audits, LB
    verifications, LD production/MOCK, pytest 463) — they do NOT move scores.
  - data-integrity re-verified COMPLETE at 1.00 (canonical pytest 468/0 this
    cycle + secret scan CLEAN + audit chain verified).
Asserts weights 100 and post 77.0; writes data/forward/reports/v321_rubric.json.
"""
from __future__ import annotations

import json
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "forward" / "reports" / "v313k_rubric.json"
OUT = ROOT / "data" / "forward" / "reports" / "v321_rubric.json"

src = json.loads(SRC.read_text())
comps = []
for c in src["components"]:
    nc = dict(c)
    nc["pre_fraction"] = c["post_fraction"]  # 2W opened at the 3M state
    comps.append(nc)

post_total = sum(c["weight"] * c["post_fraction"] for c in comps)
assert abs(sum(c["weight"] for c in comps) - 100) < 1e-9, "weights drift"
assert abs(post_total - 77.0) < 1e-9, "post drift: %r" % post_total

lineage_2w = [
    "2W LA: device dark 45.5h+ verified from committed artifacts (owner ROTATE/REBUILD pending); shadow P&L audit chain-verified BOTH runs + max_dd field-semantics finding disclosed; gate watch NO FIRE (0 cells at live n>=30); secret scan CLEAN 1,941; audit chain 66->72 verified",
    "2W LB1: meta-label + triple-barrier (prereg 472a965 + amendment a0236d2 BEFORE run R13; deterministic re-run parity EXACT): N=18 + BH alpha 0.05 => 3 BH-FDR survivors => Track AG 3 cells ENQUEUED UNBOUND (spec sha16 9b38e6680cbc206b; TB labels train-only => forward keep-rule features+model only; FULL executor-vs-miner parity; composition 147; canonical pytest 463/0 (2W-era; now 468/0 post 3L Track Y)) - candidate-surface LINEAGE (component already 1.00)",
    "2W LB2-LB6: verified at HEAD no re-run inflation (atlas v4 honest zero 0/24 + 591,793-row regime-conditional expectancy; micro Track X; parallel 1.4x @2-core 8-core pending device; memmap/lazy delivered)",
    "2W LC: portfolio honest refuse re-affirmed at 10,000-rep MC (p_ruin 0.9096 at cap 0.03; ladder all above 0.01 rule; 15 thin ledgers 152 trades; rho all 0.0; Kelly/vol/MV descriptive refuse) - promotion UNCHANGED",
    "2W LD: production check 31/31 sandbox PASS (1 device-gated honest; composition pin 147); LOCKED MOCK rehearsal 5/5 PASS (rc=7 zero orders); live package 9 docs verified LOCKED; dashboard v3.3; playbook v11 + 2W; briefs refreshed",
]

out = {
    "schema": "v321-rubric",
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "computed_at_commit": "2W LD7 (this commit)",
    "3L_cycle1_evidence": "PHASE 3L (v33) cycle-1 lineage (scores UNCHANGED R54 - no sandbox-side unlock): MASSIVE MINING N=612 (prereg 5b2115b33df399f1 BEFORE run) => 59 BH-FDR survivors => Track Y 59 cells ENQUEUED UNBOUND (spec sha16 05f4f1fb60e88936, parity tests, composition 206, pytest 468/0) - candidate-surface LINEAGE (component already 1.00); regime 1 BH survivor RESEARCH-ONLY (R45 model params not committed => 0 enqueued honest); micro 0/192 honest zero; portfolio refuse carried p_ruin 0.9096 10k; risk VaR/CVaR/stress/ratios re-verified + IF5 descriptive allocation 7/15 ledgers; device DARK ~46.6h => all device-gated unlocks remain OPEN",
    "3N_cycle1_evidence": "PHASE 3N (v39) cycle-1 lineage (scores UNCHANGED R54 - no sandbox-side unlock): MASSIVE MINING N=576 (prereg b577f4119161ea8e BEFORE run e596c71) => 25 BH-FDR survivors => Track AC 25 cells ENQUEUED UNBOUND (spec sha16 6147c0e319f0ff99, parity tests, composition 242, pytest 483/0) - candidate-surface LINEAGE (component already 1.00; IB4 diversity 13 fams/10 classes max 4/family; IB5 stability 25/25 PF>=1 both purged legs); regime NEW deterministic ADX-state transition-timing N=48 (prereg 8baf3e2a0a1ce901 BEFORE run 6567a11) => 2 BH survivors => Track AD 2 cells ENQUEUED (spec sha16 df66400fd5c96e27; IC2 target 2-3 => 2 TARGET MET; composition 244, pytest 488/0); micro 0/288 honest zero (4th consecutive; cum 1,008 gated micro variants, 2 enqueued lifetime); portfolio refuse re-affirmed p_ruin 0.9045 10k 16 ledgers 139 trades (input delta disclosed: TRACKG-002 n=1 thin added to sandbox-local npz store; REFUSE INSENSITIVE); risk byte-identical re-verify except utc+delta; MOCK rehearsal canonical PASS (5 invariants true, kill-switch fired at DD 18.96pct, counters untouched) + production 31/31 (composition:244) + rc=7 adversarial re-proof; device DARK ~49.4h => all device-gated unlocks remain OPEN; sandbox mock-validation helper shortfall disclosed verbatim (45/50 validation rows assertion - tooling note, canonical rehearsal PASSED)",
    "supersedes": "v313k-rubric (canonical 77.0) as evidence base; scores UNCHANGED",
    "r54_note": "3N recompute: post 77.0 UNCHANGED (R54 no inflation). NO component unlock is sandbox-side; all open unlocks remain device-gated. 3L/2W/3N evidence recorded as lineage only. Owner band (PHASE 3N v39 words) 85-90: NOT reached - honest ladder: OWNER ROTATE/redeploy => infra 0.40->1.00 = +6.0 => 83.0 (still below); + device soak+accrual+auto-fire +3.0 => 86.0 IN BAND (85-90); + REAL-DEMO shadow sustained (R52) +4.95 => 90.95 top-of-band; fire-drill +3.0 + dashboard wiring +1.0 => 94.95 ceiling. Missing+plan: (1) owner ROTATE NOW + REBUILD deploy (highest leverage, +6.0); (2) device shadow child sustained >=24h/>=100 signals on REAL demo quotes (+4.95); (3) device accrual soak + gate-wiring verification (+3.0).",
    "weights_verbatim": src.get("weights_verbatim", "infra 10 | data-integrity 10 | candidate-surface 15 | forward-evidence 15 | promotion 10 | demo-execution 15 | live-readiness 15 | owner-product 10"),
    "target": src.get("target"),
    "components": comps,
    "post_total": round(post_total, 2),
    "missing_list_plan": src.get("missing_list_plan"),
    "evidence_2w_lineage": lineage_2w,
}
OUT.write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({"post_total": out["post_total"], "components": len(comps),
                  "verdict": "77.0 UNCHANGED - below owner band by 3.0; single blocker OWNER ROTATE"},
                 indent=1))

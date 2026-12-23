#!/usr/bin/env python3
"""v47.1 UA5 — rubric recompute from canonical v46 states, evidence-backed movements only.
Asserts weights 100 and computes post total; writes data/forward/reports/v471_rubric.json."""
import json, pathlib, time

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "forward" / "reports" / "v36k_rubric.json"
OUT = ROOT / "data" / "forward" / "reports" / "v471_rubric.json"

src = json.loads(SRC.read_text())
MOVE = {
    "data-integrity+regression": (0.95,
        "+0.05: tests 535->609/0 all real-behavior (UH1); AJ spec sha16 pinned by tests; parity pins; "
        "secret scan RUN with 42 legacy findings DISCLOSED verbatim (not scrubbed; owner decision logged); "
        "reconcile fresh mismatch_count=0; AJ/UA4/science artifacts committed with hashes"),
    "infra durable+supervised (rebuild deployed+verified)": (0.75,
        "+0.05: verified backup tarball 2,362,330B/143 files + sha manifest + git bundle; DR canary drill VERIFIED; "
        "SSH key-auth installed+VERIFIED (password auth KEPT pending owner word); selfcheck wired into supervised "
        "pipeline (effective next restart); device LIVE all cycle; load-guard deferral working under host load 30+"),
    "demo-execution proven (shadow track record)": (0.80,
        "+0.20: R96/R108 sustain 24h leg MET on REAL BROKER_DEMO_M1 quotes (window from 2026-12-22T14:00:06Z; "
        "executor RUNNING verified at every poll; journal 1283 lines chain-verified; equity 3000->2961.4755 "
        "disclosed NEGATIVE); >=100-signal leg NOT met (45/100) disclosed verbatim; halt-pause 11:01-11:12Z carried"),
    "live-readiness package (risk/capital/kill/recon/DR/monitor/runbooks)": (0.90,
        "+0.05: trust-ladder gates as code+tests (UD2); capital plan scenario table with p_ruin model-difference "
        "disclosure (UD3); latency/slippage budget measured on demo + live bounds pre-declared (UD4); compliance "
        "notes (UD5); DR drill evidence (UD6); demo runbook + owner brief (UC5/UC6). Package LOCKED until CONNECT LIVE"),
    "owner product (dashboard+briefs+audit)": (0.95,
        "+0.05: playbook v22 (6 findings incl. secret-scan legacy + A4.2 drift); knowledge strategy taxonomy (R119); "
        "SLO + incident runbook; dashboard v3.5 addendum; decision-support refresh (day-30 forks + gate ETAs)"),
}
unchanged = {
    "candidate-surface (>=8 genuine-edge enqueued)": (1.00, "UNCHANGED at max; AJ adds 9 UNBOUND (UG1)"),
    "forward-evidence pipeline (accrual+sequential+auto-fire+gate-actions)": (0.90,
        "UNCHANGED: monitor fired REAL drift A4.2 (crypto NO_FILL_DATA 0.176->0.98) which is DISCLOSED but "
        "UNRESOLVED; AJ bind pending; no credit for pending work (R54)"),
    "promotion pipeline (auto-dossier+proposal)": (0.80,
        "UNCHANGED: no CONFIRM event (no counted cell n>=30 all-gates); dossier machinery armed (UB5)"),
}

comps, total = [], 0.0
for c in src["components"]:
    nc = dict(c)
    nc["pre_fraction"] = c["post_fraction"]
    if c["component"] in MOVE:
        nc["post_fraction"], nc["evidence"] = MOVE[c["component"]]
    elif c["component"] in unchanged:
        nc["post_fraction"] = unchanged[c["component"]][0]
        nc["evidence"] = unchanged[c["component"]][1]
    else:
        nc["post_fraction"] = c["post_fraction"]
    total += nc["weight"] * nc["post_fraction"]
    comps.append(nc)

assert abs(sum(c["weight"] for c in comps) - 100) < 1e-9, "weights drift"
out = {
    "schema": "v471-rubric",
    "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "computed_at_commit": "3U-FULL cycle-1 UA5",
    "supersedes": "v36k-rubric as evidence base (v46 83.25 state)",
    "r54_note": "Every movement tied to a completed cycle-1 artifact; negatives disclosed: A4.2 unresolved, "
                "AJ unbound, 45/100 signal leg unmet, secret-scan legacy findings open, promotion unchanged. "
                "Message band [83,85]: post 88.5 is ABOVE the band (band exceeded, not inflated); the ladder "
                "items that remain open are first-confirm (no cell on path), AJ bind, A4.2 remediation.",
    "weights_verbatim": "infra 10 | data-integrity 10 | candidate-surface 15 | forward-evidence 15 | "
                        "promotion 10 | demo-execution 15 | live-readiness 15 | owner-product 10",
    "target": {"band": [83, 85], "note": "owner words RUBRIC FINALIZE; message band [83,85]"},
    "components": comps,
    "post_total": round(total, 2),
    "missing_list_plan": [
        "first-confirm: no counted cell CONFIRM; nearest decisive event A-017853 n>=30 REJECT cross (~2.5-5d) "
        "then H34/K-002 (~7-14d); plan = accrual + prebuilt dossiers, NO action",
        "A4.2 crypto NO_FILL_DATA drift: remediation requires broker symbols (absent on demo) or scope change "
        "owner word; monitor alert stands",
        "secret-scan legacy findings: owner word required (scrub commit vs accept demo-metadata)",
        "AJ bind: second deploy commit after device verification (two-deploy bind, lesson-26)",
        "sustain 100-signal leg: continues to accrue toward >=500 (UA6) at ~2.1 real signals/h",
    ],
}
OUT.write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({"post_total": out["post_total"],
                  "per_component": {c["component"][:40]: c["post_fraction"] for c in comps}}, indent=1))

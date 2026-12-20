#!/usr/bin/env python3
"""PHASE 3L (v33) cycle-1 — FINAL audit ledger append + chain verify + TG report.

Appends ONE chained FINAL entry (seq 74) then verifies the whole chain, commits
nothing itself (the caller commits), and sends the scrubbed owner TG report.
Secrets are read from /home/z/my-project/.env and NEVER printed."""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3L (v33) cycle-1 complete, STOP honored: 11 milestone commits + FINAL "
    "summary; MASSIVE MINING N=612 (prereg 5b2115b33df399f1 BEFORE run; 51 NEW "
    "families RA..SZ-minus-SE x 2 ks x 6 metals bases; zero-collision vs 61 prior "
    "tags) => 59 BH-FDR survivors => Track Y 59 cells ENQUEUED UNBOUND (spec sha16 "
    "05f4f1fb60e88936; composition 147->206; registry 131->190; pytest 468/0); "
    "regime persistence+transition model delivered, NEW vol-confluence class N=36 "
    "=> 1 BH survivor RESEARCH-ONLY (R45 model params not committed => 0 enqueued "
    "honest); micro 4 NEW families N=192 => 0 survivors HONEST ZERO + taker "
    "profile autocorr~0; portfolio HONEST REFUSE STANDS (10k MC p_ruin 0.9096); "
    "risk VaR/CVaR/stress/ratios re-verified + IF5 descriptive allocation 7/15 "
    "ledgers (live sizing REFUSED); production 31/31 + MOCK 5/5 rc=7 + rubric "
    "77.0 UNCHANGED (R54; single blocker OWNER ROTATE => 83.0 in band) + "
    "dashboard v3.4 + playbook v12; device DARK ~47h owner-pending (REBUILD "
    "runbook armed); NO GATE FIRED (A auto-REJECT armed; fires ONLY at live "
    "n>=30); counters EXACT 8,125,655 fwd_demo=0 never_summed; no orders"
)

REFS = [
    "docs/bridge/v33_checkpoints/3L_00_phase_open.md",
    "docs/bridge/v33_checkpoints/3L_IA_device_shadow.md",
    "docs/preregistration/v46_mining_prereg_ib1.json",
    "data/battery/v46_ib1_mine.json",
    "data/preregistration/tracky_cells_v46.json",
    "docs/bridge/v33_checkpoints/3L_IB_mining_staging.md",
    "docs/preregistration/v46_regime_prereg_ic2.json",
    "data/battery/v46_ic_regime.json",
    "docs/bridge/v33_checkpoints/3L_IC_regime.md",
    "docs/preregistration/v46_micro_prereg_id.json",
    "data/battery/v46_id_micro.json",
    "docs/bridge/v33_checkpoints/3L_ID_micro.md",
    "data/forward/reports/v321_lc_portfolio.json",
    "data/battery/v33_ib2_risk.json",
    "data/forward/reports/v46_if5_risk_budget.json",
    "docs/bridge/v33_checkpoints/3L_IE_IF_portfolio_risk.md",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/battery/v41_ca5_demo_rehearsal.json",
    "data/forward/reports/v321_rubric.json",
    "docs/bridge/dashboard_v2/index.html",
    "docs/playbook.md",
    "docs/bridge/v33_checkpoints/3L_IH_gates_contingency.md",
    "data/forward/reports/v313l_gate_distances.json",
    "docs/bridge/v33_checkpoints/99_phase_summary_3L_cycle1.md",
]


def tg_send(token, chat, text):
    import urllib.request
    import urllib.parse
    data = urllib.parse.urlencode({"chat_id": chat, "text": text}).encode()
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % token, data=data)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return 200 <= resp.status < 300


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "FINAL_cycle1_stop_3Lv33" for r in existing):
        rec = next(r for r in existing if r.get("action") == "FINAL_cycle1_stop_3Lv33")
        print("audit FINAL already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("FINAL_cycle1_stop_3Lv33", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16], "| chain:", v)
    assert v["ok"], "audit chain BROKEN: %s" % v

    env = {}
    for ep in (ROOT / ".env", pathlib.Path("/home/z/my-project/.env")):
        if not ep.exists():
            continue
        for line in ep.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, _, val = line.partition("=")
                env.setdefault(k.strip(), val.strip())
    report = (
        "PHASE 3L (v33) CYCLE-1 COMPLETE — STOP honored. UNTESTED research build.\n"
        "1) DEVICE: dark ~47h. REBUILD (deploy/Dockerfile via Railway dashboard, KEEP /root) "
        "PENDING_OWNER — never faked. Sustained shadow PENDING_DEVICE (R52).\n"
        "2) MASSIVE MINING 500+: EXCEEDED — N=612 (51 NEW families, prereg BEFORE run), "
        "59 BH-FDR survivors => Track Y 59 cells ENQUEUED UNBOUND (composition 206; registry 190).\n"
        "3) REGIME: persistence+transition model delivered (vol-break lift 2.6-6.0x); NEW class "
        "N=36 => 1 survivor RESEARCH-ONLY (model params not committed => 0 enqueued honest).\n"
        "4) MICROSTRUCTURE: N=192 => 0 survivors HONEST ZERO; taker profile autocorr~0.\n"
        "5) PORTFOLIO: HONEST REFUSE STANDS (10k MC p_ruin 0.9096).\n"
        "6) RISK: VaR/CVaR/stress/ratios re-verified; IF5 allocation descriptive-only, live REFUSED.\n"
        "7) PRODUCTION 31/31 + MOCK 5/5 (rc=7, zero orders).\n"
        "8) RUBRIC 77.0 UNCHANGED (R54): single blocker OWNER REBUILD/ROTATE => 83.0 IN BAND.\n"
        "9) GATES: NO FIRE (0 cells n>=30; A auto-REJECT armed at live cross only). Day-30 2027-01-11 ladder held.\n"
        "Invariants: 8,125,655 fwd=0 never_summed; pass-set=0; pytest 468/0; audit chain verified.\n"
        "STOP after cycle-1 — awaiting owner words (REBUILD NOW / ROTATE NOW highest leverage)."
    )
    if env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_OWNER_CHAT_ID"):
        ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"], report)
        print("tg sent:", ok)
    else:
        print("tg SKIPPED (env keys missing)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

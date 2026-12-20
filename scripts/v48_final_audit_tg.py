#!/usr/bin/env python3
"""PHASE 3M (v38) cycle-1 — FINAL audit ledger append + chain verify + TG report.

Appends ONE chained FINAL entry (action FINAL_cycle1_stop_3Mv38) then verifies the
whole chain, commits nothing itself (the caller commits), and sends the scrubbed
owner TG report. Secrets are read from /home/z/my-project/.env and NEVER printed.
"""
from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3M (v38) cycle-1 complete, STOP honored: MA-MH full-stack cycle + FINAL "
    "summary; checkpoint-path collision disclosed (v38_checkpoints held legacy 3J "
    "artifacts - cycle wrote ONLY 3M_cycle1/ subdir); MA device dark 48.19h REBUILD "
    "owner-pending (R51 never faked) + SANDBOX shadow soak 120 signals (>=100 R52 "
    "threshold crossed SANDBOX arm ONLY; 32 fills; rc=7 live re-proof; tamper-FAIL "
    "re-proven; journal chain verified) - DEVICE sustained proof PENDING_DEVICE_RUN; "
    "MB MASSIVE MINING N=576 (prereg f4b8f31b0045d7ec commit ed155ff BEFORE run; 24 "
    "NEW families TA..TZ-minus-TF/TG x 4 ks x 6 metals bases; zero-collision vs 116 "
    "prior tags) => 10 BH-FDR survivors => Track AA 10 cells ENQUEUED UNBOUND (spec "
    "sha16 e6c7c4643a7d9e12; target >=10 MET) + FULL executor-vs-miner parity EXACT "
    "test-proven; MC deterministic ATR-state transition-timing class N=48 (prereg "
    "e9110f2f757aeff3 commit bcc63dd BEFORE run; NO model params - device-computable "
    "unlike frozen GMM/HMM classes) => 1 BH survivor RV3hi_fresh_F12 => Track AB 1 "
    "cell ENQUEUED (spec sha16 c3b5d24f9694cada; MC2 target 2-3 => 1 HONEST "
    "SHORTFALL disclosed); MD micro 6 NEW families NE-NJ N=288 (prereg "
    "f9f632fe05b60700 commit 376ea40 BEFORE run) => 0 BH survivors HONEST ZERO "
    "(third consecutive; cum 720 gated micro variants, 2 enqueued lifetime); ME "
    "portfolio canonical re-run 15 ledgers 152 trades p_ruin 0.9212 => HONEST "
    "REFUSE STANDS (input delta disclosed: root shadow journal from MA3 sandbox "
    "soak feeds the v45 loader designed uncounted sizing-only input; refuse "
    "INSENSITIVE); MF risk canonical re-run VERIFIED byte-identical except utc "
    "(asserted programmatically); MG production 31/31 (composition:217) + MOCK "
    "5/5 rc=7 + rubric 77.0 UNCHANGED (R54; single blocker OWNER ROTATE => 83.0 "
    "in band; ceiling 94.95) + dashboard rebuilt + playbook v13; MH NO GATE FIRED "
    "(0 cells n>=30; distances + honest ETAs delivered; A auto-REJECT armed "
    "state-side; day-30 2027-01-11 ladder + 7 forks carried); composition 206->217; "
    "canonical pytest 478/0 (468+5AA+5AB) + paths 7/7 + merge 16/17 same disclosed "
    "skip; counters EXACT 8,125,655 fwd_demo=0 never_summed; no orders"
)

REFS = [
    "docs/bridge/v38_checkpoints/3M_cycle1/01_MA0_MA1_device.md",
    "docs/bridge/v38_checkpoints/3M_cycle1/02_MA2_MA5_shadow.md",
    "docs/preregistration/v48_mining_prereg_mb1.json",
    "data/battery/v48_mb1_mine.json",
    "data/preregistration/trackaa_cells_v48.json",
    "docs/preregistration/v48_regime_prereg_mc.json",
    "data/battery/v48_mc_regime.json",
    "data/preregistration/trackab_cells_v48.json",
    "docs/preregistration/v48_micro_prereg_md.json",
    "data/battery/v48_md_micro.json",
    "data/forward/reports/v321_lc_portfolio.json",
    "data/battery/v33_ib2_risk.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v313l_gate_distances.json",
    "docs/bridge/v38_checkpoints/3M_cycle1/99_phase_summary_3M_cycle1.md",
]


def tg_send(token, chat_id, text):
    import urllib.request
    data = json.dumps({"chat_id": chat_id, "text": text,
                       "disable_web_page_preview": True}).encode("utf8")
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % token,
                                 data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return bool(json.load(r).get("ok"))


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "FINAL_cycle1_stop_3Mv38" for r in existing):
        rec = next(r for r in existing if r.get("action") == "FINAL_cycle1_stop_3Mv38")
        print("audit FINAL already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("FINAL_cycle1_stop_3Mv38", NOTE, REFS)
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
        "PHASE 3M (v38) CYCLE-1 COMPLETE — STOP honored. UNTESTED research build.\n"
        "1) DEVICE: dark ~48h. REBUILD (deploy/Dockerfile via Railway dashboard, KEEP /root) "
        "PENDING_OWNER — never faked. Device sustained shadow PENDING_DEVICE_RUN (R52); "
        "SANDBOX soak 120 signals crossed the >=100 threshold IN THE SANDBOX ARM ONLY "
        "(rc=7 re-proven live; tamper-FAIL proven).\n"
        "2) MASSIVE MINING 500+: MET — N=576 (24 NEW families, prereg BEFORE run), 10 "
        "BH-FDR survivors => Track AA 10 cells ENQUEUED UNBOUND (composition 217).\n"
        "3) REGIME: NEW deterministic transition-timing class (NO model params) N=48 => 1 "
        "survivor => Track AB 1 cell ENQUEUED; MC2 target 2-3 => 1 HONEST SHORTFALL.\n"
        "4) MICROSTRUCTURE: N=288 (6 NEW families) => 0 survivors HONEST ZERO (3rd consecutive).\n"
        "5) PORTFOLIO: HONEST REFUSE STANDS (10k MC p_ruin 0.9212; shadow-input delta disclosed).\n"
        "6) RISK: canonical re-run VERIFIED byte-identical except utc; IF5 carried (live REFUSED).\n"
        "7) PRODUCTION 31/31 (composition:217) + MOCK 5/5 (rc=7, zero orders); pytest 478/0.\n"
        "8) RUBRIC 77.0 UNCHANGED (R54): single blocker OWNER REBUILD/ROTATE => 83.0 IN BAND; "
        "ceiling 94.95.\n"
        "9) GATES: NO FIRE (0 cells n>=30; A auto-REJECT armed at live cross only). Day-30 "
        "2027-01-11 ladder + 7 forks held. First-confirm: no CONFIRM => no PROPOSE (R50/R25).\n"
        "Invariants: 8,125,655 fwd=0 never_summed; pass-set=0; audit chain verified.\n"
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

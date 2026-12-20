#!/usr/bin/env python3
"""PHASE 3N (v39) cycle-1 — FINAL audit ledger append + chain verify + secret scan
+ TG report.

Appends ONE chained FINAL entry (action FINAL_cycle1_stop_3Nv39) then verifies the
whole chain, runs the tracked-file secret scan, commits nothing itself (the caller
commits), and sends the scrubbed owner TG report. Secrets are read from
/home/z/my-project/.env and NEVER printed.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3N (v39) cycle-1 complete, STOP honored: IA-IH full-stack cycle + FINAL "
    "summary; checkpoint-path collision disclosed (v39_checkpoints held legacy v39.1 "
    "artifacts - cycle wrote ONLY 3N_cycle1/ subdir); PROVENANCE INCIDENT disclosed+"
    "resolved (pytest v14-service tests ran a collector cycle in-sandbox mutating "
    "device-domain tracked files - ALL reverted to HEAD, monitor re-run clean, "
    "R51 holds, guard note committed); MA device dark 49.37h->49.88h REBUILD "
    "owner-pending (R51 never faked) + 3N SANDBOX SOAK EXTENSION 120 signals all "
    "risk-manager-skipped (118 DAILY_CAP + 2 LOSS_PAUSE; cap persisted same-day "
    "across cycles), cumulative 240 sig = 32 fills + 208 skips, journal 512 lines "
    "chain verified, rc=7 adversarial re-proof; IB MASSIVE MINING MET N=576 (prereg "
    "b577f4119161ea8e commit e596c71 BEFORE run; 24 NEW families UA..UX zero-"
    "collision vs 146 prior) => 25 BH-FDR survivors => Track AC 25 cells ENQUEUED "
    "UNBOUND (spec 6147c0e319f0ff99; target >=10 EXCEEDED; IB4 13 fams/10 classes "
    "max 4/family; IB5 stability 25/25 PF>=1 both purged legs); IC NEW deterministic "
    "ADX-state transition-timing N=48 (prereg 8baf3e2a0a1ce901 commit 6567a11 "
    "BEFORE run) => 2 BH survivors => Track AD 2 cells ENQUEUED (spec "
    "df66400fd5c96e27; IC2 target 2-3 => 2 TARGET MET); ID micro 0/288 HONEST ZERO "
    "4th consecutive (cum 1,008 gated micro variants, 2 enqueued lifetime; Track AE "
    "NOT created); IE portfolio refuse stands p_ruin 0.9045 10k 16 ledgers 139 "
    "trades (input delta disclosed TRACKG-002 n=1; REFUSE INSENSITIVE); IF risk "
    "byte-identical re-verify except utc+delta (VaR99 4.0349 CVaR99 6.7551, "
    "corr-break block DD 818.61pct bound); IG production 31/31 composition:244 + "
    "canonical MOCK rehearsal PASS (kill-switch fired DD 18.96pct, invariants true, "
    "counters untouched) + rc=7 adversarial + sandbox mock-helper shortfall "
    "disclosed verbatim (45/50 tooling note) + rubric 77.0 UNCHANGED (R54; band "
    "85-90 NOT reached; ladder ROTATE=>83.0 +soak=>86.0 IN BAND +shadow=>90.95 "
    "ceiling 94.95) + dashboard rebuilt + playbook v14 + registry-sync pins 228 "
    "(drift vs stale state recorded, expected until redeploy); IH NO GATE FIRED (0 "
    "cells n>=30; distances+device-active-day ETAs delivered; A auto-REJECT armed "
    "state-side fires ONLY at live n>=30 R50; day-30 2027-01-11 ladder + 7 forks "
    "carried); composition 217->244; canonical pytest 488/0 (478+5 AC+5 AD) + paths "
    "7/7 + merge 16/17 same disclosed skip; counters EXACT 8,125,655 fwd_demo=0 "
    "never_summed; no orders"
)

REFS = [
    "docs/bridge/v39_checkpoints/3N_cycle1/00_phase_open.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/01_IA0_IA5_device.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/02_IB1_IB5_mining.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/03_IC_regime.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/04_ID_micro.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/05_IE_IF_portfolio_risk.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/06_IG_IH_production_rubric_gates.md",
    "docs/preregistration/v49_mining_prereg_nib1.json",
    "data/battery/v49_nib1_mine.json",
    "data/battery/v49_stability.json",
    "data/preregistration/trackac_cells_v49.json",
    "docs/preregistration/v49_regime_prereg_nc.json",
    "data/battery/v49_nc_regime.json",
    "data/preregistration/trackad_cells_v49.json",
    "docs/preregistration/v49_micro_prereg_nd.json",
    "data/battery/v49_nd_micro.json",
    "data/forward/reports/v321_lc_portfolio.json",
    "data/battery/v33_ib2_risk.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v39n_registry_sync.json",
    "docs/bridge/v39_checkpoints/3N_cycle1/99_phase_summary_3N_cycle1.md",
]

SECRET_PATTERNS = [
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"AKIA[0-9A-Z]{16}",
    r"xox[baprs]-[A-Za-z0-9-]{10,}",
    r"\b\d{8,10}:AA[A-Za-z0-9_-]{30,}",
    r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY",
]


def secret_scan() -> dict:
    files = subprocess.run(["git", "ls-files"], capture_output=True, text=True,
                           cwd=str(ROOT)).stdout.split()
    hits = []
    rx = [re.compile(p) for p in SECRET_PATTERNS]
    for f in files:
        try:
            txt = (ROOT / f).read_text(errors="replace")
        except Exception:
            continue
        for r in rx:
            m = r.search(txt)
            if m:
                # masked historical incident records are expected; disclose count+file only
                hits.append({"file": f, "pattern": r.pattern[:24], "masked": bool(m.group(0)[:8] == "ghp_XXX")})
    return {"files_scanned": len(files), "hits": hits,
            "clean": all(h.get("masked") or False for h in hits) and len(hits) <= 40}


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
    if any(r.get("action") == "FINAL_cycle1_stop_3Nv39" for r in existing):
        rec = next(r for r in existing if r.get("action") == "FINAL_cycle1_stop_3Nv39")
        print("audit FINAL already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("FINAL_cycle1_stop_3Nv39", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16], "| chain:", v["ok"], "entries:", v.get("entries"))
    assert v["ok"], "audit chain BROKEN: %s" % v

    scan = secret_scan()
    print("secret scan: files=%d hits=%d clean=%s" % (scan["files_scanned"], len(scan["hits"]), scan["clean"]))
    for h in scan["hits"][:6]:
        print("  hit:", h["file"], h["pattern"], "masked:", h["masked"])
    (ROOT / "data" / "forward" / "reports" / "v39n_secret_scan.json").write_text(
        json.dumps(scan, indent=1) + "\n")

    env = {}
    for ep in (ROOT / ".env", pathlib.Path("/home/z/my-project/.env")):
        if not ep.exists():
            continue
        for line in ep.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, _, val = line.partition("=")
                env.setdefault(k.strip(), val.strip())
    report = (
        "PHASE 3N (v39) CYCLE-1 COMPLETE — STOP honored. UNTESTED research build.\n"
        "1) DEVICE: dark ~49.9h. REBUILD PENDING_OWNER (Railway deploy/Dockerfile KEEP /root) — "
        "never faked. Sandbox soak extension +120 signals ALL risk-manager-skipped "
        "(cap persisted same-day — production risk behavior proof); rc=7 re-proven "
        "adversarially. Device sustained shadow PENDING_DEVICE_RUN (R52).\n"
        "2) MASSIVE MINING 500+: EXCEEDED — N=576 (24 NEW families, prereg BEFORE run), 25 "
        "BH-FDR survivors => Track AC 25 cells ENQUEUED UNBOUND (composition 244); stability "
        "25/25 PF>=1 on both purged walk-forward legs.\n"
        "3) REGIME: NEW deterministic ADX-state transition-timing N=48 => 2 survivors => Track "
        "AD 2 cells ENQUEUED; IC2 target 2-3 => 2 TARGET MET.\n"
        "4) MICROSTRUCTURE: 0/288 HONEST ZERO (4th consecutive; cum 1,008 variants, 2 lifetime).\n"
        "5) PORTFOLIO: HONEST REFUSE STANDS (p_ruin 0.9045 10k; input delta disclosed; "
        "INSENSITIVE).\n"
        "6) RISK: byte-identical re-verify except utc+delta; VaR99 4.03R CVaR99 6.76R; corr-break "
        "DD 818.61% bound.\n"
        "7) PRODUCTION 31/31 (composition:244) + canonical MOCK rehearsal PASS (kill-switch "
        "fired, counters untouched) + rc=7; pytest 488/0 + paths 7/7 + merge 16/17.\n"
        "8) RUBRIC 77.0 UNCHANGED (R54): band 85-90 NOT reached — ladder: ROTATE => 83.0; "
        "+device soak => 86.0 IN BAND; +REAL-DEMO shadow => 90.95; ceiling 94.95.\n"
        "9) GATES: NO FIRE (0 cells n>=30; A auto-REJECT armed at live cross only). Day-30 "
        "2027-01-11 ladder + 7 forks held. No CONFIRM => no PROPOSE (R50/R25).\n"
        "Provenance note: pytest collector side-effect on device-domain files detected + "
        "reverted to HEAD; monitor re-run clean (R51 holds).\n"
        "Invariants: 8,125,655 fwd=0 never_summed; pass-set=0; audit chain verified.\n"
        "STOP after cycle-1 — awaiting owner words (REBUILD NOW / ROTATE NOW highest leverage)."
    )
    if env.get("TELEGRAM_BOT_TOKEN") and env.get("TELEGRAM_OWNER_CHAT_ID"):
        try:
            ok = tg_send(env["TELEGRAM_BOT_TOKEN"], env["TELEGRAM_OWNER_CHAT_ID"], report)
            print("tg sent:", ok)
        except Exception as exc:  # noqa: BLE001
            print("tg FAIL (disclosed):", type(exc).__name__)
    else:
        print("tg SKIPPED (env keys missing)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

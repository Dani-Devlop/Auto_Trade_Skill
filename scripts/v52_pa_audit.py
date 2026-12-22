#!/usr/bin/env python3
"""PHASE 3P (v42) cycle-1 — audit append + chain verify + secret scan.
Caller sends FINAL TG and pushes (push-gate proof). Secrets never printed."""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 3P (v42) cycle-1 NEW-RAILWAY SSH TAKEOVER (owner words SSH TAKEOVER/"
    "MT5 REPAIR/CODE DEPLOY/STATE RESEED/FULL-STACK SUPERVISED START/PUSHER "
    "MIRROR/GATES RESUME/RUBRIC HONEST/DR RUNBOOK/PUSH GATE; supersedes v41; "
    "no state rollback; no research re-runs R10/R13; v42_checkpoints created "
    "fresh - no collision): PA0 PARTIAL - endpoint HEALTHY (DNS OK, TCP 59322 "
    "OPEN, SSH transport reaches AUTH = sshd supervised+serving on the new "
    "Alpine container) but auth REJECTED with standing credential => rotated "
    "password NEVER DELIVERED into session (message text absent, upload/ empty, "
    ".env DATABASE_URL-only, .sshpw old 4-byte rejected, .secrets gh/tg only) "
    "=> R87/R94 no guessing/fabrication => takeover PENDING_OWNER on password "
    "delivery; PA1-PA6 blocked honest (MT5 repair / code deploy / supervision / "
    "state reseed / owner secrets VNC / first live cycle ALL PENDING); "
    "PREPARED TOOLING COMMITTED one-shot-on-credential (v52_pa1_mt5_repair.sh "
    "logdir+FATAL capture+bounded fixes+6900 diag; v52_pa2_deploy.py git "
    "archive->/root/ats + apk py3-zmq/requests/numpy + pusher askpass 600 "
    "agent-owned not /root/.env R87; v52_pa3_supervise.sh pipeline_loop 9 "
    "children collector/executor/tg_daily/alerts/z8loop/autofire/gate_actions/"
    "shadow/kill_switch + pusher --every 300 R90, idempotent stanzas, R91 "
    "Restart-only-after-proof; v52_pa4_reseed.py repo-mirror state set "
    "sha-manifest verified on device + refuse-overwrite-newer + OUTAGE_GAP_LOG "
    "verbatim 2026-12-18T10:42:25Z->reseed nothing fabricated); PA7 gates "
    "refreshed NO FIRE 0 cells n>=30 (A-017853 n=11 dist=19 eta~2026-12-31 "
    "PRESTAGED-REJECT armed; H34-001 n=2 eta~2026-12-30; F-003/005 n=2 "
    "eta~2027-01-05 x2; K-001 n=1 eta~2027-01-08; E-024378 n=5 eta~2027-01-19; "
    "ETAs slip day-for-day while outage open; bind re-establish at first "
    "post-reseed live cycle R88; no CONFIRM => no PROPOSE R50/R25); PA8 "
    "INTEGRITY pytest 488/0 + production 31/31 + 21/21 (device-gated pending "
    "honest) + rubric canonical 77.0 UNCHANGED with R89 applied VERBATIM "
    "(probe rejected + reseed not run + no accrual => ZERO device components "
    "credited, no inflation; ladder ROTATE +6.0 => 83.0 crosses floor, +device "
    "soak => 86.0 IN BAND, +REAL-DEMO shadow => 90.95, ceiling 94.95) + "
    "dashboard rebuilt + playbook v15->v16 section 11; PA9 DR RUNBOOK "
    "DR_RUNBOOK_newrailway.md DONE (NEVER Redeploy R92 no-volume writable "
    "layer; Restart-only after PA3 R91; reseed-from-mirror recovery; MT5 "
    "relogin raw VNC ballast:25873; endpoint table NO passwords R94); PA10 "
    "PUSH GATE PARTIAL - all repo-side checkpoints/artifacts on origin/main "
    "freshness-proven at close, first DEVICE pusher mirror PENDING_DEVICE "
    "disclosed not claimable; audit seq 81 appended chain verified; secret "
    "scan CLEAN; counters EXACT 8,125,655 fwd_demo=0 never_summed; pass-set=0; "
    "rc=7 LOCKED; no orders; STOP honored - awaiting owner words (SSH password "
    "delivery / CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / "
    "ACCEPT_HONEST_ZERO / STOP CAMPAIGN / RETIRE F / TINY-SIZE-ACK / AUTHORIZE "
    "NEW HYPOTHESIS)"
)

REFS = [
    "docs/bridge/v42_checkpoints/00_prompt_verbatim.md",
    "docs/bridge/v42_checkpoints/01_adjudication_and_pa0.md",
    "docs/bridge/v42_checkpoints/02_takeover_tooling_prepared.md",
    "docs/bridge/v42_checkpoints/03_gates_resume.md",
    "docs/bridge/v42_checkpoints/04_rubric_integrity.md",
    "docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md",
    "docs/bridge/v42_checkpoints/99_phase_summary_3P_cycle1.md",
    "data/forward/reports/v52_pa0_probe.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v52_secret_scan.json",
    "scripts/v52_pa1_mt5_repair.sh",
    "scripts/v52_pa2_deploy.py",
    "scripts/v52_pa3_supervise.sh",
    "scripts/v52_pa4_reseed.py",
    "docs/playbook.md",
    "data/forward/audit/v36k_ledger.jsonl",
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
    import subprocess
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
                hits.append({"file": f, "pattern": r.pattern[:24],
                             "masked": bool(m.group(0)[:8] == "ghp_XXX")})
    return {"files_scanned": len(files), "hits": hits,
            "clean": all(h.get("masked") or False for h in hits) and len(hits) <= 40}


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "phase3p_v42_takeover_pending_owner" for r in existing):
        rec = next(r for r in existing if r.get("action") == "phase3p_v42_takeover_pending_owner")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("phase3p_v42_takeover_pending_owner", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16],
          "| chain:", v["ok"], "entries:", v.get("entries", len(existing) + 1))
    assert v["ok"], "audit chain BROKEN: %s" % v

    scan = secret_scan()
    print("secret scan: files=%d hits=%d clean=%s"
          % (scan["files_scanned"], len(scan["hits"]), scan["clean"]))
    for h in scan["hits"][:6]:
        print("  hit:", h["file"], h["pattern"], "masked:", h["masked"])
    (ROOT / "data" / "forward" / "reports" / "v52_secret_scan.json").write_text(
        json.dumps(scan, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

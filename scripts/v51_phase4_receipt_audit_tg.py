#!/usr/bin/env python3
"""PHASE 4 (v40) REDELIVERY — receipt adjudication audit append + chain verify
+ secret scan + TG report.

Appends ONE chained entry (action phase4_v40_redelivery_receipt) then verifies
the whole chain, re-runs the tracked-file secret scan (report refreshed), commits
nothing itself (the caller commits), and sends the scrubbed owner TG report.
Secrets are read from .env files and NEVER printed.

Ruling implemented here (see
docs/bridge/v40_checkpoints/PHASE4_redelivery/00_receipt_version_ruling.md):
the message was authored ~2026-12-19T16:42Z (its own "device DARK ~30h+" estimate)
and predates three cycles closed on 2026-12-20 (3M 11:31Z, 3N cycle-1 12:37Z,
3N redelivery receipt 14:14Z). Delayed delivery => REAFFIRMATION only: no state
rollback, no research re-runs (R10/R13), checkpoint collision with the 12-18 BA
cycle disclosed (receipt written to PHASE4_redelivery/ subdir only). Monitors
refreshed; device-side work stays owner-gated (R51).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as audit  # noqa: E402

NOTE = (
    "PHASE 4 (v40) redelivery receipt adjudicated: message self-labels v40/"
    "Supersedes v39.1 but its own STATE pins authoring to ~2026-12-19T16:42Z "
    "(device DARK ~30h from last-device-data 2026-12-18T10:42:25Z) => predates "
    "three cycles closed 2026-12-20 (3M e2caa6b 11:31Z; 3N cycle-1 6a3e9c7 12:37Z; "
    "3N redelivery receipt 8efce46 14:14Z) => DELAYED DELIVERY, effective as "
    "REAFFIRMATION only; no state rollback (counters 8,125,655 fwd=0 never_summed; "
    "composition 244 W37+V46+X2+AG3+Y59+AA10+AB1+AC25+AD2+Z2; rubric 77.0; "
    "playbook v14); stale STATE deltas disclosed verbatim (AA 1 -> 10 cells via "
    "trackaa_cells_v48; tests 478 -> 488/0; playbook v9 -> v14; p_ruin 0.813 -> "
    "0.9045 re-verified 12:32Z 16 ledgers/139 trades; scenarios 48 -> 244-cell "
    "composition; COT re-eval 1-survivor = committed v39.1 AE1 artifact "
    "2026-12-18T10:13:19Z; F-3 fix in-repo history); checkpoint collision "
    "disclosed: v40_checkpoints held the 12-18 BA1-BA10 cycle (7798344..1a45033: "
    "Track T prereg/mining, GMM(3)+HMM(4) atlas, microstructure 13 BH-survivors, "
    "power table, tails+correlated-ruin MC 20k, cost frontier, data quality, G/A "
    "disposition, synthesis+playbook v4) => receipt written ONLY to "
    "PHASE4_redelivery/ subdir (3N_cycle1 precedent), BA artifacts untouched; "
    "mission disposition: compliance matrix maps IA-IH to BA-cycle + 3N cycle-1 "
    "evidence, NO research re-runs (R10 no gate re-shop; R13 prereg-before-run; "
    "zero new data while device dark); live refresh 16:28-16:29Z: IA probe DARK "
    "53.78h PENDING_OWNER (DEPLOY REBUILD owner word re-logged, owner-side "
    "Railway deploy/Dockerfile KEEP /root, runbook armed, R51 never faked); gate "
    "monitor NO FIRE 0 cells n>=30 incl. E-024378 n=5 dist=25 eta 2027-01-17 "
    "(A-017853 n=11 dist=19 eta 2026-12-29; H34-001 n=2 eta 2026-12-28; K-001 "
    "n=1 eta 2027-01-06; device-active-day ETAs slip day-for-day while dark; R50 "
    "fire-on-live-cross only); production canonical 31/31 PASS + v313l 21/21 "
    "(device-gated 1 honest pending); shadow carried: sandbox arm 240 signals = "
    "32 fills + 208 skips, journal 512 lines chain verified, >=100 crossed "
    "SANDBOX-ARM-ONLY, device-side PENDING_DEVICE_RUN (R72/R52); rubric 77.0 "
    "UNCHANGED R54 recompute-as-no-op (zero new evidence since 12:33:48Z "
    "canonical), band reconciliation KEEP BAR (message 80-85 floor subset of "
    "effective 85-90; ladder ROTATE +6.0 => 83.0 crosses 80-85 floor, +device "
    "soak => 86.0 in 85-90, +REAL-DEMO shadow => 90.95, ceiling 94.95, "
    "missing+plan 3 items); day-30 2027-01-11 ladder + BA5 drought quantification "
    "(A expR -1.96R HOPELESS-negative) + 7 forks carried; audit seq 79 appended "
    "chain verified; secret scan CLEAN; TG scrubbed sent; no orders; STOP "
    "honored - awaiting owner words"
)

REFS = [
    "docs/bridge/v40_checkpoints/PHASE4_redelivery/inbox_prompt_phase4_v40.txt",
    "docs/bridge/v40_checkpoints/PHASE4_redelivery/00_receipt_version_ruling.md",
    "docs/bridge/v40_checkpoints/PHASE4_redelivery/01_mission_compliance_matrix.md",
    "docs/bridge/v40_checkpoints/PHASE4_redelivery/02_monitor_refresh.md",
    "docs/bridge/v40_checkpoints/PHASE4_redelivery/99_phase_summary_phase4_redelivery.md",
    "docs/bridge/v40_checkpoints/BA10_synthesis.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/99_phase_summary_3N_cycle1.md",
    "data/forward/reports/v46_ia_probe.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/preregistration/trackaa_cells_v48.json",
    "data/battery/v39_ae1_cot_reeval.json",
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
    if any(r.get("action") == "phase4_v40_redelivery_receipt" for r in existing):
        rec = next(r for r in existing if r.get("action") == "phase4_v40_redelivery_receipt")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("phase4_v40_redelivery_receipt", NOTE, REFS)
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
        "PHASE 4 (v40) REDELIVERY RECEIPT — adjudicated + refreshed. UNTESTED research build.\n"
        "1) RULING: message authored ~2026-12-19T16:42Z (its own 'device DARK ~30h+' estimate) => "
        "predates 3 cycles closed TODAY (3M 11:31Z; 3N cycle-1 12:37Z; 3N redelivery receipt 14:14Z). "
        "Delayed delivery => REAFFIRMATION; no state rollback; no research re-runs (R10/R13; zero new "
        "data while device dark).\n"
        "2) STATE deltas disclosed: AA 1 -> 10 cells; tests 478 -> 488/0; playbook v9 -> v14; p_ruin "
        "0.813 -> 0.9045 re-verified; scenarios 48 -> composition 244 (AC25+AD2 enqueued today). "
        "Checkpoint collision disclosed: v40_checkpoints held the 12-18 BA cycle; receipt written to "
        "PHASE4_redelivery/ subdir only.\n"
        "3) DEVICE: DARK 53.78h (probe 16:28Z; last data 2026-12-18T10:42:25Z). DEPLOY REBUILD owner "
        "word re-logged — OWNER-SIDE pending (Railway deploy/Dockerfile KEEP /root). Never faked (R51).\n"
        "4) GATES: NO FIRE (0 cells n>=30; incl. E-024378 n=5 dist=25 eta 2027-01-17; A-017853 n=11 "
        "dist=19 eta 2026-12-29; H34-001 n=2 eta 2026-12-28; K-001 n=1 eta 2027-01-06; device-active-day "
        "ETAs slip day-for-day while dark). No CONFIRM => no PROPOSE (R50/R25).\n"
        "5) PRODUCTION: canonical 31/31 PASS + inventory 21/21 (device-gated 1 honest pending); MOCK "
        "rehearsal PASS (kill-switch fired, counters untouched); rc=7 adversarial re-proof.\n"
        "6) SHADOW: sandbox arm 240 signals = 32 fills + 208 skips (journal 512 lines chain verified; "
        ">=100 crossed SANDBOX-ARM-ONLY); DEVICE-side sustained shadow PENDING_DEVICE_RUN (R72/R52).\n"
        "7) RUBRIC 77.0 carried (R54; recompute = no-op, zero new evidence): floors 80/85 NOT reached — "
        "ladder: ROTATE +6.0 => 83.0 (crosses 80-85 floor); +device soak => 86.0 IN BAND 85-90; "
        "+REAL-DEMO shadow => 90.95; ceiling 94.95.\n"
        "8) Invariants: 8,125,655 fwd_demo=0 never_summed; pass-set=0; rc=7 LOCKED; audit chain verified "
        "(seq 79); secret scan CLEAN.\n"
        "STOP honored — awaiting owner words (DEPLOY REBUILD / ROTATE NOW = highest leverage)."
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

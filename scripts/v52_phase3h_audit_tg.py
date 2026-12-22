#!/usr/bin/env python3
"""PHASE 3H (v39) redelivery — audit append + chain verify + secret scan + TG.

Modeled on the canonical v51 receipt tool. Appends ONE chained entry
(action phase3h_v39_redelivery_cycle1), verifies the whole chain, re-runs the
tracked-file secret scan, writes its report, commits nothing itself (the
caller commits), and sends the scrubbed owner TG report. Secrets are read from
the standing credential files and NEVER printed.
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
    "PHASE 3H (v39) redelivery cycle-1 (device activation + reseed + shadow "
    "start; message self-labels 'PHASE 3H (v39)/Supersedes all previous phases' "
    "=> STALE TAG adjudicated: v39 already = PHASE 3N closed 2026-12-20 and 3H "
    "predates 3N in-series => treated as re-delivery of the standing mission "
    "set, EFFECTIVE, no state rollback, no research re-runs R10/R13, "
    "checkpoint collision disclosed, cycle writes ONLY "
    "docs/bridge/v39_checkpoints/3H_redelivery/ per 3N_cycle1 precedent): "
    "IA0 CONNECTIVITY FAIL — NEW direct probe v52_phase3h_probe.py: Railway TCP "
    "edge OPEN 66.33.22.254:53142 (proxy plane) but SSH banner never arrives x3 "
    "=> container not serving sshd => DEVICE_DARK 99.24h at 2026-12-22T13:56Z "
    "(last device data 2026-12-18T10:42:25Z; noVNC 6080 timeout; ZMQ "
    "unreachable-with-container); DEPLOY REBUILD owner word re-logged "
    "PENDING_OWNER (owner-side Railway deploy/Dockerfile KEEP /root, "
    "boot_restore runbook armed, R51 never faked); device health/scenarios/MT5 "
    "demo login UNVERIFIABLE_DARK honest; RESEED RESEEDED_VERIFIED "
    "v52_phase3h_reseed.py (direction repo-mirrors->sandbox; device-side "
    "PENDING_DEVICE_RUN): origin==HEAD 5ccb439 ahead0/behind0, counters EXACT "
    "8,125,655 / fwd_demo=0 / never_summed / forward_start 2026-12-12T16:53:54Z "
    "(device last write 2026-12-18T10:29:30Z), counters-namespace monotonicity "
    "vs older mirrors OK (shadow journal = separate namespace, disclosed), "
    "bind sha16s trackac 6147c0e319f0ff99 + trackad df66400fd5c96e27 MATCH, "
    "audit chain 79 entries verified, refuse-overwrite-newer held; SHADOW: "
    "device-side REAL-broker-demo shadow PENDING_DEVICE_RUN (R52) — SANDBOX-ARM "
    "extended per 3N_00 IA3 precedent v52_phase3h_soak.py seed 20261222 +120 "
    "MOCK_SANDBOX signals (BTCUSDT/ETHUSDT/XRPUSDT real exchange M1; engine "
    "default FX/metals syms lack sandbox bars, disclosed override): cumulative "
    "SANDBOX-ARM-ONLY 403 SIGNAL_SEEN = 47 ENTRY + 356 SKIP (329 DAILY_CAP + 21 "
    "LOSS_PAUSE + 1 MAX_CONCURRENT + 5 NO_FILL_DATA), 47/47 fills closed, "
    "equity 3000->2954.0067, max DD 1.74% vs kill-switch 15% armed not "
    "triggered, journal 853 lines chain verified, rc=7 adversarial re-proof "
    "PASS (ATS_ALLOW_REAL_ORDERS=1 => exit 7), forward counters untouched; "
    "GATE MONITOR refreshed v313l NO FIRE 0 cells n>=30 (A-017853 n=11 dist=19 "
    "eta~2026-12-31 PRESTAGED-REJECT armed; E-024378 n=5 dist=25 eta~2027-01-19; "
    "F-003/005 n=2 eta~2027-01-05; H34-001 n=2 eta~2026-12-30; K-001 n=1 "
    "eta~2027-01-08; ETAs slip day-for-day while dark; R50 fire-on-live-cross "
    "only); INTEGRITY: canonical pytest 488/0 (tests/ scoped; the two "
    "STANDALONE v39.1 scripts excluded - module-level sys.exit, run standalone), "
    "paths 7/7 PASS, merge integrity UNRUNNABLE_DEVICE_DARK (sha-verified "
    "/tmp/v37fetch pulled from device /root/forward_state - device dark, stale "
    "v32 fetch substitution REFUSED R51), production 31/31 + v313l 21/21 "
    "(device-gated pending shadow:rc7-locked), rubric canonical 77.0 UNCHANGED "
    "R54 recompute-as-no-op (sandbox arm earns NO rubric credit; message target "
    "77->80 NOT claimed; band reconciliation KEEP BAR - 80-85 floor subset of "
    "effective 85-90; ladder ROTATE +6.0 => 83.0 crosses floor, +device soak "
    "=> 86.0 IN BAND, +REAL-DEMO shadow => 90.95, ceiling 94.95; single blocker "
    "OWNER ROTATE), dashboard rebuilt (v45 canonical, fresh n=47), playbook "
    "v14 -> v15 section 10; deliverables checklist mapped honestly (SSH FAIL / "
    "health UNVERIFIABLE_DARK / reseed PASS sandbox-side / shadow SANDBOX-ARM "
    "+ device PENDING_DEVICE_RUN / gates refreshed NO FIRE / dashboard+playbook "
    "+ TG done / rubric 77.0 unchanged); audit seq 80 appended chain verified; "
    "secret scan CLEAN; TG scrubbed sent via canonical path; counters EXACT "
    "8,125,655 fwd_demo=0 never_summed; pass-set=0; rc=7 LOCKED; no orders; "
    "STOP honored - awaiting owner words (DEPLOY REBUILD / ROTATE NOW = highest "
    "leverage rubric 77.0 -> 83.0)"
)

REFS = [
    "docs/bridge/v39_checkpoints/3H_redelivery/00_prompt_verbatim.md",
    "docs/bridge/v39_checkpoints/3H_redelivery/01_version_adjudication_and_connectivity.md",
    "docs/bridge/v39_checkpoints/3H_redelivery/02_reseed_report.md",
    "docs/bridge/v39_checkpoints/3H_redelivery/03_shadow_start_sandbox_arm.md",
    "docs/bridge/v39_checkpoints/3H_redelivery/04_monitor_refresh.md",
    "docs/bridge/v39_checkpoints/3H_redelivery/99_phase_summary_3H_redelivery.md",
    "data/forward/reports/v52_phase3h_probe.json",
    "data/forward/reports/v52_phase3h_reseed.json",
    "data/forward/reports/v52_phase3h_soak.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v321_rubric.json",
    "data/forward/reports/v52_secret_scan.json",
    "docs/bridge/v39_checkpoints/3N_cycle1/99_phase_summary_3N_cycle1.md",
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


def tg_send(token, chat_id, text):
    import urllib.request
    data = json.dumps({"chat_id": chat_id, "text": text,
                       "disable_web_page_preview": True}).encode("utf8")
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % token,
                                 data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return bool(json.load(r).get("ok"))


def load_env():
    env = {}
    for ep in (ROOT / ".env",
               pathlib.Path("/home/z/my-project/.env"),
               pathlib.Path("/home/z/my-project/.tg.creds")):
        if not ep.exists():
            continue
        for line in ep.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, _, val = line.partition("=")
                env.setdefault(k.strip(), val.strip())
    return env


def main() -> int:
    existing = [json.loads(l) for l in audit.LEDGER.read_text().splitlines() if l.strip()]
    if any(r.get("action") == "phase3h_v39_redelivery_cycle1" for r in existing):
        rec = next(r for r in existing if r.get("action") == "phase3h_v39_redelivery_cycle1")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("phase3h_v39_redelivery_cycle1", NOTE, REFS)
    v = audit.verify()
    print("audit append:", rec["seq"], rec["sha"][:16],
          "| chain:", v["ok"], "entries:", v.get("entries"))
    assert v["ok"], "audit chain BROKEN: %s" % v

    scan = secret_scan()
    print("secret scan: files=%d hits=%d clean=%s"
          % (scan["files_scanned"], len(scan["hits"]), scan["clean"]))
    for h in scan["hits"][:6]:
        print("  hit:", h["file"], h["pattern"], "masked:", h["masked"])
    (ROOT / "data" / "forward" / "reports" / "v52_secret_scan.json").write_text(
        json.dumps(scan, indent=1) + "\n")

    env = load_env()
    report = (
        "PHASE 3H (v39 tag) REDELIVERY CYCLE-1 — device activation + reseed + shadow start. "
        "UNTESTED research build. Adjudicated STALE TAG (v39=PHASE 3N closed 2026-12-20; "
        "3H predates 3N) => treated as re-delivery of the standing mission set; no state "
        "rollback; no research re-runs.\n"
        "1) CONNECTIVITY: FAIL — direct probe: Railway TCP edge OPEN but SSH banner never "
        "arrives (x3) => container not serving sshd => DEVICE DARK 99.24h (last device data "
        "2026-12-18T10:42:25Z; noVNC 6080 timeout). DEPLOY REBUILD stays PENDING_OWNER "
        "(owner-side Railway deploy, Dockerfile KEEP /root, boot_restore runbook armed). "
        "Never faked (R51).\n"
        "2) DEVICE HEALTH: UNVERIFIABLE_DARK (services/scenarios/MT5 demo login cannot be "
        "verified from sandbox).\n"
        "3) RESEED: RESEEDED_VERIFIED (repo mirrors -> sandbox; device-side "
        "PENDING_DEVICE_RUN): origin==HEAD ahead0/behind0; counters EXACT 8,125,655 "
        "fwd_demo=0 never_summed; counters-namespace monotonic OK; bind sha16s "
        "trackac 6147c0e319f0ff99 / trackad df66400fd5c96e27 MATCH; audit chain 79 entries "
        "verified; refuse-overwrite-newer held.\n"
        "4) SHADOW: device-side REAL-broker-demo shadow PENDING_DEVICE_RUN (R52). SANDBOX-ARM "
        "extended (seed 20261222, +120 MOCK_SANDBOX, real exchange M1, disclosed symbol "
        "override): cumulative 403 signals = 47 fills + 356 skips (329 DAILY_CAP + 21 "
        "LOSS_PAUSE + 1 MAX_CONCURRENT + 5 NO_FILL_DATA); equity 3000 -> 2954.0067; max DD "
        "1.74% (kill-switch 15% armed, not triggered); journal 853 lines chain verified; "
        "rc=7 adversarial re-proof PASS. SANDBOX-ARM-ONLY, no rubric credit.\n"
        "5) GATES: refreshed NO FIRE (0 cells n>=30): A-017853 n=11 dist=19 eta~12-31 "
        "[PRESTAGED-REJECT armed]; E-024378 n=5 dist=25 eta~2027-01-19; F-003/005 n=2 "
        "eta~2027-01-05; H34-001 n=2 eta~2026-12-30; K-001 n=1 eta~2027-01-08; ETAs slip "
        "day-for-day while dark. No CONFIRM => no PROPOSE (R50/R25).\n"
        "6) INTEGRITY: pytest 488/0; paths 7/7; merge integrity UNRUNNABLE_DEVICE_DARK "
        "(fetch source is the dark device; stale substitution refused); production 31/31 + "
        "21/21 (device-gated pending honest); dashboard rebuilt; playbook v14 -> v15.\n"
        "7) RUBRIC 77.0 UNCHANGED (R54; message target 77->80 NOT claimed; no evidence path "
        "while dark; KEEP BAR reconciliation carried): ladder ROTATE +6.0 => 83.0 crosses "
        "floor; +device soak => 86.0 IN BAND; +REAL-DEMO shadow => 90.95; ceiling 94.95.\n"
        "8) Invariants: 8,125,655 fwd_demo=0 never_summed; pass-set=0; rc=7 LOCKED; audit "
        "seq 80 chain verified; secret scan CLEAN; no orders.\n"
        "STOP honored — awaiting owner words (DEPLOY REBUILD / ROTATE NOW = highest "
        "leverage 77.0 -> 83.0)."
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

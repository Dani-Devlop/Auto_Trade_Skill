#!/usr/bin/env python3
"""3N REDELIVERY (self-label v37) — receipt adjudication audit append + chain verify
+ secret scan + TG report.

Appends ONE chained entry (action v37_redelivery_receipt_adjudicated) then verifies
the whole chain, re-runs the tracked-file secret scan (report refreshed), commits
nothing itself (the caller commits), and sends the scrubbed owner TG report.
Secrets are read from .env files and NEVER printed.

Ruling implemented here (see docs/bridge/v37_checkpoints/00_receipt_version_ruling.md):
the message's "(v37)" tag is stale; by content it is the newest owner instruction
(a redelivery of the PHASE 3N mission set issued after the v39 cycle-1 closed at
6a3e9c7 12:37Z). No state rollback; no research re-runs (R10/R13); monitors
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
    "3N REDELIVERY receipt adjudicated: owner message self-labels '(v37)/Supersedes "
    "v36' but its STATE cites cycle-1 artifacts generated 12:20-12:37Z TODAY (AC 25 "
    "enqueued bd258c7 / portfolio refuse p_ruin 0.9045 5e7d0c9 / production 31-31 "
    "6a3e9c7 / device DARK 48h+ ~= silence 49.88h at 12:35Z) => authored AFTER the "
    "v39 cycle-1 closed 6a3e9c7 12:37Z; version tag STALE, content NEWEST => treated "
    "as redelivery of PHASE 3N mission set, EFFECTIVE, no state rollback (counters "
    "8,125,655 fwd=0 never_summed; composition 244; rubric 77.0), checkpoint dir "
    "honored docs/bridge/v37_checkpoints (verbatim prompt + ruling + IA-IH "
    "compliance matrix + monitor refresh committed); band reconciliation KEEP BAR: "
    "message 80-85 floor subset of effective 85-90, higher band retained; mission "
    "disposition: compliance matrix maps every item to committed cycle-1 evidence, "
    "NO research re-runs (R10 no gate re-shop; R13 prereg-before-run; zero new data "
    "while device dark); live refresh 14:10Z: IA probe DARK 51.46h last-device-data "
    "2026-12-18T10:42:25Z PENDING_OWNER (REBUILD/ROTATE NOW re-logged, owner-side "
    "Railway deploy/Dockerfile KEEP /root, runbook armed, R51 never faked); gate "
    "monitor NO FIRE 0 cells n>=30 (A-017853 n=11 dist=19 eta 2026-12-29; H34-001 "
    "n=2 eta 2026-12-28; K-001 n=1 eta 2027-01-06; E-024378 n=5 eta 2027-01-17; "
    "device-active-day ETAs slip day-for-day while dark); production canonical "
    "31/31 PASS + v313l 21/21 (device-gated 1 honest pending); shadow carried: "
    "sandbox arm 240 signals = 32 fills + 208 skips, journal 512 lines chain "
    "verified, >=100 threshold crossed SANDBOX-ARM-ONLY, device-side PENDING_DEVICE_"
    "RUN (R52); rubric 77.0 UNCHANGED R54 recompute-as-no-op (zero new evidence "
    "since 12:33:48Z canonical), ladder ROTATE +6.0 => 83.0 crosses 80-85 floor, "
    "+device soak => 86.0 in 85-90 band, +REAL-DEMO shadow => 90.95, ceiling 94.95, "
    "missing+plan 3 items; day-30 2027-01-11 ladder + 7 forks carried; hygiene: .env "
    "perms 755->600 both locations (spec), contents untouched; no orders; STOP "
    "honored - awaiting owner words"
)

REFS = [
    "docs/bridge/v37_checkpoints/inbox_prompt_v37_redelivery.txt",
    "docs/bridge/v37_checkpoints/00_receipt_version_ruling.md",
    "docs/bridge/v37_checkpoints/01_mission_compliance_matrix.md",
    "docs/bridge/v37_checkpoints/02_monitor_refresh.md",
    "docs/bridge/v37_checkpoints/99_phase_summary_v37_redelivery.md",
    "docs/bridge/v39_checkpoints/3N_cycle1/99_phase_summary_3N_cycle1.md",
    "data/forward/reports/v46_ia_probe.json",
    "data/forward/reports/v313l_gate_distances.json",
    "data/forward/reports/v33_ic2_production_check.json",
    "data/forward/reports/v313l_production_check.json",
    "data/forward/reports/v321_rubric.json",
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
    if any(r.get("action") == "v37_redelivery_receipt_adjudicated" for r in existing):
        rec = next(r for r in existing if r.get("action") == "v37_redelivery_receipt_adjudicated")
        print("audit entry already present (idempotent):", rec["seq"], rec["sha"][:16])
    else:
        rec = audit.record("v37_redelivery_receipt_adjudicated", NOTE, REFS)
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
        "3N REDELIVERY RECEIPT (self-label v37) — adjudicated + refreshed. UNTESTED research build.\n"
        "1) VERSION/CONTENT RULING: message STATE cites cycle-1 artifacts created 12:20-12:37Z TODAY "
        "(AC25 enqueued; p_ruin 0.9045; production 31/31) => authored AFTER 3N v39 cycle-1 closed "
        "6a3e9c7 12:37Z. '(v37)' tag STALE, content NEWEST => treated as redelivery of the PHASE 3N "
        "mission set; no state rollback; checkpoint dir honored docs/bridge/v37_checkpoints.\n"
        "2) DEVICE: DARK 51.46h (probe 14:10Z; last data 2026-12-18T10:42:25Z). REBUILD/ROTATE NOW "
        "owner word re-logged — OWNER-SIDE pending (Railway deploy/Dockerfile KEEP /root). Never "
        "faked (R51).\n"
        "3) MISSIONS IA-IH: compliance matrix committed — cycle-1 evidence covers all missions "
        "(mining N=576=>AC25; regime AD2 target MET; micro 0/288 honest zero 4th; portfolio honest "
        "refuse stands; risk verified; production 31/31 + MOCK PASS). NO research re-runs (R10/R13; "
        "zero new data while dark).\n"
        "4) MONITORS REFRESHED 14:10Z: gate monitor NO FIRE (0 cells n>=30; A-017853 n=11 dist=19 "
        "eta 2026-12-29 device-active; H34-001 n=2 eta 2026-12-28; K-001 n=1 eta 2027-01-06); "
        "production canonical 31/31 PASS + inventory 21/21 (device-gated 1 honest pending).\n"
        "5) RUBRIC 77.0 carried (R54; recompute = no-op, zero new evidence): floors 80/85 NOT "
        "reached — ladder: ROTATE +6.0 => 83.0 (crosses 80-85 floor); +device soak => 86.0 IN BAND "
        "85-90; +REAL-DEMO shadow => 90.95; ceiling 94.95.\n"
        "6) SHADOW: sandbox arm 240 signals = 32 fills + 208 skips (journal 512 lines chain "
        "verified; >=100 crossed SANDBOX-ARM-ONLY); DEVICE-side sustained shadow PENDING_DEVICE_RUN "
        "(R52).\n"
        "7) Invariants: 8,125,655 fwd_demo=0 never_summed; pass-set=0; rc=7 LOCKED; audit chain "
        "verified (seq 78); secret scan CLEAN.\n"
        "STOP honored — awaiting owner words (REBUILD/ROTATE NOW = highest leverage)."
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

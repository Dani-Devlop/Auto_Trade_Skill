#!/usr/bin/env python3
"""3N cycle-1 TG milestone sender (scrubbed, UNTESTED-labeled, no secrets echoed).

Reads TELEGRAM_* from /home/z/my-project/.env (or repo .env); NEVER prints values.
Usage: python3 scripts/v49_tg_milestone.py <tag>   # tag in MILESTONES
"""
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]

MILESTONES = {
    "3N_00": (
        "PHASE 3N (v39) cycle-1 OPEN — UNTESTED research build.\n"
        "Ruling: 3N v39 = next effective instruction (3M v38 closed e2caa6b, STOP honored, audit seq76).\n"
        "STALE-STATE disclosed verbatim (message carry 53scen/468tests vs HEAD composition:217/478-0).\n"
        "Invariants: 8,125,655 fwd=0 never_summed; pass-set=0; rc=7; HEAD==origin 0/0.\n"
        "Missions IA..IH armed; STOP after cycle-1."
    ),
    "IA0": (
        "3N IA0-IA5 DEVICE: DARK 49.37h (last data 12-18T10:42:25Z). REBUILD PENDING_OWNER "
        "(Railway deploy/Dockerfile KEEP /root; runbook v44+rollback <10min). R51: never faked.\n"
        "Sandbox soak 3N extension: +120 signals (seed 20261221) -> 0 fills, ALL 120 skipped "
        "by risk manager (118 DAILY_CAP + 2 LOSS_PAUSE; cap persisted same-day) — zero silent "
        "drops; cumulative 240 sig = 32 fills + 208 skips; journal chain verified 512 lines.\n"
        "rc=7 re-proven adversarially (allow+connect+demo1, pass_set=0 -> refuse).\n"
        "Device sustained shadow: PENDING_DEVICE_RUN (R52; sandbox is provenance-only)."
    ),
    "IB1": (
        "3N IB MASSIVE MINING: MET — N=576 (24 NEW families UA..UX, prereg BEFORE run "
        "sha16 b577f4119161ea8e), 25 BH-FDR survivors => Track AC 25 cells ENQUEUED UNBOUND "
        "(composition 244; target >=10 EXCEEDED). Stability 25/25 PF>=1 both purged legs.\n"
        "3N IC DEEP REGIME: NEW deterministic ADX-state transition-timing class N=48 (prereg "
        "BEFORE run sha16 8baf3e2a0a1ce901) => 2 BH survivors => Track AD 2 cells ENQUEUED; "
        "IC2 target 2-3 => 2 TARGET MET (no shortfall). pytest 488/0 + paths 7/7 + merge 16/17.\n"
        "Counters EXACT 8,125,655 fwd=0 never_summed; UNBOUND cells n=0 (lesson-26); staging != promotion."
    ),
    "ID1": (
        "3N ID DEEP MICROSTRUCTURE: result placeholder (filled by IG sender)."
    ),
}


def tg_send(token, chat_id, text):
    data = json.dumps({"chat_id": chat_id, "text": text,
                       "disable_web_page_preview": True}).encode("utf8")
    req = urllib.request.Request("https://api.telegram.org/bot%s/sendMessage" % token,
                                 data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return bool(json.load(r).get("ok"))


def main() -> int:
    tag = sys.argv[1]
    if tag not in MILESTONES:
        print("unknown milestone tag:", tag)
        return 2
    env = {}
    for ep in (ROOT / ".env", pathlib.Path("/home/z/my-project/.env")):
        if not ep.exists():
            continue
        for line in ep.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, _, val = line.partition("=")
                env.setdefault(k.strip(), val.strip())
    tok, chat = env.get("TELEGRAM_BOT_TOKEN"), env.get("TELEGRAM_OWNER_CHAT_ID")
    if not tok or not chat:
        print("tg SKIPPED (env keys missing)")
        return 0
    try:
        print("tg sent:", tg_send(tok, chat, MILESTONES[tag]))
    except Exception as exc:  # noqa: BLE001
        print("tg FAIL (disclosed):", type(exc).__name__)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

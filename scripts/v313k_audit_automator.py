#!/usr/bin/env python3
"""PHASE 3K (v31) IA9 — COMPLIANCE AUDIT TRAIL v2 AUTOMATOR (owner word COMPLIANCE AUTOMATION).

Wraps the v36k sha256-chained ledger (data/forward/audit/v36k_ledger.jsonl) with automation:
  - rationale MANDATORY (--rationale; appended to the note verbatim);
  - commit sha AUTO-pinned from git HEAD (no manual sha copying, no stale refs);
  - action taxonomy ENFORCED (3K_*/3L_* mission ids + FINAL_* closures; no free-form
    actions; 3L_* added PHASE 3L v31 — taxonomy is additive, 3K entries unchanged);
  - SCRUB GUARD: rejects notes containing secret-looking tokens (ghp_/github_pat_/xoxb-/AKIA/
    bot-token shapes / password=) before they ever reach the ledger;
  - chain verified after every append (fail-closed on any break).

Usage:
  /usr/bin/python3 scripts/v313k_audit_automator.py record --action 3K_IA10_rubric \
      --rationale "..." --refs path1,path2
  /usr/bin/python3 scripts/v313k_audit_automator.py verify
"""
from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import v36k_audit as aud  # noqa: E402

ALLOWED_PREFIXES = ("3K_IA", "3K_IB", "3K_IC", "3K_ID", "3K_IE", "FINAL_", "3K checkpoint",
                    "3L_IA", "3L_IB", "3L_IC", "3L_ID", "3L_IE", "3L_IF", "3L checkpoint",
                    "3M_IA", "3M_IB", "3M_IC", "3M_ID", "3M_IE", "3M checkpoint")
SECRET_PATTERNS = (
    r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"xoxb-",
    r"AKIA[0-9A-Z]{16}", r"\bbot[0-9]{6,}:[A-Za-z0-9_-]{30,}",
    r"(?i)password\s*=", r"(?i)token\s*=\s*['\"][A-Za-z0-9]{20,}",
)


def head_sha() -> str:
    out = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                         capture_output=True, text=True)
    return out.stdout.strip() or ""


def scrub_check(text: str) -> None:
    for pat in SECRET_PATTERNS:
        if re.search(pat, text):
            raise SystemExit("FATAL: rationale matches secret pattern %r — scrub it "
                             "(nothing was written)" % pat)


def record(action: str, rationale: str, refs: list) -> dict:
    if not rationale or len(rationale) < 20:
        raise SystemExit("FATAL: --rationale mandatory and must be substantive "
                         "(>=20 chars); nothing was written")
    if not action.startswith(ALLOWED_PREFIXES):
        raise SystemExit("FATAL: action %r outside taxonomy %s — nothing was written"
                         % (action, ALLOWED_PREFIXES))
    scrub_check(rationale)
    rec = aud.record(action, rationale, refs, commit=head_sha())
    v = aud.verify()
    if not v.get("ok"):
        raise SystemExit("FATAL: chain verify FAILED after append: %s" % v)
    return {"seq": rec["seq"], "sha": rec["sha"][:16], "commit": rec["commit"],
            "chain": v}


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rec = sub.add_parser("record")
    rec.add_argument("--action", required=True)
    rec.add_argument("--rationale", required=True)
    rec.add_argument("--refs", default="")
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "verify":
        print(json_dumps(aud.verify()))
        return 0 if aud.verify()["ok"] else 1
    refs = [r for r in args.refs.split(",") if r]
    out = record(args.action, args.rationale, refs)
    print(json_dumps(out))
    return 0


def json_dumps(o) -> str:
    import json
    return json.dumps(o, indent=1)


if __name__ == "__main__":
    raise SystemExit(main())

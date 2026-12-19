#!/usr/bin/env python3
"""PHASE 3K (v31) IA9 — AUDIT CHAIN REPAIR (disclosed, deterministic, content-preserving).

DEFECT (discovered at 3K phase open, disclosed verbatim):
  The 3J cycle appended its last 7 ledger entries (indices 32..38: 3J_IA0-IA4 ...
  FINAL_cycle1_stop_3J) as PLAIN JSONL records WITHOUT the chain fields
  (seq/prev/sha). scripts/v36k_audit.py verify() therefore reports
  "chain break at 32" and record() crashes with KeyError('seq').

REPAIR (this script, run once; kept in repo as evidence):
  For each plain entry: core fields (utc/action/actor/note/refs/commit) are
  preserved BYTE-IDENTICAL (same parsed values, same canonical serialization);
  only the chain fields are added: seq = line index, prev = previous entry sha
  (GENESIS before the first), sha = sha256(prev + canonical(core)) — the same
  scheme as v36k_audit.py. No content is altered, removed, or re-ordered.
  After re-chaining, a NEW disclosure entry is appended describing the repair.

Usage: /usr/bin/python3 scripts/v313k_audit_repair.py [--apply]
       (default: dry-run prints the plan; --apply writes the ledger atomically)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEDGER = ROOT / "data" / "forward" / "audit" / "v36k_ledger.jsonl"
GENESIS = "0" * 64


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _sha(prev: str, core: dict) -> str:
    return hashlib.sha256((prev + _canon(core)).encode("utf-8")).hexdigest()


CHAIN_KEYS = ("seq", "prev", "sha")


def plain_indices(entries: list) -> list:
    """Indices of entries lacking chain fields."""
    return [i for i, d in enumerate(entries)
            if not ("seq" in d and "prev" in d and "sha" in d)]


def rechain(entries: list) -> list:
    """Pure repair: same core fields verbatim, chain fields recomputed."""
    out, prev = [], GENESIS
    for i, d in enumerate(entries):
        core = {k: v for k, v in d.items() if k not in CHAIN_KEYS}
        rec = {"seq": i, "prev": prev, "sha": _sha(prev, core), **core}
        prev = rec["sha"]
        out.append(rec)
    return out


def disclosure_entry(prev_sha: str, plain_idx: list, utc: str | None = None) -> dict:
    repair_note = (
        "PHASE 3K (v31) IA9 AUDIT CHAIN REPAIR: defect disclosed verbatim — 3J cycle "
        "appended entries at indices %s (actions 3J_IA0-IA4 ... FINAL_cycle1_stop_3J) as "
        "plain JSONL WITHOUT chain fields (seq/prev/sha); v36k_audit.py verify() reported "
        "'chain break at 32' and record() KeyError'd at 3K open. Repair applied by "
        "scripts/v313k_audit_repair.py: for every entry the CORE content fields "
        "(utc/action/actor/note/refs/commit) preserved byte-identical (same parsed values, "
        "same canonical serialization); ONLY chain fields added per the same sha256 scheme "
        "(seq=line index, prev=previous sha, sha=sha256(prev+canon(core))). No content "
        "altered, removed, or re-ordered; no counters touched; no orders." % plain_idx)
    core = {"utc": utc or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "action": "3K_IA9_audit_chain_repair_disclosure",
            "actor": "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>",
            "note": repair_note, "refs": ["scripts/v313k_audit_repair.py"], "commit": ""}
    return {"seq": None, "prev": prev_sha,
            "sha": _sha(prev_sha, core), **core}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    entries = [json.loads(l) for l in LEDGER.read_text().splitlines() if l.strip()]
    plain_idx = plain_indices(entries)
    print("total entries:", len(entries))
    print("plain (unchained) entries:", plain_idx)
    if not plain_idx:
        print("nothing to repair")
        return 0

    # rebuild chain: keep core fields verbatim for ALL entries
    out = rechain(entries)
    prev = out[-1]["sha"]
    rec = disclosure_entry(prev, plain_idx)
    rec["seq"] = len(out)
    out.append(rec)

    if args.apply:
        tmp = LEDGER.with_suffix(".jsonl.tmp")
        tmp.write_text("".join(_canon(r) + "\n" for r in out), encoding="utf8")
        tmp.replace(LEDGER)
        # self-verify after write
        prev, ok = GENESIS, True
        for i, r in enumerate(json.loads(l) for l in
                              LEDGER.read_text().splitlines() if l.strip()):
            if r.get("seq") != i or r.get("prev") != prev:
                ok = False
                break
            core_ = {k: v for k, v in r.items() if k not in CHAIN_KEYS}
            if _sha(prev, core_) != r.get("sha"):
                ok = False
                break
            prev = r["sha"]
        print("applied; post-write verify:", "OK %d entries" % (i + 1) if ok else "FAIL")
        return 0 if ok else 1
    print("dry-run plan: re-chain %d entries + append disclosure entry seq=%d"
          % (len(entries), len(out) - 1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

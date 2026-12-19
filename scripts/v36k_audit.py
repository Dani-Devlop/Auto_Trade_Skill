#!/usr/bin/env python3
"""PHASE 3K (v36) HB7 — COMPLIANCE AUDIT TRAIL (R61).

Append-only, sha256-chained decision/action ledger:
  data/forward/audit/v36k_ledger.jsonl

Each record: {seq, prev, sha, utc, action, actor, note, refs, commit}
- sha = sha256(prev + canonical(core)) — same tamper-evident scheme as the
  v45 journal (v45_shadow_engine._sha_record / _canon).
- `refs` lists committed artifact paths; `commit` pins the git commit SHA the
  action belongs to (traceable via git).

Usage:
  record one entry:   /usr/bin/python3 scripts/v36k_audit.py record --action NAME \
                        --note "..." --refs path1,path2 [--commit SHA]
  verify chain:       /usr/bin/python3 scripts/v36k_audit.py verify
  seed v36k cycle:    /usr/bin/python3 scripts/v36k_audit.py seed-v36k

No orders; counters untouched; secrets never written (only scrubbed notes).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEDGER = ROOT / "data" / "forward" / "audit" / "v36k_ledger.jsonl"
GENESIS = "0" * 64


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _sha(prev: str, core: dict) -> str:
    return hashlib.sha256((prev + _canon(core)).encode("utf-8")).hexdigest()


def _read_entries() -> list:
    if not LEDGER.exists():
        return []
    out = []
    for line in LEDGER.read_text().splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def record(action: str, note: str, refs: list, commit: str = "",
           actor: str = "Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>") -> dict:
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    entries = _read_entries()
    if entries:
        last = entries[-1]
        # v313k fail-closed: refuse to append if the tail entry is not chained
        # (3J defect pattern: plain tail entries silently broke the chain and
        # record() crashed KeyError('seq') — disclosed+repaired by
        # scripts/v313k_audit_repair.py at 3K open).
        if not ("seq" in last and "prev" in last and "sha" in last):
            raise SystemExit(
                "FATAL: ledger tail entry lacks chain fields (seq/prev/sha); "
                "run scripts/v313k_audit_repair.py --apply first (disclosed repair)")
        seq = last["seq"] + 1
        prev = last["sha"]
    else:
        seq = 0
        prev = GENESIS
    core = {"utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "action": action, "actor": actor,
            "note": note, "refs": refs, "commit": commit}
    sha = _sha(prev, core)
    rec = {"seq": seq, "prev": prev, "sha": sha, **core}
    with LEDGER.open("a", encoding="utf8") as fh:
        fh.write(_canon(rec) + "\n")
    return rec

def verify() -> dict:
    prev = GENESIS
    n = 0
    for raw in LEDGER.read_text().splitlines():
        raw = raw.strip()
        if not raw:
            continue
        rec = json.loads(raw)
        if rec.get("seq") != n or rec.get("prev") != prev:
            return {"ok": False, "lines": n, "detail": "chain break at %d" % n}
        core = {k: v for k, v in rec.items() if k not in ("seq", "prev", "sha")}
        if _sha(prev, core) != rec.get("sha"):
            return {"ok": False, "lines": n, "detail": "sha mismatch at %d" % n}
        prev = rec["sha"]
        n += 1
    return {"ok": True, "lines": n, "detail": "chain verified"}


SEED_ENTRIES = [
    ("HB1_prereg_committed_before_run",
     "N=150 disclosed; gates VERBATIM v45 GB3 ladder; sign-flip 1000 shuffles seed 20261219 + BH-FDR q=0.10 family-wide",
     ["docs/preregistration/v36k_mining_prereg_hb1.json"], "da87cbc"),
    ("HB1_mining_run",
     "HONEST ZERO: 150/150 variants clean, 162,737 trades, 0 candidates, 0 BH-FDR survivors, enqueue 0 (R45)",
     ["data/battery/v36k_hb1_results.json", "docs/bridge/v36_checkpoints/HB1_mining_survivors.md"], "0958b5a"),
    ("HB2_parallel_bench",
     "1.40x @ 2 vCPU sandbox with full metric parity (seq==par==committed HB1); 8-core verify PENDING_DEVICE_RUN",
     ["data/battery/v36k_parallel_bench.json", "docs/bridge/v36_checkpoints/HB2_parallel_benchmarks.md"], "bea43a4"),
    ("HB3_risk_modeling",
     "71 series + 3 pools; methodology pre-declared in script header; S2 no-persistence collapses pools (edge concentration disclosed)",
     ["data/battery/v36k_risk_results.json", "docs/bridge/v36_checkpoints/HB3_risk_results.md"], "3735b03"),
    ("HB4_portfolio_locked",
     "prereg a785bc7 committed-before-run; 21 clusters; 19/21 NOT_LIVEABLE at floor; Kelly refuses negative-mu pools; LOCKED R53/R58",
     ["data/battery/v36k_portfolio_results.json", "docs/bridge/v36_checkpoints/HB4_portfolio.md"], "c95dd4b"),
    ("HB5_demo_rehearsal_mock",
     "pipeline PASSED: 8 MOCK fills, kill-switch fired DD 18.9561% >= 15%, flatten + post-halt block, chain verified 37 lines; rc=7 refusal executed live; demo STILL LOCKED R49",
     ["data/forward/demo_rehearsal_v36k/rehearsal_summary.json", "docs/bridge/v36_checkpoints/HB5_demo_pipeline.md"], "da7b137"),
    ("HB6_owner_product",
     "dashboard v2.1 (risk gauges + cycle panel + audit tail) + 5 decision briefs (promote/retire/pivot/accept-honest-zero/go-live); commit field self-referential and left empty (pinned by the commit containing this ledger)",
     ["docs/bridge/dashboard_v2/index.html", "docs/bridge/v36_checkpoints/HB6_owner_product.md"], ""),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["record", "verify", "seed-v36k"])
    ap.add_argument("--action")
    ap.add_argument("--note")
    ap.add_argument("--refs", default="")
    ap.add_argument("--commit", default="")
    args = ap.parse_args()

    if args.cmd == "verify":
        print(json.dumps(verify(), indent=1))
        return 0 if verify()["ok"] else 1
    if args.cmd == "record":
        if not args.action or not args.note:
            print("--action and --note required"); return 2
        rec = record(args.action, args.note,
                     [r for r in args.refs.split(",") if r], args.commit)
        print("recorded seq=%d sha=%s" % (rec["seq"], rec["sha"][:16]))
        return 0
    if args.cmd == "seed-v36k":
        existing = _read_entries()
        have = {e["action"] for e in existing}
        n = 0
        for action, note, refs, commit in SEED_ENTRIES:
            if action in have:
                continue
            record(action, note, refs, commit or args.commit)
            n += 1
        print("seeded %d entries; chain: %s" % (n, verify()))
        return 0 if verify()["ok"] else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())

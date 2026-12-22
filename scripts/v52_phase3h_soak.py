#!/usr/bin/env python3
"""PHASE 3H (v39) redelivery — SANDBOX-ARM SHADOW SOAK EXTENSION (mission item 4).

Device-side shadow on REAL broker demo quotes is PENDING_DEVICE_RUN (device
DARK, R51 never-faked, R52 device contract). This cycle extends the standing
SANDBOX ARM soak exactly per the 3N_00 IA3 precedent:

  - +120 synthetic signals labeled MOCK_SANDBOX, seed 20261222 (day-scoped,
    distinct from 20261221 and 42);
  - symbols BTCUSDT/ETHUSDT/XRPUSDT (real exchange M1 bars present in repo —
    the engine default MOCK_SYMS XAUUSD/EURUSD/XAGUSD has no sandbox bars;
    override is DISCLOSED here and in the checkpoint, matches 3N precedent);
  - processed by the canonical engine --run (risk manager + kill-switch +
    conservative fills + tamper-evident journal);
  - journal chain verified;
  - rc=7 adversarial re-proof (ATS_ALLOW_REAL_ORDERS=1 => exit 7).

Evidence: data/forward/reports/v52_phase3h_soak.json
The soak NEVER touches forward counters (separate namespace, by design).
"""
from __future__ import annotations

import collections
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import v45_shadow_engine as eng  # noqa: E402

OUT = ROOT / "data" / "forward" / "reports" / "v52_phase3h_soak.json"
SHADOW = ROOT / "data" / "forward" / "shadow"
SEED = 20261222
N_NEW = 120
SOAK_SYMS = ["BTCUSDT", "ETHUSDT", "XRPUSDT"]  # real exchange M1 in repo (disclosed)


def inbox_stats():
    labels = collections.Counter()
    keys = set()
    seed_keys = set()
    for line in (SHADOW / "signals_inbox.jsonl").read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        labels[r.get("label")] += 1
        keys.add(r.get("key"))
        k = (r.get("key") or "").split("|")
        if len(k) == 4 and k[0] == "MOCK" and k[2] == str(SEED):
            seed_keys.add("|".join(k))
    return labels, len(keys), len(seed_keys)


def dedup_inbox():
    """Housekeeping: keep FIRST occurrence per key (engine dedup semantics;
    duplicates are ignored by --run anyway — this normalizes the file)."""
    p = SHADOW / "signals_inbox.jsonl"
    seen = set()
    kept = []
    dropped = 0
    for line in p.read_text().splitlines():
        if not line.strip():
            continue
        key = json.loads(line).get("key")
        if key in seen:
            dropped += 1
            continue
        seen.add(key)
        kept.append(line)
    if dropped:
        tmp = p.with_suffix(".jsonl.tmp")
        tmp.write_text("\n".join(kept) + "\n")
        tmp.replace(p)
    return dropped


def journal_lines():
    p = SHADOW / "shadow_journal.jsonl"
    if not p.exists():
        return 0, {}
    ev = collections.Counter()
    n = 0
    for line in p.read_text().splitlines():
        if not line.strip():
            continue
        n += 1
        try:
            ev[json.loads(line).get("event")] += 1
        except Exception:
            pass
    return n, dict(ev)


def main() -> int:
    t0 = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    dropped = dedup_inbox()
    j0, ev0 = journal_lines()
    lab0, key0, seed0 = inbox_stats()

    # extend inbox (engine default MOCK_SYMS has no sandbox bars -> disclosed override)
    # IDEMPOTENT: skip append when this seed is already present (re-run safety)
    appended = 0
    if seed0 >= N_NEW:
        print("soak: seed %d already present (%d keys) — append skipped (idempotent re-run)"
              % (SEED, seed0))
    else:
        eng.MOCK_SYMS = SOAK_SYMS
        rc_append = eng.mock_inbox(N_NEW, SEED, allow_mock=True)
        appended = N_NEW if rc_append == 0 else 0
    lab1, key1, seed1 = inbox_stats()

    # process through canonical engine
    run = subprocess.run([sys.executable, str(ROOT / "scripts" / "v45_shadow_engine.py"),
                          "--run"], capture_output=True, text=True, timeout=600, cwd=str(ROOT))
    run_out = (run.stdout or "").strip().splitlines()
    run_tail = run_out[-1] if run_out else (run.stderr or "").strip()[-200:]

    # journal chain verify
    ver = subprocess.run([sys.executable, str(ROOT / "scripts" / "v45_shadow_engine.py"),
                          "--verify-journal"], capture_output=True, text=True,
                         timeout=300, cwd=str(ROOT))
    try:
        ver_json = json.loads((ver.stdout or "{}").strip().splitlines()[-1])
    except Exception:
        ver_json = {"ok": False, "raw": (ver.stdout or "")[-200:]}

    j1, ev1 = journal_lines()

    # cumulative summary
    summ_path = SHADOW / "shadow_summary.json"
    summ = json.loads(summ_path.read_text()) if summ_path.exists() else {}

    # rc=7 adversarial re-proof
    rc7 = subprocess.run([sys.executable, str(ROOT / "scripts" / "v45_shadow_engine.py"),
                          "--run"], capture_output=True, text=True, timeout=120,
                         cwd=str(ROOT),
                         env={"PATH": "/usr/bin:/bin", "ATS_ALLOW_REAL_ORDERS": "1"})
    rc7_ok = rc7.returncode == 7

    rec = {
        "tool": "v52_phase3h_soak.py",
        "generated_utc": t0,
        "mode": "SANDBOX_ARM_MOCK_SOAK (labels MOCK_SANDBOX; quotes EXCHANGE_M1 real)",
        "disclosure": ("device-side shadow on REAL broker demo quotes PENDING_DEVICE_RUN "
                       "(device DARK per v52_phase3h_probe.json; R51 never faked; R52); "
                       "symbols overridden to BTCUSDT/ETHUSDT/XRPUSDT (real exchange M1 "
                       "bars present; engine default FX/metals syms lack sandbox bars) — "
                       "same precedent as 3N_00 IA3"),
        "seed": SEED,
        "inbox_dedup_dropped_lines": dropped,
        "appended_signals": appended,
        "inbox": {"before_labels": dict(lab0), "after_labels": dict(lab1),
                  "unique_keys_before": key0, "unique_keys_after": key1,
                  "seed_keys_before": seed0, "seed_keys_after": seed1},
        "journal": {"lines_before": j0, "events_before": ev0,
                    "lines_after": j1, "events_after": ev1,
                    "verify": ver_json},
        "engine_run_rc": run.returncode,
        "engine_run_tail": run_tail,
        "summary_after": {k: summ.get(k) for k in
                          ("generated_utc", "n", "equity", "max_dd_pct", "halted")},
        "rc7_adversarial": {"rc": rc7.returncode, "expected": 7, "ok": rc7_ok,
                            "stderr_head": (rc7.stderr or "").strip()[:120]},
        "counters_namespace": "shadow never touches forward counters (by design)",
    }
    ok = (seed1 >= N_NEW and run.returncode == 0
          and ver_json.get("ok") is True and rc7_ok)
    rec["verdict"] = "SOAK_EXTENDED_VERIFIED" if ok else "SOAK_FAIL"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print("soak verdict:", rec["verdict"],
          "| seed_keys:", seed1,
          "| journal %d -> %d" % (j0, j1),
          "| verify_ok:", ver_json.get("ok"),
          "| run_rc:", run.returncode,
          "| rc7_ok:", rc7_ok)
    print("engine:", run_tail)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

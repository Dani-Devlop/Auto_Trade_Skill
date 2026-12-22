#!/usr/bin/env python3
"""v44 RA7 — DR-BOOT RESEED (R100): sha-verified reseed-from-mirror at boot.

R100 (owner words PHASE 3R (v44) 2026-12-22, verbatim): "DR-BOOT RESEED: bake
reseed-from-mirror into boot hook so a future Redeploy (e.g., plan upgrade)
self-heals within ~20 min; proven by canary."

Boot semantics (idempotent, never fatal at boot):
  - state MISSING            -> restore the origin mirror (repo data/forward)
  - state PRESENT, older     -> restore only missing/stale files (refuse-overwrite-newer)
  - state PRESENT, newer     -> REFUSE (log verbatim, exit 0; local is truth)
  - mirror invariants bad    -> REFUSE (never write garbage; log verbatim)

Mirror source = the git repo (origin/main data/forward tree; the pusher commits
state artifacts + manifest+sha; bars/trades stay VPS-local per V1 — a true wipe
loses bars BY DESIGN and the collector re-backfills from Binance/Yahoo).

Repo resolution order:
  1. reuse /root/ats checkout (fast path: git fetch + git archive origin/main)
  2. missing (true Redeploy)  -> git clone --depth 1 (public; no creds needed)

Invariants asserted on the mirror counters.json BEFORE any write:
  forward_and_historical_never_summed == true
  historical_replays_total_all_phases == 8125655  (honest zero, never rewritten)
  forward_start_utc present
Any failure = no write + verbatim log + exit 0 (boot must not die; owner sees log).

Exit codes: 0 ok/no-op/refused (boot-safe), 2 environment failure (also
boot-safe: supervisor records it; pipeline unaffected).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

ORIGIN_URL = "https://github.com/Dani-Devlop/Auto_Trade_Skill"
MIRROR_SUBDIR = "data/forward"
NEVER_SUMMED_MUST_BE = True
HISTORICAL_MUST_BE = 8125655
TOP_LEVEL_FILES = ("cells_v14.jsonl", "counters.json", "checkpoints.json",
                   "collector_heartbeat.json", "forward_service_heartbeat.json",
                   "postmortems_v14.jsonl", "postmortems_v34.jsonl")


def log(msg: str) -> None:
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ"), msg, flush=True)


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resolve_mirror(tmp: pathlib.Path, ats: pathlib.Path) -> pathlib.Path:
    """Return a directory holding the origin/main data/forward tree."""
    git = shutil.which("git")
    if not git:
        raise RuntimeError("git not found")
    if (ats / ".git").exists():
        log("mirror source: existing checkout %s (fetch origin main)" % ats)
        subprocess.run([git, "-C", str(ats), "fetch", "origin", "main"],
                       capture_output=True, timeout=180)
        out = subprocess.run([git, "-C", str(ats), "rev-parse", "--short",
                              "origin/main"], capture_output=True,
                             text=True, timeout=30)
        log("origin/main HEAD: %s" % out.stdout.strip())
        archive = tmp / "mirror.tar"
        with open(archive, "wb") as fh:
            # canary lesson (2026-12-22): stdout=fh is INCOMPATIBLE with
            # capture_output=True (ValueError) — pipe stderr explicitly.
            r = subprocess.run([git, "-C", str(ats), "archive", "origin/main",
                                MIRROR_SUBDIR], stdout=fh,
                               stderr=subprocess.PIPE, timeout=300)
        if r.returncode != 0:
            raise RuntimeError("git archive failed: %r" % r.stderr[:200])
        dest = tmp / "tree"
        dest.mkdir()
        with tarfile.open(archive) as tf:
            tf.extractall(dest)  # noqa: S202 - trusted local archive
    else:
        log("mirror source: fresh shallow clone (true-wipe path) %s" % ORIGIN_URL)
        repo = tmp / "repo"
        r = subprocess.run([git, "clone", "--depth", "1", ORIGIN_URL,
                            str(repo)], capture_output=True, timeout=1200)
        if r.returncode != 0:
            raise RuntimeError("clone failed: %r" % r.stderr[:200])
        dest = tmp
    mirror = dest / MIRROR_SUBDIR
    if not (mirror / "counters.json").exists():
        raise RuntimeError("mirror counters.json missing after resolve")
    return mirror


def assert_invariants(mirror: pathlib.Path) -> dict:
    c = json.loads((mirror / "counters.json").read_text())
    if c.get("forward_and_historical_never_summed") is not NEVER_SUMMED_MUST_BE:
        raise RuntimeError("invariant never_summed violated: %r"
                           % c.get("forward_and_historical_never_summed"))
    if c.get("historical_replays_total_all_phases") != HISTORICAL_MUST_BE:
        raise RuntimeError("invariant historical replays != %d (got %r)"
                           % (HISTORICAL_MUST_BE,
                              c.get("historical_replays_total_all_phases")))
    if not c.get("forward_start_utc"):
        raise RuntimeError("invariant forward_start_utc missing")
    log("invariants OK: never_summed=true hist=%d fwd_start=%s fwd_demo=%s"
        % (HISTORICAL_MUST_BE, c.get("forward_start_utc"),
           c.get("forward_demo_trades")))
    return c


def copy_file(src: pathlib.Path, dst: pathlib.Path) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return len(src.read_bytes())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="/root/forward_state")
    ap.add_argument("--ats", default="/root/ats")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    root = pathlib.Path(a.root)
    ats = pathlib.Path(a.ats)
    log("dr_boot_reseed start root=%s ats=%s dry_run=%s" % (root, ats, a.dry_run))
    try:
        with tempfile.TemporaryDirectory(prefix="dr_reseed_") as td:
            mirror = resolve_mirror(pathlib.Path(td), ats)
            mc = assert_invariants(mirror)
            mirror_gen = str(mc.get("generated_utc") or "")
            state_gen = None
            local_counters = root / "counters.json"
            if local_counters.exists():
                try:
                    state_gen = str(json.loads(local_counters.read_text())
                                    .get("generated_utc") or "")
                except ValueError:
                    state_gen = None
            if state_gen and mirror_gen and state_gen > mirror_gen:
                log("REFUSE: local state generated_utc=%s is NEWER than mirror "
                    "%s (refuse-overwrite-newer; local is truth; exit 0)" %
                    (state_gen, mirror_gen))
                return 0
            files = [p for p in sorted(mirror.rglob("*")) if p.is_file()]
            log("mirror holds %d files (generated_utc=%s)" % (len(files), mirror_gen))
            restored, skipped, total_bytes = 0, 0, 0
            if a.dry_run:
                log("dry-run: no writes")
                return 0
            for p in files:
                rel = p.relative_to(mirror)
                dst = root / "data" / "forward" / rel
                if dst.exists():
                    if not (state_gen and mirror_gen and state_gen < mirror_gen):
                        # v44 canary lesson (2026-12-22): equal generation with
                        # differing content may hold UNPUSHED tail rows (pusher
                        # ~5min cadence) — R100 verbatim scope is "missing/older"
                        # only; never clobber on a hunch. Log + skip.
                        log("skip existing-differs (not provably older): %s" % rel)
                        skipped += 1
                        continue
                    # provably older generation: heal the stale file from mirror
                    total_bytes += copy_file(p, dst)
                    restored += 1
                    continue
                total_bytes += copy_file(p, dst)
                restored += 1
            for name in TOP_LEVEL_FILES:
                src = mirror / name
                dst = root / name
                if not src.exists():
                    continue
                if dst.exists():
                    if not (state_gen and mirror_gen and state_gen < mirror_gen) \
                            and sha256(dst) != sha256(src):
                        log("skip existing-differs (not provably older): %s" % name)
                        skipped += 1
                        continue
                    if sha256(dst) == sha256(src):
                        skipped += 1
                        continue
                total_bytes += copy_file(src, dst)
                restored += 1
            log("reseed done: restored=%d skipped=%d bytes=%d "
                "(per-file rule: restore MISSING or PROVABLY-OLDER only; "
                "equal-generation differs = logged + skipped; bars/trades stay "
                "VPS-local per V1 — collector re-backfills)"
                % (restored, skipped, total_bytes))
            log("dr_boot_reseed done")
            return 0
    except Exception as exc:  # noqa: BLE001
        log("dr_boot_reseed FAILED (boot-safe exit, pipeline unaffected): %r"
            % (exc,))
        return 2


if __name__ == "__main__":
    sys.exit(main())

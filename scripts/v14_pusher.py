#!/usr/bin/env python3
"""2I-v14 PUSHER (V1) — runs on the owner VPS next to the collector.

Every --every seconds: if campaign artifacts changed, git add (ONLY the
whitelisted forward artifacts — raw bars/trades npz stay VPS-local and
gitignored), commit (author+committer Dani-Devlop, NEVER overwrites
history), push, and deliver §2 reports via alerts.reporter (§T contract):
every 2h of runtime, daily, per-1k forward/research trades, and a final
report on graceful stop. Secrets never echoed; .env never staged.

2I-PERSIST: the whitelist also carries the persistent-service heartbeat
(scripts/forward_execution.py, systemd ats-forward.service) and the
DATA-ONLY MT5-bridge status (scripts/v14_mt5_bridge.py).

Usage:
  python3 scripts/v14_pusher.py --every 300 --resume
  python3 scripts/v14_pusher.py --every 300 --once   (tests / dry-run with --dry-run)
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
FWD = ROOT / "data" / "forward"
STATE_ROOT = pathlib.Path("/root/forward_state")  # v46 R107: device state tree (source of truth for mirrors)
GIT_NAME = "Dani-Devlop"
GIT_EMAIL = "214831379+Dani-Devlop@users.noreply.github.com"
WHITELIST = [
    "data/forward/manifest.json",
    "data/forward/checkpoints.json",
    "data/forward/backfill_log.jsonl",
    "data/forward/counters.json",
    "data/forward/cells_v14.jsonl",
    "data/forward/portfolio_v14.json",
    "data/forward/postmortems_v14.jsonl",
    "data/forward/collector_heartbeat.json",
    "data/forward/cot/cot_forward.json",
    "data/forward/cot/cot_merged_v10.json",
    "data/forward/reports/",
    # 2I-PERSIST: service + MT5-bridge status reach GitHub so the agent can
    # orchestrate via artifacts (raw broker/bars stores stay VPS-local per V1)
    "data/forward/forward_service_heartbeat.json",
    "data/forward/mt5_bridge_status.json",
    "data/forward/mt5_ingest_log.jsonl",
    # v45.1 GB1 (R52): SHADOW-DEMO namespace — simulated fills on REAL broker
    # demo quotes; never orders, never counted; journal is tamper-evident
    "data/forward/shadow/signals_inbox.jsonl",
    "data/forward/shadow/shadow_journal.jsonl",
    "data/forward/shadow/shadow_track_record.json",
    "data/forward/shadow/shadow_pnl_curve.csv",
    "data/forward/shadow/shadow_summary.json",
    "data/forward/shadow/emitted.json",
    "data/forward/shadow/validation/",
    # v46 R107 (owner words PHASE 3T 2026-12-23): retirements.json MUST persist
    # device-side AND be mirrored to GitHub (owner diagnosis: "RA3 clear didn't
    # stick because retirements.json never persisted device-side"); kill-switch
    # state + audit ledger mirrored for verbatim transparency (R51).
    "data/forward/retirements.json",
    "data/forward/kill_switch_state.json",
    "data/forward/audit/",
]


def log(m):
    print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), m, flush=True)


def sh(cmd: list[str]) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=180)
    return p.returncode, (p.stdout + p.stderr)[-500:]


def mirror_state() -> int:
    """v46 R107/R51 mirror: copy whitelisted forward artifacts from the device
    state tree (/root/forward_state/data/forward) into the repo tree before
    staging. DISCLOSED verbatim: the repo-tree mirror for counters.json,
    cells_v14.jsonl, manifest.json, checkpoints.json, backfill_log.jsonl,
    reports/ and audit/ went stale at 2026-12-18T10:37Z (last fresh commit
    36fc278) when the deployment moved state to /root/forward_state while the
    pusher staged only the repo tree; shadow/broker writers updated the repo
    tree directly, so only those reached GitHub. This step restores the
    intended state mirror (copy-only; never rewrites device state; byte-
    identical files skipped)."""
    n = 0
    for w in WHITELIST:
        src_f = STATE_ROOT / w
        dst_f = ROOT / w
        # v49.1 WO8-REPAIR (R132): the audit ledger is REPO-AUTHORITATIVE — the
        # state-tree copy is a stale mirror and must NEVER overwrite a LONGER
        # repo copy (incident 2026-12-23: stale 86-line state copy truncated the
        # live 95-line ledger; repaired from git 9e739ff; entry re-appended).
        if w.rstrip("/") == "data/forward/audit" and src_f.is_dir():
            repo_ledger = dst_f / "v36k_ledger.jsonl"
            state_ledger = src_f / "v36k_ledger.jsonl"
            try:
                if repo_ledger.exists() and state_ledger.exists() and \
                        state_ledger.stat().st_size < repo_ledger.stat().st_size:
                    log("audit mirror SKIP (state copy shorter than repo - refuse-newer, R132)")
                    continue
            except OSError as exc:
                log("audit mirror check error: %s" % exc)
        if src_f.is_dir():
            for sf in sorted(src_f.rglob("*")):
                if not sf.is_file():
                    continue
                df = dst_f / sf.relative_to(src_f)
                df.parent.mkdir(parents=True, exist_ok=True)
                try:
                    if df.exists() and df.read_bytes() == sf.read_bytes():
                        continue
                    df.write_bytes(sf.read_bytes())
                    n += 1
                except OSError as exc:
                    log("mirror error %s: %s" % (sf.name, exc))
        elif src_f.is_file():
            dst_f.parent.mkdir(parents=True, exist_ok=True)
            try:
                if dst_f.exists() and dst_f.read_bytes() == src_f.read_bytes():
                    continue
                dst_f.write_bytes(src_f.read_bytes())
                n += 1
            except OSError as exc:
                log("mirror error %s: %s" % (src_f.name, exc))
    if n:
        log("v46 R107 mirror: %d state artifact(s) synced from %s"
            % (n, STATE_ROOT / "data" / "forward"))
    return n


def stage_and_commit() -> tuple[bool, str]:
    rc, out = sh(["git", "status", "--porcelain"])
    changed = [ln[3:].strip('"') for ln in out.splitlines()
               if ln.strip() and any(ln[3:].strip('"').startswith(w.rstrip("/")) for w in WHITELIST)]
    if not changed:
        return False, ""
    sh(["git", "add", "--"] + [c for c in changed])
    rc, out = sh(["git", "diff", "--cached", "--name-only"])
    if not out.strip():
        return False, ""
    msg = "2I-v14 forward checkpoint: %d artifact file(s) updated (bars/trades stay VPS-local per V1; manifest+sha committed); counters recomputed idempotently; never summed with historical replays" % len(out.strip().splitlines())
    rc, out = sh(["git", "-c", "user.name=" + GIT_NAME, "-c", "user.email=" + GIT_EMAIL,
                  "commit", "-m", msg])
    if rc != 0:
        return False, out
    return True, out


def sync_and_push() -> tuple[bool, str]:
    """v43 fix: fetch+rebase over origin/main BEFORE push (device<->sandbox
    concurrency: the sandbox closes cycles between device pushes, so a bare
    push non-fast-forwards and the mirror goes stale R90/R93). Stash-safe for
    mid-cycle whitelist dirt; -X theirs fallback favors the DEVICE commit being
    replayed (device commits touch data/forward/* only, sandbox owns docs/)."""
    rc, out = sh(["git", "fetch", "origin", "main"])
    if rc != 0:
        return False, "fetch failed: " + out[-160:]
    rc, out = sh(["git", "status", "--porcelain"])
    stashed = False
    if out.strip():
        rc, out = sh(["git", "stash", "push"])
        stashed = rc == 0
    rc, out = sh(["git", "rebase", "origin/main"])
    if rc != 0:
        sh(["git", "rebase", "--abort"])
        rc, out = sh(["git", "rebase", "-X", "theirs", "origin/main"])
        if rc != 0:
            sh(["git", "rebase", "--abort"])
            if stashed:
                sh(["git", "stash", "pop"])
            return False, "rebase failed x2, push skipped this cycle"
    ok, pout = sh(["git", "push", "origin", "main"])
    if stashed:
        rc2, pout2 = sh(["git", "stash", "pop"])
        if rc2 != 0:
            log("stash pop conflict (kept in stash; next cycle commits tree state): %s"
                % pout2[-120:])
    return ok, pout[-300:]


def report_if_due(state: dict, dry: bool) -> None:
    sys.path.insert(0, str(ROOT))
    from alerts.reporter import send_telegram  # noqa: E402
    now = time.time()
    counters = json.loads((FWD / "counters.json").read_text()) if (FWD / "counters.json").exists() else {}
    body = ("Skill Trade — 2I-v14 forward checkpoint (VPS, paper/research per V8)\n"
            "📊 forward_paper_trades %(fp)s | research_trades %(rt)s (target 10k) | forward_demo_trades %(fd)s (demo locked until pass-set>0 + CONNECT MT5)\n"
            "🕒 runtime_h %(rh).1f | last cycle %(hc)s commits\n"
            "Done: collector+executor cycles, checkpoints committed+pushed; backfill ranges logged verbatim\n"
            "Broke: %(broke)s\nSTOP: awaiting owner words (USE DEFAULTS / Track B names / CONNECT MT5 / CONNECT LIVE / PROMOTE RELAXED / STOP CAMPAIGN)"
            % {"fp": counters.get("forward_paper_trades", 0),
               "rt": counters.get("research_trades", 0),
               "fd": counters.get("forward_demo_trades", 0),
               "rh": (now - state["t0"]) / 3600.0,
               "hc": state.get("commits", 0),
               "broke": state.get("broke") or "none"})
    due_2h = now - state["last_2h"] >= 7200
    per_1k = (counters.get("research_trades", 0) // 1000 > state.get("last_1k", -1)) or \
             (counters.get("forward_paper_trades", 0) // 1000 > state.get("last_1k_fp", -1))
    if due_2h or per_1k:
        if dry:
            log("DRY-RUN report suppressed (%d chars)" % len(body))
        else:
            r = send_telegram(body)
            log("§2 report sent: ok=%s" % r.get("ok"))
        state["last_2h"] = now
        state["last_1k"] = counters.get("research_trades", 0) // 1000
        state["last_1k_fp"] = counters.get("forward_paper_trades", 0) // 1000


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--every", type=int, default=300)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    state = {"t0": time.time(), "last_2h": 0.0, "last_1k": -1, "last_1k_fp": -1,
             "commits": 0, "broke": None}
    log("v14 pusher: every %ds%s" % (a.every, " dry-run" if a.dry_run else ""))
    while True:
        try:
            if a.dry_run:
                rc, out = sh(["git", "status", "--porcelain"])
                log("DRY-RUN changed files:\n%s" % out[:800])
            else:
                mirror_state()  # v46 R107: state->repo mirror before staging
                did, out = stage_and_commit()
                ok, pout = sync_and_push()
                if did:
                    state["commits"] += 1
                    log("checkpoint committed+pushed (committed=%s pushed=%s)%s"
                        % (did, ok, "" if ok else " :: " + pout))
                state["broke"] = None if ok else "push/rebase issue: " + pout[-160:]
            report_if_due(state, a.dry_run)
        except Exception as e:  # noqa: BLE001
            state["broke"] = "%s: %s" % (type(e).__name__, str(e)[:160])
            log("pusher error (logged, retrying): %s" % state["broke"])
        if a.once:
            return 0
        time.sleep(a.every)


if __name__ == "__main__":
    sys.exit(main())

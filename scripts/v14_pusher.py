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
import os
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
    # v52 ZA1 (R135/R156) safety net: NO git-mirrored append-only ledger may
    # approach GitHub's 100MB hard file limit (cells_v14.jsonl hit 123MB and
    # GH001-declined the push 2026-12-24). The executor rotates the DEVICE file
    # at 60MB (archive stays device-side per V1); this guard tail-rotates the
    # REPO copy at 90MB should the device copy ever land large.
    for w in WHITELIST:
        f = ROOT / w
        try:
            if f.is_file() and f.suffix == ".jsonl" and f.stat().st_size > 90 * 1024 * 1024:
                with open(f, "rb") as fi:
                    fi.seek(0, 2)
                    sz = fi.tell()
                    fi.seek(sz - 10 * 1024 * 1024)
                    tail = fi.read().splitlines(True)
                if tail and not tail[0].endswith(b"\n"):
                    tail = tail[1:]
                tmp = f.with_suffix(".jsonl.rotating")
                with open(tmp, "wb") as fo:
                    fo.writelines(tail)
                tmp.replace(f)
                log("v52 R135 repo-mirror rotation: %s %d -> %d bytes"
                    % (w, sz, sum(len(x) for x in tail)))
        except OSError as exc:
            log("v52 R135 repo-mirror rotation error %s: %s" % (w, exc))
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


_LAST_PUSH_ALERT = 0.0  # v52 R156: rate-limited alert dedup (1/1800s)


def _alert(msg: str) -> None:
    """v52 R156: NO SILENT SKIP — every push-gate failure alerts the owner via
    the device reporter (secret-scrubbed, R94/R115), rate-limited 1/1800s so a
    persistent failure cannot flood the channel; every failure is ALSO logged
    verbatim to the pusher log (the 2026-12-23 defect discarded the underlying
    git error, which hid the root cause for 21h)."""
    global _LAST_PUSH_ALERT
    now = time.time()
    if now - _LAST_PUSH_ALERT < 1800:
        log("R156 alert suppressed (rate-limit): %s" % msg[:160])
        return
    _LAST_PUSH_ALERT = now
    try:
        sys.path.insert(0, str(ROOT))
        from alerts.reporter import send_telegram  # noqa: E402
        send_telegram("ATS pusher R156 PUSH-GATE ALERT: %s" % msg[:400])
    except Exception as exc:  # noqa: BLE001
        log("R156 alert send FAILED (non-blocking): %r" % (exc,))


def _verify_fresh(ok: bool) -> None:
    """v52 R156: prove origin==device fresh after every push attempt
    (ls-remote vs HEAD; verbatim log; alert when they diverge)."""
    rc, out = sh(["git", "ls-remote", "origin", "-h", "refs/heads/main"])
    parts = out.split()
    remote = parts[0] if parts else ""
    head = sh(["git", "rev-parse", "HEAD"])[1].strip()
    # sh() returns git's EXIT CODE: 0 == success, != 0 == failure (R156 verbatim).
    if ok == 0 and remote == head:
        log("PUSH-GATE FRESH: origin==device %s" % head[:12])
    elif ok == 0:
        log("PUSH-GATE STALE AFTER PUSH: remote=%s head=%s" % (remote[:12], head[:12]))
        _alert("push rc=0 but origin!=device (remote=%s head=%s)"
               % (remote[:12], head[:12]))
    else:
        _alert("push FAILED rc=%s this cycle (will retry next cycle; R156 no-silent-skip)" % ok)


def sync_and_push() -> tuple[bool, str]:
    """v52 R156 PUSH-GATE CONCURRENCY HEAL (root cause + fix, disclosed).

    ROOT CAUSE (2026-12-23T11:57:09Z -> 2026-12-24T09:13Z, 157 skips): sandbox
    commits created scripts/v50_xa0_ao_patch.py + scripts/v50_xa1_aq_patch.py
    at origin while the device held the same paths as UNTRACKED files -> every
    rebase failed checkout ("untracked working tree files would be
    overwritten") -> the old code discarded the underlying git error AND
    skipped the push silently 121 commits deep.

    FIX (this function):
      1. fetch (fail -> verbatim log + rate-limited alert, never silent).
      2. AUTO-HEAL: untracked files whose paths exist at origin/main are
         committed device-side first (bytes preserved, device-wins) so they
         can never block a checkout again (regression-tested sandbox-side).
      3. Fast-forward path: if origin/main is an ancestor of HEAD, plain push.
      4. Diverged path: stash tracked dirt -> rebase origin/main (plain ->
         -X theirs device-wins content -> merge -X ours device-wins as the
         final fallback; the append-only audit ledger merges via the union
         driver in .gitattributes so entries from BOTH sides survive; the
         refuse-newer mirror guard for audit is unchanged) -> push.
      5. Every failure logs the verbatim git output and alerts (R156);
         origin==device freshness is proved after every push attempt.
    """
    rc, out = sh(["git", "fetch", "origin", "main"])
    if rc != 0:
        _alert("fetch failed: %s" % out[-200:])
        return False, "fetch failed: " + out[-160:]
    # R156 auto-heal: untracked files at origin-owned paths block checkout.
    rc, out = sh(["git", "ls-files", "--others", "--exclude-standard"])
    rc2, out2 = sh(["git", "ls-tree", "-r", "--name-only", "origin/main"])
    if rc == 0 and rc2 == 0:
        remote_paths = set(out2.split())
        blockers = [ln.strip() for ln in out.splitlines()
                    if ln.strip() and ln.strip() in remote_paths]
        if blockers:
            log("R156 auto-heal: %d untracked file(s) block rebase checkout; "
                "committing device-wins (bytes preserved): %s"
                % (len(blockers), ",".join(blockers[:8])))
            sh(["git", "add", "-f", "--"] + blockers)
            sh(["git", "-c", "user.name=" + GIT_NAME, "-c", "user.email=" + GIT_EMAIL,
                "commit", "-m",
                "v52 R156 auto-heal: track device-side untracked files that would block rebase checkout (device bytes preserved)"])
    # fast-forward path: nothing to reconcile
    rc, out = sh(["git", "rev-list", "--count", "HEAD..origin/main"])
    try:
        behind = int((out or "0").strip() or 0)
    except ValueError:
        behind = 1
    if behind == 0:
        ok, pout = sh(["git", "push", "origin", "main"])
        _verify_fresh(ok)
        return ok, pout[-300:]
    # diverged (or behind): stash tracked dirt, reconcile history, push
    rc, out = sh(["git", "status", "--porcelain"])
    stashed = False
    if out.strip():
        rc, out = sh(["git", "stash", "push"])
        stashed = rc == 0
    rc, out = sh(["git", "rebase", "origin/main"])
    if rc == 0:
        ok = True
    else:
        rerr = out
        sh(["git", "rebase", "--abort"])
        rc, out = sh(["git", "rebase", "-X", "theirs", "origin/main"])
        if rc == 0:
            ok = True
            log("R156 rebase used -X theirs (device-wins content) after plain rebase conflict: %s" % rerr[-160:])
        else:
            sh(["git", "rebase", "--abort"])
            rc, mout = sh(["git", "merge", "-X", "ours", "--no-edit", "origin/main"])
            if rc == 0:
                ok = True
                log("R156 fallback merge -X ours used after rebase x2 failure (rebase err verbatim: %s | %s)"
                    % (rerr[-160:], out[-160:]))
            else:
                sh(["git", "merge", "--abort"])
                log("R156 sync FAILED verbatim: rebase1=%r rebase2=%r merge=%r"
                    % (rerr[-200:], out[-200:], mout[-200:]))
                if stashed:
                    sh(["git", "stash", "pop"])
                _alert("push-gate sync failed after rebase x2 + merge fallback; push skipped THIS cycle only (retries next cycle; alert rate-limited 1/1800s)")
                return False, "rebase x2 + merge failed (alert sent; will retry)"
    okp, pout = sh(["git", "push", "origin", "main"])
    if stashed:
        rc2, pout2 = sh(["git", "stash", "pop"])
        if rc2 != 0:
            log("stash pop conflict (kept in stash; next cycle commits tree state): %s"
                % pout2[-120:])
    _verify_fresh(okp)
    return okp, pout[-300:]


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
    # v81 R300 IDENTITY-GUARD (fail-closed): assert repo identity == TRUE owner
    # identity BEFORE any commit cycle. Foreign identity (container default
    # "Z User <z@container>", typo-id lookalikes) => repair repo-locally to
    # TRUE, or exit nonzero — never commit under a foreign identity (root-cause
    # fix for the 2026-12-31 identity contamination disclosed in v81).
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ats_identity_guard as _guard
        ok, gmsg = _guard.ensure_identity(fix=True)
        log("R300 identity-guard: %s" % gmsg)
        if not ok:
            log("R300 identity-guard FATAL: refusing to run commit loop")
            return 7
    except Exception as e:  # noqa: BLE001
        log("R300 identity-guard error: %s — aborting (fail-closed)" % e)
        return 7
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

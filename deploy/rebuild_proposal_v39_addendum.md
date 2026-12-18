# DURABLE REBUILD PROPOSAL — v39.1 ADDENDUM (AG2; PROPOSAL ONLY, switch gated on `REBUILD NOW`)

Carries deploy/rebuild_proposal_v32.md (O2) verbatim; this addendum records what changed since
v32 and what the image must include to be drop-in current as of 2026-12-18 (HEAD 523b8c5).
NOT BUILT, NOT PUSHED, NOT DEPLOYED (R2; owner word REBUILD NOW required).

## 1. Image deltas since v32 spec

| Layer | v32 spec | v39 requirement |
| --- | --- | --- |
| Interpreter | py3.8.15 + numpy 1.19.5 pin (wheel caveat noted) | UNCHANGED canonical pin (selfcheck asserts `/usr/bin/python3` == 3.8.15 + numpy 1.19.5; PATH hard-pinned in pipeline_loop.sh) |
| Pipeline services | collector + executor + tg_daily + selfcheck | + alerts daemon (v34, membership-based AF7), + boot_restore parity, + MT5 DATA-ONLY bridge unit (locked, R26) |
| Executor composition | v32-era scenario set | 41 scenarios incl Track P/R (AE4) + Track Q research note; B retired/frozen 35; per-trade npz persistence (AF4) |
| Data-integrity | manifest sha12 | + AF5 per-cycle fetch-coverage validation (silent-gap alerts), + AF2 merge-integrity semantics (degenerate COT rows skipped, seen-per-add), + AF3 registry-sync checker (`scripts/v39_registry_sync.py`) |
| Supervisor set | sshd/noVNC/pipeline | + selfcheck interval 900s (AG3-expanded: coverage gaps, R36 ledger presence, AF1 path strays, AF2 panel cleanliness) |
| Rollback | /root volume preserved | UNCHANGED: switch source only swaps /root/ats code; `sh /root/boot_restore.sh` remains the one-line post-redeploy restore; prev tree preserved at /root/ats_prev_<ver> |

## 2. Rollback procedure (carried verbatim, v32 §rollback + v39 refinements)

1. `mv /root/ats /root/ats_prev_<new>` (never delete — the live rollback anchor).
2. Extract pinned-commit tarball → /root/ats.
3. `sh /root/boot_restore.sh` (idempotent; sshd + interpreter pin + pipeline resub).
4. Verify: executor.log first cycle prints the expected composition line
   (`41 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / C 18)`);
   `selfcheck_latest.json` executor_rc=0 collector_rc=0; registry sync no drift
   (`/usr/bin/python3 /root/ats/scripts/v39_registry_sync.py`).
5. Binds: Track P/R bind constants pin AFTER the first observed cycle (lesson-26) — pin commit
   is a code change and rides the next refresh; UNBOUND cells count 0 until pinned (safe).

## 3. Switch conditions (unchanged)

- Only `REBUILD NOW` switches source to deploy/Dockerfile.proposal and KEEPS /root (R2).
- Until then this file is evidence the rebuild path stays warm and current.

## 4. v44 addendum (2026-12-19): SWITCH EXECUTED

Owner word `REBUILD NOW` received in the v44 mission message (2026-12-19) —
the gate above is now OPEN. This file remains the proposal-stage record; the
ACTIVE package is:

- `deploy/Dockerfile` (replaces Dockerfile.proposal as build source)
- `deploy/supervisord.conf` (replaces supervisord.conf.example)
- `deploy/firstboot.sh` (new: GitHub refresh at every boot + sshd hardening
  + verify-apply report)
- `deploy/REBUILD_RUNBOOK_v44.md` (owner steps + verification + rollback)

Proposal→active deltas: wine-edge manual extraction → WineHQ 11 apt; supervised
sshd added (core fragility fix); GitHub-at-boot code refresh (ends manual-apply
tax); v44 gate_actions child wired into pipeline_loop.sh (R50 pre-staged, no-op
until live crossing); verify-apply report committed back by v14_pusher so
post-rebuild verification no longer requires any interactive shell.

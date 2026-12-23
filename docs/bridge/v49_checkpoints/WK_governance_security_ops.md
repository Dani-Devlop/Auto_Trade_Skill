# WK MODEL-RISK GOVERNANCE + SECURITY-DEPTH + OPS RESILIENCE — v49.1 (owner words: GOVERNANCE)

## WK1 MODEL INVENTORY + INDEPENDENT VALIDATION + CHANGE-CONTROL + SIGN-OFF
- INVENTORY (data/battery/v49_wk1_model_inventory.json): every staged/bound
  track with version, spec sha16, bind instant, status, gate/defense status.
- INDEPENDENT VALIDATION: WC overfitting-defense (separate harness from the
  miners; replay parity 0/2048) + WI rebuild proof + R117 test pins — the
  validator code path is DISTINCT from the producer code path (disclosed).
- CHANGE-CONTROL: every machinery change = owner word + commit + audit-chain
  entry (R10/R16/R25/R121/R133); NO unpinned drift (WI3 manifest).
- SIGN-OFF LEDGER: owner words per binding/enqueue/retire carried verbatim in
  counters notes + checkpoints (A/E/F/G/K/H34/L2/M/N/P/R/AJ/AK + retirements).

## WK2 SECRET/KEY ROTATION SCHEDULE + ACCESS AUDIT + EGRESS + LEAST-PRIVILEGE
- ROTATION SCHEDULE (POLICY, not executed): TG/GH tokens are OWNER-ROTATED
  (NO ROTATE owner word effective — device stable, DR proven); .env/.sshpw
  0600, gitignored, never printed/committed (R94/R115/R122); schedule =
  rotate on ANY suspected exposure + quarterly review; rotation drill = DR
  canary re-bootstrap (proven v48).
- ACCESS AUDIT: device access = SSH key-only (sshd password auth REJECTED —
  v48 VC verified); repo push = token-in-.env (600); no other access paths.
- EGRESS CONTROL (whitelist): api.binance.com (klines/ticker),
  query1.finance.yahoo.com (chart), api.telegram.org (daily report +
  owner alerts), github.com (push) — enumerated; anything else = defect.
- LEAST-PRIVILEGE: single root container (disclosed limitation) — all
  secrets 0600 + gitignored; improvement path (non-root service user)
  documented as a candidate for the next infrastructure cycle (owner fork).

## WK3 WATCHDOG + AUTO-RESTART SLO + LOG-ROTATION + DISK + RESOURCE BUDGETS
- WATCHDOG: pipeline_loop supervisor — 17 supervised children, restart-on-
  crash with bounded backoff 5s->300s; load guard warn>4/defer>8 (5 ticks,
  FAIL-OPEN R5); R19 PID-file discipline.
- AUTO-RESTART SLO: nominal <=10s; under host load <=5min (guard defer cap;
  WE7 drill observed restart within ~2-5min under load1 24-33) — SLO
  documented, breach => incident runbook (WM2).
- LOG-ROTATION: logs dir 2.0MB total (bounded by design; per-child append);
  policy: size-based review weekly (WM5); no rotation mechanism needed at
  current growth (disclosed).
- DISK QUOTA: repo data/forward 88.1MB; host disk 65% used (863G free) —
  within budget; cells ledger append-only (52MB) mirrors via pusher prefix
  sync (WE6 semantics).
- RESOURCE BUDGETS: cgroup ~1GB/2vCPU; device OOM during WF first attempt
  DISCLOSED + corrected (sandbox-side R101); memory OK (189MB used / 384MB
  visible).

## WK4 MULTI-REGION / BACKUP-DEVICE FAILOVER (LOCKED design)
- Primary: Railway container (single region). Backup-device design LOCKED:
  second device bootable from the DR-boot canary (rebuild-from-state proved
  v48: canary-verified); region failover = Railway platform feature (not
  self-managed); data continuity via git (origin) + state re-fetch (L28
  lesson: context files are boot-critical). NOT provisioned (single-device
  owner infrastructure — disclosed).

## WK5 REPRODUCIBLE-OPS RUNBOOK (boot -> restore -> verify)
- BOOT: pipeline_loop.sh detached start (setsid nohup) -> 17 children.
- RESTORE: boot_restore.sh (state from git origin + context re-fetch) ->
  .env/.sshpw 0600 -> pusher mirror v2 heal.
- VERIFY (checklist): heartbeat fresh (<60s); executor.log composition line
  (279 scenarios, AK bound); counters invariants (never_summed, demo 0,
  historical 8,125,655); journal chain verify; kill-switch state clean;
  audit chain verify; push-gate origin==device; secret scan CLEAN.
- The runbook mirrors the DR drill (v48) and the WO7 push-gate proof.

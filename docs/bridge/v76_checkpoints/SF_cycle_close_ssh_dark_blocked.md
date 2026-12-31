# v76 SF — CYCLE CLOSE (SSH-dark blocked; honest state; no fabricated metrics)

Phase: 10A (v76) — SIGNAL PIPELINE DIAGNOSIS + FIX + FIRST DEMO TRADE
Close: 2026-12-31 17:05Z. Executor: autonomous agent (paper/demo only).

## EXECUTION VERDICT (verbatim)

- SSH planes dark for the ENTIRE v76 execution window (13:09Z carried incident → 17:05Z, ~4h):
  reseau.proxy.rlwy.net:36034 = TCP-accept + immediate reset (no banner, raw-probe + paramiko retries throughout);
  carried yamabiko.proxy.rlwy.net:57900 = TCP-hold + no banner (long-timeout paramiko attempt included);
  VNC turntable.proxy.rlwy.net:28066 = RFB 003.008 alive the whole window (container up);
  owner-confirmed MT5 healthy (EA attached, 15557 PONG, demo 5061039758).
- Root cause of block: sshd is NOT a supervisord program (LKG conf: slim/x11vnc/dbus/envstart/metatrader
  only) → nothing restarts it; it cannot self-recover; owner one-time action queued (VNC terminal
  `/usr/sbin/sshd`, Railway shell, or SSH-service restart; full Redeploy DISCOURAGED — device-state
  wipe risk to /root/ats + /root/forward_state disclosed in TG).
- Consequence: SA0-SA5, SB0-SB3, SC0-SC3, SD0-SD3, SE0-SE2 device evidence = **PENDING-DEVICE**.
  All mission artifacts were PRE-BUILT, syntax-checked, and pin-tested locally (10/10 pin tests pass);
  deploy+run is single-command via scripts/v76_deploy_run.py on banner-up.

## WHAT EXISTS NOW (committed, evidence-grade)

| item | state | proof |
|---|---|---|
| Pipeline map (5 stages, exact paths/verbs/gates) | COMPLETE from repo HEAD | SA0 checkpoint + dossier v76 layer |
| SA recon script (read-only, one-pass, all stages) | STAGED | scripts/v76_sa_recon.sh |
| SA5 idempotent relaunch (engine+watch, 24h bounds, bracket-trick dedup) | STAGED | scripts/v76_sa5_relaunch.sh |
| SB/SC force harness (EA-truth PONG fail-closed; registry cells exp>0.5/PF>1.5/DD<15%; dispatcher gates G0-G9 via place_order; scan + force modes) | STAGED, 5/5 pin tests pass | scripts/v76_force_harness.py |
| SC0 30min bounded monitor (early-exit on ORDER_PLACED) | STAGED | scripts/v76_sc0_monitor.py |
| SD0 trade-log builder (decisions.jsonl → v76_trade_log.jsonl) | STAGED | scripts/v76_sd0_trade_log.py |
| Single-session orchestrator (SA→SB→SC conditional force→SD) | STAGED | scripts/v76_execute.sh + v76_deploy_run.py |
| SE0 pin tests (allowlist/completed-bar/EQ-0.45/N=100; dispatcher state contract; MAX_LOT 0.01/idempotency/R304 thresholds/fail-closed) | 10/10 LOCAL PASS | tests/test_v76_*.py (3 files) |
| SE2 dossier v17 v76-layer DRAFT | STAGED | docs/bridge/v76_checkpoints/SE2_dossier_v17_v76_layer_DRAFT.md |
| SF0/SF1 template (scorecard + fork table, evidence slots) | STAGED | docs/bridge/v76_checkpoints/SF0_SF1_template.md |
| TG owner notifications (blocker + restore instructions x2) | SENT (TG API ok both) | local send logs |

## CARRIER STATE (unchanged, carried verbatim)

- counters: fwd_demo=0 (pre-cycle); 8,125,655 historical replays NEVER summed; pass-set=0; LIVE rc=7 locked.
- rubric 77.0 canonical UNCHANGED; binding bar 55/1.5/15/n30 UNCHANGED; entry-quality DEMO 0.45 UNCHANGED.
- audit ledger: device-side v36k_ledger.jsonl seq chain UNTOUCHED this cycle (append PENDING-DEVICE — no fake seq numbers).
- no orders placed, no fills, no fabricated signals; ladder n=0 honest.

## RESUME PATH (next prompt)

- Owner restores exec (one of: VNC terminal `/usr/sbin/sshd`; Railway shell; Railway SSH-service restart).
- Next prompt "CONTINUE V76" → agent runs scripts/v76_deploy_run.py → orchestrator completes SA-SF
  (recon → relaunch-if-dead → engine-once → harness scan → dispatcher-once → 30min monitor →
  conditional R304 force → trade log → audit seq append → SE0 device suite → dossier finalize →
  scorecard → final TG → STOP).

## FORK TABLE (no auto-decide)

| fork | trigger word | effect |
|---|---|---|
| KEEP-PAPER-ARMED | KEEP-PAPER-ARMED | resume path above; paper-feeds relink |
| SCALE_UP_ACK | SCALE_UP_ACK | actionable only after gate (ladder n) |
| ROTATE | ROTATE NOW | rotate ALL credentials (SSH/desktop/MT5/TG/GH) |
| RE-LOCK | RE-LOCK | re-assert LIVE rc=7 (already locked) |
| ACCEPT_HONEST_ZERO | ACCEPT_HONEST_ZERO | zero pass-set formally accepted |
| STOP | STOP_CAMPAIGN | stop all device processes |
| SSH-RESTORE | owner action | restores exec → full v76 execution |

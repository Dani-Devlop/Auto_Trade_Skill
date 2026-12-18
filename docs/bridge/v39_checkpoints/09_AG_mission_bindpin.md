# v39.1 Checkpoint 09 — MISSION AG (autonomy/durability) + BIND PIN + AF4/AG3 corrections

Generated: 2026-12-18 cycle-1. PASS SET=0. No orders. No bar lowering.

## AG1 — supervised pusher + watchdog (LIVE, sandbox side)

- `scripts/v39_pusher_supervisor.sh` (repo copy) + `v39_watchdog_send.py`: restart loop around
  v14_pusher (--every 300 --resume), heartbeat watchdog (TG when stale >1500s), rate-limited
  FATAL alerts (>=1800s between, routed via the device alerts.reporter — creds never leave the
  device; R3). STARTED 10:17:20Z; first §2 report delivered ok=True; restart budget bounded
  (6 consecutive fails → 900s backoff).
- Note: the pusher lives on the SANDBOX (device has no git); AG1 makes its supervision durable
  across cycles instead of ad-hoc manual runs (the v39 debt "pusher not supervised").

## AG2 — durable rebuild (PROPOSAL ONLY; REBUILD NOW not given)

- `deploy/rebuild_proposal_v39_addendum.md`: image deltas since v32 (41-scenario executor,
  AF1-AF8 integrity layer, AG3 selfcheck set, bridge locked unit), rollback procedure with the
  bind-pin step and boot_restore parity, switch conditions UNCHANGED (R2). Nothing built.

## AG3 — selfcheck expansion (LIVE on device after the final refresh)

- v27_selfcheck.py v39 block: AF5 coverage gaps (0 anomalies), R36 ledger presence for counted
  cells (accepts state-side backfill npz), AF1 path-stray scan of 6 pipeline scripts ([] clean),
  AF2 merged-COT-panel cleanliness (dup-free, degenerate-free; legacy XAU 2025-12-30 exempt).
- Live selfcheck v39 block output: coverage_gaps=0, path_strays=[], cot_panel_clean=true.

## AG4 — disaster-recovery test (PASS)

- Backup (whitelisted metadata+ledgers+npz, bars excluded as refetchable) sha16 2f0d222c08c79b5b
  → restore to /tmp/dr_restore_v39 → verified: counters critical fields match, per-cell n maps
  match, npz sets match + loadable. Artifact reports/v39_ag4_dr_test.json: **dr_test=PASS**.

## AG5 — owner playbook v3 + scenario trees

- `docs/reports/v39/owner_playbook_v3.md`: standing state, the 16 exact owner-word tokens,
  6 decision trees (A-cell DD-breach fire, confirm path, starvation menu, Track Q activation,
  device failure, cred recycle), reporting contract.

## BIND PIN (lesson-26)

- Track P/R forward_start PINNED to the first observed post-patch cycle **2026-12-18T09:55:01Z**
  (executor.log verbatim line cited in-code). Live composition line now reads
  `p_bound=2026-12-18T09:55:01Z, r_bound=2026-12-18T09:55:01Z`. Nothing before that ts counts.

## AF4/AG3 corrections (caught live by the AG3 selfcheck — honest feedback loop, dbfc0dd)

1. `metrics_and_save` internal `n >= 30` gate silently defeated the executor's save_trades=True
   → `min_n_save` param (battery default 30 unchanged; executor passes 1 → per-trade ledger for
   EVERY counted cell with n>=1, R36).
2. Battery `TRADES` default points at the CODE repo → executor retargets `vb.TRADES` to the
   STATE `data/forward/trades` at startup (R36 location contract).
3. AG3 self-stray: the path-sanity literals flagged the checker file itself → obfuscated scan
   literals; R36-pending check accepts state-side backfill npz.
4. Backfill npz relocation: the AE3/AF4 backfill files had landed code-side (pre-fix TRADES
   default, preserved in /root/ats_prev_v39b) → copied to the state side; the next selfcheck
   cycle clears the pending flag.

## AF4 accounting consequence (disclosed rebaseline)

- `forward_paper_trades` 0 → 8: the A+B paper-sim was DORMANT pre-AF4 (pool empty — no npz to
  load); post-AF4 it runs and accepted 8 of A-017853's 11 trades under the paper execution
  constraints (pause_3loss/daily caps rejected 3). A SIMULATION only — `forward_demo_trades`
  stays 0 (rc=7 order guard unchanged; integrity suite now asserts demo==0 AND paper<=counted_n).
- `research_trades` 95 → 129: pre-AF4 only 2 C cells had battery-side npz, so the research
  counter covered just those; with min_n_save=1 ALL 18 C cells persist per-trade npz and the
  counter covers the FULL C pool (one-time accounting correction; v38 B 34→35 precedent).
- Integrity suite updated to the AF4 semantics: **45 checks** (2 new), all PASS at the 10:29Z
  fetch apart from the R36-pending flag that clears at the next selfcheck cycle (files in place).

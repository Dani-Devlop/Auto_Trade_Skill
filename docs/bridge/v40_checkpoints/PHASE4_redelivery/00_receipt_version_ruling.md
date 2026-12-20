# PHASE 4 (v40) REDELIVERY — RECEIPT + VERSION/CONTENT ADJUDICATION

- Generated: 2026-12-20T16:29Z (sandbox)
- Verbatim owner message: `inbox_prompt_phase4_v40.txt` (this dir)
- Checkpoint collision handling: `docs/bridge/v40_checkpoints/` ALREADY holds a
  prior "v40"-labeled cycle (BA1-BA10, commits `7798344`..`1a45033`, 2026-12-18
  13:19-13:56Z). Per the 3N_cycle1 precedent this receipt writes ONLY into the
  `PHASE4_redelivery/` subdir; legacy BA artifacts untouched.

## R1 — Facts (all traceable to committed artifacts)

- **F1 Occupied checkpoint dir:** the v40 BA cycle (2026-12-18) covered Track T
  lead-lag prereg+mining, GMM(3)+HMM(4) REGIME ATLAS (`BA2_regime_atlas.md`),
  microstructure 13 BH-survivors (`BA3_microstructure.md`), seasonality, POWER
  TABLE incl. A/E/F/K/H34 distances (`BA5_power_timeline.md`), portfolio tails +
  correlated-ruin MC 20k (`BA6_portfolio_tails.md`), cost frontier, data quality,
  G/A disposition, synthesis + playbook v4 — a full prior execution under the
  same checkpoint path.
- **F2 Authoring time pinned by the message's own device estimate:** "device
  DARK ~30h+" from last-device-data 2026-12-18T10:42:25Z => authored
  ≈ 2026-12-19T16:42Z. That PRE-dates three cycles already closed today
  (2026-12-20): 3M (v38) close `e2caa6b` 11:31Z, PHASE 3N (v39) cycle-1 close
  `6a3e9c7` 12:37Z, 3N redelivery receipt `8efce46` 14:14Z.
- **F3 Stale STATE values vs current repo-authoritative state:**
  - "Track AA enqueued (1 cell, COT re-eval survivor)": the 1-cell AA came from
    the v39.1 AE1 COT-corrected re-eval (`data/battery/v39_ae1_cot_reeval.json`,
    2026-12-18T10:13:19Z) and was later expanded to **AA 10 cells**
    (`data/preregistration/trackaa_cells_v48.json`, n=10).
  - "48 scenarios" (no AC/AD): current composition **244 cells**
    (W37+V46+X2+AG3+Y59+AA10+AB1+AC25+AD2+Z2).
  - "tests 478/0" -> current canonical **488/0**; "playbook v9" -> **v14**;
    "dashboard v3" -> rebuilt at 3N IG5; "p_ruin 0.813" -> re-verified
    **0.9045** (10k, 16 ledgers/139 trades) at 12:32Z today.
  - "F-3 latent bug FIXED": in-repo history; carried.
  - "rebuild PENDING_OWNER": still true — device DARK 53.78h at probe 16:28:57Z.

## R2 — RULING (honest, no rollback, no re-execution)

1. **Delayed delivery / replay:** authored ≈2026-12-19T16:42Z; numerically it
   supersedes only v39.1 and cannot supersede the three cycles closed since.
   The "(v40)" label collides with the 12-18 BA session's checkpoint dir.
2. **Effective as REAFFIRMATION** of the same mission set (device activation +
   sustained shadow + gate-fire + first-confirm + deep research continuation +
   production + rubric). No state rollback: counters EXACT 8,125,655 /
   fwd_demo=0 / never_summed; composition 244; rubric 77.0; playbook v14.
3. **No research re-runs** (R10 no gate re-shop; R13 prereg-before-run blocks
   same-prereg re-runs; zero new data while the device is dark — re-runs would
   be byte-identical or risk double-enqueue). The deep-research continuation
   was DELIVERED TODAY in the 3N v39 cycle-1 (regime target 2-3 => Track AD 2
   enqueued, MET; micro 0/288 honest zero 4th consecutive; portfolio refuse
   re-verified INSENSITIVE; risk byte-identical re-verify; production 31/31).
4. **Checkpoint dir honored with collision disclosure** (this subdir). The
   message's "HEAD=<latest post-v39 commit>" is pinned to the actual tip
   `8efce46` (post-v39 lineage tip at receipt).
5. **Band reconciliation (R10 KEEP BAR):** message band 80-85% is a floor
   subset of the effective 85-90% band. Higher band retained. Current 77.0 <
   both floors; honest ladder: OWNER ROTATE/redeploy +6.0 => 83.0 (crosses
   80-85 floor); + device soak/accrual/auto-fire +3.0 => 86.0 (in 85-90);
   + REAL-DEMO shadow sustained (R72/R52) +4.95 => 90.95; ceiling 94.95.
6. **Owner words re-logged:** DEPLOY REBUILD (owner-side Railway deploy of
   `deploy/Dockerfile`, KEEP /root; runbook `deploy/REBUILD_RUNBOOK_v44.md` +
   `deploy/rollback.md` <10min armed; PENDING_OWNER — R51 never faked);
   KEEP BAR; CONTINUE ACCRUAL (frozen while device dark — disclosed, no
   fabrication); GATE-FIRE MONITORING H34/A/E/F/K (monitor refreshed 16:28Z —
   **NO FIRE**; E-024378 n=5 dist=25 eta 2027-01-17 included); FIRST-CONFIRM
   DELIVERY (machinery armed; no CONFIRM => no PROPOSE per R50/R25);
   PRODUCTION-READY VERIFICATION (31/31 + 21/21 sandbox PASS re-run 16:28Z);
   RUBRIC PUSH (77.0 carried, R54 no-inflation).

## R3 — Invariants at receipt

counters EXACT 8,125,655 fwd_demo=0 never_summed; pass-set=0; rc=7 LOCKED;
no orders; audit chain verified (append seq 79 this cycle); secret scan CLEAN;
STOP honored — awaiting owner words.

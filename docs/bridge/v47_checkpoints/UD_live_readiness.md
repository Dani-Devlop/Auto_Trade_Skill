# v47.1 UD — LIVE READINESS + TRUST LADDER + CAPITAL/COMPLIANCE (UD1..UD6)

## UD1 LIVE CHECKLIST (R110 carry; LOCKED until CONNECT LIVE)
Carried verbatim from v46 (TG): capital allocation (heat cap 3%, RUIN_P_MAX 0.01, heat floor
0.5%); risk limits (per-cell 1% R, max concurrent 3, daily cap 7); kill-switch procedures
(RB-4 EXERCISED live with owner words verbatim; pre-staged A_REJECT armed for A-017853 at
n>=30); daily reconciliation (v45_reconcile + counters regen + mismatch_count=0); monitoring
(v34_alerts + v38_ad8_autofire + v44_gate_actions loops + TG contract); DR (dr_boot reseed
canary-proven; mirror ops runbook for D1/D2/D3 failure modes; v47.1 adds verified tarball
backup + bundle); compliance notes (paper-first; demo before live; pass-set>0 gate; never real
orders without owner words). LOCKED until CONNECT LIVE.

## UD2 TRUST LADDER (R111) — gates as CODE (scripts/v471_trust_ladder.py, 9 tests)
- rung0 SHADOW: sustain 24h OR >=100 real-quote signals + honest expectancy disclosed —
  **MET this cycle (24h leg)**.
- rung1 AUTONOMOUS DEMO: rung0 + first-confirm + pass_set>0 + owner word `AUTONOMOUS DEMO`.
- rung2 TINY-SIZE LIVE: >=100 demo trades + positive aggregate expectancy + DD<=cap +
  slippage in bounds + owner `TINY-SIZE-ACK`.
- rung3 SCALE: >=300 live trades positive + owner word. Never skip/auto-advance (asserted in
  tests: wrong rung, missing evidence, or wrong word => False).

## UD3 CAPITAL PLAN (LOCKED; scenario table)
Allocation across tracks subject to ruin budget + heat cap:
- Per-trade risk 0.25% of equity; portfolio heat cap 1.0% open risk; kill-switch 15% session DD.
- Scenario table (pre-declared arithmetic, NOT forecasts):
  | scenario | per-track weight | heat | expected monthly N (all tracks) | p_ruin (iid model) | decision |
  |---|---|---|---|---|---|
  | S1 equal | 1/6 each counted track | 1% cap | ~90-150 | 0.0 (iid; prior correlated MC 0.80-0.90 REFUSE stands) | BLOCKED by R112 legs 2+3 |
  | S2 risk-parity | inverse-vol (see UE4) | 1% cap | ~90-150 | 0.0 (iid) | BLOCKED by R112 |
  | S3 concentrated | CVaR-optimal candidate | 1% cap | ~90-150 | 0.0 (iid) | BLOCKED by R112 |
- The p_ruin model-difference disclosure (UE8 leg1) is REPEATED here: the i.i.d. bootstrap is
  NOT the prior correlated-ruin model; the unlock rule (R112) still refuses on legs 2+3. No
  capital moves until CONNECT LIVE owner word + ladder rung2 anyway.

## UD4 BROKER/LATENCY/SLIPPAGE BUDGET (measured demo, live bounds pre-declared)
- Measured (demo, real spreads): quote sweep 12 symbols = 60 wire rows in 1.52-1.75s
  (~34-39 bars/sec); EA bridge latency_ms ~44-51 (SA3 wire evidence); spread sources:
  BROKER_DEMO_SPREAD median 0.15000 (metals n=2) / MODEL_DEFAULT_SPREAD fallback elsewhere.
- Fill stats (shadow, real-quote fills): hold_bars median 34 / p90 163 / max 209; cost model
  commission 2e-5/side + slippage max(0.25*spread, 1e-4*mid); swap not modeled (holds <1d).
- LIVE BOUNDS (pre-declared, LOCKED until CONNECT LIVE): quote staleness > 5s => no entry;
  latency p95 > 250ms => alert; spread > 3x trailing median => skip entry; slippage realized
  > 1.5x modeled => TG alert + de-risk 50%; fill-rate NO_FILL_DATA > 50% rolling 50 skips =>
  alert (already FIRED on demo — see UA4).

## UD5 COMPLIANCE NOTES (informational, LOCKED)
Jurisdiction: owner-operated personal research account (demo); no client funds; no advice.
Record-keeping: hash-chained journals + monotonic counters + git audit trail (chain verified
86+ seq) = durable records; TG messages scrubbed (R94). Tax/audit: no live P&L exists
(pass-set=0; demo only) => no reportable trading income; demo ledger retained for audit.
Audit-trail: every order path change goes through tests + MOCK rehearsal + owner words;
retirements/freeze events recorded device-side + mirrored (R107). No automated external
reporting exists or is planned without owner words.

## UD6 DISASTER RECOVERY (R120)
- Backup (this cycle): /root/forward_state/mirror/fwd_state_backup_20261223T133459Z.tar.gz
  (2,362,330 bytes, 143 files, sha256 manifest backup_20261223T133459Z.sha256) + ats git bundle
  (74.8MB). Restore path: untar to a NEW root (refuse-overwrite-newer preserved) + reseed
  protocol (dr_boot canary-proven v46).
- DR drill (canary, production untouched): write canary -> sha -> mirror copy -> wipe -> restore
  -> sha verify => DR_CANARY_VERIFIED (sha 96660a55748f9f01...).
- Redeploy in prod NEVER without owner word (R92); Restart-only after PA3 (R91).

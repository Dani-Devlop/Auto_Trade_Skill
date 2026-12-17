# v32.1 — MISSION P + remaining H items (cycle-1 closeout)

## P3 — Promotion dossier auto-builder (BUILD PROMOTION DOSSIER LOCKED)
`scripts/v32_p3_dossier.py`: builds the complete dossier (identity, FULL B6 re-measure,
C3 PBO gate, P1 acceleration record, C4 sizing math, demo runbook, pre-committed retirement
conditions, H10 promotion steps). DRY-RUN built: `docs/dossiers/V10-024378_dossier.md`
(labeled DRY-RUN — not a pass claim). Promotion mode REFUSES without a verified gate pass
(locked behavior tested: REFUSING message verbatim). Reduces time-to-demo to one command
after a real PASS SET event.

## P4 — Demo rehearsal (mock, LOCKED)
`v28_demo_ops.py selftest` re-run this cycle: **22/22 PASS** (OrderGate rc=7 semantics,
pre-trade checklist, kill-switch HALT+FLATTEN journal chain, PaperToDemoTransition locks).
No sockets, no MT5, no real orders. Path signal→risk→order→journal→kill-switch proven in
mock; rc=7 unchanged.

## P5 — Observability upgrade
Dashboard v32.1 (`docs/dashboard/index.html`, 17,184B): Track F/G cell panels, P1 SPRT
boundary status per counted cell, ETA-to-confirm DISPLAY estimates (observed n/day × LLR
slope; labeled not-a-commitment), ruin gauge (REAL-tail MC rows per rung), STARVED 0/27,
SSH restored badge, executor 47 scenarios. Regenerated from fetch2 (sha a4c979bf==device).
tg_daily now carries the Track G line (deployed; next daily picks it up — pid-file was
stale because the daily job exits after sending; supervisor respawns hourly; no kill).

## P6 — Playbook
`docs/playbook.md`: 10 validated lessons, honest-zero framing, viable candidate table
(A/B/E/F/G/C), risk plan summary. Owner-readable.

## P7 — Unattended closed-loop
`scripts/v32_p7_weekly_auditor.sh`: weekly fetch sha-verified → integrity → P1 → H1H2 →
dashboard → one commit+push (abort on sha mismatch, no partial commits). Device side is
already unattended (pipeline_loop supervises children; selfcheck alerts). Deployment note:
sandbox-side scheduler runs the script; the device pipeline is NEVER touched by it.

## P8 — Capital/risk plan
`docs/capital_risk_plan_v32.md`: rung ladder table with H2 MC P(DD≥15%) per rung (0.10%
default; >0.25% rungs mathematically ruled out for non-elite samples), ruin budget (1%
daily halt / 3% weekly / 15% absolute), H6 allocation rules (1/3 budget cap, 1/σ_R weights,
corr-adjusted pairs), demo→live stage gates with sizing.

## H6 — Portfolio gate
NO new portfolio rule pre-registered this cycle: no cell reached gate-evaluable state; the
only gate-pass (G) just entered forward accrual (n=0). H6 stays a promotion-time gate
(corr-adjusted, only-validated-edges). Honest no-op.

## H7 — Closed-loop mining (cap≤20/cycle)
`scripts/v32_h7_closed_loop.py` committed with preflight (interpreter+numpy+heartbeat
asserts — O1 semantics), hard cap, verbatim retirement ledger, no-auto-enqueue (R13).
Selftest 3 mock trials PASS. Deployment at NEXT device refresh (R23 discipline; no
mid-cycle new processes beyond the owner-authorized G enqueue).

## H8 — Execution-quality model (mock-tested, LOCKED)
`scripts/v32_h8_exec_quality.py`: slip = A·spread_med + B·vol_proxy (A=0.55, B=1.85 pinned,
provenance v24_y2 LSQ R² 0.81) + latency lag penalty; outputs RT expected/p90 + reject
thresholds per symbol; selftest 5/5 PASS; artifact `execution_quality_model_v32.json`.
LOCKED: informational for runbook+sizing only; no order path touches it (R1).

## H9/H10 — Stress/PBO + promotion
No promotion this cycle (PASS SET=0 unchanged). H9 evidence attaches at gate time: G's
gate already carries cost2x/shift1/shuffle legs; full D6-style S1-S5 suite + set-PBO run
before any promotion (pre-registered in the dossier builder). H10 mechanics (row+block+
stress+sizing+version bump+test_validated green) encoded in P3 template, waiting for a
real PASS event.

## H11 — Reporting
Dashboard regen done; daily TG gains Track G; weekly TG = P7 automation; anomaly alerts =
selfcheck TG (anomalies=0 as of 12:53Z). All outputs scrubbed, traceable, UNTESTED labeled.

## H12 — Decision support
`docs/decision_support_v32.md`: options for owner on F underpower (keep/retire/raise-N/
low-cadence fork), 017853 variance-zone DD flag, PBO paths, delegated ruin default
(untriggered). Agent decides nothing beyond the delegated default.

PASS SET=0. No orders. Historical 8,125,655 never summed. No bar lowering. R21 honored.

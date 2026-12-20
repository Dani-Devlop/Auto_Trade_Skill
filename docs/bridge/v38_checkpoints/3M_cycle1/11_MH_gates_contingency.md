# PHASE 3M (v38) cycle-1 — MH1-MH6 GATES + CONTINGENCY + DECISION SUPPORT

- generated_utc: 2026-12-20T12:50:00Z
- owner word: FIRST-CONFIRM DELIVERY

## MH1/MH4 GATE MONITOR REFRESH — NO FIRE

- report: `data/forward/reports/v313l_gate_distances.json` regenerated 2026-12-20T11:27:43Z
- device silence: **48.76 h** (last device data 2026-12-18T10:42:25Z, git(cells_v14.jsonl)); no accrual while dark; ETAs = resume date + days_needed (DEVICE-ACTIVE days), day-for-day slip per dark day.
- 16 counted cells watched; **0 cells at live n>=30 => NO FIRE** (R50: fire-on-live-cross only; no verdicts pre-applied).
- distances (n / dist-to-30 / honest ETA at observed device-active rates):
  - Track A V10-017853: n=11, dist=19 (~9.9 active days at 1.92/d)
  - Track E V10-024378: n=5, dist=25 (~29 active days at 0.87/d)
  - Track F-003 CHFJPY / F-005 USDJPY: n=2 / n=2, dist=28 (~15 active days at 1.91/d)
  - Track H34-001 REGDIV XAGUSD: n=2, dist=28 (~8 active days at 3.32/d)
  - Track K-001 ML-SHORT XAUUSD: n=1, dist=29 (~17 active days at 1.66/d)
  - all other counted cells: n=0, dist=30, rate 0.0/d, ETA n/a
  - Track Y (59): all n=0 UNBOUND (lesson-26 — device has not observed a post-patch cycle; FWD_START None) — NOT counted, distance n/a by design
  - Track AA (10) / Track AB (1): all n=0 UNBOUND (staged this cycle; same lesson-26 bind rule) — NOT counted
- **NO CONFIRM => NO PROPOSE** (R50/R25): no dossier delivery fired; dossier machinery stays armed (v45_dossier_build; prebuilt T-001/H34-001 carried).

## MH3 TRACK A PRE-STAGED AUTO-REJECT — ARMED, STATE-SIDE

- The A-REJECT switch is a device-state artifact (`/root/forward_state/retirements.json`, v44_gate_actions) — sandbox probe with `--root` returned "**data missing (counters/cells) - no-op**" (honest: the switch cannot be exercised sandbox-side; R51). It fires ONLY at the live n>=30 checkpoint per R50 (never pre-applied by the monitor).

## MH5 DAY-30 CONTINGENCY (2027-01-11) — ladder carried verbatim (3K IA12 via 3L IH5)

- RUNG1 (default): continue counted tracks; research stopped; acceptance criteria per brief 4.
- RUNG2: ACCEPT_HONEST_ZERO closes the campaign with the honest-zero ledger.
- RUNG3: owner extends (RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS — new pre-reg cycle R13/R46).
- RUNG4: owner pivots (RELAX words are OWNER-ONLY, R10/R25).
- Day-for-day slip: while dark, gate ETAs slip day-for-day; ladder dates hold unless the owner re-baselines.

## MH6 DECISION FORKS (restated; agent defaults in force — no decision beyond ruin default)

1. Device recovery: DEPLOY REBUILD (deploy/Dockerfile via Railway dashboard, KEEP /root) vs ROTATE NOW — OWNER dashboard action; harness verifies either via pusher report.
2. Promotion: PROMOTE RELAXED / RELAX WR40 / RELAX RR15 — owner-only; defaults stand.
3. Demo execution: CONNECT MT5 (after pass-set>0) — owner-only (R49/R11).
4. Live: TINY-SIZE-ACK then CONNECT LIVE / AUTONOMOUS LIVE — owner-only (R53).
5. Honest zero: ACCEPT_HONEST_ZERO — owner-only.
6. Forward N: RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS — owner-only.
7. Stop: STOP CAMPAIGN — owner-only.

Counters EXACT 8,125,655 / fwd_demo=0 / never summed; pass-set=0; no orders.

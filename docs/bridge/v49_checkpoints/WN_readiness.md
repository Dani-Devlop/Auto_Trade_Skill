# WN DEMO/LIVE READINESS + TRUST LADDER + CAPITAL — v49.1 (owner words: DEMO/LIVE READINESS, TRUST LADDER, CAPITAL SAFETY, FIRST-CONFIRM, DECISION SUPPORT)

## WN1 ACTIVATION PACKAGE (LOCKED + COMPLETE)
- data/battery/v43_demo_activation.json carried (manifest) + v49.1 additions:
  WB5 trust dossier (R130) delivered; WC defense context; WK5 verify
  checklist; WN4 live checklist. Manifest committed; NO order-path changes
  (VF1 carried; rc=7 LOCKED).

## WN2 MOCK REHEARSAL (re-proved this cycle)
- tests/test_v36k_rehearsal.py: 5/5 GREEN (rc=7 lock, under-lock=0, MOCK
  order path isolated, halt->block->flatten invariants, counters untouched).
- WE7 chaos drill + WJ4 kill-switch evaluator state clean ("no trigger").
- rc=7 adversarial re-proof: WE4 live (engine FATAL rc=7 + service V8
  REFUSAL verbatim).

## WN3 DEMO RUNBOOK + OWNER BRIEF (GATED — AWAIT WORD)
- Runbook: activation requires pass-set>0 AND first confirm (n>=30 + ALL
  frozen gates on LIVE counters) AND trust-ladder rung1 AND trust-dossier
  delivered AND explicit owner word AUTONOMOUS DEMO.
- CURRENT STATUS (honest): pass-set=0; first-confirm NOT MET (no active cell
  at n>=30); dossier DELIVERED (WB5) — rung1 NOT satisfied => NOT requested.
- What the owner would see at a first-confirm: dossier + PROPOSE (TG+chat) +
  owner brief; NO promote without word (R25/R124).

## WN4 LIVE CHECKLIST + COMPLIANCE + LATENCY/SLIPPAGE BUDGET (LOCKED)
- Compliance: no regulated-market solicitation; educational/paper framing
  carried (LICENSE/SKILL.md); owner assumes broker relationship + tax
  reporting (disclosed, not advice).
- LATENCY budget: SYMBOLINFO RTT p99 <=500ms; signal-to-order <=250ms (WD4;
  observed 192.4ms p99 — inside).
- SLIPPAGE budget: fills at bid/ask + slip max(0.25*spread, 1bp) model
  (WD1/WD3 calibration); live TCA attribution per WD6 at rung2+.
- fat-finger/max-order-size: REQUIRED implementation before TINY-SIZE (WN6).
- Circuit breaker: DD-halt 15% + kill-switch state + daily-loss cap.

## WN5 TRUST LADDER (R111) — EXPLICIT, NO AUTO-ADVANCE
- rung0 SHADOW (CURRENT): paper replay + real-quote shadow; sustained
  (leg-24h MET; leg-100 87/100 polling); rc=7 LOCKED.
- rung1 AUTONOMOUS DEMO: gated (pass-set>0 + first confirm + rung + dossier
  + owner word) — NOT satisfied (honest).
- rung2 TINY-SIZE LIVE: gated on demo campaign pass + TINY-SIZE-ACK word.
- rung3 SCALE: gated on rung2 evidence + owner word; never auto-advanced.

## WN6 CAPITAL SAFETY (R131)
- Demo equity 3000 USD (MetaQuotes-Demo); risk 1%/trade; heat cap 25R =
  ruin boundary (breach => kill-switch); TINY-SIZE live sizing gated by
  TINY-SIZE-ACK word (locked); NO capital at risk in the current state.

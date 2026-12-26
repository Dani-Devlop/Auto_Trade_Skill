# PHASE 5A (v52) OG0-OG2 — COST CALIBRATION + ACTIVATION + SAFEGUARDS

## OG0 cost calibration (historical + crypto REAL spreads)
- Carried engine: cost_model_measured.json + v50_xe2_cost_tca.json (1,080
  spread snapshots TCA) + XAUUSD live broker snapshot (v54 ZF5: spread 16.52,
  latency 55.9ms, 50 samples).
- v52: crypto legs of held-out replay used the SAME CostEngine (0.10% cost
  assumption family standard); REAL crypto taker cost from binance_vision
  carried. Refine-on-first-demo-fills: DECLARED (runbook; TCA delta computed
  at first live fills; no cost change pre-applied).

## OG1 activation package + mock rehearsal
- Carried: production 31/31 + 21/21 (v313l), rc=7 adversarial re-proof PASS
  (v50 XF1 RC7_REPRODUCED), activation package locked (v48F).
- Device mock rehearsal re-prove: PENDING_DEVICE (dark) — carried proofs cited,
  NO re-run claim.

## OG2 live safeguards drills
- Carried LOCKED (v54 ZH2 safeguards + ZG2 chaos 4 drills). Device re-drill:
  PENDING_DEVICE. Manual KILL-file path + pre-declared triggers unchanged and
  armed (kill_switch child, 5-min evaluator).

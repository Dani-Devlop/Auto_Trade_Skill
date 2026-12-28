# AF2 — UNLOCK DIAGNOSE
- Status: DONE
- Blockers to portfolio/demo/live unlock, in order (all evidence-cited):
  1. pass-set = 0 (no strategy has passed the promotion bar; R142).
  2. FIRST-CONFIRM ABSENT (R252: 0 active cells at n>=30; rates market-paced).
  3. Portfolio p_ruin 0.9061 REFUSE (needs <0.05) — pool composition risk, not single-cell risk.
  4. Demo activation gates (AE1 table) + owner word (R1/R211).
  5. MT5 demo-bridge data path pending owner EA attach (15557); collector path unaffected.
- What would change the verdict: forward accrual to n>=30 on any active cell with gates intact AND pool p_ruin recomputed <0.05 post-backfill on the converged R-series. Neither can be accelerated by code (R251).

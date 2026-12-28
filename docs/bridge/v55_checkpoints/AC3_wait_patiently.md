# AC3 — WAIT PROTOCOL (R251/R253)
- Status: DONE (protocol documented + running)
- R251 ACCRUAL TIME-BOUND: signals come at market pace; code cannot accelerate them. Honest ETAs are recomputed hourly by the gate monitor from observed per-cell rates (e.g., V10-017853 rate 0.75/d -> eta 2027-01-21); rate-0 cells show eta n/a honestly rather than a fabricated date.
- R253 HONEST-ZERO ACCEPTANCE: if no cell reaches n=30 after 30 days, ACCEPT_HONEST_ZERO is the standing recommendation (AJ2/AJ3); not a failure — honest disclosure.
- Daily status: device tg_daily sends one scrubbed accrual message per UTC day (pipeline child; restarted with the pipeline).
- STOP discipline: this cycle stops after one full pass; no scheduled tasks (R97); awaiting owner words (AUTONOMOUS DEMO / ACCEPT_HONEST_ZERO / STOP CAMPAIGN).

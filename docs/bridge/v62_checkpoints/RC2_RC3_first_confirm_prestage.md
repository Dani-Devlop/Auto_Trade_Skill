# v62 RC2 — FIRST-CONFIRM WATCH + RC3 — A PRESTAGED-REJECT — 2026-12-29 cycle

## RC2 First-confirm status

Two separate confirm layers are tracked (both governed by KEEP BAR; strict conjunction from P7 ruling A.3):

**Layer 1 — WALK-FORWARD FIRST-CONFIRM: ACHIEVED (owner-granted, prior cycle).**
pass-set=4 (P7_TD1_passset.json, run sha ede5732c... repo<->device IDENTICAL, BH-FDR alpha 0.05, strict bar exp>0 + PF>1.5 + DD<15% + wr>0.5 + Sharpe>1.0):
- TRACKAS-013 x USDJPY (n58 wr0.7241 PF7.5405 exp+1.8622 DD0.62 sh1.0334) — demo-eligible
- TRACKAK-015 x XAUUSD (n56 PF15.4025) — demo-eligible
- TRACKAS-007 x XAGUSD (n59 PF16.3515 sh1.7432) — demo-eligible
- TRACKAK-005 x XAUUSD (n15, THIN) — flagged NOT demo-eligible (thin)
Owner words ACCEPT_WALK_FORWARD + TINY_SIZE_ACK captured verbatim in P7_TD1. This satisfied the FIRST-CONFIRM mission; demo UNLOCKING remains owner-word-gated (v62: "demo/live only via owner word"; order EA V9 LOCKED rc=7).

**Layer 2 — LIVE n>=30 watch: NO FIRE.** 0 counted cells at n>=30 (RC1 table); nearest is Track A V10-017853 n=12 dist=18. When ANY counted cell crosses n>=30 live, the per-cell verdict gate evaluates (confluence for crypto cells, expectancy, DD gates per cell spec) => dossier + PROPOSE to owner; NEVER auto-promoted (R25/R50).

**RC2 verdict: walk-forward first-confirm STANDS (no new evidence changes it); live watch NO FIRE; no PROPOSE issued this cycle (nothing new to propose — demo unlock brief = RD3, awaiting owner word).**

## RC3 Track A prestaged-reject

- V10-017853 PRESTAGED-REJECT remains ARMED state-side and device-side: fires ONLY on a LIVE n>=30 checkpoint cross (R50), evaluating the cell's CURRENT forward stats against the A-track reject conditions; on fire => verbatim log + RETIRE + freeze (retirements.json, pusher-whitelisted) — never pre-applied.
- Current n=12 (dist=18, eta ~2027-01-23 at 0.71/d) — NOT fired; no drift in the armed state; the armed definition is pinned in the gate engine tests (test_gate_engine.py) and unchanged.
- Honest note: the cell's CURRENT live stats (wr 0.4167, pf 0.322, exp -1.8641 over 12 trades) are REJECT-DIRECTION right now; if it reaches n>=30 in this state, the pre-staged reject fires and the cell retires+freezes. This is disclosed as observation, NOT a pre-applied verdict.

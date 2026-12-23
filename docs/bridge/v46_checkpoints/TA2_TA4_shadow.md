# v46 TA2/TA3/TA4 — SHADOW SUSTAIN + P&L VERIFICATION + FILL STATS (R96/R108/R52)

## TA2 SUSTAIN (clock running, NOT yet met — honest)
- 47 REAL-QUOTE signals (BROKER_DEMO_M1) — target >=100: 47% of bar
- Window 2026-12-22T14:00:06Z -> 2026-12-23T11:15:52Z (~21.3h elapsed; halt-pause 11:01-11:12Z disclosed per R108 — executor halted, no signals flow)
- R96 sustain bar (>=24h OR >=100 real-quote signals) NOT YET MET; device autonomous continues; completion is a TIME event, not a blocker for this cycle's other deliverables
- quotes_label distribution (live journal 1283 lines): BROKER_DEMO_M1 47 / EXCHANGE_M1 407 / MISSING 212

## TA3 P&L VERIFICATION — PASS with honest negatives
- --verify-journal: ok=true, lines=1283, "chain verified" (sha256 chain intact through the D1 restore: restore took the LONGER git version; chain continues)
- Equity 3000.00 -> 2961.4755 (-1.28%), peak 3006.31, max_dd 1.49%, n=49 fills, positions_open 0
- WR 36.7%, PF 0.838, E[R] -0.103, sum_R -5.07 — NEGATIVE P&L disclosed verbatim (shadow tests EXECUTION machinery, not alpha; R52)
- kill_switch_halted=false; halted=false

## TA4 FILL STATS (production-readiness evidence)
- Spread: BROKER_DEMO_SPREAD n=2 median 0.15000; MODEL_DEFAULT_SPREAD n=47 median 0.72140 (crypto symbols absent on MT5 demo -> fallback, disclosed; spread_source "median broker demo SYMBOLINFO; else MODEL_DEFAULT_SPREAD")
- hold_bars: median 34, p90 163, max 209
- Risk-manager triggers (live): DAILY_CAP 386 / NO_FILL_DATA 140 / LOSS_PAUSE 41 / MAX_CONCURRENT 1
- Cost model: commission 2e-05/side; slippage max(0.25*spread, 0.0001*mid); swap not modeled (holds <1d, disclosed)

## SHADOW_DD conservative upgrade
Kill-switch now evaluates BOTH shadow records (state-tree + live repo-tree, script-relative ROOT) and fires on the WORSE. Test-caught fixes (hermeticity + NameError + OSError-safe) in e6ec8ab; full suite 535/0.

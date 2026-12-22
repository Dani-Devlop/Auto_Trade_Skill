# 3R cycle-1 checkpoint RA5 — GATES LIVE (manual daily per R97) (2026-12-22)

Verdict: **NO FIRE — 0 counted cells at n>=30; all distances from LIVE ledger rows; A pre-staged REJECT remains armed (NOT fired, n<30); ETAs CONDITIONAL on resumed accrual (rate was 0 while kill-switch-halted 3Q→RA3).**

## Distances (cells_v14.jsonl last rows, ledger-authoritative, 22:19:50Z fetch)

| Track | Cell | n | DD@rung | WR | PF | dist to n>=30 |
| --- | --- | --- | --- | --- | --- | --- |
| A | V10-017853 | 11 | 28.25% | 0.4545 | 0.3298 | **19** |
| A | V10-017850 / V10-017900 | 0 | — | — | — | 30 / 30 |
| E | V10-024378 | 5 | 3.49% | 0.0 | 0.0 | **25** |
| F | TRACKF-003-PEF-CHFJPY | 2 | 2.90% | 0.0 | 0.0 | 28 |
| F | TRACKF-005-PEF-USDJPY | 2 | 0.84% | 0.5 | 0.3373 | 28 |
| K | TRACKK-001-ML-SHORT-XAUUSD | 1 | 0.0% | 1.0 | 999.0 | 29 |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 2 | 5.01% | 0.0 | 0.0 | 28 |

autofire view (20:36:28Z device artifact): n_cells_counted=226, n_at_or_above_30=0, fires=[], confirm_candidates=[].

## Rules in force (verbatim carry)

- A-017853: DD@rung 28.25% > 15% bar, but n=11 < 30 → the v39.1 pre-declaration keeps
  default KEEP ACCRUING until n=30; at the first n>=30 checkpoint the pre-staged
  auto-REJECT fires via v44_gate_actions ACTION A_REJECT (retirements.json switch,
  executor excludes, counters frozen) — R50, never pre-applied.
- H34-001 CONFIRM path: pre-registered v38 AD5/AD8 computable bundle (SPRT legs + DD 15%
  + PF 1.2 + ruin proxy) fires ONLY on live crossing at n>=30 → dossier + PROPOSE only
  (R25); owner word PROMOTE then CONNECT MT5 required.
- Kill-switch FWD_DD now skips ONLY the two R99-rejected cells (owner-worded); every
  other counted cell at n>=30 DD>15 still halts the executor (15% bar UNCHANGED).

## Honest ETA (conditional lower bounds, day-for-day slip while rate=0)

With the executor RESUMED (RA3, 22:25:57Z) accrual restarts; while any halt persists the
rate is 0 and these dates slip day-for-day:

- A-017853: 19 entries to checkpoint — at the pre-3Q observed pace (~1.5 active-day
  entries) ≈ 13 active days → ≈ 2027-01-05 (CONDITIONAL; 3Q estimate was 2026-12-31
  before the halt gap).
- E-024378: 25 → ≈ 2027-01-17+; F-003/005: 28 → ≈ 2027-01-20+; K-001: 29 → ≈ 2027-01-21+;
  H34-001: 28 → ≈ 2027-01-20+ (all CONDITIONAL lower bounds, honest, never promises).

## Monitoring cadence (R97-compliant)

MANUAL daily poll (no cron, no scheduled tasks — R97). Source of truth = device ledger
via SSH + the pusher's ~5-min origin mirror; the agent's next daily check happens at the
next owner cycle or explicit agent session — no automated scheduling exists (verified in
RA0).

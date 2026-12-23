# WB4 A PRESTAGED-REJECT STATUS — v49.1 cycle-1 (R50: never pre-apply)
As-of: 2026-12-23T18:00:39Z

- Pre-declared (v39.1, owner word PRE-STAGE GATE EVENTS 2026-12-19): A-017853
  auto-REJECT at FIRST n>=30 checkpoint with DD@rung > 15% (live cross only).
- Current: V10-017853 n=21, dd_pct=28.25 (autofire 2026-12-23T17:50:19Z — VERBATIM;
  dd unchanged 28.25 from n=20 carried disclosure; wr 57.14% PF 0.7618
  exp_R -0.3946 — negative expectancy too).
- Mechanism (armed, verbatim from v44 FA3): the ONLY switch is the state-side
  file <FWD>/retirements.json, created exclusively by scripts/v44_gate_actions.py
  ACTION A_REJECT when the live pre-declared predicate crosses. No file = A cells
  accrue unchanged. Never pre-apply (R50).
- ETA to n>=30: ~4.7 days at measured 1.90/day (~2026-12-28). When it fires:
  verbatim disclosure + retire + freeze (counters frozen, never rewritten),
  commit + TG; R140 ledger entry (no resurrection without NEW prereg).
- fired_now: false (n=21 < 30) — honest no-op this cycle.
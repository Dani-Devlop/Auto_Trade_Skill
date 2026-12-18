# v44 FA3 — PRE-STAGE A-REJECT (~2026-12-28/29) (checkpoint)

Owner words: PRE-STAGE GATE EVENTS / PRE-STAGE A-REJECT; hard rule R50
(pre-staged gate actions must be pre-declared (thresholds+date) and only FIRE
when the live gate actually crosses; never pre-apply a verdict).

## Pre-declaration (verbatim, already in writing BEFORE the event)

`docs/bridge/v39_checkpoints/03_AE3_a_forensics.md` (owner-facing, v39.1):

> "at the first n>=30 checkpoint, if DD@rung > 15% (currently 28.25%) the cell
> REJECTS automatically (P1 DD-breach=reject) ... no owner word can be inferred
> from this document, and the default remains KEEP ACCRUING until n=30."

## Pre-staged action (thresholds + date + effect)

- Predicate (exact, code `scripts/v44_gate_actions.py` ACTION A_REJECT):
  a track_a cell at n >= 30 AND live cell max_dd_pct > 15.0 (DD at the
  pre-registered rung). NOTHING else fires it — no time trigger, no
  extrapolation, no early verdict.
- Expected window (honest estimate): eta 10.4d from the 2026-12-18T17:04Z
  last-known run at the last-known cadence => ~2026-12-29 (v43 said
  ~12-28/29; the window moves with live cadence, the ENGINE reads live data).
- Fire effect (state-side only): writes `data/forward/retirements.json`
  (the ONLY executor-consumed retirement switch) with the verbatim
  pre-declaration + fire evidence; appends to
  `data/forward/reports/v44_gate_actions.jsonl` (append-only ledger);
  Telegram notification (scrubbed). Counters are FROZEN, never rewritten.
- Executor effect (v44 patch in `select_scenarios`): retired A cells are NOT
  selected next cycle (composition line reflects the exclusion, e.g. A 2);
  fail-OPEN on an unreadable switch (a corrupt retirement file can never
  silently retire a cell — disclosed in the log instead).
- Idempotency: the ledger entry is the marker; one fire per (action, cell).

## R50 proof (this cycle, live rehearsal)

`v44_gate_actions.py` was run against the last-known device state (n=11,
dd=28.25% — the exact cell in the pre-declaration): **honest no-op, exit 0,
NO artifacts written** (no retirements.json, no ledger, no dossier). The
retirement CANNOT pre-apply because the predicate is code, not intent.

## Tests (committed)

`tests/test_v44_gate_actions.py` (12 PASS):
- n=11 dd=28.25% (live shape) does NOT fire (R24/R50 below-bar);
- n=31 dd=20 fires; n=31 dd=10 does not;
- fire writes verbatim pre-declaration switch + ledger, idempotent;
- main() honest no-op below bar leaves NO artifacts;
- executor excludes retired cells + fails open on corrupt switch;
- DD/PF/n bars imported from the autofire module (no silent redefinition, R10).

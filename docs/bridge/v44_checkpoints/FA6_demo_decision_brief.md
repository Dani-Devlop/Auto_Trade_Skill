# v44 FA6 — DEMO READINESS: OWNER DECISION BRIEF (locked package carried)

The activation package is LOCKED since v43 EA5 (BUILD-ONLY, R49): switch
T1-T7 + 7-step runbook + MOCK end-to-end rehearsal proven (gate rc=7;
place_order 0 structural; halt/flatten + hash-chained journal verified; rc=7
invariant intact). This brief is the owner-facing decision document FA6 asks
for. It authorizes NOTHING.

## What each owner word does (exact semantics)

| word | unlocks | still blocked by |
| --- | --- | --- |
| `PROMOTE` (after a candidate's dossier + owner review) | pass-set := 1 for THAT candidate (T2 precondition) | demo orders still impossible until CONNECT MT5 |
| `CONNECT MT5` | demo-activation switch T3; executor may place **DEMO** orders on MetaQuotes-Demo via the MT5 bridge, ONE mock order first | T1 (a candidate must have crossed ALL gates live), T4 device reachable, T6 kill-switch armed, T7 journal initialized |
| `AUTONOMOUS DEMO` | removes the per-order confirm handshake INSIDE demo mode | all of the above + owner accept of the risk note below |
| `CONNECT LIVE` / `AUTONOMOUS LIVE` | live orders | pass-set>0 AND a PASSING demo campaign (R11: demo before live) + owner words |

## What a first CONFIRM will look like (~2026-12-30 window, H34)

1. Hourly engine detects the live bundle pass (all five computable legs).
2. Auto-dossier lands in `<state>/dossiers_autofire/` + Telegram PROPOSE with
   verbatim evidence (row, legs, ruin bootstrap, PENDING stress disclosure).
3. Nothing else happens automatically. No order. No promotion.
4. You decide: review dossier -> `PROMOTE` -> `CONNECT MT5` -> the ONE mock
   order -> demo campaign accrues.

## Risks stated plainly (no bar lowering)

- n=30 is the MINIMUM book: SPRT can still say HOLD; the DD-breach retirement
  is pre-declared and mechanical (same engine family as FA3).
- The stress harness (slippage/partial-fill/disconnect) attaches at dossier
  stage; if PENDING at fire time it is disclosed, and demo sizing stays at
  the SMALLEST ladder rung until it attaches (any larger sizing also needs
  `TINY-SIZE-ACK`).
- Ruin proxy is a bootstrap on a SHORT series at n=30 — wide uncertainty;
  treated as a gate, not a guarantee.
- Demo fills on MetaQuotes-Demo can be optimistic vs live spreads; nothing
  from demo is ever summed with the 8,125,655 historical replays.

## Runbook reference

v43 EA5 runbook (7 steps, LOCKED) + `deploy/REBUILD_RUNBOOK_v44.md` (the
rebuild that makes T4 device-reachable durable). The activation switch reads
`data/battery/v43_demo_activation.json` preconditions at run time — T1 flips
only when a real dossier exists (R25 semantics preserved).

## Current T1-T7 snapshot (2026-12-19, honest)

T1 no (0 at n>=30) | T2 no (pass-set=0) | T3 no (no owner word) | T4 no
(SSH sandbox-blocked; rebuild pending owner deploy) | T5 yes (creds present,
never read) | T6 yes (kill-switch mock-armed) | T7 yes (journal initialized).
=> Switch state LOCKED; rc=7 guarantee unchanged.

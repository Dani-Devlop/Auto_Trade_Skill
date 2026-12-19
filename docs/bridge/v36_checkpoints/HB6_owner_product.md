# HB6 — OWNER PRODUCT (PHASE 3K v36k): DASHBOARD v2.1 + 5 DECISION BRIEFS

- Status: DELIVERED — dashboard v2.1 regenerated from committed artifacts (`scripts/v36k_dashboard_build.py` -> `docs/bridge/dashboard_v2/index.html`, supersedes v45.1 dashboard); playbook v5 remains current for ops trees (v6 refresh lands in HB9); the 5 decision briefs below are the owner-facing deliverable.
- Every number traces to committed artifacts; ESTIMATE labels on projections (R54); pass-set=0 banner throughout; no orders (R1).

## Brief 1 — WHEN TO PROMOTE (candidate -> demo -> live)

Trigger chain (all machine-checkable, pre-staged R50):
1. A counted track's cell crosses the verdict gate (n>=30/cell with FULL bundle: SPRT bounds P1, DD<=15%, PF>1.2, ruin<1% real tail, v37 AC4 stress, FULL B6) — gate-actions fire ONLY on live cross (R50), auto-fill dossier from the 6 prebuilt skeletons, and emit PROPOSE (R25: never auto-promote).
2. Owner reviews the PROPOSE; if owner word PROMOTE given, candidate enters demo under the HB4 portfolio rule — heat per prereg caps (demo 3%), sized only if the cluster passes the ruin budget (P(DD>=15%)<1%).
3. Demo must sustain >=24h or >=50 signals on REAL broker demo quotes (R52) with the sha256 journal chain intact and daily reconciliation clean (v45_reconcile, exit 0) before any live word is even discussed.
Current state: 0 candidates at n>=30; nearest windows: A auto-REJECT ~2026-12-29, H34 confirm ~2026-12-30, F ~2027-01-06, K ~2027-01-12 (ESTIMATE cadence).

## Brief 2 — WHEN TO RETIRE

- Auto: A auto-REJECT pre-staged (n>=30 AND DD>15 predicate) — retirement is data substitution into the state-side switch; no owner action needed; executed verdict is immutable in counters.
- Manual criteria (owner words): a track whose forward DD crosses 15% at n>=30 (R50-gated), or whose full bundle fails at verdict window, or whose 0.10% prereg bind is breached without a NEW owner word RAISE FORWARD N.
- HB1/HB3 evidence to weigh: S2 no-persistence stress collapses nearly every historical pool — if forward accrual starts showing edge concentrated in a tail of trades, treat fragility as a retirement argument, not a sizing argument.
- B pool: RETIRED frozen at n=35 (2026-12-18) — stays retired unless a NEW owner word explicitly unfreezes (no such word exists).

## Brief 3 — WHEN TO PIVOT

- Pivot = change the candidate generator, NOT the bar (R10).
- Signals to pivot: two consecutive full mining cycles (this HB1 cycle + next) with 0 candidates AND forward accrual flat (0 counted trades at n>=15 across all 13 counted tracks) -> pivot the mining family toward the closest confirmed-failure diagnostics (e.g., single-symbol concentration: X2CFG-london-h4-long passed per-symbol on XAUUSD only — a family pre-restricted to metals-only sessions is the preregistrable pivot, N disclosed, same gates).
- Pivot does NOT touch: forward counters, pass-set, promotion gates, portfolio lock. Pivot proposals come to the owner as PROPOSE with the diff in gates (must be none — only family/pre-reg changes).

## Brief 4 — WHEN TO ACCEPT HONEST ZERO

- The 8,125,655-replay honest zero is a legitimate end-state, not a failure to hide. Accept it when: (a) day-30 (2027-01-11) arrives with 0 confirmed candidates AND (b) >=2 further mining cycles (150+ variants each, same gates) also produce zero, AND (c) forward accrual shows no cell reaching n>=30.
- On acceptance: archive campaign state, keep the engine + gates + journal + audit trail as the reusable negative-result corpus (every artifact stays committed), counters frozen, rc=7 permanently.
- What acceptance is NOT: it is not permission to lower WR/PF/DD bars, not permission to sum historical with forward, not permission to run live with unvalidated edges.

## Brief 5 — HOW TO GO LIVE (only after BOTH: demo pass + owner words)

Hard sequence (no step skippable):
1. Owner word CONNECT MT5 (unlocks demo bridge on the device; rc=7 lock remains until demo pass-set>0).
2. Portfolio rule (HB4) must produce an investable plan for the confirmed set: cluster weights from one of the four prereg schemes, heat accepted by the ruin budget at LIVE cap 1%, not_liveable=false.
3. Demo (REAL broker demo quotes): >=24h or >=50 signals sustained, reconciliation exit 0 daily, journal chain verified, kill-switch untested-in-prod status replaced by at least one clean drill (GB8 device fire-drill).
4. Owner words CONNECT LIVE + TINY-SIZE-ACK (0.10% forward rung per prereg) — live-readiness package (8 docs) executes as built; R53 stays BUILD-ONLY until these words exist.
5. Continuous: kill-switch armed (3 pre-declared triggers), daily reconcile, hourly gate-actions (R50), weekly scrubbed Telegram reports.
Kill conditions (any -> flatten + halt + owner notification): FWD cell DD>15% at n>=30; shadow DD>=15%; MANUAL KILL file; reconcile mismatch.

## Dashboard v2.1 sections (regenerable; current build committed)

v36k cycle panel (HB1-HB5 verbatim states) | candidate accrual + ESTIMATE ETAs | gate calendar (R50) | risk gauges (HB3 pools) | portfolio LOCKED panel (HB4) | shadow P&L SVG (MOCK_SANDBOX_VALIDATION labeled) | rehearsal panel (HB5) | rubric bar | audit-trail tail (HB7) | owner-words panel | honesty footer.

## Pending (honest)

- Device-side regeneration after GB8 rebuild deploy (dashboard shows live counters then; today's build reads the committed mirror).
- Playbook v6 refresh is HB9's deliverable (v5 remains the ops tree of record for this cycle).

# DECISION BRIEF 4/5 — WHEN TO ACCEPT HONEST ZERO (owner: Dani-Devlop)

Question: at day-30 (2027-01-11, 23 days out) — or earlier — when is ACCEPT_HONEST_ZERO the right
owner word, and what does acceptance actually do?

## The day-30 ladder (4 rungs, carried verbatim discipline: FA8/783d81d/v36k/v36m)
- RUNG 1 (default): CONTINUE — forward accrual continues if any gate event is still pending or any
  track is still within its pre-declared window. Nothing is accepted; nothing is promoted.
- RUNG 2: ACCEPT-HONEST-ZERO-PARTIAL — accept specific surfaces (e.g., regime-gated variants,
  microstructure-signal research) while counted tracks keep accruing.
- RUNG 3: ACCEPT-HONEST-ZERO-FULL — accept the campaign outcome: pass-set=0 was the honest result.
- RUNG 4: WRAP — preserve artifacts, close the campaign, final report; repo remains as the
  evidence base.

## Acceptance criteria (operationalized; carried from v36m IB9)
Accept FULL honest zero when ALL of:
1. Forward confirm failed or is structurally impossible (device unavailable past day-30 without an
   owner deploy decision);
2. Mining surfaces exhausted or STOPPED (4 zero cycles + 2 honestly-gated survivors that failed
   their own gates = 1,088 variants total, N disclosed every time);
3. Every failure mode is documented verbatim (costs: taker signal net-of-cost -9.94/-10.00bps;
   regime gating: state-gated slices cannot sustain G1 both-symbols; forward: device silence >48h);
4. pass-set=0 and fwd_demo=0 (no promotion ever occurred — R25 held throughout).

## What acceptance does
- STOPS accrual targets (no more waiting for n>=200/occ 200-confirmations that cannot arrive).
- PRESERVES every artifact, counter, prereg, and the audit chain (they are the product: an honest,
  fully-traceable negative result with a proven pipeline).
- Does NOT delete the forward registry; does NOT alter counters (EXACT 8,125,655 historical /
  fwd_demo=0 / never_summed stays the permanent record).
- Does NOT preclude a later restart: a restart = NEW prereg + NEW forward_start (lesson-26).

## What acceptance must NOT be
- Not a stealth bar movement (the ladder is not "relax the gates until something passes").
- Not a shutdown of the safety rails: rc=7 LOCKED and no-orders (R1) stay enforced through wrap.

## Fork behavior
If no owner word arrives by 2027-01-11, the default is RUNG 1 (continue) for counted tracks with
pending windows and STOP for research surfaces — i.e., the system keeps its locks and does nothing
irreversible. Acceptance is always an explicit owner word.

## Trace
docs/bridge/v38_checkpoints (v36m IB9 ladder), inbox/state.json, 3K IA12 checkpoint, 3K IA13 forks.

## 2W update (2026-12-20)

- Honest zeros this cycle: LB2 regime atlas v4 0/24 BH (finer slice of an already-strict
  gate — sample-size consequence, disclosed); LC portfolio refuse re-affirmed at 10k MC
  (insufficient evidence, not negative evidence). Both are results, not discipline
  failures — acceptance options unchanged and live at day-30 (2027-01-11).

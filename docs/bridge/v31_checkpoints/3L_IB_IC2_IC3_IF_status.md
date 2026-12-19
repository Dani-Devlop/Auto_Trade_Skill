# PHASE 3L (v31) — 3L_IB/IC2/IC3 SUSTAINED-SHADOW STATUS + 3L_IF CONTINGENCY + FORKS

Generated: 2026-12-19 (UTC). Honest status only — nothing fabricated; device-gated items
labeled PENDING_ROTATE with their unlock conditions.

## IB1-IB3 SUSTAINED DEVICE SHADOW (R52/R56) — PENDING_ROTATE
- Requirement: device shadow child runs sustained (>=24h wall OR >=100 signals, whichever
  first) on REAL broker demo quotes; commits shadow P&L + sha256-chain journal + fill stats
  hourly; rc=7 LOCKED (no real orders). Production proof.
- Status: shadow child config spec committed (3L_IA0_rotate_runbook.md IA2 section);
  sandbox shadow proof carried (72 signals / 31 fills era artifacts under data/forward/shadow/);
  device launch UNTESTED-on-device — PENDING_ROTATE. IB2 (P&L verification) and IB3 (fill
  stats) have NOTHING to verify yet — no device shadow data exists post-rotate; reported as
  N/A-now, not fabricated.
- Sandbox relay note: sandbox processes do not survive session recycling; the device child is
  the sustained run by design (R52 requires REAL broker quotes — sandbox cannot substitute).

## IC2 AUTO-DOSSIER — armed, not fired (R50/R25)
- Dossiers prebuilt: DOSSIER_track_h34_v45.md (H34-001 PROPOSE-on-CONFIRM) and
  DOSSIER_track_t_v45.md (T-001) verified present (production check #dossier).
- No CONFIRM event (no live n>=30 cross) => no dossier delivered this cycle. On H34 CONFIRM:
  auto-deliver dossier + PROPOSE promotion (TG+chat) + owner brief (what CONNECT MT5 does,
  risks, runbook); DO NOT promote; await owner CONNECT MT5.

## IC3 PRE-STAGED A-REJECT — armed (R50)
- Mechanism verified: scripts/v44_gate_actions.py ACTION A_REJECT creates the state-side
  switch <FWD>/retirements.json ONLY when the live pre-declared predicate crosses (first
  n>=30 checkpoint with DD@rung > 15%, v39.1); executor FA3 excludes retired cells and
  freezes their counters. The monitor NEVER pre-applies (this cycle's gate report is
  distances-only; A-017853 dist=19, PRESTAGED-REJECT armed marker set).
- IE4 reinforcement (evidence only, not the verdict): A-017853 stress ladder tail×3 maxDD
  40.8% >> 15% kill line at 1% sizing.

## IF1 — DAY-30 CONTINGENCY (2027-01-11, 23 days out) — ladder carried verbatim
- RUNG1 (default): continue counted tracks; research stopped if zero confirms; honest zero
  documented per track with verbatim distances.
- RUNG2: ACCEPT_HONEST_ZERO owner word => archive with counters frozen, no retroactive
  recounts.
- RUNG3: RELAX WR40 / RELAX RR15 / PROMOTE RELAXED — owner-only; R10/R25 defaults stand.
- RUNG4: RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS => new pre-reg cycle (R13/R46).
- ETA note: gate dates are device-active-day ETAs; each dark day slips them day-for-day. If
  the device resumes 2026-12-20, A ~12-29/30, H34 ~12-28/30, F ~01-03/06, K ~01-06/12.

## IF2 — DECISION FORKS (no decision beyond ruin default; R25/R10/R49/R11/R53/R58 honored)
1. ROTATE/redeploy (owner dashboard) — highest leverage (+6.0 rubric => 83.0 in band; resume
   accrual for 55 counted cells incl. Z2/W47).
2. Track Z/W scale: keep 49 new UNBOUND cells accruing (default) vs owner RAISE FORWARD N /
   AUTHORIZE NEW HYPOTHESIS to stage more — agent default: keep, no new staging this cycle.
3. Mining continuation: default STOP until next explicit owner word (v38 fork rule; this
   cycle ran on the explicit 3L DEEP RESEARCH word — one-shot authorization, not standing).
4. A-017853: pre-staged REJECT stands (owner can override only with an explicit word).
5. Day-30: RUNG1 default unless owner words otherwise.
6. Portfolio: LOCKED (R53/R58) until FULL device ledgers + pass-set>0 + CONNECT MT5.
7. Agent does NOT decide: CONNECT MT5 / CONNECT LIVE / AUTONOMOUS / PROMOTE / RELAX / ACCEPT
   / STOP — owner words only.

# v47.1 UC — DEMO ACTIVATION (LOCKED, R109) — UC1..UC6

## UC1 ACTIVATION PACKAGE — complete + LOCKED + manifest
Components (all present, canonical): OrderGate (v28_demo_ops, rc=7 LOCK while pass_set=0) ->
runbook risk checks (symbol/headroom) -> MT5BridgeV1 (PAPER backend: spread-shock / stale-quote /
daily-cap / consec-loss guards, idempotent ledger, heartbeat, graceful shutdown) -> hash-chained
journal (KillSwitchHarness) + halt-and-flatten. v47.1 hardening additions (pure-logic, tests
green, device-deployable): `scripts/v471_order_hardening.py` (idempotency + retry/backoff +
partial fills + reject policy) and `scripts/v471_sizing.py` (risk-per-trade, lots-from-risk,
heat cap, vol targeting) — wired into the ORDER MODULE at the AUTONOMOUS DEMO deploy, not before.
Manifest: see `data/battery/v471_uc_manifest.json`.

## UC2 ORDER MODULE HARDENING — done + tests (12)
Idempotent client order ids (duplicate replay returns recorded outcome; conflicting outcome =>
DuplicateOrderError refuse); transient retry with capped exponential backoff (0.5s base, x2,
8s cap, max 3 retries); FATAL codes never retried; partial-fill accumulator (complete at
cumulative >= requested, overfill clamped, negative refused); reject policy (requote budget 1,
transients route to retry, unknown => conservative drop). tests/test_v471_order_hardening.py 12 PASS.

## UC3 POSITION SIZING — done + tests (11) + LOCKED
Fixed-fractional risk 0.25% per trade (campaign convention); risk_frac refused > 2% (R10);
lots-from-risk bounded [0.01, 100]; heat cap 1.0% open-risk accounting (refuse over cap);
vol-target multiplier clamped [0.5, 1.5]. LOCKED constants; no bar movement.

## UC4 MOCK REHEARSAL — re-proven DEVICE-SIDE this cycle (rc=0, all mock)
- v41_ca5 5/5 PASS (gate LOCKED rc=7; bridge zero orders under lock; paper mechanics; journal+halt).
- v36k kill-switch halt path: invariants all true; forward_counters_touched=false.
- rc=7 adversarial re-proof on v45_reconcile: FATAL refusal verbatim.
Device evidence: v41_ca5_demo_rehearsal.json (5/5 PASS) + v36k summary invariants.

## UC5 DEMO RUNBOOK (what AUTONOMOUS DEMO does)
1. OWNER WORD `AUTONOMOUS DEMO` (gated: rung0 PASS + first-confirm + pass_set>0 — pass_set>0 is
   ITSELF gated by pass-set=0 today; the word AUTHORIZES the pass-set flip AFTER those legs).
2. Deploy diff: order module hardening + sizing wired; pass_set 0->1 in .env (owner-visible);
   executor restart (supervisor child); bind constants set; counters unchanged.
3. Behavior: demo ORDERS only (MT5 demo account 10013976002@MetaQuotes-Demo); per-trade risk
   0.25%; heat cap 1%; daily cap; consec-loss pause; kill-switch 15% DD halt+flatten armed.
4. Monitoring: v34_alerts + gate_actions + reconcile every 6h + TG on anomalies (R94 scrubbed).
5. Kill: owner word STOP CAMPAIGN => supervisor children stopped; flatten via ORDER_CLOSE only.
6. Reconcile: broker balance vs journal vs counters daily; mismatch => TG + halt (fail-closed).
7. Rollback: revert pass_set to 0 (one line); executor restart; counters/journal preserved;
   retirements stick (R107).

## UC6 OWNER BRIEF (decision support — await word)
DECISION REQUESTED (not executed): AUTONOMOUS DEMO.
- Pre-conditions: rung0 PASS (sustain 24h MET this cycle), first-confirm (NO counted cell
  CONFIRM yet — NOT MET), pass-set>0 (NO — flips only on owner word), trust-ladder rung1 word
  (NOT GIVEN). => AUTONOMOUS DEMO is NOT yet available; the blocking leg is FIRST-CONFIRM
  (nearest: H34-001/K-002 n=8 dist=22; A-017853 crosses n>=30 first and REJECTS).
- What you get on word: LOCKED package above + runbook + TG-visible demo orders (rc=7 lifts
  only for the demo path), counters/journal separation preserved, kill-switch armed.
- Risks: demo fills model live mechanics but NOT real liquidity/slippage; negative shadow
  expectancy today (PF 0.8344) means demo trades are EXPECTED to lose small money in the demo
  account — that is evidence, not failure; no real funds at risk in DEMO.
- Alternatives: KEEP accruing (default), RELAX WR40/RELAX RR15 (explicit bar changes — refused
  without your word), ACCEPT_HONEST_ZERO at day-30.

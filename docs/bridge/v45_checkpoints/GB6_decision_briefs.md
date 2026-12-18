# v45.1 GB6 — OWNER DECISION BRIEFS

Companion to the dashboard v2 and playbook v5. Scrubbed; verbatim owner words;
no fabrication. PASS SET=0; no orders ever placed (R1).

## BRIEF 1 — CONNECT MT5 (what the owner word would actually do)

**Preconditions (all hard):** pass-set>0 (currently 0 — the word is INERT
until a promotion event creates a pass set); kill-switch state clean;
reconcile OK; rebuild deployed and verified (GB8).

**What happens, step by step** (RB-2, docs/live_readiness/08_owner_runbooks.md):
1. The MT5 demo terminal comes up under Wine (supervised; bridge DATA-ONLY
   today — data + spread snapshots only).
2. The demo-order switch (v44 FA6 contract T1-T7) is LOCKED rc=7: it opens
   ONLY after the owner word is repeated in a message (a single mention is
   acknowledged, not acted on — the v44 activation contract).
3. Demo orders run at the 0.25% demo rung (GB2 sizing plan); limits: 3
   concurrent symbols, 7 entries/day, loss-pause 3, kill DD 15%; portfolio
   heat per GB4 (computed at activation; currently NOT LIVEABLE on thin
   evidence — the gate refuses until more evidence exists).
4. The shadow engine keeps running independently (R52) — demo execution and
   shadow are separate namespaces; forward_demo_trades counts demo orders;
   shadow journal stays simulated-only.

**Risks (verbatim, no minimization):** demo fills differ from simulation
(spread/latency/swap); the 8.1M-replay honest zero means NO validated edge
exists yet — a pass-set>0 event is REQUIRED before this brief becomes
actionable; Wine/MT5 fragility on the legacy container is mitigated only by
the rebuild deploy.

## BRIEF 2 — A-track fork (auto-REJECT window ~2026-12-29)

- Pre-declared (v39.1, verbatim, in writing before any n>=30 event): at the
  first n>=30 checkpoint, DD@rung > 15% -> auto-REJECT. A-017853 already shows
  DD 28.25% at n=11 (committed cells snapshot) — the reject is the expected
  live crossing.
- Mechanics: v44 gate-actions writes ONLY the state-side retirements.json
  switch (R50: fires on live cross, never pre-applied); executor excludes the
  cell next cycle; counters FROZEN (never rewritten); composition line
  reflects exclusion; Telegram report verbatim.
- Owner forks: RETIRE A (manual, immediate) | KEEP (default until n=30) |
  REGIME-GATE A (requires AUTHORIZE NEW HYPOTHESIS + NEW prereg — not a
  relaxation).

## BRIEF 3 — H34 confirm fork (~2026-12-30)

- Pre-staged CONFIRM bundle (v38 AD5/AD8 computable + v44 FA4): P1 SPRT legs
  not REJECT + DD gate + PF gate + ruin proxy (median DD < 15, P(DD>=15)<1%)
  at n>=30. H34 forward n=2 as of the committed snapshot — the window is a
  cadence ESTIMATE, not a promise.
- On live cross: full dossier auto-fill (GB5 skeleton) + PROPOSE (R25 —
  proposal only) + Telegram. Owner words afterward: CONNECT MT5 (gated by
  pass-set>0) or nothing.
- On fail: honest-fail recorded verbatim; accrual continues.

## BRIEF 4 — Day-30 contingency (2027-01-11, v44 FA8 carried)

- If NO counted cell has crossed n=30 by day-30: the honest-zero posture
  stands (honest zero allowed; documented verbatim). Menu (owner decision,
  no default beyond ruin-default): CONTINUE ACCRUAL (default) | RAISE FORWARD
  N | ACCEPT_HONEST_ZERO (close campaign honestly) | AUTHORIZE NEW HYPOTHESIS
  (new prereg required; no on-device fitting).
- G drought remains UNDERPOWERED (verdict ETA ~2028-01 at current cadence);
  keep-theta relaxation = BAR LOWERING — refused by rule (R10).

## BRIEF 5 — Portfolio readiness (GB4)

- The portfolio gate is ALREADY REFUSING: with only thin committed ledgers,
  portfolio_v45.json computes not_liveable=True (p_ruin 0.813 at the 3% heat;
  halving path exhausted). This is correct behavior — no demo/live portfolio
  can be sized on insufficient evidence. It becomes liveable only when the
  full device per-trade ledgers + confirmed tracks exist.

## What the owner needs to do now (single action)

Deploy the rebuild (GB8 runbook — RB-1). Everything else is already
authorized and running on schedule; the device apply is the only pending
step, and GitHub-at-boot means the deploy also applies all v45.1 code at once.

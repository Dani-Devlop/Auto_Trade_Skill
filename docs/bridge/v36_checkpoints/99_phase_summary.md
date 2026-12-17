# v36 (PHASE 3A) CYCLE-1 PHASE SUMMARY — ENQUEUE + DEEPEN + ACCELERATE

- Phase: v36 (3A), supersedes v35.1. Owner words effective: ENQUEUE TRACK L2; KEEP BAR;
  KEEP F AS RESEARCH; DEEPEN SCIENCE; ACCELERATE TO n>=30; MONITOR SEQUENTIAL;
  PREPARE FIRST PROMOTION. STOP after cycle-1; await owner words (delivered).
- Device: HEALTHY throughout. 4 bounded refreshes (all marker-verified, exact-PID R19,
  no survivors, no respawn, /root preserved R2, prev trees kept):
  refresh-1 21:35:06Z (L2 patch-1 UNBOUND, tarball sha 54200c13...), refresh-2 21:37:20Z
  (L2 bind), refresh-3 21:52:14Z (M/N patch-1 UNBOUND), refresh-4 21:53:57Z (M/N bind).
- HEAD at phase start: 7561b05. Cycle-1 pushes: afeb108, b01b096, d05f2ab, c680519,
  1b82202, c8025bd, 1789c75 (this commit = 99 summary).

## AC1 — ENQUEUE TRACK L2 (owner word ENQUEUE TRACK L2) — DONE

- Executor cell TRACKL2-001-HTF-XAUUSD per trackL2_htfalign_v35.md (frozen): registry
  entry V10-017853 copied verbatim, ONLY id changed; overlay = h1 EMA50 slope sign==+1
  at entry (long side), entry-side only (R15), missing H1 = dropped (conservative).
- Lesson-26 mechanical bind: first post-patch cycle observed verbatim at
  2026-12-17T21:35:08Z ("51 scenarios ... l2_bound=UNBOUND") -> bound to that ts.
- Verified: 53 scenarios final (A3/B14/E5/F5/G2/K2/H34 1/L2 1/M 1/N 1/C 18); L2 accrues
  from bind (0 trades yet — no qualifying signal since bind; base cell rate ~1.8/day).
- Supporting: tg daily L2 line; alerts membership + sigma 3.0; z7 TRACKL2- prefix;
  P1 membership; dashboard table; integrity v36 checks.

## AC2 — DEEPEN MINING (owner word DEEPEN SCIENCE) — DONE, 2 SURVIVORS ENQUEUED

- Family N=10 DECLARED+FROZEN before eval (v36_ac2_mine.py; 4 regime-conditional,
  2 session, 2 alt-data, 2 meta-label). Multi-TF class declared EXHAUSTED verbatim
  (AB2 tried all 24 counted bases; sole survivor L2 enqueued AC1).
- Frozen gate = AB2 d806332 gate + BH-FDR (alpha .05, within family) + pre-declared
  keep-mask permutation shuffle (seed 1234).
- SURVIVORS (2 = owner target "2-3 new genuine-edge candidates"):
  M3 -> Track M: V10-002209 + entry ADX<20 (filt OOS PF 3.0388 n=52 vs base 2.3553
  n=63; p_t 0.001823; BH-reject TRUE).
  M7 -> Track N: V10-024378 + CGATE (engine COT z gate; gated OOS PF 5.3889 n=110 vs
  base 4.4593 n=301; p_t 0.0; BH-reject TRUE).
- Honest negatives verbatim: M1 p_t .0522 near-miss; M2 PF 2.396<1.2x base; M4 PF
  4.390<1.2x base; M5/M6 session filters are no-ops on these bases (registry masks
  already restrict entries — kept n == base n); M8 FGATE kept 0 (XAGUSD funding P90
  never triggers); M9 PF 4.650<1.2x; M10 n=24<50.
- NEW pre-regs R13: trackM_range_xau_v36.md (TRACKM-001-RNG2-XAUUSD),
  trackN_cot_xag_v36.md (TRACKN-001-COT-XAGUSD).
- ENQUEUE (owner conditional "enqueue if gate pass" — read as the explicit grant in the
  v36 message; enqueue = PAPER accrual only, pass-set=0, NO promotion R25):
  lesson-26 bind first post-patch cycle observed verbatim 2026-12-17T21:52:16Z
  ("53 scenarios ... m_bound=UNBOUND, n_bound=UNBOUND") -> both bound to that ts.

## AC3 — DEEPEN ATTRIBUTION — DONE (descriptive)

- Kept-vs-dropped: L2 keeps 147/187 (kept PF 1.939 vs DROPPED PF 0.275 — the overlay
  drops systematically worse trades; real information). M keeps 52/63 (3.039 vs 0.637).
  N keeps 110/301 (5.389 vs 4.062 — COT gate trims a strong base).
- Regime/session breakdowns + robust flags: L2 ROBUST (positive in 3/3 ADX classes,
  max share 53.1%; NOTE kept set is session-constant s2 by the base kill_ny mask —
  f2_session feature-importance weight is a degenerate-variance artifact, excluded from
  interpretation, disclosed). M and N are REGIME-DEPENDENT BY CONSTRUCTION (M keeps only
  ADX<20; N keeps only trend class per base regime mask) — flagged verbatim, that IS the
  registered hypothesis; N's COT z separation clean (kept mean +0.70 vs dropped -1.13).
- Artifact: data/battery/v36_ac3_attribution.json. No gates, no promotion.

## AC4/AC7 — TRACK B POOL n>=30 GATE-FIRE (owner words ACCELERATE TO n>=30, N>=30 AUTO-FIRE) — DONE, HONEST-FAIL

- B pool crossed n=30 (34 trades). Device auditor rebuilt the B pool FORWARD trades
  engine-exact (per-cell n 6/16/0/0/8/0/0/0/0/3/0/0/0/1 = 34 = deployed counters
  exactly; per-cell WR/expR cross-checked against metrics_and_save).
- Disclosed: current live recompute shows 022208 wr .1875/expR -.4718 vs the stale
  v35.1 fetch .25/-.4275 — backfilled bars changed open-trade exits; window recompute
  is idempotent-by-design.
- Gate pack frozen before eval; verdicts verbatim:
  G1 FORWARD FULL B6 BAR: FAIL (WR .2353 vs .55; PF .4441 vs 1.5; expR -.3948R; DD at
  rungs 1.80/2.87/4.46% — all <=15). 9 of 14 B cells have 0 forward trades.
  G2 RUIN MC (20k paths, day-block bootstrap, REAL forward tail, horizon 200 trades,
  seed 20261218): FAIL at all rungs (P(DD>=15%) = .025% PASS but P(eq<=90%) = 14.34%
  FAIL — negative-drift decay, not tail-ruin).
  G3 battery-side stress P1-P5: PASS (pool base OOS n=521 PF 1.6236 expR +.3738 DD 3.78%).
  G4 CSCV PBO = 0.9225 > 0.5 => R14 rider (n>=300 forward + deflated SR REQUIRED for
  any future promotion); 8 cells excluded <20 OOS rows, disclosed.
- VERDICT: B pool NOT CONFIRM-CANDIDATE at n=34. HONEST-FAIL recorded verbatim.
  KEEPS ACCRUING (AC7 else-branch). No bar lowering (R24). Per-cell P1 unchanged
  (all B cells n<30 HOLD). Pool SPRT recorded DESCRIPTIVE-ONLY (not pre-registered).

## AC5 — SEQUENTIAL MONITOR (daily) — DONE

- P1 SPRT regen: 37 counted cells (incl L2/M/N) ALL HOLD — no CONFIRM, no REJECT, no
  DD breach. Closest to WR-confirm: V10-024378 (base E cell) n=5 dist 3.19.
  Bounds +3.4657/-1.5841. Report: data/forward/reports/v32_p1_sequential_status.json.

## AC6 — CONTINUE ACCRUAL + INTEGRITY — DONE

- Bounded fetch sha 53cff208... (44 files, sha-verified). INTEGRITY v36 46/46 PASS.
  Counters: fwd_paper 0, research 51 (C never counts), E5 F2 G0 K0 H34-0 L2-0 M-0 N-0;
  demo 0; historical 8,125,655 CONSTANT never summed; backfill active; all binds set.
- Dashboard regen 20.2KB incl L2/M/N tables. z7 readiness regen (0 ready cells;
  pre-existing A-cells quirk disclosed).
- NOTE: executor child restarts bounded; collector/executor/alerts/tg daily alive.

## AC8 — DOSSIER PIPELINE — 0 READY (correct)

- No CONFIRM-CANDIDATE exists (B pool honest-fail AC4; per-cell P1 all HOLD) => 0
  dossiers. Pipeline ready-state verified; will auto-build on the first CONFIRM.

## AC9 — F FORK — DEFAULT STANDS

- Owner word RETIRE F absent => Track F stays KEEP-AS-RESEARCH (F n=2 bars 5910+;
  WIDE VARIANCE disclosed; R22 owner fork unchanged).

## AC10 — REBUILD — NOT TRIGGERED

- Owner word REBUILD NOW absent => no rebuild; source stays GitHub; /root preserved.

## AC11 — DECISION SUPPORT

- No counted track is REJECTed; ruin/PBO block nothing accruing (R14 rider applies to
  future promotion of high-PBO sets). No forced decision. Standing options menu below.

## OWNER OPTIONS (await words; nothing auto-runs)

CONNECT MT5 (needs pass-set>0 + dossier) / AUTONOMOUS DEMO / CONNECT LIVE /
AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR /
ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW / RAISE FORWARD N / RETIRE F /
REBUILD NOW / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS.

## PASS SET / GUARDS

- PASS SET=0. No orders. Demo 0. Kill-switch armed. Historical 8,125,655 never summed
  with forward. No bar lowering. No fabricated metrics. STOP after cycle-1 — awaiting
  owner words.

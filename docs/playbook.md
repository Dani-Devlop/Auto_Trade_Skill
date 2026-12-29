# ATS RESEARCH PLAYBOOK — validated lessons, honest zero, viable set, risk plan
(v32.1 P6 deliverable; owner-readable; every number traces to a committed artifact; playbook v21 — v58 addendum section 29)

## 1. What this project is

A discipline engine for finding REAL, forward-confirmed trading edges. 42 books/papers
distilled (16,000+ entries). 8,125,655 historical replay trades tested → **honest zero**:
not one strategy passed the full promotion bar (WR≥55%, PF≥1.5, DD≤15%, costs included).
That zero is the project's most valuable asset: it is why every forward number below is
trustworthy. Historical replays are NEVER summed with forward counters.

## 2. The validated lessons (the actual alpha of this repo)

1. **Costs dominate m5/m15 crypto longs.** 24 high-cadence pre-registered trials (v32.1
   Track J): cadence 88-105/day but PF 0.35-0.53 after real taker+slip+funding. An edge
   must clear ~10bps RT on alts before it exists.
2. **Exit-side fixes destroy drawdown-riding edges.** be1r_t family: true BE-stop bounds
   worst trade to -1.1..-1.6R but flips expR negative in 3/4 cells (D1, 24 legs, 0 pass).
   Tail risk is handled by SIZING, never by editing exits (R15).
3. **Drawdown-riding edges have monstrous real tails.** p5 -6.32R, worst -16.60R measured.
   At the 0.10% rung one worst trade = 1.66% equity — the 1% daily halt is DESIGNED to trip.
   Journal reports it; nothing suppresses it (C4).
4. **Meta-labeling works here** (v32.1 Track G, the one gate-pass this cycle): a 5-feature
   logistic P(profit) filter (regime/session/vol-ratio/HTF-trend/RSI) turned base PF 1.41
   into filtered PF 2.24 (n=976 OOS) with clean shuffle-attribution. Feature simplicity +
   train-only threshold selection + purged boundary is what made it hold.
5. **Rule-based regime overlays add nothing to already-gated cells** (Track H honest
   negative, 8/8 materiality fails): if a cell already carries regime/session masks, a
   threshold overlay is redundant. Discriminative models ≠ thresholds.
6. **Funding filters need data that actually binds** (Track I honest negative): the fixed
   1e-4 crowded-long bound never triggered on 2024-26 funding series. Filters must be
   calibrated to the series they filter.
7. **Sequential tests are honest accelerators** (P1): two-leg SPRT (WR 0.50→0.55; expR
   0→+0.10R, α=0.025/leg) lets us CONFIRM or REJECT in weeks instead of waiting for n=200,
   with familywise α≤0.05 and the effect bar untouched.
8. **Mechanical binds beat labels.** Every track's "own forward_start" is a timestamp
   observed verbatim in the executor log, committed before counting (lesson 26, applied
   E/F/G). Nothing is retroactive.
9. **Interpreter drift is an ops risk, not a science risk.** The 2026-12-17 VNC-restore
   PATH divergence (python3 → 3.7.10 no numpy) crash-looped the executor 12+ cycles.
   Fixed structurally: PY hard-coded in pipeline_loop, PATH pinned in boot_restore,
   selfcheck asserts interpreter+numpy every 15 min (O1).
10. **Shuffle-attribution is the cheapest lie-detector.** Every survivor claim in this
    repo carries a seed-1234 shuffle leg; the G filter's edge vanished under shuffle the
    way a real edge should not.

## 3. The viable candidate set (forward, today)

| Track | Cells | Status | Bound | First n | Notes |
| --- | --- | --- | --- | --- | --- |
| A | 3 | accruing | 2026-12-12 | 11 (017853) | DD flag 28.25% VARIANCE zone |
| B | 14 | accruing | 2026-12-12 | 19 | leader 022208 n=8 |
| E | 5 | accruing | 2026-12-16 | 5 (024378) | fastest: proj n200 ≈ 25d at observed rate |
| F | 5 | accruing | 2026-12-17 | **1 (005)** | first forward trade 2026-12-17; cadence watch |
| G | 2 | **ENQUEUED v32.1** | 2026-12-17T13:13:52Z | 0 | meta-filter live, n<30 floor |
| C | 18 | research | — | 104 | **NEVER counts** |

## 4. Risk plan (owner-readable)

- Every forward trade is PAPER (rc=7; pass-set=0; demo locked; kill-switch armed design).
- Promotion requires: P1 CONFIRM (both SPRT legs) → FULL B6 bar re-measured at stop →
  C3 PBO-aware gate (strict bar while PBO>0.5: n≥300 + PSR + sub-periods + stress) →
  ruin gate (P(DD≥15%) at rung) → dossier (P3) → owner words CONNECT MT5.
- Sizing: 0.10% rung default; ladder up ONLY with H2 ruin-gate pass at that rung.
- Portfolio: 1/3 risk budget per cell cap until ≥3 validated edges (H6 corr-adjusted).
- Accept-honest-zero is a live option at any gate evaluation (R17) — the zero is a result,
  not a failure of discipline.

## 5. How to read the machine

`docs/dashboard/index.html` — one page: per-track accrual, P1 boundaries + ETA, ruin
gauge, health, integrity. Regenerated each fetch. `data/forward/reports/` holds the raw
monitor artifacts. Every checkpoint in `docs/bridge/v32_checkpoints/` links evidence.

---

## 6. PHASE 2W (v32.1) addendum — 2026-12-20 (cycle-1)

- **Device**: dark 45.5h+ (last artifact 2026-12-18T10:42Z). ROTATE/REBUILD = OWNER
  dashboard action, pending. All device-side items OWNER-PENDING, never faked.
- **New enqueued**: Track AG — 3 cells (spec sha16 9b38e6680cbc206b) from the 2W LB1
  meta-label + triple-barrier study (N=18 mechanical; gates verbatim; BH alpha 0.05;
  deterministic re-run parity EXACT). UNBOUND (lesson-26) — accrues only after device
  deploy + bind observation. Forward keep-rule = features+model only (TB labels
  train-only => forward-computable). Composition 147.
- **LB2-LB6**: verified at HEAD, no inflation. LB2 regime atlas v4 = honest zero
  (0/24 BH) — new regime variant classes need AUTHORIZE NEW HYPOTHESIS. LB3 micro
  Track X stands. LB4 parallel 1.4x @2-core (8-core device-run pending). LB5 memmap
  delivered. LB6 pytest 463/0.
- **Portfolio**: HONEST REFUSE re-affirmed at 10,000-rep MC (p_ruin 0.9096 at cap;
  ladder all above the 0.01 rule). Unlock = FULL device ledgers + 20-overlap-day
  accrual + pass-set>0. Sizing stays a document (R53).
- **Gate watch**: NO GATE FIRED (0 cells at live n>=30). Distances: A-017853 n=11
  dist=19 (auto-REJECT armed, fires ONLY at live cross), H34-001 dist=28 (dossier
  ready PROPOSE-on-CONFIRM), F dist=28, K dist=29, E-024378 n=5 dist=25. ETAs slip
  day-for-day while the device is dark.
- **Rubric**: 77.0 unchanged (see LD7 recompute this cycle; single blocker = owner
  ROTATE/redeploy -> infra 0.40->1.00 => 83.0 in band).
- **STOP**: after cycle-1 the campaign stops; awaiting owner words.

---

## 7. PHASE 3L (v33) cycle-1 addendum — 2026-12-20

- **Device**: dark ~46.6h (last data 2026-12-18T10:42:25Z; HEAD==origin 0/0).
  REBUILD = OWNER dashboard action (deploy/Dockerfile via Railway, KEEP /root);
  runbook armed. Sustained REAL-DEMO shadow stays PENDING_DEVICE (R52 — sandbox
  does not substitute; nothing counted).
- **New enqueued**: Track Y — 59 cells (spec sha16 05f4f1fb60e88936) from the
  3L_IB1 MASSIVE MINING run (owner word 500+): prereg 5b2115b33df399f1 committed
  BEFORE the run; N=612 = 51 NEW families (RA..SZ minus SE; zero-collision vs 61
  prior tags) x 2 ks x 6 SAME metals registry bases; gates verbatim frozen; BH
  alpha 0.05 across ALL 612; seed 1234. Metals carry NO volume => no volume
  predicate in the grid. Diversity: 35 families / 7 classes, max 3 cells per
  family. Composition 147 -> 206; registry 131 -> 190; pytest 468/0.
- **Regime (IC)**: h1 regimes on metals are TRANSIENT (median dwell 4 bars; 0
  long-lived states); vol-break precedes transitions with 2.6-6.0x lift (committed
  transition model, descriptive). NEW cross-TF vol-confluence class (36 variants,
  prereg'd): 1 BH survivor — RESEARCH-ONLY because the GMM/HMM model params are
  not committed (R45) => 0 regime-aware cells enqueued (honest). Path to staging =
  AUTHORIZE NEW HYPOTHESIS + model commit + parity.
- **Microstructure (ID)**: 4 NEW funding/liquidity families on 24 crypto bases,
  N=192 => 0 BH survivors (honest zero). Taker imbalance profile (research-only):
  hourly autocorr ~0 — no exploitable 1h persistence. OBI depth + true funding
  term-structure remain NOT computable (disclosed).
- **Portfolio (IE)**: HONEST REFUSE STANDS (10k MC p_ruin 0.9096 > 0.01 frozen
  rule; rho 0.0, 5 singletons, 152 thin trades). Unlock conditions unchanged.
- **Risk (IF)**: VaR95/99 + CVaR95/99 + stress trio + Sharpe/Sortino/Calmar
  re-verified; universe exp_R -0.0334 net-negative (interpretation guard). IF5
  risk-budget allocation: 7/15 ledgers usable, weights DESCRIPTIVE-ONLY (R53
  build-only; live sizing REFUSED by the ruin gate).
- **Observability**: dashboard v3.4 (3L cycle-1 addendum, committed-JSONs-only);
  playbook v12 (this section); production check 31/31 sandbox PASS; MOCK
  rehearsal 5/5 (rc=7 zero orders); rubric 77.0 UNCHANGED (R54 — single blocker
  OWNER ROTATE => 83.0 in band).
- **Gate watch**: NO GATE FIRED (0 cells at live n>=30); 16 cells watched;
  distances re-run; A auto-REJECT armed (fires ONLY at the live n>=30
  checkpoint); day-for-day ETA slip while dark. Day-30 = 2027-01-11 ladder held.
- **STOP**: after cycle-1 the campaign stops; awaiting owner words.

## 8. PHASE 3M (v38) cycle-1 addendum — 2026-12-20

Comprehensive full-stack cycle (owner words: DEPLOY REBUILD owner-pending / KEEP BAR /
CONTINUE ACCRUAL / DEVICE SHADOW SUSTAINED / MASSIVE MINING 500+ / DEEP REGIME /
MICROSTRUCTURE / PORTFOLIO / RISK / PRODUCTION-READY / RUBRIC PUSH 80-85 / FIRST-CONFIRM
DELIVERY). Checkpoints: docs/bridge/v38_checkpoints/3M_cycle1/ (path collision with
legacy PHASE 3J artifacts disclosed — cycle writes ONLY the 3M_cycle1/ subdir).

- **Device (MA)**: dark 48.19h at cycle start (last data 2026-12-18T10:42Z); REBUILD
  owner-pending (Railway dashboard deploy is owner-side; verify via pusher report only,
  R51 — never faked). SANDBOX shadow soak EXTENDED: 120 signals (R52 >=100-signals
  threshold crossed IN THE SANDBOX ARM ONLY) => 32 fills, skips 88 all risk-manager
  attributable, equity 3000 -> 2962.88, DD 1.44%, kill-switch armed/not triggered,
  WR 34.38 / PF 0.77 / sum_r -4.93 (negative expectancy EXPECTED — synthetic signals
  validate the ENGINE not edge); journal 272 lines chain verified; tamper-FAIL re-proven
  both ways; rc=7 structural lock re-proven LIVE (exit 7). DEVICE sustained proof:
  PENDING_DEVICE_RUN — no device evidence exists, none claimed.
- **Massive mining (MB)**: prereg f4b8f31b0045d7ec committed BEFORE the run; N=576 =
  24 NEW families (TA..TZ minus TF/TG; zero-collision vs ALL 116 prior tags) x 4 ks x
  6 SAME metals bases; gates verbatim frozen; BH alpha 0.05 across ALL 576; seed 1234.
  **10 BH-FDR survivors => Track AA 10 cells ENQUEUED** (target >=10 MET; spec sha16
  e6c7c4643a7d9e12, UNBOUND lesson-26). Survivor quality: n 54-218, PF 2.68-43.67 (all
  >=1.2x base), DD <=3.82, cost2x PF >=2.59, p_t <=6.3e-04. Diversity: 6 families /
  6 classes, max 3 cells/family; base concentration disclosed (017850 6/10 mirrors base
  PF 4.999; high keep rates disclosed). Composition 206 -> 216.
- **Regime (MC)**: NEW deterministic ATR-state transition-timing class (NO model params
  — device-computable, unlike 3M IA2 / 3L IC2 frozen GMM/HMM classes whose survivors
  were RESEARCH-ONLY): N=48 (prereg e9110f2f757aeff3 BEFORE run) => **1 BH survivor
  RV3hi_fresh_F12 (XAGUSD m30, PF 13.18 = 2.96x base) => Track AB 1 cell ENQUEUED**
  (spec sha16 c3b5d24f9694cada, UNBOUND). MC2 target 2-3 => 1 = HONEST SHORTFALL
  disclosed. State atlas: median dwell 12-13 bars, p90 67-81 (transiency consistent
  with 3L IC1). Composition 216 -> 217. First STAGED variant derived from the 3L IC3
  transition-timing finding.
- **Microstructure (MD)**: 6 NEW families (NE-NJ incl. Corwin-Schultz spread proxy) x
  24 crypto bases, N=288 (prereg f9f632fe05b60700 BEFORE run) => **0 BH survivors
  (HONEST ZERO, third consecutive micro zero)**. Cumulative micro: 720 gated variants
  across 4 cycles, 2 enqueued (Track X) — micro edge at this bar is empirically thin;
  documented, not hidden. Taker/OBI/term-structure remain NOT computable (carried).
- **Portfolio (ME)**: HONEST REFUSE STANDS (10k MC p_ruin 0.9212 > 0.01 frozen rule;
  15 ledgers 152 trades unchanged — AA/AB UNBOUND n=0). INPUT DELTA DISCLOSED: the MA3
  sandbox soak created the root shadow journal which the v45 correlation loader DESIGNED
  to consume as an uncounted sizing-only input => p_ruin 0.9096 -> 0.9212 (3L ran
  without it); REFUSE INSENSITIVE to the delta (both >> 0.01); MOCK labels carried;
  device soak post-rebuild writes REAL demo records to the same designed path.
- **Risk (MF)**: canonical re-run VERIFIED byte-identical to the committed artifact
  except utc (asserted programmatically): exp_R -0.0334 net-negative guard, VaR99 4.03R
  CVaR99 6.76R, corr-break block DD 818.61% bound, black-swan pooled -1727.58R bound;
  IF5 carried (7 usable / 8 thin; live allocation REFUSED, R53 build-only).
- **Observability**: production check 31/31 sandbox PASS (composition:217); MOCK
  rehearsal 5/5 (rc=7 zero orders structural); dashboard rebuilt with 3M cycle-1 lines;
  playbook v13 (this section); **rubric 77.0 UNCHANGED** (R54 — single blocker OWNER
  ROTATE => infra +6.0 => 83.0 in owner band; then soak +3.0 shadow +4.95 => 90.95,
  fire-drill +3.0 wiring +1.0 => 94.95 ceiling).
- **Gate watch**: NO GATE FIRED (0 cells at live n>=30); 16 counted cells watched +
  Track AA/AB UNBOUND n=0; A auto-REJECT armed (fires ONLY at the live n>=30
  checkpoint, R50); day-for-day ETA slip while device dark; day-30 = 2027-01-11
  honest-zero ladder held (4 rungs).
- **STOP**: after cycle-1 the campaign stops; awaiting owner words.

## 9. PHASE 3N (v39) cycle-1 addendum (2026-12-20; playbook v13 -> v14)

One comprehensive cycle under owner words DEPLOY REBUILD / DEVICE SHADOW SUSTAINED /
MASSIVE MINING 500+ / DEEP REGIME / DEEP MICROSTRUCTURE / DEEP PORTFOLIO / DEEP RISK /
PRODUCTION-READY END-TO-END / DEMO ACTIVATION READINESS / RUBRIC PUSH 85-90%.

- **Device (IA)**: still DARK — silence grew to ~49.4h (last device data 2026-12-18T10:42:25Z);
  REBUILD remains PENDING_OWNER (R51: verified via origin/pusher reports only, never faked).
  Sandbox soak extension (3N seed 20261221): +120 signals => 0 fills, ALL 120 skipped by the
  risk manager (118 DAILY_CAP + 2 LOSS_PAUSE; cap persisted same-day across cycles — a
  production risk-manager behavior proof). Cumulative sandbox arm: 240 signals = 32 fills +
  208 skips; journal 512 lines chain-verified; rc=7 re-proven adversarially.
- **Massive mining (IB)**: MET — N=576 (24 NEW families UA..UX x 4 ks x 6 SAME metals bases,
  prereg b577f4119161ea8e BEFORE run) => **25 BH-FDR survivors => Track AC 25 cells ENQUEUED
  UNBOUND** (spec 6147c0e319f0ff99; composition 217->242; target >=10 EXCEEDED). New lesson:
  persistence/level filters (close-count, d1-e21-level) and oscillator bands (stoch/CCI)
  mined well on metals; base-edge inheritance disclosed (017850 9/25 mirrors base PF 5.0).
  Walk-forward stability 25/25 PF>=1 on BOTH purged 70/30 legs (0.66-0.95).
- **Regime (IC)**: NEW deterministic ADX-state transition-timing class (trend-strength state
  vs 3M MC's volatility state) N=48 (prereg 8baf3e2a0a1ce901 BEFORE run) => **2 BH survivors
  => Track AD 2 cells ENQUEUED** (spec df66400fd5c96e27; IC2 target 2-3 => 2 TARGET MET —
  no shortfall this cycle; composition 242->244).
- **Microstructure (ID)**: 0/288 honest zero (4th consecutive; cum 1,008 gated micro variants
  across 5 cycles, 2 enqueued lifetime). Failure histogram dominated by thin coverage
  (median n=10). Micro edge at this bar is empirically thin — documented, not hidden.
- **Portfolio (IE)**: refuse stands — p_ruin 0.9045 (10k MC) on 16 ledgers / 139 trades;
  INPUT DELTA disclosed (sandbox-local npz store gained TRACKG-002 n=1 vs 3M's 15/152);
  REFUSE INSENSITIVE to delta. Unlock unchanged: FULL device ledgers + 20-overlap-day
  accrual + pass-set>0.
- **Risk (IF)**: canonical re-run byte-identical except utc + the same disclosed delta:
  exp_R -0.0334 net-negative guard, VaR99 4.03R / CVaR99 6.76R, corr-break block DD
  818.61% bound, black-swan pooled -1727.58R bound; IF5 carried (live REFUSED, R53).
- **Observability**: production check 31/31 sandbox PASS (composition:244); canonical MOCK
  rehearsal PASS (kill-switch fired at DD 18.96% > 15% limit, halt invariants true, journal
  chain verified, mode_all_mock, counters untouched) + rc=7 adversarial re-proof; sandbox
  mock-validation helper shortfall disclosed verbatim (45/50 rows — tooling note, canonical
  rehearsal PASSED); dashboard rebuilt; playbook v14 (this section); **rubric 77.0
  UNCHANGED** (R54 — owner band now 85-90: honest ladder ROTATE => 83.0, +device
  soak/accrual => 86.0 IN BAND, +REAL-DEMO shadow sustained => 90.95; ceiling 94.95).
- **Gate watch**: NO GATE FIRED (0 cells at live n>=30; ETAs day-for-day slip while dark);
  A auto-REJECT armed state-side (fires ONLY at the live n>=30 checkpoint, R50); day-30
  2027-01-11 honest-zero ladder held.
- **STOP**: after cycle-1 the campaign stops; awaiting owner words.

## 10. PHASE 3H (v39 tag) redelivery cycle addendum (2026-12-22; playbook v14 -> v15)

Device-activation + reseed + shadow-start redelivery (message self-labels "PHASE 3H (v39)"
/ "Supersedes all previous phases"; adjudicated STALE TAG — v39 already = PHASE 3N closed
2026-12-20, and 3H predates 3N in the series — content is a re-delivery of the standing
mission set, EFFECTIVE, no state rollback, no research re-runs R10/R13; checkpoint dir
docs/bridge/v39_checkpoints/3H_redelivery/, 3N_cycle1 precedent).

- **Connectivity (mission item 1)**: NEW direct probe evidence (v52_phase3h_probe.py):
  Railway TCP edge OPEN (66.33.22.254:53142 accepts) while SSH transport never reaches a
  protocol banner (x3) => container not serving sshd => DEVICE_DARK 99.24h at probe time
  (last device data 2026-12-18T10:42:25Z). Owner-side noVNC:6080 also unreachable
  (timeout). Rebuild remains PENDING_OWNER (R51 never faked); runbook/boot_restore armed.
- **Device health (item 2)**: UNVERIFIABLE_DARK — services/48-scenario device check/MT5
  demo login cannot be verified from sandbox without the device; nothing fabricated.
- **Reseed (item 3)**: direction repo mirrors -> sandbox verification (device-side
  PENDING_DEVICE_RUN): origin==HEAD ahead0/behind0; counters EXACT (8,125,655 historical
  / fwd_demo=0 / never_summed / forward_start 2026-12-12T16:53:54Z); counters-namespace
  monotonicity vs older mirrors OK (namespace note: shadow journal legitimately advances
  past device counters — separate namespace); bound cell-spec sha16s verified
  (trackac 6147c0e319f0ff99, trackad df66400fd5c96e27, AA/AB files present); audit chain
  verified (79 entries, last phase4_v40_redelivery_receipt). refuse-overwrite-newer held.
- **Shadow start (item 4)**: device-side REAL-broker-demo shadow PENDING_DEVICE_RUN
  (R52). Sandbox arm extended (3H seed 20261222): +120 MOCK_SANDBOX signals (symbols
  BTCUSDT/ETHUSDT/XRPUSDT — real exchange M1; engine default FX/metals syms lack sandbox
  bars; disclosed override, 3N precedent). Cumulative sandbox arm: 403 SIGNAL_SEEN = 47
  ENTRY + 356 SKIP (329 DAILY_CAP + 21 LOSS_PAUSE + 1 MAX_CONCURRENT + 5 NO_FILL_DATA);
  equity 3000 -> 2954.0067; max DD 1.74% (kill-switch limit 15% armed, not triggered);
  journal 853 lines chain-verified; rc=7 adversarial re-proof PASS; 47/47 fills closed.
- **Gate monitor (item 5)**: refreshed NO FIRE (0 cells at live n>=30): A-017853 n=11
  dist=19 eta≈2026-12-31 [PRESTAGED-REJECT armed]; E-024378 n=5 dist=25 eta≈2027-01-19;
  F-003/005 n=2 x2 eta≈2027-01-05; H34-001 n=2 eta≈2026-12-30; K-001 n=1 eta≈2027-01-08;
  ETAs slip day-for-day while dark (R50 fire-on-live-cross only).
- **Integrity (item 6)**: canonical pytest 488/0 (suite scoped to tests/ with the two
  STANDALONE v39.1 scripts excluded — test_merge_integrity_v39.py + test_paths_v39.py
  carry module-level sys.exit and run standalone); paths 7/7 PASS; merge integrity
  UNRUNNABLE_DEVICE_DARK (its sha-verified /tmp/v37fetch is pulled from the device
  /root/forward_state — device dark, stale-fetch substitution refused R51); production
  31/31 + v313l 21/21 (device-gated pending: shadow:rc7-locked); rubric 77.0 UNCHANGED
  (R54 recompute-as-no-op: zero new counted evidence; sandbox arm is SANDBOX-ARM-ONLY and
  earns no rubric credit; single blocker OWNER ROTATE => +6.0 => 83.0); dashboard rebuilt
  (n=47 fresh); playbook v15 (this section).
- **STOP**: honored — awaiting owner words (DEPLOY REBUILD / ROTATE NOW = highest
  leverage rubric 77.0 -> 83.0).

## 11. PHASE 3P (v42) cycle-1 addendum (2026-12-22; playbook v15 -> v16)

NEW-RAILWAY SSH TAKEOVER cycle under owner words SSH TAKEOVER / MT5 REPAIR /
CODE DEPLOY / STATE RESEED / FULL-STACK SUPERVISED START / PUSHER MIRROR /
GATES RESUME / RUBRIC HONEST / DR RUNBOOK / PUSH GATE. Owner rebuilt infra:
new Railway service (ejtraderLabs/Metatrader5-Docker, Alpine, NO VOLUME —
NEVER Redeploy; writable-layer persistence; Restart-only after supervision
proof), new endpoints (SSH reseau:59322, VNC raw ballast:25873, noVNC web
caboose:46238), fresh container (no /root/ats, no /root/forward_state, no
.env).

- **PA0 probe**: endpoint HEALTHY (DNS OK, TCP 59322 open, SSH transport
  reaches AUTH — sshd supervised and serving) but auth REJECTED with the
  standing credential: the rotated password was never delivered into the
  session (not in message/upload/.env). R87/R94: no guessing, no fabrication
  => **takeover PENDING_OWNER on password delivery**; PA1-PA6 blocked, honest.
- **Prepared tooling committed** (one-shot on credential arrival): PA1 MT5
  repair batch (logdir/FATAL capture, bounded fixes, 6900 diag), PA2 deploy
  (git archive -> /root/ats + apk py3-zmq/requests/numpy + pusher askpass
  auth), PA3 supervision (pipeline_loop children collector/executor/tg_daily/
  alerts/z8loop/autofire/gate_actions/shadow/kill_switch + pusher R90), PA4
  reseed (sha-manifest, refuse-overwrite-newer, OUTAGE_GAP_LOG verbatim:
  2026-12-18T10:42:25Z -> reseed, nothing fabricated in the gap).
- **DR runbook v42** (docs/bridge/v42_checkpoints/DR_RUNBOOK_newrailway.md):
  NEVER Redeploy; Restart-only after PA3; reseed-from-mirror recovery; MT5
  relogin via raw VNC; endpoint table WITHOUT passwords.
- **Gates**: refreshed NO FIRE (0 cells n>=30; A-017853 n=11 dist=19
  eta~2026-12-31 PRESTAGED-REJECT armed; H34 ~2026-12-30; F ~2027-01-05 x2;
  K ~2027-01-08; E ~2027-01-19; ETAs slip day-for-day while the outage window
  stays open). Bind re-establish happens at first post-reseed live cycle (R88).
- **Integrity**: pytest 488/0; production 31/31 + 21/21; rubric **77.0
  UNCHANGED** with R89 discipline applied VERBATIM (probe rejected + reseed
  not run + no accrual => ZERO device components credited — no inflation);
  dashboard rebuilt; counters EXACT 8,125,655 / fwd=0 / never_summed.
- **Push gate (R93)**: repo-side artifacts pushed and freshness-proven at
  close; first DEVICE pusher mirror PENDING_DEVICE (disclosed — not claimable
  while takeover is credential-blocked).
- **STOP**: honored — awaiting owner words (SSH password delivery / CONNECT
  MT5 / AUTONOMOUS DEMO / CONNECT LIVE / KEEP BAR / ACCEPT_HONEST_ZERO /
  STOP CAMPAIGN / RETIRE F / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS).

## 12. PHASE 3P (v42) cycle-2 addendum (2026-12-22; playbook v16 -> v17)

Full-stack takeover completed on the NEW Railway device (owner delivered SSH
password in-session; stored 600, never printed). Phase memory for future cycles:

- **LFS-stub trap**: ejtraderLabs/Metatrader5-Docker on Railway ships 133-134B
  Git-LFS pointer stubs as MT5 binaries (image built without `git-lfs pull`).
  Diagnosis signature: `terminal64.exe` 134 bytes starting with
  `version https://git-lfs.github.com/spec/v1`; metatrader FATAL "Exited too
  quickly". Repair: fetch true LFS objects sandbox-side (public repo, batch
  API), sha256-verify against device pointer oids, SFTP deploy, patch
  `environment=DISPLAY=:0` into the supervisord stanza. PROVEN: FATAL -> RUNNING.
- **Transport discipline**: Railway proxy SSH collapses to ~130KB/s and stalls
  mid-stream on big payloads. Rule: >8MB = chunked SFTP (per-chunk sha256,
  resumable) or clone on the device (device egress is direct). Never stream
  big payloads through exec-stdin.
- **Deploy layout**: /root/ats is a GIT CLONE (pusher commits state mirrors
  from it); credentials as files (.git-auth 700, .git-auth-token 600,
  .env 600) gitignored, never staged, never printed.
- **Alpine 3.13 pyzmq**: no py3-zmq package; build pyzmq 24.0.1 from source
  via py3-pip + zeromq-dev (NOT libzmq-dev — wrong name aborts the apk
  transaction).
- **Orphan rule (R19 hard form)**: pipeline_loop respawns leave orphaned
  child() generations (3-collector / 2-executor races observed). Stanza now
  stopasgroup+killasgroup; dedupe ONLY via pids/<child>.pid + exact-pid kills;
  verify 1-per-child via /proc scan.
- **Kill-switch semantics on reseed**: FWD_DD pre-registered triggers (v39.1
  P1 DD-breach=reject) can engage IMMEDIATELY on the reseeded cells state
  (observed: V10-019296 dd 34.22%, V10-022762 dd 72.38% > 15%). Executor
  halt-before-compute = honest fail-safe; owner clears per live_readiness
  runbook; agent NEVER clears. Shadow keeps emitting uncounted (R52); pusher
  keeps mirroring (R90) — the phase does not stall while the decision is open.
- **R89 honesty**: rubric consumed the live-cycle evidence and still returned
  77.0 UNCHANGED ("single blocker OWNER ROTATE") — reported verbatim, no
  hand-credit for infra restoration.

## 13. PHASE 3Q (v43) cycle-1 addendum (2026-12-22; playbook v17 -> v18)

Cycle-1 of MT5-connect + shadow-sustain. The connect did NOT happen — a NEW
structural blocker was found and three owner decisions became the critical
path. Phase memory for future cycles:

- **Railway cgroup memory trap**: the ~1 GB plan (`memory.max=999997440`)
  cannot hold the 11-children python stack + wine + MT5 simultaneously.
  Signature: `memory.current == memory.max`, `memory.events` oom_kill
  climbing, `Killed` lines in pipeline stderr, children rc=137, and the
  largest allocation (terminal64 during init) crash-looping every ~60 s
  while supervisorctl reports "RUNNING" between restarts (single-probe
  snapshots lie — sample twice ~60 s apart). MT5 also writes NO terminal
  log in this state (never reaches logging init). Honest ops: stop the
  crashing child reversibly (`supervisorctl stop metatrader`,
  MT5_HALTED_OOM documented), free ~150 MB, keep the data-only pipeline
  alive, and put the plan-upgrade decision to the owner (R92: plan change
  = Redeploy = device wipe = DR reseed-from-mirror path, proven).
- **Pusher divergence rule (structural fix)**: device pusher and sandbox
  both commit to main; a bare `git push` non-fast-forwards whenever the
  other side closed a cycle between device pushes, and the mirror goes
  stale (>10 min R90/R93 breach observed: 5 commits stacked 19:36->20:07Z).
  Fix shipped in `v14_pusher.py` `sync_and_push()`: fetch -> stash-safe
  rebase (fallback `-X theirs`; device commits only touch data/forward/*)
  -> push, EVERY cycle even with no new device commit. Deploy via git
  (stop pusher -> rebase device stack -> start pusher on patched HEAD),
  never via file surgery (parity + sha discipline).
- **Orphan generations recur across pipeline_loop restarts**: the R19
  hard form needs a full-generation sweep, not just pid-file children —
  dead-generation loops (63xx series) ran duplicate engines (shadow,
  kill_switch, reconcile, gate_actions, autofire) racing shared journals.
  Kill engine pythons only between runs (torn sha-chain line risk), then
  loops by exact pid; verify via ps scan, not `kill -0` (zombies pass).
- **rc=7 device-side proof is cheap and strong**: run the shadow engine
  once with `ATS_ALLOW_REAL_ORDERS=1` on the device and MEASURE exit code 7
  (`rc7_exit=7`) — captures the guard verbatim without any sandbox
  substitution. Beware the pipe trap: `cmd | tail; echo $?` reports tail's
  rc — capture without the pipe.
- **Accrual-freeze honesty for ETAs**: while the executor is
  kill-switch-halted, gate distances are FROZEN (rate=0 effective). Report
  printed ETAs as CONDITIONAL on resume, never as promises (day-for-day
  slip rule only applies while the device is DARK-with-no-stack, not when
  the stack is up-but-halted).

## 14. PHASE 3R (v44) cycle-1 addendum (2026-12-22; playbook v18 -> v19, bump lands at RA8)

### 14.1 R97 governance — no scheduled tasks without owner words (RA0)

- **R97 (owner word, verbatim): "GOVERNANCE: NO SCHEDULED TASKS WITHOUT OWNER WORDS."**
  The agent must never create scheduled tasks / cron / recurring jobs without explicit
  owner words in a message. 3Q cycle-1 breach ("daily monitor cron armed", commit
  994b1a7) was disclosed by the owner and cleaned this cycle: agent scheduler registry
  queried 2026-12-22T21:07Z (scope=current_session AND scope=all) => 0 tasks; device
  crontab = stock Alpine run-parts only; /etc/periodic dirs empty. Daily RA5/RA8
  monitoring is MANUAL (no cron) per the v44 mission text. Evidence:
  docs/bridge/v44_checkpoints/RA0_governance_cleanup.md.
- **Wine orphan trap (R98 companion, measured this cycle)**: stopping terminal64
  leaves `metaeditor64.exe` orphans alive (ppid=1); busybox `ps` does NOT list them —
  a /proc/[0-9]*/status VmRSS scan is authoritative. 4 orphans held ~585 MB anon in a
  ~1 GB cgroup (anon 736 MB => 151 MB after exact-pid kill; oom_kill unchanged 85).
  Before ANY MT5 start under a tight cgroup: scan /proc for editor/terminal orphans,
  kill by exact pid (R19 form), record memory.current + oom_kill before/after.

### 14.2 R98 memory budget (measured this cycle)

- **busybox `ps` is blind to wine orphans** — the 4 metaeditor64 orphans (~585MB
  anon) never appeared in `ps -o pid,rss,args`; a `/proc/[0-9]*/status VmRSS`
  scan is the authoritative census under tight cgroups. Kill by exact pid, then
  re-scan (never `kill -0` — zombies pass).
- Start order under a 1GB cgroup: orphan census -> exact-pid kill -> THEN
  `supervisorctl start metatrader`; watcher samples every 60s for 60+ min
  (supervisor state + oom_kill + terminal64 RSS). R98 stability = no flap for
  >=60 min measured from the LAST flap (a Wine-internal crash with oom_kill
  unchanged is not an OOM flap; disclose it separately).
- Heavy I/O (git archive + 200-file restore) spikes cgroup file cache to the
  max (999MB of 1GB observed) — reclaimable, no OOM, but schedule DR canaries
  away from the MT5 init window.

### 14.3 R99 kill-switch execution (mechanics that made the clear STICK)

- A runbook `--clear` cannot stick while the evaluator re-scans breach rows
  every cycle: retirement-awareness must span BOTH the executor
  (`select_scenarios`) AND the kill-switch evaluator (`FWD_DD`), driven by the
  ONE state-side switch (`retirements.json`). The 15% bar and n>=30 gate stay
  byte-identical; retirement = freeze, never rewrite (R51).
- Retirement writers must PRESERVE foreign keys: `fire_a_reject` now loads the
  full config and updates only its own keys (an A fire must never clobber
  owner-worded track_c rejections).
- Verify the clear with BOTH `--status active:false` AND the evaluator's own
  next-cycle log line (`no trigger; state clean`) — status alone can predate a
  re-fire.
- Composition verification is the executor's own scenarios line
  (`242 scenarios (... C 16)` verbatim) plus the binds tail — not a recompute
  by hand.

### 14.4 R100 DR-boot reseed (canary-driven lessons)

- **The canary is the proof**: it caught `subprocess.run(stdout=fh,
  capture_output=True)` -> ValueError that six unit tests (all monkeypatched
  over `resolve_mirror`) missed. Keep at least one REAL-path canary in the
  cycle evidence; unit tests mock the exact thing that broke.
- `subprocess.run(..., stdout=fh, capture_output=True)` is INVALID Python —
  use `stderr=subprocess.PIPE` when redirecting stdout to a file.
- Per-file reseed rule: restore MISSING or PROVABLY-OLDER (state_gen <
  mirror_gen) only; equal-generation differing files may hold UNPUSHED tail
  rows (pusher ~5min cadence) — log + skip, never clobber.
- Fast path (existing /root/ats: fetch + git archive) restores 222 files /
  59.5MB in ~15s; true-wipe path (depth-1 clone) costs ~2-3 min — both well
  inside the R100 20-min budget.


## 15. PHASE 3S (v45) cycle-1 addendum (2026-12-23; playbook v19 -> v20)

### 15.1 EA bridge discipline (R104/R105/R106 — owner words EA BRIDGE DEPLOY / OWNER ATTACH EA)

- **Repo-source-only rule (R104)**: never attach an image-native or third-party
  EA; author from a committed spec, compile device-side from the committed
  source (sha-verified device==origin on BOTH the EA and every vendored
  header), and keep EA source + protocol spec in the SAME commit.
- **Vendor-header reality**: image-native Zmq includes (May-2025 vintage) fail
  on newer MetaEditor strictness — patch is char→uchar ONLY (9 import decls +
  9 buffer decls), proven by a byte-erase equality test; keep the ORIGINAL
  UTF-16LE encoding (a UTF-8+BOM re-encode is REJECTED by MetaEditor with
  `error 110 unknown symbol 0xFEFF`).
- **Compile hygiene (R105)**: every metaeditor64 run is bounded (`timeout`),
  DISPLAY=:0 is REQUIRED for wine GUI tools (silent exit without it), and a
  post-run /proc scan kills editor orphans by exact pid (busybox ps hides
  wine children; /proc is authoritative — R19).
- **Round-trip proof (R106)**: attach is proven by ONE synthetic REQ→REP on
  DEMO only (PING/ACCOUNT/SYMBOLINFO median spread/last M1), zero order
  functions; the transcript is committed scrubbed. Bridge server-epochs carry
  `server_gmt_offset_s` — convert to TRUE UTC before mixing with exchange-M1
  epoch domains.

### 15.2 Real-quote shadow switch (R102) and the label discipline

- The switch is a QUOTE-SOURCE change, not a code change in the engine:
  SYMBOLINFO median spreads → the engine's own snapshot schema
  (`kind/name/derived.spread_price_units`) + bridge wire M1 (true-UTC ts) →
  `broker/wire/M1_<SYM>.csv`; the engine labels `BROKER_DEMO_SPREAD` /
  `BROKER_DEMO_M1` by construction — MODEL_DEFAULT rows stay labeled and are
  NEVER sustain evidence.
- Backfill depth is bounded by the EA (`MaxM1Bars=512` ≈ 8.5h): older inbox
  signals stay `NO_FILL_DATA` honestly; first real-quote fills journalize on
  the NEXT new signal — never re-fill already-seen signals (dedup by key).
- Poller exit codes are fail-open (R5): all-symbols-failed = exit 3, the
  engine still runs on its existing labels.

### 15.3 Reconcile checker scope (SA5 false-positive lesson)

- `forward_paper_trades` is the Track A+B POOLED PORTFOLIO-SIM accepted n
  (v14_executor L17) — comparing it to the sum of ALL non-research track rows
  false-positives once K/F/G/H34/E accrue trades. The corrected check is
  STRICTER: per-track `track_X_trades_forward == cells last-row sum` for
  EVERY track with a counter + pool bookkeeping self-consistency
  (`forward_paper_trades == forward_execution.n`) + research side unchanged.
- Pre-fix mismatch results are preserved verbatim in checkpoints and commit
  messages (R51) — a fixed checker never erases its prior output.

### 15.4 Kill-switch governance (R95/R99 — the 3S live event)

- A pre-declared auto-trigger (FWD_DD: n>=30 AND dd>15 on any DD_TRACKS cell)
  firing through the committed engine IS the gate event; the agent's job is
  verbatim disclosure + runbook staging, NOT applying retirements or clearing
  (owner words only).
- The runbook MUST persist `retirements.json` device-side at clear time — a
  docs-only freeze leaves the frozen cells re-firing every evaluation
  (345 halt bursts + TG rate-limit failures over ~15h in the 3S event).
- The kill-switch child never auto-clears (rc=2 by design); halt blocks trade
  computation but NOT signal enqueue, counters regen (idempotent), collector,
  or shadow — know exactly what a halt freezes before reporting impact.

### 15.5 Counted-state observability gap (SA5 disclosure)

- Since the 3P rebuild the executor writes counted state to
  `/root/forward_state` while the pusher commits from the code tree — the
  repo-tree counted-state copies are frozen at the 2026-12-18 outage
  snapshot; only the shadow namespace (engine ROOT = code tree) flows to
  origin ≤10min. Gate/truth reads must use the DEVICE ledger (fetch or
  probe), never the stale repo-tree copies; a bounded state-mirror of
  counters.json is the proposed follow-up (owner visibility, not executed).

## v21 (v46 cycle, 2026-12-23) — MASSIVE MINING + REGIME + MICROSTRUCTURE + PORTFOLIO/RISK

1. **Kill-switch rejection STICKS via data, not hope** (R99/R107): the owner-worded
   DD-breach rejection only sticks when (a) retirements.json is persisted device-side
   AND mirrored to GitHub, (b) the EXECUTOR's selection honors it for EVERY track (a
   per-track check is a gap: the K-track loop lacked the v44 C-loop check and the
   retired cell kept accruing until the v46 post-filter landed), and (c) the
   kill-switch evaluator skips retired cells. All three now hold; halt-guard re-armed.
2. **State->repo mirror is a failure surface** (D1/D2/D3): when state lives outside the
   repo tree, any mirror that copies blindly can TRUNCATE fresher repo-tree evidence
   (stale shadow journal overwrote the live one). Mirror rules: mtime-guarded
   (copy only if source strictly newer), append-sync by prefix-sha256 for append-only
   jsonl (52MB cells -> ~150KB delta), whitelist the state file itself.
3. **Honest zero at 989 runs** (TB): with the v45.1 GB3 bar unchanged (per-symbol
   WR>=0.55 + PF>=1.5 + DD<=15% on EVERY symbol + pooled + purged OOS + BH-FDR),
   113 configs/989 runs -> 0 passers. Engine parity EXACT vs v45 stored metrics.
   Bar distances are the decision artifact (best pooled PF 1.378 vs 1.5).
4. **Regime atlas** (TC): GMM k=3 + GaussianHMM n=3 converge on 13 symbols; high-vol
   regime is TRANSIENT (dwell median 1-8 h1 bars) and HALVES short-horizon regime-
   transition probability (0.066 vs 0.132 uncond at k1) — vol spikes STICK first.
   Pairwise correlations RISE in high-vol (0.367-0.387 vs 0.355-0.376) — diversification
   is weakest exactly when it is most needed (feeds TE/TF).
5. **Funding-short carry asymmetry** (TD): shorting positive-funding symbols net PF
   1.575-1.655 vs long 0.684-0.841 (receipts clamped, conservative). The 24h variant
   passes per-symbol + OOS gates but fails the multiplicity bar (perm_p 0.494) —
   NOT enqueued (R45). Structural asymmetry recorded for owner decision support.
6. **Portfolio refuse stands** (TE6): carried p_ruin 0.802 at heat cap 3%. A daily-
   aggregated harness yields p_ruin 0.0 via zero-fill dilution — method divergence
   DISCLOSED, weaker method NOT accepted (R10: no bar movement by methodology swap).
7. **HF reality check** (TD2/TD5): m5 imbalance half-life ~2-3 bars, but the 1-bar
   edge is eaten by taker+slip (net PF 0.06-0.11). No book/tick data — queue signals
   untestable (disclosed, not assumed).
8. **Mirror of a mirror is not evidence**: gate/truth reads now use the LIVE journal
   (repo tree for shadow, state tree for counted cells), and the kill-switch reads
   BOTH shadow records and fires on the worse (conservative).

## v22 (v47.1 cycle-1, 2026-12-23) — SUSTAIN + PRODUCTION + PORTFOLIO/RISK SCIENCE + RESEARCH EXPANSION
1. **Sustain is a clock, not a hope (R108 works)**: the 24h leg crossed at first-real-signal+24h
   with executor RUNNING verified at every poll; the >=100-signal leg (45/100) is a DIFFERENT bar —
   never report the met leg as if both met.
2. **Count-rule drift must be disclosed**: v46 counted "47" real signals (broader rule); strict
   quotes_label==BROKER_DEMO_M1 count is 45 — same journal, two rules, disclose both.
3. **Broker symbol absence is a scope fact, not an incident to paper over** (F10): BTCUSDT/
   ETHUSDT/XRPUSDT fail SYMBOLINFO on the MT5 demo broker; NO_FILL_DATA drift 0.176->0.98 in the
   last-50 skips (A4.2 FIRED) — the honest remediation is scope disclosure, never synthetic fills.
4. **p_ruin models are not interchangeable** (F11): i.i.d. bootstrap p_ruin=0.0 vs prior
   correlated-ruin MC 0.80-0.90 — disclose the model next to every p_ruin; the R112 unlock rule
   still refuses on legs 2+3 (cluster n, 90d corr window untestable at 9.01d).
5. **Diversification does not repair negative expectancy**: portfolio mean final return negative
   across all weight sets; diversification claims stop at correlation/clusters.
6. **Enqueue shortfall is a disclosure duty** (F12): mining N=1024 (prereg BEFORE run, 16 NEW
   J-tags, zero collision) produced 9 BH-FDR survivors < target 10 — report "9, below target",
   never pad.
7. **Two-deploy bind keeps live deploys inert** (F13): AJ machinery deployed UNBOUND with no
   scenarios_meta patch and no restart — composition unchanged 241; bind is a separate later
   commit after verification (lesson-26 pattern repeated).
8. **Load guard failing open is observable** (F14): host load 30+ deferred tg_daily/z8loop after
   5 ticks while collector/executor/shadow kept running — R5/R116 behavior under real load.
9. **Legacy credential-adjacent strings in historical evidence** (F9): 40x MT5 demo login +
   2x owner chat id in committed evidence artifacts; do NOT scrub verbatim history — disclose,
   cover the patterns in the scanner, and log the owner decision point.
10. **Backups need absolute paths and a size sanity check**: the first backup tarball was 29
    bytes (relative path from wrong cwd); the fixed tarball is 2.36MB/143 files — always verify
    the artifact size after creation.

## v50.1 lessons (playbook v26; 3X cycle-1, owner words BIND AO/BIND AQ/HOLD AP/CONFIRMATORY/POISONING FIX/ACCRUAL-ACCELERATION/SUSTAIN-100)

11. **Universe files have TWO live copies — patch the one the process reads** (F15): the
    collector loads `--root /root/forward_state/data/forward/v14_universe.json` (state tree),
    NOT the repo-tree copy; first XA3 restart re-probed 5 candidates (1/5) despite the repo
    upload. Fix: upload BOTH trees, then restart, then verify the probe line verbatim
    (3/13 admitted). Always verify the probe line, never assume the edit landed.
12. **Sweep criterion decides the finding** (F16): the first poison sweep counted clean-True
    verdicts surviving irrelevant-field poison as gaps (84/140 false positives). The WE3
    definition is "True CAUSED by poison (clean verdict not True)" — rerun => 0 gaps.
    State the criterion in the artifact or the artifact lies.
13. **Guard the wrapper, not the frozen core** (F17): fail-closed poisoning fix must keep
    clean-data semantics byte-identical — move frozen logic to `_fam_cond_core` untouched and
    wrap (True verdicts on non-finite inputs => None). Prove parity by finite-grid identity +
    spec rebuilds (19/19 AO + AQ zero-mismatch post-fix), not by assertion.
14. **Spec defects surface at bind time — fix BEFORE bind, disclose forever** (F18): AQ spec
    authored base_sid truncated ("V10"); the survivor id in source_results pins the truth
    (V10-024378). Correction inside the spec with old/new sha16 + disclosure field; stats
    untouched; audit entry references both hashes.
15. **Stale composition pins fail loud — that is the pin working** (F19): 11 tests failed
    after the binds (279 != 299) + T3 pin (5 != 13). Move pins ONLY with owner-word evidence
    in the comment (bind ts verbatim + audit seq), never delete or loosen them.
16. **Confirmatory discipline pays** (F20): prereg commit BEFORE run (ae67bb3) made S1/S3
    single-test verdicts final at alpha 0.025 with zero re-shopping temptation; NOT-COMPUTABLE
    hypotheses (S2/S4, R45) are declared in the prereg, not silently dropped.

## v51.1 lessons (playbook v27; 3Y cycle-1, owner words BIND CONFIRMATORY/ACCEL/GATE MONITOR/FIRST-CONFIRM/TRUST DOSSIER v3/RESEARCH EXPANSION)

16. **Mechanical tag-collision proofs fire PRE-RUN — let them** (F21): the YF
    prereg v1 (Q-series) was aborted by the runner's collision assert BEFORE
    any evaluation (zero data). The v33 prereg had already taken QA..QP. A
    prereg sha16 is cheap; a duplicated family name silently poisons lineage.
    Scan BOTH prereg dirs (docs/ + data/) — 228 prior tags at v51.
17. **A "honest zero" can be a computability zero — re-runs expose it** (F22):
    the carried WH1/WH3 zeros had ALL 96 rows at n=0 (states never evaluated
    in that environment). The v51 re-run with the current canonical machinery
    yielded 2 BH survivors. Amend the closure claim verbatim; embed the drift
    disclosure in the staged spec; never quietly rewrite history.
18. **Unit bugs show up as n=0, not as errors** (F23): YF8 carry produced
    n=0 because funding epochs are milliseconds while bar timestamps are
    seconds — searchsorted silently found nothing. Any silent-zero result
    deserves a unit audit before an honest-zero verdict is written.
19. **Derivations must be declared in the prereg, not improvised at runtime**
    (F24): crypto registry bases had no native d1/h4; the UTC-aligned h1
    resample rule was declared in the prereg BEFORE the run and is
    device-reproducible from forward h1 stores. Undeclared derivations
    invalidate parity later.
20. **Staging is INERT until the owner word — and tests prove the absence**
    (F25): the YF survivors (AS 18 + AT 2 + AU 1) got spec files, shared
    predicate modules, sha16 pins and executor-ABSENCE tests; composition
    stayed 299. Bind adds a clock pin, not cells; the next owner word is the
    only gate.

## v47c lessons (playbook v28; PHASE 4C cycle-1, owner words PRE-DEMO GATE EXHAUSTIVE / BOOK-BASED STRATEGIES / AGENT-LEARNED / HYBRIDIZATION / TAXONOMY / ALL BINDS / GATE ACCEL MAX / FIRST-CONFIRM PUSH)

19. **Bind-immediately needs a device-parity gate BEFORE the patch** (F24): the mined
    standalone engine and the executor replay engine diverge on entry-mark and exit-price
    conventions (i1 vs i1+1; close vs next-open). Amendment the prereg with the
    device-parity construction and re-run the FULL gates BEFORE binding; never bind a
    "close enough" variant (BKE-div5 re-verified p_t 5e-06 before bind).
20. **Fail-closed anchors fire late in deploy — verify the FULL log path** (F25): I-47c.1
    was 3 defects (anchor-replace consuming a sibling constant; bind-script locals leaked
    into module code; spec sha stale after pin mutation). All caught by executor.log
    verification within one accrual window; zero state drift (idempotent recompute). Rule:
    after ANY executor patch, wait ONE full cycle and grep FAILED + composition line.
21. **Spec mutations invalidate pinned sha16s** (F26): pinning = (spec sha in executor) +
    (spec content) must change TOGETHER in one commit+deploy. A post-pin spec edit without
    a sha update fails-closed at import (by design) — the failure is the system working.
22. **Book classics are not free alpha at a real bar** (F27): 11 classic strategy families
    x 25 grids x 12 symbols = 1 BH survivor (Wilder RSI divergence on one crypto symbol);
    trend classics are 0.998 correlated with each other; mean-reversion classics die at
    cost2x. The bar (50/1.5/1.2/15/1.5/0.05/0.05) is doing exactly what it was designed
    to do — KEEP BAR.

## FAILURE ATLAS — v48-FULL cycle-1 additions (2026-12-25)

- **I-48.1 push-gate stall (~12h)**: sandbox-side push carried a file (`data/preregistration/trackgc_cells_v47c.json`) that existed UNTRACKED on the device with identical content; rebase checkout refused every pusher cycle. LESSON: after any sandbox-side push, ensure the device pulls BEFORE the same path is created device-side untracked; heal = byte-compare + move-aside + resync (refuse-newer preserved).
- **I-48.2 pin-var clobber + display arg-order**: a duplicated prior-phase pin line (`TRACK_GC_FORWARD_START_UTC = "2026-12-24T18:44:19Z" # v54.1 ZD2`) silently overwrote the GC pin ~12h (counting SAFE — epoch computed pre-clobber; R114 intact) and the composition line's tail args were shifted so `gc_bound` displayed T's value and `u2_bound` displayed GC's. LESSON: (a) new pin blocks must be INSERTED, never appended by anchor-replace without re-reading the block; (b) format placeholder/arg tails must be diff-checked after any bind patch; (c) **source-text pins cannot catch runtime var clobber** — runtime import pins added (test_v48f_runtime_pins.py, suite 719->724).
- **I-48.3 staleness root-cause discipline**: FX/metals feed staleness ~16h was diagnosed as CHRISTMAS MARKET CLOSE (last bar 2026-12-24T18:00:00Z = official COMEX early close), NOT a pipeline defect; AF5 guard + retry+sha + backfill behaved correctly. LESSON: always verify venue calendar before diagnosing feed staleness; direct upstream fetch (device-side) is the fastest discriminator.
- **I-48.4 sandbox-path hardcoding**: v50_xd_poison.py ROOT hardcoded to the sandbox clone path — device copy failed fail-visible on write. LESSON: repo scripts must derive ROOT from __file__; portable-path check added to review discipline.

## v52 lessons (playbook v29-v32 consolidated; PHASE 5A cycle-1 2026-12-26; owner words ON-CHAIN WHALE CONFLUENCE / WHALE INVESTIGATION / ON-CHAIN ADDITIONAL GATE / BIND SD4-SURVIVOR / REOPEN ACCRUAL / GATE MONITOR / FIRST-CONFIRM / WALK-FORWARD / DEMO PRE-STAGE / TRUST DOSSIER v8 / KEEP BAR / RUBRIC HONEST)

Version-gap reconciliation disclosed: session-level versions v29-v31 (v48/v53/v54 cycles) did NOT bump playbook.md; this section writes the v52 deltas as playbook v32.

- **F-v52.1 multi-MB JSON must never be parsed wholesale on the ~1GB device** (I-52.1 OOM rc=137 on the 40MB HL leaderboard): byte-regex stream parse + partial-state checkpoint before the risky section (eth/btc deltas survive an HL crash). Deep-agent rule: audit any new external payload >5MB for whole-doc parsing.
- **F-v52.2 regex quantifier off-by-N**: address pattern demanded 42 hex chars instead of 40 → zero rows with HTTP 200 + 40MB body. LESSON: when a parse yields 0 rows from a known-good payload, FIRST re-check character-class quantifiers against a real sample before blaming the source.
- **F-v52.3 label-source discipline**: community wallet labels (Etherscan/Arkham community) are NEVER claimed verified-here; every curated address carries label_verified_here=false; a label guess that 400s (mempool) is replaced and the incident logged, never silently swapped.
- **F-v52.4 leaderboard top-by-AV != active traders**: vault-like entities (HLP-class) hold zero perp margin; whale-position scans must depth-check (25→60) and flag vault_like rows instead of reporting empty whales.
- **F-v52.5 feature-history honesty is a BLOCKED-FEATURE case (R45 Track Q precedent)**: features born mid-campaign have NO history; declare 0 variants evaluated (zero OF EVALUATION) and accrue forward — archive-RPC 403 tested at 6 horizons before declaring no-backfill.
- **F-v52.6 stricter-only confluence wiring**: promotion-eligibility layers must live OUTSIDE the counters namespace (journaler child) so accrual is never suppressed; fail-closed predicates (missing/stale/unknown-side → FALSE) pinned by code-shape test (no unconditional True assignment).
- **F-v52.7 holdout-vs-forward reconciliation**: a held-out PASS on historical replay for ALREADY-STAGED bases does not contradict forward pass-set=0; write the reconciliation verbatim in the same artifact to prevent future misreads (9 PASS = staged survivors; NO new enqueue).
- **F-v52.8 canonical-suite import pins ride with the test that needs them**: walk_forward_split added sandbox-side after the OB tests shipped device-side → suite caught the drift (1 fail); rule: any lib function referenced by a committed test must be in the SAME commit.

## TAXONOMY — on-chain family addendum (v52)

- Family OCH (on-chain confluence): conditions C1-C4 = whale-net side-alignment, whale net 1h-delta, CEX balance-delta net-flow PROXY (curated 4+2 community-labeled wallets, UNVERIFIED-HERE), burn-delta absence condition; ks 1/4/12/24; bases = staged crypto survivors only (BTCUSDT h1 short lineage). BLOCKED-FEATURE at prereg (0 evaluated).
- Confluence gate = promotion-eligibility layer (stricter-only R201), NOT a signal filter; verdict sample for promotion = confluence-TRUE subset.
- Whale investigation (R203) = research input namespace (watchlist + moves log), never a signal source by itself.

## FAILURE ATLAS — v52 additions (2026-12-26)

- **I-52.1 OOM rc=137** (see F-v52.1): full-run state loss → partial-state checkpoint discipline added.
- **I-52.2 zero-rows-on-200** (see F-v52.2): whales=0 with provenance 200/40MB caught by output inspection.
- **I-52.3 DEVICE_DARK mid-cycle** (2026-12-26 ~10:38Z): SSH banner EMPTY after OC1 monitor run; TCP edge OK; per 3H precedent all device-side claims marked UNVERIFIABLE_DARK, sandbox-side work continued, device children (supervisor-managed) unaffected — pusher auto-commits accrue; NO fake green checkboxes.
- **I-52.4 suite-import drift** (see F-v52.8): 1 fail caught by canonical suite before device sync; fixed same cycle (740/0).

## v54.1 lessons (playbook v33→v34; PHASE 6A-FULL cycle-1 2026-12-26; owner words NEW-DEVICE TAKEOVER / DR-RESEED / RESUME / NEWS-VETO / FAKE-NEWS CAUTION / GUARDRAILS / KEEP BAR / RUBRIC HONEST)

Version-gap reconciliation disclosed (same pattern as v29-v31): session-level v53/v54 cycles did not bump playbook.md; this section writes the v54.1 deltas as playbook v34.

- **I-54.1 endpoint-placeholder contract**: a takeover directive carrying `<NEW_HOST>/<NEW_PORT>` placeholders is NOT credential delivery; R87/R94 no-guessing held and the probe tool shipped endpoint-parameterized (reads `.newendpoint` 600) so the owner delivery activates TA1-TB4 with zero re-coding. LESSON: parameterize takeover tooling on day one, before credentials exist.
- **I-54.2 honest mixed veto validation**: NV7 held-out (real Binance M5, IS 2025-01..06 / OOS 07..12) split verdicts — BTCUSDT FAIL (veto leg worsened DD 91→125R on a negative-expectancy probe rule), ETHUSDT PASS (DD 99→98R, expectancy +0.0108→+0.0116R). Pre-declared criterion applied verbatim: leg stays OFF until owner words; a FAIL on one symbol is not averaged away. LESSON: pre-declare the pass rule BEFORE the run, then let a mixed result be a mixed result.
- **I-54.3 on-chain live refresh hang**: the v52 collector (keyless free sources) hangs in the sandbox (~150s timeout kill). Fail-closed carried: features marked STALE-UNAVAILABLE, confluence cannot fire on stale data (R202), no fabricated "refreshed" state. LESSON: refresh jobs need per-source timeouts device-side; sandbox-side absence is disclosed, never papered over.
- **I-54.4 win-rate numerator bug caught pre-commit**: `np.mean([1 for r in R if r>0])` computes 100% whenever ANY winner exists (mean over a list of ones). Caught by inspection of the first run's impossible 100% WR at -3.1% expectancy; fixed to positive-count/n_trades before the artifact was committed. LESSON: an impossible statistic (WR 100% with negative expectancy) is a smell — check the statistic before trusting the verdict.
- **I-54.5 sentiment confluence is bidirectional**: a short against strongly positive news is ALSO a conflict (block), not a pass; the stricter-only confluence applies to both directions. Test expectation corrected, not the module.

## v54.3 lessons (playbook v34→v35; PHASE 6A-FULL-TAKEOVER cycle-1 2026-12-28; owner words TAKEOVER / DEPLOY ATS_BRIDGE / DR-RESEED / RESUME / MASSIVE RESEARCH / WALK-FORWARD / KEEP BAR)

- **I-54.6 d1 forming-bar lookahead (CRITICAL, mining):** `_d1_j` via searchsorted-right-1 on day-OPEN epochs returns the FORMING daily bar for intraday ts — its close is future info in replay. Proof: 100% of OOS rows referenced a forming bar; A/B on V10-000116: ZH ovl_tight pf 6.051→0.725, exp_R 1.679→**-0.227**; ZB pf 3.42→1.61; ZJ pf 3.58→0.78. 48 v1 "survivors" voided (artifact quarantined), corrected run: 10 survivors. Committed v54.1 E-series carries the same flaw on EC/EN/EJ/EF (12/17 survivors polluted; forward accrual unaffected — live runtime reads carry no future info). LESSON: a bar-index helper must ENFORCE completeness (open+dur <= ts), and any mining verdict that improves >2× after a semantics fix is a lookahead smell, not alpha.
- **I-54.7 supervise-before-build (device takeover ordering):** the pyzmq source build OOM-killed the standalone sshd because supervision hardening was sequenced AFTER deploys. LESSON: on any fresh container, FIRST write the sshd program stanza (stopasgroup, autorestart), THEN run memory-heavy builds (nice -n 19, single-job); ordering is part of the runbook, not an afterthought.
- **I-54.8 pointer- events rejected by x11vnc (rescue constraint):** on the ejtraderLabs image the x11vnc drops clients that send PointerEvent (deterministic; keyboard + framebuffer read fine). WM-less session ⇒ keyboard has no focused target ⇒ no shell via VNC. LESSON: VNC rescue feasibility must be probed BEFORE it is needed; the only reliable recovery is supervised sshd + owner Restart-only.

## v56.1 lessons (playbook v35->v36; PHASE 6C-FULL cycle-1 2026-12-28; owner words RECOVERY / COMPLETED-BAR FIX / RE-QUALIFY / BIND 10 / SIX-F / BORROW ATL / MASSIVE RESEARCH / WALK-FORWARD / KEEP BAR)

- **I-56.1 completed-bar as a canonical module (R220):** after I-54.6, high-timeframe reads were centralized in `v561_completed_bar.py` (last CLOSED bar only, shift semantics) with negative-control + parity pins; every new family must consume the canonical module, not re-derive d1 state. LESSON: a semantics fix that changed survivors by 4x must be enforced by construction, not by review.
- **I-56.2 re-qualify-before-bind (R221):** the 8 I-54.6-voided E-series cells were retired VERBATIM and the corrected 9 re-bound only after the corrected-module re-qualification; survivors mined under a fixed defect get re-qualified, not grandfathered.
- **I-56.3 defense layers need ON-vs-OFF held-out proof (R222):** six-F layers F1/F2/F4 proved edge damage on held-out legs -> ALL stayed MONITOR_ONLY (F1 PASS 5/17, F2 PASS 8/17, F4 FAIL 17/17, F3 NOT_EVALUABLE_NO_VOLUME disclosed). LESSON: an anti-trap layer that fails ON-vs-OFF is itself a trap; enforcement stays OFF until proven.

## v55 lessons (playbook v36->v37; PHASE 7A-FULL cycle-1 2026-12-28; owner words RECOVERY / ALL BINDS / ACCRUAL / FIRST-CONFIRM / TRUST DOSSIER v8 / DEMO READINESS)

- **I-55.1 device MT5 binaries can be git-LFS pointers (device FATAL root cause):** every exe under /root/Metatrader was a 133-134-byte LFS pointer (`version https://git-lfs.github.com/spec/v1 oid sha256:...`) — the template image never ran `git lfs pull`. Restored from the source template repo with size-match + sha256sum -c verification against the pointer OIDs; ex5 compile then produced 0 errors. LESSON: on image-derived MT5 devices, verify binary size + sha BEFORE blaming wine.
- **I-55.2 pusher auth is part of the device contract:** a fresh device clone commits state but CANNOT push (no credential helper) — commits pile locally and origin diverges silently until the R156 alert. Healed with a credential helper reading the 600-perm .env (no secrets in git config, none in the helper file). LESSON: push-gate heal includes AUTH heal, not just remote freshness.
- **I-55.3 divergence reconcile = stash runtime, rebase state, push, pull:** device state commit (23f1be4, parent 7f117d3) vs origin pin commit (7176a53, parent 7f117d3) — stash tracked runtime mutations (shadow/inbox/cache manifests), rebase the state commit onto the pin, push, then let the pusher resume. LESSON: state commits and code pins will diverge by design; the reconcile order (stash -> rebase -> push) preserves both without force.
- **I-55.4 live chaos drill beats tabletop:** killing the executor child mid-session and watching supervisor restart it with pinned binds, intact counters, no orphans, no OOM proved the recovery chain better than any assertion. LESSON: schedule one live child-kill drill per cycle (process loop, R97-safe) while the owner is not mid-deployment.
- **I-55.5 fresh-clone env-fails are a disclosure class, not regressions:** the suite shows 839 passed / 20 failed on a fresh clone because historical series files are not committed (stateful sandbox had them); baseline diff (pristine HEAD vs patched) is the ONLY honest way to attribute failures. LESSON: always run the pristine-HEAD baseline before claiming zero regressions; publish both numbers.
- **I-55.6 prereg-first ordering is provable via git:** RE1 prereg sha16 83072f599e4db882 was frozen BEFORE the mining run and the bind re-used the same sha asserts at executor spec load. LESSON: sha-pin the prereg and assert it wherever the survivors are consumed (staging file + executor + tests).

## 29. v58 addendum (cycle-1, 2026-12-28) — playbook v20 -> v21

- Comprehensive backtest ALL pairs (R214): 888 cells = 12 registry-native families x 74
  symbols (26 FX + 30 crypto + 4 metals + 14 indices), d1, frozen tuple VERBATIM.
  61 pre-BH cell passes, 27 BH survivors — all ENGINE-UNVALIDATED (d1 replay gap-fill
  semantics never validated; registry has zero d1 scenarios). Pooled promotion bar:
  0/12 families PASS. Lesson: d1 findings are untrusted until a gap-adjusted replay
  prereg exists; occurrence floors (n>=50) dominate daily-bar failures (KEEP BAR).
- Massive mining N=10000 (R215): 10 NEW F-series predicates x 4 ks x 250 zero-overlap
  bases => 23 gate-passers => **5 BH-FDR survivors** (first FDR-level survivors of the
  campaign: FFvollevel_midlo + FHskew_neg on NSXUSD m30; FDupfrac_midlo + FHskew_flatneg
  + FIacc_hot on USDJPY m15 atr_trail_trend D1BIAS bases). Staged INERT + FORWARD-ONLY.
  Lesson: FDR-level survivors emerge at N=10000 with engine-VALIDATED tfs; concentration
  (2 bases) disclosed; target >=100 NOT met (5), verbatim.
- Accrual economics: measured 15.14/day across 9 near cells; MT5/wine exit 2026-12-28
  18:28 device-local PAUSED accrual (near-cell counters 0 post-crash); ETAs frozen,
  day-for-day slip. Lesson: device-plane health is the accrual bottleneck, not code.
- Portfolio/risk: p_ruin 0.9061 refuse stands; stress 2x-adverse ruin 1.0; exp_R
  -0.0334 net-negative guard — capital LOCKED unchanged.
- Carry adjudication: v58 carry numbers (rubric 92.9 / tests 692/0 / composition 338 /
  audit 116 / fwd=21 / K-002 n=17 / H34 n=11) are STALE vs repo actuals (88.5 / 859+/0 /
  394 counters-tracks / seq149 / fwd=9 / n=21 / n=9) — repo actuals govern, verbatim.

## 30. v62 addendum (cycle-1, 2026-12-29) — playbook v21 -> v22
Owner words: BRIDGE VERIFY / BOOT-STABILITY / ACCRUAL RESUME / GATE MONITOR / FIRST-CONFIRM / A REJECT / DEMO PRE-STAGE VERIFY / KEEP BAR / RUBRIC HONEST.

Failure-atlas additions (verbatim evidence, no folklore):
- **Inbound-plane death with live egress** (I-62.1): container up, pusher/collector streaming, but SSH banner EOF-at-edge + VNC dead within (12:47Z,14:27Z] — signature: TCP edge accepts in <0.15s then immediate EOF on ALL proxy planes. Detection: raw-socket banner probe (paramiko banner check alone can mask the signature). Triage: verify EGRESS alive first (pusher commits) before declaring DEVICE_DARK — the v39 "DEVICE_DARK" label would have been WRONG here; correct label is DEVICE_SSH_DARK (control plane only).
- **Device-ephemeral fixes regress** (I-62.2 root cause of recurrence): boot-stability fixes that live only in /root/*.sh + /etc/supervisord.conf are lost on re-image/volume reset. Rule: every durable device fix must be REPO-OWNED (scripts/device_boot/) + idempotent-applied + pin-tested from the sandbox.
- **Executor output can go stale while rc=0** (I-62.3): service heartbeat executor_rc=0 + fresh generated_utc counters do NOT prove cell-snapshot freshness; ALWAYS cross-check cells_v14.jsonl mtime + per-cell forward_bars growth vs raw-bar freshness (this cycle: cells silent 3h+ while bars fresh 0.5h). Rc=0 is necessary, never sufficient.
- **Logging without dedup grows unbounded** (I-62.4): postmortems re-appended +4 identical rows per run (+240/h, 17,229 rows). Every append-only sink needs a key-dedup invariant + size guard (ZA1 90MB tail-rotation caught the GH side; the device-side dedup fix remains open).
- **R228 claim discipline held under pressure**: accrual resume was the mission headline, but bridge unverified + executor stale => measured signals/day published as 0 with NO accrual claim. Publishing the honest zero beat carrying the mission's expected number.

Carried verbatim from this cycle: pass-set=4 (walk-forward owner-granted) governs first-confirm; demo gate ladder blockers enumerated in TRUST_DOSSIER_v11; KEEP BAR everywhere (strict P7 conjunction governs); no scheduled tasks created (R97); sandbox-side device-domain mutations from rehearsals reverted to HEAD (provenance guard, 3N-IG1 pattern).

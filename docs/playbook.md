# ATS RESEARCH PLAYBOOK — validated lessons, honest zero, viable set, risk plan
(v32.1 P6 deliverable; owner-readable; every number traces to a committed artifact)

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

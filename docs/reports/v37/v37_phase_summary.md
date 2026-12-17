# PHASE 3B (v37) — CYCLE-2 SUMMARY — DEEP FORENSICS + HPO + REGIME + STRESS + BRIDGE

- generated_utc: 2026-12-17T23:1xZ (device clock ref)
- Mission directives executed in order, none skipped; all artifacts committed;
  PASS SET remains **0**; forward counters unchanged in counted tracks (E5/F2, all others 0
  at bind); demo trades 0; historical 8,125,655 never summed; no orders placed anywhere.

## AC1 — B-pool forensic autopsy → **VERDICT: RETIRE**

- Engine-exact rebuild re-verified 1:1 against the frozen v36 gate artifact
  (`v36_trackb_pool_trades.json`): pool n=34, WR 23.53%, PF 0.4441, expR −0.3948R, ΣR −13.42R,
  max loss run 10, equity trough −18.19R.
- Segmentation (frozen net_r): 12–16 UTC n=15 PF 0.1549; ADX≥25 entries n=12 PF 0.0285;
  ATR-Q1 n=7 PF 0.0; CHFJPY m15 n=6 all full stop-outs; XAGUSD V10-022208 n=16 PF 0.34 with
  COT z −1.9458 on every entry (contra-crowd, long-only).
- Positive pockets exist (16–20 UTC PF 2.22 n=13; ADX<20 PF 1.52 n=10; cell V10-022223 PF 1.57 n=8)
  but NO counterfactual removal lifts pool PF ≥ 1.0 (best 0.8418) → pre-declared rules → RETIRE.
- SYSTEM FINDING (verbatim): `merged_cot_file()` inverted the PAIR2COT map — every merge added
  "+0 forward weeks" since v14; the fresh collector COT feed (through 2026-12-14) was never merged;
  deployed CGATE data was stale (2025-12-30 vintage). Counted-data impact verified ZERO
  (track_n_trades_forward=0; no other CGATE cells). Fixed in `scripts/v14_executor.py` this cycle;
  device refreshed; post-refresh merge adds +166 forward weeks.
- Funding proximity: NOT_AVAILABLE for FX/metals (engine funding store is crypto-only) — disclosed, not fabricated.
- Exit-drift disclosure: 17/34 trade exits drifted after the v36 snapshot (live bars grow);
  the frozen snapshot remained the verdict basis; entries verified 1:1 per cell (all verified).
- Deliverables: `docs/reports/v37/b_pool_forensic_report.md`,
  `data/forward/reports/v37_ac1_b_pool_forensics.json`. track_b_status left ACTIVE — state
  mutation is an owner decision (menu in the report §7).

## AC2 — Nested-CV HPO (Tracks M & N), exactly 500 configs per track

- Dataset constraint discovered verbatim: Yahoo 30m rejects windows older than ~60d (HTTP 422 on
  every older chunk). Also SI=F h1 via a single 360d request returned 0 rows (recovered via 90d
  chunks; final: XAUUSD h1 11,495 bars, XAGUSD h1 11,491 bars, both 2024-12-17 → 2026-12-17).
  PRIMARY dataset = h1 2y (grids in h1 bars ≈ half the m30 count; TF-variant study, disclosed).
- Harness: engine-exact clone primitives (VALIDATED identical to engine at defaults:
  mask/primitive/CGATE all True), purged+embargoed expanding walk-forward (7 segments, 4 OOS
  folds, 48-bar embargo, 400-bar context), inner-val selection ONLY (OOS never used for ranking),
  engine cost model, seeded (rng 37) 500 unique configs per track, checkpoint/resume.
- **Track M: 0/500 survivors** under the pre-declared strict bar (any fold PF_OOS < 0.95×PF_IS).
  Min-fold degradation diagnostic: 347/500 pass a min-fold basis (diagnostic only, NOT the bar).
  IV-optimal neighborhood = the frozen-equivalent params (n_break 10, retest 6, ADX<20, be1r_t) —
  supports the frozen cell design. Nested per-fold re-selection: f1 OOS PF 1.87, f2 6.06,
  f3 1.01, f4 0.30/DD 27.9R (Sep–Dec 2026 regime break for gold breakouts).
- **Track N: 0/500 OOS-robust** — structural, by design: XAG leveraged-money z turned negative
  Oct-2025 → Dec-2026 (monthly table in artifact), so the long-only CGATE stands down in every
  later fold (OOS n=0 = no harm, no trades). IS evidence (268–494 gated trades) concentrated in
  the 2025 z-positive window. Forward expectation for TRACKN-001 accrual: near-zero trades while
  z<0 (z currently −2.02).
- Artifact: `data/forward/reports/v37_hpo_survivors.json` (honest zeros recorded verbatim)
  + full per-config results `data/battery/v37/hpo_results_{M,N}.json`.

## AC3 — Regime clustering & regime-aware execution

- GMM(k=3, diagonal, EM) + Gaussian HMM(k=3, Baum-Welch), features = vol-rank/ADX/COT-z,
  fit on the first 60% only; CAUSAL probabilities (GMM point density, HMM scaled forward).
  First attempt diverged (NaN in first-250-bar pct_rank) — fixed with disclosed neutral fill.
- Track M deltas (exact, full 2y h1): static PF 1.6736 / maxDD 48.5R → GMM stand-down
  (P(shock)>0.70 at entry): PF 3.4322, 102/134 entries dropped → HMM half-size: PF 2.0085.
  OOS (last 40%): static PF 0.673.
- Track N deltas: gate dominates; regime-aware variants ≈ static (stand-down drops 0 — entries
  already COT-selected); HMM half-size slightly degrades (PF 1.57 → 1.45).
- Artifacts: `data/battery/v37/ac3_regime_{M,N}.json`.

## AC4 — Execution stress ("Black Swan") — ALL VARIANTS DOWNGRADED TO RESEARCH-ONLY

- Pre-declared shock model: vol-skewed slippage 1–5 pips/side (XAU pip 0.1, XAG pip 0.01),
  5% partial fills (net_r×0.5), 2%/day disconnects (3-bar blackout; entries skipped; exits
  delayed to reconnect close — stop/TP touches during blackout do NOT execute). 25 seeds/config.
- Pre-declared gates: PF > 1.2 AND maxDD < 15% at the engine RISK 1% equity basis
  (0.10% rung walk reported alongside — it cannot breach 15% below ~150R DD and is therefore
  not the gate basis). DOWNGRADE rule: any seed DD ≥ 15% OR median PF ≤ 1.2.
- Results: M base median PF 1.5292 / worst DD 38.82% → pass_rate 0.00 → DOWNGRADED.
  N base median PF 1.4537 / worst DD 27.88% → DOWNGRADED; all N HPO-tops DOWNGRADED
  (median PF 0.62–0.96). NOTE the DD breach is driven by the 1% basis (static clean DD at 1%
  is already 38.8%/27.9%); at the 0.10% pre-registered rung the same paths sit ≈3–4% — the
  basis sensitivity is disclosed explicitly, the strict pre-declared verdicts stand.
- Artifacts: `data/battery/v37/ac4_stress_{M,N}.json`; simulator = `scripts/v37_ac4_stress.py`.

## AC5 — MT5 bridge preparation & paper-trading harness

- `scripts/mt5_bridge_v1.py`: production-ready adapter — PAPER-first (V8: real MetaTrader5 path
  fully drafted but gated behind allow_real=True AND ATS_ALLOW_REAL_ORDERS=1), idempotent orders
  via persisted client-order-id ledger (dedupe returns the ORIGINAL result, no re-send),
  spread-shock guard (>2× 20-day mean, seeded from 74 REAL broker spread snapshots in
  /root/src/broker_spread_snapshots.jsonl), stale-quote guard, daily cap + loss-pause
  (engine LIMITS mirror), heartbeat sequence, R19 graceful shutdown (exact-PID discipline,
  no pkill).
- Paper loop (tick replay): ticks SYNTHESIZED from m15 stores (no tick archive on device —
  verbatim disclosure; conservative intrabar order), m30 bars derived with the engine's 1800s
  left-closed rule; strategy = TRACKM-001 base (V10-002209, engine-exact primitive+masks+costs).
  1017 m30 bars replayed; 5 signal bars seen, 4 suppressed by open/pending position state,
  1 entry armed and filled at the m30 open; 41 heartbeats; IDEMPOTENT_DEDUPE demonstrated
  (resend → original result, ledger unchanged); SPREAD_SHOCK demonstrated (0.60 vs 2×0.169
  abort); R19 SHUTDOWN_COMPLETE marker.
- Deliverables: `data/forward/reports/paper_trade_log_v37.txt`, `data/battery/v37/ac5_paper_summary.json`.

## AC6 — Integrity + report + pushes

- Bounded device fetch: 55 files, sha256 d5bfe34e1426c15bbc1b95db7f6a54ecc2a301469673282e6d2479db74d4a03e (verified).
- **v37 integrity suite: 47/47 PASS** (`docs/reports/v37/v37_integrity_result.json`) —
  carried markers (historical constant, never-summed, demo 0, research 51 C-never-counts,
  53 scenarios, L2/M/N membership authority, all binds verbatim, monotonic counters,
  no-double-count all tracks, freshness, canonical interpreter, PID exactness audit) +
  v37 additions (AC1 verdict recorded with frozen-artifact equality, B-pool artifact intact,
  hpo artifact honest zeros, paper-log completeness, COT fix pending-expected pre-refresh,
  PASS SET zero unchanged).
- P1 SPRT regen (ROOT resolution fixed — was hardcoded to an agent checkout path, broken for
  fresh clones/device): all tracks HOLD, no CONFIRM/REJECT; closest WR-confirm V10-024378 n=5
  distance 2.989 (bounds ln_A 3.4657 / ln_B −1.5841).
- Device refresh with this commit; post-refresh verification of executor cycle + COT merge
  (+166 weeks) logged in the session log.

## Honest negatives / no-fabrication ledger

1. Track M HPO: zero survivors under the strict bar (recorded as zero; no bar lowering).
2. Track N HPO: zero OOS-robust configs (COT regime; gate stands down by design).
3. AC4: all stress-tested variants RESEARCH-ONLY under the pre-declared 1%-basis gates.
4. Yahoo 30m >60d unavailable (verbatim 422s); SI=F 360d single-request empty (worked around,
   verbatim logged).
5. No true tick archive on device (paper loop uses synthesized ticks — disclosed).
6. B-pool autopsy: funding proximity NOT_AVAILABLE (FX/metals), COT z stale-vintage disclosed.
7. PASS SET = 0. forward_demo_trades = 0. No orders. No promotion. STOP after cycle-2.

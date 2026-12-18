# v45.1 GB5 PREBUILD PROMOTION DOSSIER — Track T2 — collector-unlocked lead-lag cells (v43 EA1)

STATUS: **PREBUILD — NOT A PASS. PASS SET=0.** Forward metrics below are
as-of-snapshot values or placeholders; the live dossier is auto-filled at
fire time from dossiers_autofire/ WITHOUT inventing anything. NO promotion
without owner words (R25). Registry table of StrategyAfterPassedBackTest.md
is NOT touched (populate ONLY on promotion).

Owner words in force (v45.1, 2026-12-19): AUTHORIZE PORTFOLIO / DEMO READINESS;
CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set>0.

## 0. Identity and pre-registration

- Track: track_t2 (7 cells)
- Prereg refs: docs/preregistration/track_t2_prereg_v43.md (sha16 7d31c8d9144bb1ea); v40 BA1 prereg (sha16 6f1a1100fe92c601)
- Bind: OWN forward_start UNBOUND until first post-patch cycle observed verbatim (lesson-26 two-deploy).

## 1. Gate bundle (verbatim, unchanged)

- P1 SPRT prereg docs/preregistration/p1_sequential_v32.md VERBATIM:
  P0 0.50 / P1 0.55 / alpha .025 / beta .20 (bounds LN_A +3.4657 / LN_B
  -1.5844) / Delta_R .10 / sigma 3.0 default / min-n 30 / DD-breach=REJECT.
- DD gate: max_dd_pct <= 15.0 at the pre-registered rung (P1 DD-breach=reject,
  declared verbatim in docs/bridge/v39_checkpoints/03_AE3_a_forensics.md).
- PF gate: profit_factor > 1.2 at fill.
- Ruin (R17): ruin < 1% with REAL tail (D1 be1r_t tail p5 -6.32R disclosed).
- Stress (v37 AC4 pre-declared): PF>1.2 AND DD<15% at RISK 1% basis under
  vol-skew slippage 1-5 pips + 5% partial fills + 2%/day 3-bar disconnects.
- FULL B6 bar: cost-inclusive + >=2 symbols + >=2 regimes
  (StrategyAfterPassedBackTest.md update protocol).
- n>=30 per cell before any per-cell verdict; sequential never relaxes bars
  (R24); C3 PBO-aware gate + R14 rider where the track prereg states it.

## 2. Cells and current forward status (as-of committed snapshot)

  - counters.json snapshot (generated_utc 2026-12-18T10:29:30Z) does not carry track_t2 (cells enqueued later or unbound) -> status NOT_IN_SNAPSHOT (never guessed; device recomputes each cycle)

Historical OOS evidence (verbatim from the executor cell table):
  - TRACKT-002-LLSPX-V10-017850-k4 | lead SPXUSD k=4 | hist OOS filtered: n=73 PF=7.4958 expR=3.9431R DD@rung=3.59% | base PF 4.999
  - TRACKT-003-LLBTC-V10-017850-k12 | lead BTCUSDT k=12 | hist OOS filtered: n=76 PF=6.4081 expR=3.6606R DD@rung=3.77% | base PF 4.999
  - TRACKT-006-LLEUR-V10-017853-k12 | lead EURUSD k=12 | hist OOS filtered: n=99 PF=2.4844 expR=1.1558R DD@rung=2.71% | base PF 1.454
  - TRACKT-007-LLEUR-V10-017853-k24 | lead EURUSD k=24 | hist OOS filtered: n=114 PF=2.8646 expR=1.2891R DD@rung=2.75% | base PF 1.454
  - TRACKT-008-LLEUR-V10-005713-k4 | lead EURUSD k=4 | hist OOS filtered: n=51 PF=10.7397 expR=2.1255R DD@rung=0.71% | base PF 6.7628
  - TRACKT-009-LLJPY-V10-024378-k4 | lead USDJPY k=4 | hist OOS filtered: n=126 PF=5.5326 expR=1.3753R DD@rung=0.93% | base PF 4.4593
  - TRACKT-010-LLSPX-V10-005713-k4 | lead SPXUSD k=4 | hist OOS filtered: n=55 PF=9.538 expR=2.0428R DD@rung=0.51% | base PF 6.7628

- Filter semantics: collector-unlocked v40 BA1 survivors (universe mappings + VERIFIED h1-from-m1 derivation; feature path _load_h1_feature_series closed/aligned trim; zero counted-data impact disclosed pre-result; prereg sha16 7d31c8d9144bb1ea).

## 3. Confirm path (auto-fire; R50/R25)

- Auto-fire: scripts/v38_ad8_autofire.py (hourly, device) computes the
  bundle from LIVE data and writes dossiers_autofire/ + v38_autofire_latest.json.
- v44 gate-actions (scripts/v44_gate_actions.py, hourly) pre-stages the track's
  confirm/reject action (R50: fires ONLY on the live cross; never pre-applies).
- On CONFIRM: full dossier auto-filled from live data + PROPOSE via Telegram.
  PROPOSAL ONLY — promotion NEVER automatic (R25); owner words required.
- On REJECT: executor excludes via the state-side retirements.json switch
  (counters FROZEN, never rewritten; composition line reflects exclusion).

## 4. Sizing and portfolio

- Demo/shadow sizing rung 0.25%/trade, live 0.10% pre-registered rung
  (docs/live_readiness/01_capital_allocation.md; GB2). Portfolio heat + ruin
  budget per docs/preregistration/v45_portfolio_prereg.md (GB4).
- Evidence namespace unchanged: forward counters recompute-only; NEVER summed
  with the historical 8,125,655 replays (never_summed).

## 5. Retirement trigger (pre-declared)

- v39.1 P1: at the first n>=30 checkpoint, DD@rung > 15% -> cell REJECTS
  automatically; retirement via state-side retirements.json (v44 gate-actions,
  R50 live-cross only; counters FROZEN, never rewritten).
- Track-level: the track's own prereg retirement clauses apply verbatim.

## 6. Decision protocol at fill

- CONFIRM-CANDIDATE flag from auto-fire is REQUIRED but NOT sufficient.
- Dossier fill + owner proposal only; CONNECT MT5 requires pass-set>0 (currently 0).

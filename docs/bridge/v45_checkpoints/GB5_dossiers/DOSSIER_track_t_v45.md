# v45.1 GB5 PREBUILD PROMOTION DOSSIER — Track T — lead-lag co-movement conditioned cells (v41.1 CA1)

STATUS: **PREBUILD — NOT A PASS. PASS SET=0.** Forward metrics below are
as-of-snapshot values or placeholders; the live dossier is auto-filled at
fire time from dossiers_autofire/ WITHOUT inventing anything. NO promotion
without owner words (R25). Registry table of StrategyAfterPassedBackTest.md
is NOT touched (populate ONLY on promotion).

Owner words in force (v45.1, 2026-12-19): AUTHORIZE PORTFOLIO / DEMO READINESS;
CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set>0.

## 0. Identity and pre-registration

- Track: track_t (5 cells)
- Prereg refs: docs/preregistration/trackT_leadlag_v40.md (v40 BA1; sha16 6f1a1100fe92c601)
- Bind: OWN forward_start UNBOUND until first post-patch cycle observed verbatim (lesson-26); nothing counts before.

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

  - counters.json snapshot (generated_utc 2026-12-18T10:29:30Z) does not carry track_t (cells enqueued later or unbound) -> status NOT_IN_SNAPSHOT (never guessed; device recomputes each cycle)

Historical OOS evidence (verbatim from the executor cell table):
  - TRACKT-001-LLXAU-V10-017853-k24 | lead XAUUSD k=24 | hist OOS filtered: n=142 PF=1.7597 expR=0.7577R DD@rung=5.77% | base PF 1.454
  - TRACKT-004-LLXAG-V10-017850-k12 | lead XAGUSD k=12 | hist OOS filtered: n=93 PF=9.7498 expR=3.3577R DD@rung=2.65% | base PF 4.999
  - TRACKT-005-LLXAG-V10-017850-k24 | lead XAGUSD k=24 | hist OOS filtered: n=89 PF=8.9905 expR=3.539R DD@rung=2.26% | base PF 4.999
  - TRACKT-011-LLXAU-V10-002209-k4 | lead XAUUSD k=4 | hist OOS filtered: n=60 PF=3.1076 expR=1.1371R DD@rung=0.94% | base PF 2.3553
  - TRACKT-012-LLXAU-V10-002209-k24 | lead XAUUSD k=24 | hist OOS filtered: n=54 PF=3.8197 expR=1.2696R DD@rung=0.83% | base PF 2.3553

- Filter semantics: lead h1 k-bar return side-aligned > 0 at entry (v40 BA1 prereg sha16 6f1a1100fe92c601, frozen; entry-side only, R15).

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

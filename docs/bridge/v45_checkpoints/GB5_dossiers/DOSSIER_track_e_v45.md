# v45.1 GB5 PREBUILD PROMOTION DOSSIER — Track E — regime/session-gated variants (v27.1)

STATUS: **PREBUILD — NOT A PASS. PASS SET=0.** Forward metrics below are
as-of-snapshot values or placeholders; the live dossier is auto-filled at
fire time from dossiers_autofire/ WITHOUT inventing anything. NO promotion
without owner words (R25). Registry table of StrategyAfterPassedBackTest.md
is NOT touched (populate ONLY on promotion).

Owner words in force (v45.1, 2026-12-19): AUTHORIZE PORTFOLIO / DEMO READINESS;
CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set>0.

## 0. Identity and pre-registration

- Track: track_e (5 cells)
- Prereg refs: docs/preregistration/trackE_v27.md
- Bind: forward_start bound to the 2026-12-16T20:50:08Z refresh cycle (v28.1 integrity fix, disclosed verbatim in executor).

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

  - cells (5): V10-023912, V10-024378, V10-005713, V10-016567, V10-002209
  - forward n (as-of 2026-12-18T10:29:30Z): 5 (all n<30; no verdict possible yet)

- Family: regime/session-gated variants of registry bases (5 cells; gate artifacts data/battery/tracke_b2_sweep.json; shuffle-attribution leg PASSED for these 5).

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

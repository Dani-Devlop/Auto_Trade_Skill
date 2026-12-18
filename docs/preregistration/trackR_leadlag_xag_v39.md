# PRE-REGISTRATION — Track R (XAU h1 24h-return trend-alignment filter on V10-017850) — v39.1 (3D.1 AE4)

Frozen 2026-12-18 BEFORE any forward accrual. Source: FROZEN mining pre-registration
`data/preregistration/v39_mining_prereg.json` (sha16 ab0661bac577e3e2, committed ea8dd9e BEFORE
eval); survivor record `data/battery/v39_ae4_mine.json` trial `F1-V10-017850-k24`.
Owner words: NEW-FEATURE MINING (this message). No bar lowering. No orders.

## Cell

- Cell id: **TRACKR-001-LL2-XAGUSD** (COUNTED cell, own counter, own bind).
- Base: registry V10-017850 (XAGUSD h4 pullback_ma__p1__be1r_t__long) copied VERBATIM; the ONLY
  change is the id (R15 — entry-side filter, exits untouched).

## Overlay (the ONLY change)

- Filter (frozen rule F1-k24): keep a base entry iff `side * ret(XAU h1 close over k=24 bars,
  at/before the entry bar ts) > 0` — trend alignment between gold's 24h momentum and the trade
  direction. Missing/insufficient XAU h1 feature → entry dropped (structural, disclosed).
- Feature-timing convention: h1 bar whose ts <= entry bar ts, using that bar's close — the SAME
  convention as the engine's Track G f4 and the mining harness (disclosed).
- No learned weights, no parameters beyond the pre-registered k=24.

## Frozen evidence at registration (mining gate, all legs pre-declared)

| Leg | n | PF | notes |
| --- | --- | --- | --- |
| base OOS | 121 | 4.999 | registry walk-forward OOS |
| filtered OOS | 76 | 16.3527 | keep rate 0.6281 (LOW CADENCE: XAG h4 ~121 base OOS trades per 6-month OOS span) |
| cost-2x | 76 | pass (>=1.5, expR>0) | engine cost model, mult 2.0 |
| shuffle-attribution | 76 | shuffled PF < filtered PF | keep-mask permutation, seed 1234 |
| p_t | — | <=0.05 (BH rank within 47 valid) | BH-FDR alpha .05 within the 48 declared tests |
| gate | — | PASS + BH reject | frozen v36 gate verbatim |

- Mechanism evidence (disclosed counterfactual on the 11 forward A trades, NOT a verdict): the
  filter would have dropped ALL SIX 12-14 crash-leg losses (XAG 24h ret -0.018..-0.042 at those
  (+0.007) at the 12-15 winners — direction-consistent behavior, device forward stores, verbatim (counterfactual on R base trades NOT computable: base 017850 had 0 forward trades).

## Forward confirmation plan

- Executor scenario TRACKP-001-LL2-XAUUSD appended as a COUNTED cell with own counter
  track_r_trades_forward + track_r_cells_forward, own bind (lesson-26 mechanical bind on first
  observed post-patch cycle), NO change to existing cells; select_scenarios 39 -> 41 (same patch as Track P).
- Verdict path unchanged: P1 SPRT (bounds +3.466/-1.585, min-n30, DD-breach=reject, sigma default
  3.0), FULL B6 bar incl cost-2x + shift1 + shuffle + C3 PBO-aware gate (R14 rider: if family PBO
  >0.5 at promotion review => n>=300 + deflated), ruin<1% with REAL tail.
- Disclosures: the XAG h4 entry stream is independent of Track A (different symbol and TF); cadence is LOW (h4 + 62.8% keep rate) — n>=30 verdict floor will take months, UNDERPOWERED risk flagged in AE2-style monitoring;
  construction); the family PF level is subject to the FULL forward bar (no battery credit).

# v27.1 B1 — TRACK E PRE-TEST GATE (cycle-1): HONEST ZERO — 0 of 5 eligible, none enqueued

Owner word in force: AUTHORIZE TRACK E PREREG (R13 gate still applies: never enqueue without gate pass).
Result: **Track E cycle-1 = 0 cells**. PASS SET remains 0. No pre-reg doc created (nothing to register —
admission gate failed for every candidate). All evidence below is battery-faithful (see fidelity proof).

## Mining (v11 battery, 29,586 rows / 5.5M trades, 51 families, 0 pass_full_bar — honest zero at family level)

Ranked beyond the 3 tracked families (pullback_ma__p1__be1r_t__long = Track A; squeeze_break__p1__mm__long +
vol_breakout_lowvol__p0__R3__long = Track B) by FULL-bar legs at native TF (n>=200, WR>=0.55, PF>=1.5 @1x and
@2x costs, DD<=15% at rung, >=2 regimes; stored v11 stats):

| rank | family (niche scenario) | n | WR | PF@1x | PF@2x | bars/7 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | double_bb__p1__be1r_t__long (V10-004543 XAUUSD m30) | 1567 | 0.565 | 1.651 | 1.586 | 6/7 (sym=1) |
| 2 | sr_test_hold__p1__be1r_t__long (V10-022785 XAUUSD h1, regime=trend) | 776 | 0.602 | 2.052 | 1.980 | 5/7 (sym=1) |
| 3 | profile_extreme_fade__p1__be1r_t__long (V10-017311 CHFJPY m15) | 586 | 0.572 | 1.728 | 1.563 | 6/7 (sym=1) |
| 4 | round_number_fade__p0__be1r_t__long (V10-019306 CHFJPY h1, ny, range, CGATE) | 531 | 0.573 | 1.671 | 1.575 | 6/7 (sym=1) |
| 5 | sr_test_hold__p0__be1r_t__long (V10-022475 SPXUSD h4, london) | 222 | 0.631 | 1.881 | 1.760 | 5/7 (sym=1) |

Preliminary BH-FDR (p = 1 - PSR_no_deflation, stored v11 OOS): V10-004543 0.000, V10-022785 0.0008,
V10-017311 0.0139, V10-019306 0.0513, V10-022475 0.0742 → 3 survive BH-FDR(q=0.05, N=5).

## Data fidelity (sha-verified restore, bounded)

Original battery series (data/universe/histdata per-year m1, 2024-01..2025-12) were lost to sandbox recycle.
Bounded restore (v27.1 cycle-1): re-fetched XAUUSD + CHFJPY m1 2024+2025 via the verified histdata route
(scripts/p2d_histdata.py), re-derived m5/m15/m30/h1/h4/d1, and **sha256-12 VERIFIED byte-identical** to the
battery manifest for all 4 m1 files AND all derived TFs (m15/m30/h1/d1) — `ALL SHA MATCH: True`.
Manifest kept 44/44 entries; coverage_histdata.csv restored from HEAD (script had truncated it to 4 rows —
fixed same session, verbatim). SPXUSD NOT restored (2026 fetch fails upstream; battery window 2024-25 only
anyway) → V10-022475 judged on stored v11 stats only, disclosed.

First gate attempt ran on data/historical stores (43-day windows) and produced NON-reproducing stats
(XAUUSD h1 pf 1.437 vs battery 2.0521) — **discarded, never used for any admission decision**; loader switched
to vb.load_series (battery-faithful) after sha restore. Verbatim lesson: never gate on substitute series.

## Fidelity proof (fresh re-run on sha-exact data vs battery cell rows)

| scenario | fresh n/WR/PF (full) | battery n/WR/PF | OOS n / PF fresh vs battery |
| --- | --- | --- | --- |
| V10-004543 | 1567 / 0.565 / 1.651 | 1567 / 0.5654 / 1.6511 | 388 / 1.712 vs 1.712 |
| V10-022785 | 776 / 0.602 / 2.052 | 776 / 0.6018 / 2.0521 | 196 / 1.895 vs 1.8946 |
| V10-017311 | 586 / 0.572 / 1.728 | 586 / 0.5717 / 1.7278 | 70 / 2.097 vs 2.0972 |
| V10-019306 | 531 / 0.573 / 1.671 | 531 / 0.5725 / 1.6712 | 85 / 1.586 vs 1.5864 |
| V10-022475 | (no local series — stored stats used) | 222 / 0.6306 / 1.8813 | 53 / 1.6813 |

EXACT reproduction on 4/5 — the gate machinery (unchanged v10 engine path) is battery-faithful.

## Gate results (P1-P5, artifacts data/battery/tracke_v27_gate.json + tracke_v27_results.json + oos pnl npz)

Admission basis (pre-registered in scripts/v27_b1_tracke_gate.py BEFORE results): N_confirm=1 per candidate
(Track A precedent; AD-017 — historical DSR at N=1 forbidden, disclosed at battery granularities verbatim);
BH-FDR q=0.05 across N=5; P2 expR>0 & PF>=1.5 @2x; P3 shift1 expR>0, shuffle-destroys-edge, params ±20% expR>0,
OOS halves both >0; P4 >=2 regimes & >=2 sessions (n>=10 each); P5 PSR_no_deflation>=0.90 + n_oos >= MinBTL_N1
(LdP alpha=5%, power=50%).

**ALL 4 runnable candidates FAIL on exactly ONE shared leg: P3 shuffle-attribution.** Shuffle (random-entry,
same frequency, same exits) keeps PF 1.3-2.0 and expR 0.25-0.67:
- V10-004543: shuffle_oos PF=1.319 expR=+0.249 (base OOS PF=1.712 expR=+0.292) → 15% degradation only
- V10-022785: shuffle_oos PF=1.956 expR=+0.671 (base 1.895 / +1.044)
- V10-017311: shuffle_oos PF=1.672 expR=+0.389 (base 2.097 / +0.472)
- V10-019306: shuffle_oos PF=1.385 expR=+0.341 (base 1.586 / +0.491) — also fails BH-FDR (p=0.0455),
  P2 PF@2x 1.488<1.5, P4 regimes<2 (range-gated cell is structurally single-regime — criterion note for future
  pre-reg design: regime-gated cells need multi-cell registration to satisfy P4), P5 MinBTL 85<86.
- V10-022475: BH_FDR fail (p=0.0742) on stored stats; no fresh P3 (no series) — FAIL regardless.
Passing legs (for the record): P2 0.5x/1x/2x monotone + PF@2x>=1.5 for the 3 BH-passers; shift1 expR>0 all 4;
params ±20% expR>0 all 4; OOS halves both positive all 4; PSR_no_deflation 0.985-1.0; MinBTL_N1 pass (39-66
vs n_oos 70-388).

## Finding (goes to ledger/anatomy — B3/B8)

The mined near-bar families' historical PF on long-only metals/FX over 2024-01..2025-12 is **not
entry-attributable**: random entries with the same exit structure (be1r_t BE-at-1R + 24-bar time stop) and
similar frequency capture comparable expectancy from trend beta (gold +~35% in window). The P3 shuffle leg
exists precisely to catch this; it did. Track A/B were admitted BEFORE this leg existed (owner-worded
admission, ±20%-only P3 era) — their forward cells remain the honest live test, but the same attribution
weakness now QUALIFIES interpretation of their historical pools (disclosure; NO pre-reg change, R10).

Actions taken per R13: Track E registry additions = NONE; executor scenario list unchanged; forward pipeline
untouched (R2). Track E stays empty; candidates remain documented here for future cycles (any entry-logic
change = NEW hypothesis, B3 cap <=20/cycle, full gate re-run incl. shuffle).

## Cost of cycle-1 gate (honest bookkeeping)

2 symbols x 2 years re-download (~16 MB zips, gitignored), sha-exact; 5 scenario re-runs ~2.2s total;
no strategy/config/registry/bar changes; device untouched.

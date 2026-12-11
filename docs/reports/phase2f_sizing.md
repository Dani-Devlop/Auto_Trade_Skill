# PHASE 2F — SIZING & GRANULARITY CORRECTION (v11) — report

Generated 2026-12-11 14:54 UTC. Bar UNCHANGED: WR>=55%, PF>=1.5, DD<=15% (at the chosen sizing rung), costs incl (v10 model + 2x sensitivity), >=200 occ, >=2 symbols AND >=2 regimes, OOS-DSR>0 at N_confirm=99, PBO disclosed. High-R low-WR families remain OWNER-PROPOSAL track only.

## Prereq verification (H0)

- remote HEAD `7b3c388` verified ancestor of origin/main; v10 funnel artifacts present with matched counts (29,586 registry / 19,324 base / 5,506,988 real replay trades / 3,996->471->136->99->38 candidates->0 promoted).
- v10 trades npz + raw bars were lost with a sandbox recycle. Raw bars re-acquired with the SAME committed scripts and verified sha256-12 byte-identical to the committed manifests BEFORE replay: histdata 44 pair-years (264 derived-TF hashes), Binance Vision 240 monthly files (+zips) and 40 full-span TF hashes, mismatches **0**.
- Replayed the 471 v10 stage-0 passer ids through the UNCHANGED v10 engine: **471/471 cells reproduce v10 metrics exactly** (n, WR, PF, exp_R, max_dd@1%, IS/OOS split, quarters, regime counts — v11_determinism.json verdict PASS). The sizing ladder therefore runs on trades proven identical to the v10 funnel.

## H1 — SIZING LADDER (risk-per-trade [1.0%, 0.75%, 0.5%, 0.25%], all <= user cap 1%)

Equity model identical to v10: eq_{i+1}=eq_i*(1+risk*pnl_i), trades ordered by entry ts. WR/PF/n are sizing-invariant (asserted identical at every rung). DD is EXACT per rung (full equity walk, not scaling). DD monotone-in-risk holds for all 51 families; dd(rung)/dd(1%) ratios disclosed per family in `data/battery/v11_sizing_ladder.json`.

### 38 stage-3 candidates — metrics at each rung (proposal table, H6)

WR/PF/n/syms/regs are rung-invariant. dd columns are %. DD rungs: 1.00% / 0.75% / 0.50% / 0.25%. maxDDok = largest exact 0.01%-grid risk with DD<=15% (headroom under the 1% cap; -1 = none).

| family | n | WR | PF | dd@1.00% | dd@0.75% | dd@0.50% | dd@0.25% | maxDDok | syms | regs | failed legs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `atr_trail_trend__p0__R3__long` | 696 | 0.342 | 1.508 | 35.521 | 27.8031 | 19.3408 | 10.0882 | 0.0037 | 1 | 2 | wr,symbols |
| `atr_trail_trend__p0__R3__long__D1BIAS` | 2530 | 0.339 | 1.422 | 48.9414 | 39.3846 | 28.2073 | 15.1689 | 0.0024 | 3 | 3 | wr,pf,dd_all_rungs |
| `atr_trail_trend__p0__R3__short__D1BIAS` | 2411 | 0.338 | 1.397 | 46.9321 | 37.757 | 27.0479 | 14.5574 | 0.0025 | 3 | 3 | wr,pf |
| `atr_trail_trend__p1__R3__long__D1BIAS` | 1891 | 0.346 | 1.484 | 63.0164 | 52.2986 | 38.7117 | 21.56 | 0.0016 | 1 | 3 | wr,pf,symbols,dd_all_rungs |
| `breakout_donchian__p1__R3__short` | 209 | 0.397 | 1.679 | 18.3233 | 14.0578 | 9.588 | 4.9051 | 0.0080 | 1 | 3 | wr,symbols |
| `breakout_donchian__p1__mm__long` | 725 | 0.470 | 1.680 | 21.3849 | 16.4583 | 11.2603 | 5.7784 | 0.0067 | 1 | 3 | wr,symbols |
| `breakout_pullback__p0__R2__long` | 509 | 0.420 | 1.389 | 15.4288 | 11.7865 | 8.004 | 4.0768 | 0.0097 | 1 | 3 | wr,pf,symbols |
| `donchian_adapt__p0__R3__long` | 633 | 0.346 | 1.494 | 27.9659 | 21.6068 | 14.8327 | 7.6334 | 0.0050 | 1 | 3 | wr,pf,symbols |
| `donchian_adapt__p0__R3__short__D1BIAS` | 424 | 0.401 | 1.799 | 26.8813 | 20.8412 | 14.3648 | 7.4265 | 0.0052 | 1 | 3 | wr,symbols |
| `double_bb__p1__be1r_t__long` | 1567 | 0.565 | 1.651 | 39.1016 | 30.8057 | 21.5781 | 11.3381 | 0.0033 | 1 | 3 | symbols |
| `ewmac_set__p0__R3__long` | 3069 | 0.357 | 1.595 | 74.5574 | 63.9492 | 49.1318 | 28.5264 | 0.0012 | 1 | 3 | wr,symbols,dd_all_rungs |
| `ewmac_set__p0__R3__long__D1BIAS` | 7770 | 0.357 | 1.590 | 98.3133 | 95.2344 | 86.6956 | 63.3026 | 0.0004 | 1 | 3 | wr,symbols,dd_all_rungs |
| `ewmac_set__p0__R3__short__D1BIAS` | 226 | 0.460 | 1.978 | 17.3327 | 13.2755 | 9.0389 | 4.6162 | 0.0085 | 1 | 2 | wr,symbols |
| `ewmac_set__p1__R3__long__D1BIAS` | 7752 | 0.324 | 1.330 | 93.1193 | 86.4343 | 73.4264 | 48.282 | 0.0006 | 3 | 3 | wr,pf,dd_all_rungs |
| `ewmac_set__p1__R3__short__D1BIAS` | 456 | 0.325 | 1.404 | 34.4209 | 27.0882 | 18.9634 | 9.9643 | 0.0038 | 1 | 2 | wr,pf,symbols |
| `ewmac_set__p1__atr_trail__long` | 867 | 0.449 | 1.510 | 28.2331 | 21.9463 | 15.1673 | 7.8634 | 0.0049 | 1 | 3 | wr,symbols |
| `kama_er__p0__R3__long` | 8446 | 0.342 | 1.515 | 90.6073 | 82.4338 | 67.8955 | 42.6717 | 0.0007 | 3 | 3 | wr,dd_all_rungs |
| `kama_er__p0__R3__long__D1BIAS` | 9553 | 0.316 | 1.256 | 91.7015 | 84.3907 | 70.8243 | 45.8126 | 0.0006 | 4 | 3 | wr,pf,dd_all_rungs |
| `kama_er__p0__R3__short` | 424 | 0.340 | 1.442 | 30.7819 | 24.0514 | 16.7119 | 8.7127 | 0.0044 | 1 | 3 | wr,pf,symbols |
| `kama_er__p0__R3__short__D1BIAS` | 5252 | 0.361 | 1.454 | 78.9435 | 68.6265 | 53.5414 | 31.6271 | 0.0010 | 6 | 3 | wr,pf,dd_all_rungs |
| `ma_cross__p1__R3__long` | 515 | 0.334 | 1.446 | 18.4312 | 14.1059 | 9.5955 | 4.8951 | 0.0080 | 1 | 3 | wr,pf,symbols |
| `perfect_order__p1__R3__long` | 974 | 0.368 | 1.546 | 35.5571 | 27.9869 | 19.5927 | 10.2931 | 0.0037 | 2 | 3 | wr |
| `perfect_order__p1__R3__short` | 303 | 0.340 | 1.504 | 22.4655 | 17.3175 | 11.8671 | 6.0997 | 0.0064 | 1 | 3 | wr,symbols |
| `profile_extreme_fade__p1__be1r_t__long` | 586 | 0.572 | 1.728 | 19.0452 | 14.5936 | 9.9401 | 5.0779 | 0.0077 | 1 | 3 | symbols |
| `pullback_ma__p0__be1r_t__long` | 966 | 0.541 | 1.414 | 72.3506 | 60.758 | 45.3691 | 25.4689 | 0.0013 | 1 | 2 | wr,pf,symbols,dd_all_rungs |
| `pullback_ma__p0__be1r_t__short` | 360 | 0.550 | 1.715 | 42.2892 | 33.3552 | 23.3878 | 12.3001 | 0.0030 | 1 | 2 | symbols |
| `pullback_ma__p1__be1r_t__long` | 1361 | 0.576 | 1.922 | 64.7912 | 53.8017 | 39.8146 | 22.1468 | 0.0016 | 3 | 3 | dd_all_rungs |
| `pullback_ma__p1__be1r_t__short` | 277 | 0.552 | 1.672 | 37.8538 | 29.5728 | 20.5331 | 10.6907 | 0.0035 | 1 | 2 | symbols |
| `round_number_fade__p0__be1r_t__long` | 531 | 0.573 | 1.671 | 45.3902 | 36.2969 | 25.829 | 13.7998 | 0.0027 | 1 | 2 | symbols |
| `squeeze_break__p0__mm__long` | 1267 | 0.394 | 1.256 | 37.5961 | 29.5191 | 20.5991 | 10.8124 | 0.0035 | 1 | 2 | wr,pf,symbols |
| `squeeze_break__p1__mm__long` | 292 | 0.544 | 2.454 | 15.2738 | 11.6512 | 7.9001 | 4.0175 | 0.0098 | 1 | 3 | wr,symbols |
| `sr_test_hold__p0__be1r_t__long` | 222 | 0.631 | 1.881 | 61.398 | 49.9572 | 36.081 | 19.6251 | 0.0018 | 1 | 3 | symbols,dd_all_rungs |
| `sr_test_hold__p1__be1r_t__long` | 776 | 0.602 | 2.052 | 52.7857 | 42.633 | 30.6374 | 16.527 | 0.0022 | 1 | 2 | symbols,dd_all_rungs |
| `value_zone__p0__R2__long` | 2695 | 0.410 | 1.327 | 56.3875 | 46.0128 | 33.4341 | 18.2495 | 0.0020 | 2 | 3 | wr,pf,dd_all_rungs |
| `value_zone__p0__R2__short` | 702 | 0.427 | 1.286 | 30.1595 | 23.5567 | 16.3629 | 8.5286 | 0.0045 | 1 | 2 | wr,pf,symbols |
| `vol_breakout_lowvol__p0__R3__long` | 388 | 0.474 | 2.271 | 28.523 | 22.2037 | 15.3692 | 7.9813 | 0.0048 | 1 | 3 | wr,symbols |
| `vol_breakout_lowvol__p0__R3__short` | 387 | 0.426 | 1.511 | 32.4625 | 25.3857 | 17.651 | 9.2071 | 0.0041 | 1 | 2 | wr,symbols |
| `vol_regime_hold__p1__R3__long__D1BIAS` | 940 | 0.344 | 1.440 | 32.8852 | 25.7444 | 17.9212 | 9.3596 | 0.0041 | 2 | 3 | wr,pf |

### 13 leftover families (pooled n<200, ladder recorded — no silent drops)

| family | n | WR | PF | dd@1.00% | dd@0.25% | maxDDok |
|---|---|---|---|---|---|---|
| `breakout_donchian__p0__mm__long` | 193 | 0.456 | 1.742 | 13.913 | 3.5869 | 0.01 |
| `donchian_adapt__p0__R3__long__D1BIAS` | 183 | 0.410 | 1.885 | 21.9733 | 5.9909 | 0.0065 |
| `ewmac_set__p1__R3__long` | 186 | 0.414 | 2.097 | 12.3535 | 3.2306 | 0.01 |
| `ma_gap_test__p0__atr_trail__long` | 88 | 0.386 | 2.359 | 11.6042 | 3.0153 | 0.01 |
| `orb_session__p0__partial__long` | 113 | 0.398 | 1.845 | 9.9789 | 2.5315 | 0.01 |
| `orb_session__p1__partial__long` | 140 | 0.421 | 2.107 | 7.02 | 1.7962 | 0.01 |
| `perfect_order__p0__R3__long__D1BIAS` | 156 | 0.404 | 1.943 | 17.5457 | 4.6597 | 0.0084 |
| `profile_balance_break__p0__R3__long` | 174 | 0.460 | 2.308 | 7.7926 | 2.0003 | 0.01 |
| `profile_balance_break__p1__R3__long` | 174 | 0.460 | 2.308 | 7.7926 | 2.0003 | 0.01 |
| `sr_test_hold__p0__be1r_t__short` | 181 | 0.624 | 1.946 | 51.3273 | 15.547 | 0.0024 |
| `vol_breakout_lowvol__p0__mm__long` | 162 | 0.562 | 2.339 | 17.0523 | 4.5143 | 0.0087 |
| `zscore_mr__p0__be1r_t__long` | 113 | 0.735 | 1.733 | 18.0595 | 4.789 | 0.0081 |
| `zscore_mr__p1__R2__long` | 153 | 0.627 | 1.686 | 16.3116 | 4.3025 | 0.0091 |

**Promote-eligible rung = smallest ladder rung meeting DD<=15% with all other legs: 0 of 38 candidates have one.** The sizing ladder fixed the DD leg for 25/38 candidates (DD<=15% at some rung), but the OTHER legs are rung-invariant and remain eliminating: WR<0.55 30/38, syms<2 28/38, PF<1.5 16/38, DD>15% at every rung 13/38. The single candidate passing ALL rung-invariant legs (`pullback_ma__p1__be1r_t__long`, WR 0.576 / PF 1.9216 / n 1,361 / 3 syms / 3 regs) fails DD at EVERY ladder rung (64.79% -> 22.15% at 0.25%; headroom rung 0.16% is below the ladder's smallest rung 0.25%).

## H2 — DSR GRANULARITY (methodological fix, disclosed at 3 granularities)

- DSR/PSR computed on **OUT-OF-SAMPLE returns** (per-trade net R, is_oos flag col 13). Deflation counts: **N_confirm=99** (promotion leg), cell N=19,324 and global N=29,586 (disclosed alongside; registry counts asserted from registry_v10.json header).
- **OOS-DSR at N_confirm=99: 0.0 for all 51 families** — no family clears deflation at ANY disclosed granularity (0.0 also at 19,324 and 29,586). OOS per-trade SR range 0.015-0.705; PSR (no deflation) median 0.995, max 1.000 — OOS profitability is real, the deflation count is the eliminating leg, exactly as the v10 pooled-DSR was. Never a silent granularity swap: all three counts disclosed per family in `data/battery/v11_dsr.json`.
- MinBTL method unchanged (recomputed on OOS sr/skew/kurt at N_confirm=99); PBO-CSCV recomputed with the unchanged v10 construction: **PBO = 0.1143** (identical to v10's 0.1143 — consistency proof).

## H3 — CROSS-SYMBOL / CROSS-REGIME CONFIRMATION

- Per-symbol and per-regime pooled cells recorded per family (1x, rung-invariant stats) in `v11_sizing_ladder.json` (families[].per_symbol_cells / per_regime_cells).
- Bar legs >=2 symbols AND >=2 regimes at the chosen rung: **0 candidates qualify** (28/38 fail >=2 symbols; regimes>=2 passes 38/38; n>=200 passes 38/38).
- Breadth evidence for the one rung-invariant candidate: `pullback_ma__p1__be1r_t__long` pools 3 niches across symbols ['CHFJPY', 'XAGUSD', 'XAUUSD'] with [('mid', 334), ('trend', 473), ('range', 554)].

## H4 — FULL BAR at chosen rung + cost sensitivity

- Full bar passers: **0** (fourth consecutive honest zero: 2B, 2B-EXT, 2E-v10, 2F-v11).
- Cost robustness at 2x (exact re-pricing of the SAME saved trades, v10 sensitivity semantics, funding never swept): **38/38 candidates keep exp_R>0 at 2x**; per-family 2x WR/PF/exp_R/DD disclosed in the artifact.
- Monte-Carlo: **0 paths** (MC runs only on full-bar passers; SEPARATE counter, never summed with real replays). Real replays this round: 471 cells re-verified (determinism re-run of already-counted v10 trades — no new trades added to the cumulative real-replay counter).

## Leftovers disclosure (471-cell cell-level ladder)

- tier counts: {"s0_leftover": 335, "s2": 99, "s1_leftover": 37} (s2 = the 99 OOS-confirmed; s1_leftover = 37 failed stage-2 OOS legs; s0_leftover = 335 failed stage-1 stability/perturbation legs).
- 22/471 cells have a cell-level rung meeting DD<=15% with cell WR/PF/n — but every such cell already failed a RUNG-INVARIANT stage-1/stage-2 leg (named per cell in `v11_leftovers.json`); no sizing rung can resurrect them, recorded per cell with the failed leg.

## H6 — OWNER MENU (verbatim, no self-relaxation)

```
OWNER MENU (choose ONE; default KEEP BAR):
1. KEEP BAR  — WR>=55, PF>=1.5, DD<=15, >=200 occ, >=2 syms, >=2 regs, OOS-DSR>0 at N_confirm=99.
               Current pass-set at this bar: 0.
2. RELAX WR40 — WR>=40 with R:R>=3 and PF>=1.5 (all other legs unchanged).
3. RELAX RR15 — WR>=55 with R:R>=1.5 (all other legs unchanged).
```

The 38-candidate proposal table above gives the owner every candidate's exact metrics at each sizing rung. Owner words required to change any leg; the agent never self-relaxes.

## Verdict / STOP

- PASS SET stays **0**; `StrategyAfterPassedBackTest.md` remains empty of strategies (executable registry contract intact). High-R low-WR families stay OWNER-PROPOSAL only.
- Demo FORBIDDEN until pass-set>0 AND owner words CONNECT MT5 (then v9 F8 10k demo loop, 60-70% bar, +1k learning loops); live only via CONNECT LIVE.
- **STOP — awaiting owner review.**

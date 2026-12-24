# Strategy Taxonomy & Edge Attribution (R119) — v47.1 cycle-1

Provenance rule: every enqueued/counted family is tagged to its SOURCE (book / paper / mining /
regime-atlas / microstructure / ML meta-label) and its edge CLAIM status is recorded with the
evidence pointer. No unattributed "learned" claims (R119).

## Counted forward tracks (pool 241 post-R107; per-cell gates fire only at live cross, R50)

| Track | Cells | Family source (attribution) | Evidence status |
|---|---|---|---|
| track_a | 3 | pullback_ma__p1__be1r_t__long — Book-derived pullback/MA family (B1-B7 anchor set) | A-017853 n=20 dd 28.25 PRESTAGED-REJECT armed at n>=30; A-017900 n=2; A-017850 n=0 |
| track_b | 0 (RETIRED) | squeeze_break + vol_breakout — Mining v2B candidate family | RETIRED frozen n=35 (owner word v38); frozen trades never counted forward |
| track_e | 5 | cost-frontier survivors (Y5 anatomy -> E gate track) | n=1 (V10-024378) |
| track_f | 5 | EWMAC + PEF (trend/carry families) — Book-derived trend family | F-003 n=7; F-001/002/005 n=2-3 |
| track_g | 2 | ML meta-label base (XAUUSD/XAGUSD) | G-001 n=6; G-002 n=3 |
| track_h34 | 1 | REGDIV regime-divergence (regime atlas lineage) | n=8 |
| track_k | 1 | ML meta-label short (K-001 RETIRED dd-breach; K-002 alive) | K-002 n=8 |
| track_t/t2/u2 | 16 | lead-lag / TSMOML vol-gated — Book-derived TSMOM family | n=0 counted forward |
| track_w/v/x/y/aa/ab/z/ag | 122 | v45/v46/v48/v49 mining survivors (filter families on base OOS rows) | n=0 counted forward (UNBOUND) |
| track_ac | 25 | v49 nib1 mining survivors (13 families) | n=0 (UNBOUND) |
| track_ad | 2 | v49 regime ADX-state transition-timing | n=0 (UNBOUND) |
| track_aj | 9 | **v47.1 J-series mining survivors (NEW)** — JA body dominance x3 / JB close-location / JC return z-score / JD realized-vol ratio / JE e200 ATR-distance x2 / JJ RSI persistence; bases XAGUSD m30, XAUUSD m30, XAUUSD h1 | UNBOUND (spec sha16 25876d975839b407; bind = later commit) |
| track_c | 16 | research sidecar (V10 id space) | 92 trades research-side (never summed with forward counters) |

## Honest zeros (family attempts with zero enqueued)
- Microstructure: 0/288 gated micro variants enqueued lifetime (funding asymmetry fails multiplicity).
- Regime model-based: 1 BH survivor RESEARCH-ONLY (R45 model params not committed => 0 enqueued).
- v47.1 JL seasonality grid: 0/64 survivors (inside J mining).
- Ensemble: 0 (no CONFIRM edges to combine — R118).

## Edge attribution notes
- Every surviving family's OOS filter stats come from BASE OOS rows (not fresh out-of-sample) —
  the candidate surface is a FILTER surface; the FULL promotion bar (WR>=55/PF>=1.5/DD<=15/
  >=200 occ/2 symbols/2 regimes, costs incl.) applies only at forward accrual.
- Book anchors (42) remain the provenance root for trend/pullback/carry families; mining
  preregs are the provenance for all filter families; the atlas is the provenance for regime
  families; ML meta-label preregs for AG/K/G.

## v51.1 addendum (3Y cycle-1): confirmatory binds + research stagings

| Track | Cells | Family source (attribution) | Evidence status |
|---|---|---|---|
| track_ad | 2 | deterministic ADX-pctile state/age regime gates (3N IC mining; S3 confirmatory pooled perm_p 0.0000) | BOUND 2026-12-23T23:32:26Z (R151); n=0 accruing; wc6 defense FAIL (PBO 0.1044/SPA_c 1.0/DSR degenerate) => SERIES-PENDING forward-only |
| track_aj | 9 | v47.1 J-series mining survivors | BOUND 15:05:37Z; n=0; wc6 FAIL => SERIES-PENDING |
| track_ak | 29 | v48 VE1 K-series mining survivors | BOUND 17:24:11Z; n=0; wc6 FAIL => SERIES-PENDING; WH8 confirmatory on AK-008 perm_p 0.0000 |
| track_ao | 19 | v49.1 WH2 O-series mining survivors | BOUND 22:11:25Z; n=0; wc6 FAIL => SERIES-PENDING |
| track_aq | 1 | WH5 seasonality survivor (S1 confirmatory perm_p 0.0000) | BOUND 22:15:06Z; n=0; wc6 FAIL => SERIES-PENDING |
| track_as | 18 (INERT UNSTAGED-EXEC) | v51.1 YF2 B-series mining survivors (6 families x 10 bases incl FIRST crypto bases ADA/BNB/BTC/DOT/LINK) | staged INERT spec c8939121535e2e80; SPA/ADA defense PENDING; binding = owner word |
| track_at | 2 (INERT UNSTAGED-EXEC) | v51.1 YF1 VE2 closure re-run survivors (realized-vol regime; WH1 drift amended — carried zero was computability) | staged INERT spec e9ce7255136a4c21; binding = owner word |
| track_au | 1 (INERT UNSTAGED-EXEC) | v51.1 YF6 meta-label LR (purged-CV AUC 0.6470, 5/5 folds >= 0.55; weights PINNED) | staged INERT spec 2ecb5b40d776eafe; binding = owner word |
| ensemble ENS-CONF | n=211 pooled | confirmatory-validated members only (AQ-001 + AD-001/002 + AK-008; R148) | RESEARCH ARTIFACT ONLY; AP HELD; ALL frozen gates PASS + BH(1) |

Composition remains 299 executor scenarios (INERT stagings add NO cells).
Honest zeros this cycle: ER-regime (96), funding gates (48), cross/season/event
(222), carry own-alpha (n=8,782 gates FAIL). Attribution rule unchanged (R119).

---

# PHASE 4C (v47.1) cycle-1 taxonomy update — R166/R167/R168/R169 (2026-12-24)

## Composition update: 378 -> 379 (+Track GC)

| Track | Cells | Family source (attribution) | Provenance | Evidence status |
|---|---|---|---|---|
| track_gc | 1 | **BOOK-BASED CLASSIC (class 1)**: BKE-div5 RSI Divergence — J. Welles Wilder, "New Concepts in Technical Trading Systems" (1978): price lower-low + RSI(14) higher-low (RSI<45) long; higher-high + lower-high (RSI>55) short; protective stop 2*ATR(14); exit close-vs-ema50 z-rule; max_hold 720 bars | prereg v47c_sg1_book_strategies_prereg.json (amendments 1-5 pre-run) + module v47c_families_book.py sha16 084f632db207ff8f + spec 197827f47e00c040 + device-parity re-verification PASS p_t 5e-06 BEFORE bind | BOUND 2026-12-24T22:12:11Z (UNBOUND observed verbatim then pinned); SPA SERIES-PENDING alpha 0.05; accrual-ONLY R158 |

## Book-based classic battery (SG1, N=296) — provenance per tag

| Tag | Strategy | Book provenance | Result (frozen gates + BH-FDR alpha 0.05) |
|---|---|---|---|
| BKA | Turtle S1 20/10 + S2 55/20, ATR sizing, 2N stop | Curtis Faith, "Way of the Turtle" (2007) ch.5-6 | honest zero (0 BH survivors) |
| BKB | Donchian channel breakout | Richard Donchian channel rules (public domain corpus) | honest zero |
| BKD | MA crossover (EMA 5/20, 10/30, 20/50, 50/100) | John J. Murphy, "Technical Analysis of the Financial Markets" (1999) ch.10 | honest zero (near-miss x20_50 XRP/DOGE) |
| BKE | RSI divergence (pivots 3/5) | J. Welles Wilder (1978) | **1 BH SURVIVOR: div5-AVAXUSDT -> Track GC BOUND** |
| BKG | Bollinger mean-reversion touch | John Bollinger, "Bollinger on Bollinger Bands" (2001) | honest zero |
| BKF | MACD histogram flip | Gerald Appel (MACD) | honest zero |
| BKH | Stochastic %K/%D | George Lane (stochastic corpus) | honest zero |
| BKI | VWAP cross (day/24h rolling) | Institutional VWAP literature (Berkowitz/Logue/Noser 1988 practice) | honest zero |
| BKJ | ATR volatility breakout k=1/1.5/2 | Wilder (1978) ATR ch. + volatility-breakout practice | honest zero (near-miss ab15 ETH/SOL) |
| BKK | Short-term momentum 6/12d | Jegadeesh & Titman (1993) | honest zero |
| BKL | Long-term mean-reversion 30/45d | De Bondt & Thaler (1985) | honest zero |

## Agent-discovered (class 2) — round-6 MB-series added

- SF1 round-6: 16 NEW MB-series predicates (MBA..MBP, OHLC-only cross-TF, distinctness documented per-tag in module docstring) x 80 NEW zero-overlap bases x 4 ks = **N=5120 → HONEST ZERO** (prereg d4ba5d5ac5ef551c BEFORE run; 30 near-miss disclosed).

## Hybrid (class 3) — R168 families

- 8 message-mandated hybrids (HYA Turtle+regime / HYB MA+microstructure / HYC RSI-Div+seasonality / HYD MACD+cross-asset / HYE BB+vol-regime / HYF VWAP+liquidity / HYH ATR+event / HYI Momentum+carry-PROXY disclosed) x 4 ks x 10 bases = **N=320 → HONEST ZERO** (prereg a0fb85a732b9a675 BEFORE run).

## Agent-learned ML (class 2/4 boundary) — SF3

- ML meta-label LR + purged 3-fold CV on 213 mechanical SG1 pools → HONEST ZERO (prereg be92d81b8f361db5 BEFORE fit).

## Edge attribution update

- ONLY live-book edge found this cycle: **Wilder RSI divergence (BKE)** — survivor + SF4 confirmatory perm_p 0.0001 (single pre-registered test).
- Diversity metric: mean |monthly-R corr| across 11 book families 0.206; BKA-BKB 0.998 (Turtle ≡ Donchian construction overlap — playbook rule: collapse before mining).
- Survivor robustness: positive expR across ALL vol terciles (lo .469 / mid .748 / hi .450).

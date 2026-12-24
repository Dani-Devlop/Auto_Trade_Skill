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

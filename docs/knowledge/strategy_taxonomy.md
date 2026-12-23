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

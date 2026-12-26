# PHASE 5A (v52) OD1 — 11 BOOK STRATEGIES HELD-OUT TABLE (SG1 OOS aggregation, no re-replay)

Source: data/battery/v47c_sg1_book_mine.json (prereg sha16 data/battery/v47c_sg1_book_mine.json (generated 2026-12-24; prereg sha16 0ae7d46; generated
2026-12-24) — SG1 carried per-variant IS/OOS splits; this table aggregates the
OOS rows verbatim (no engine re-run; disclosure: aggregation-only).

- **BKA** (24 variants): verdict-fail 24; best filt-OOS: BKA-s2-XRPUSDT pf 2.47 expR +0.977; survivors: none
- **BKB** (24 variants): verdict-fail 24; best filt-OOS: BKB-dc55-XRPUSDT pf 2.47 expR +0.973; survivors: none
- **BKD** (48 variants): verdict-fail 48; best filt-OOS: BKD-x50_100-XAUUSD pf 3.83 expR +1.642; survivors: none
- **BKE** (24 variants): verdict-fail 24; best filt-OOS: BKE-div5-DOGEUSDT pf 3.7 expR +0.582; survivors: none
- **BKG** (24 variants): verdict-fail 24; best filt-OOS: BKG-bb25-XAUUSD pf 1.68 expR +0.242; survivors: none
- **BKF** (24 variants): verdict-fail 24; best filt-OOS: BKF-macd_std-XAGUSD pf 1.28 expR +0.130; survivors: none
- **BKH** (24 variants): verdict-fail 24; best filt-OOS: BKH-st14-AVAXUSDT pf 1.27 expR +0.149; survivors: none
- **BKI** (20 variants): verdict-fail 20; best filt-OOS: BKI-vwap_24h-SOLUSDT pf 1.17 expR +0.059; survivors: none
- **BKJ** (36 variants): verdict-fail 36; best filt-OOS: BKJ-ab20-BTCUSDT pf 2.65 expR +1.336; survivors: none
- **BKK** (24 variants): verdict-fail 24; best filt-OOS: BKK-mom12-XAGUSD pf 5.45 expR +3.151; survivors: none
- **BKL** (24 variants): verdict-fail 24; best filt-OOS: BKL-mr45-XRPUSDT pf 1.04 expR +0.031; survivors: none

## Honest summary
- 296 variants across 11 book strategies; **10/11 families = honest zero** on
  the FULL gates (BH-FDR + cost2x + shuffle + OOS legs); 1 survivor
  BKE-div5-AVAXUSDT = Track GC (bound 2026-12-24T22:12:11Z, n=0 honest).
- Best-OOS rows are NOT survivors: full gate set (cost2x PF/expR + shuffle
  significance + BH-FDR across 296) failed them (SG1 fails[] verbatim).

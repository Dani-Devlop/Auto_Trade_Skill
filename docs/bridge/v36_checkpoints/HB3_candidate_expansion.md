# HB3 CANDIDATE EXPANSION — batch-2 mining (new families AA/AB/AC/AD)

Phase 3K (v36) · 2026-12-19 · prereg 2dcce89 (committed BEFORE run, R13/R10) ·
results data/battery/v36k_hb3_results.json · R55 disclosure: **N=120**

## Verdict: HONEST ZERO — 0 candidates, 0 BH-FDR survivors, enqueue 0 (R45)

Second mining batch of the cycle on NEW conditioning dimensions (no variant
overlaps the same-cycle HB1 grid V2/W2/X2/Y/Z or the v45.1 GB3 grid V/W/X):

| Track | Family | Variants | Result |
| --- | --- | --- | --- |
| AA | d1-trend-confirmed pullback (h1 tf, closed-bar d1 EMA{20,50} gate) | 24 | all FAIL at G1/G2 |
| AB | quiet-regime squeeze (ADX14 < 18/22, h1+h4) | 48 | all FAIL at G1/G2 |
| AC | momentum-k-confirmed pullback (k=8 signal-bar close vs close[k]) | 24 | all FAIL at G1/G2 |
| AD | vol-spike squeeze (ATR14/price floor 0.003/0.006, h1) | 24 | all FAIL at G1/G2 |

Fail-stage distribution across the 20 configs: 20/20
`per_symbol_base_or_min_symbols` — the pooling/OOS/permutation stages were
never reached. Same structural finding as HB1 and v45.1 GB3: the best runs
are single-symbol patterns and the config gate (>=2 symbols passing G1) is
never met. NOT weakened.

## Best per-symbol metrics disclosed verbatim (FAIL — for the record)

- AD-h1-AUDJPY-0.0060-long: n=13 WR 76.92% PF 3.68563 DD 3.02% (tiny-n)
- AB-18-h4-EURUSD-long: n=34 WR 61.76% PF 3.39743 DD 3.08%
- AB-18-h4-XAUUSD-long: n=53 WR 60.38% PF 3.12706 DD 5.91%
- AB-22-h4-XAUUSD-long: n=101 WR 60.40% PF 3.06637 DD 10.48%
- AD-h1-SPXUSD-0.0030-long: n=133 WR 57.14% PF 2.64825 DD 10.64%

Each is the ONLY base-passing symbol in its config (others 1/6 pass) →
`min_symbols=2` FAIL. Nothing is enqueued; the executor is NOT patched.

## Disclosures

- Device full data UNAVAILABLE (device down 23h+, HB0) — the batch runs on the
  committed histdata universe (2024-2025, 6 symbols), disclosed in the prereg.
- Multiplicity: BH-FDR q=0.10 over ALL 120 variants (non-passing assigned
  p=1.0); permutation sign-flip 1000 shuffles seed 20261219 (G5) — reached by
  0 configs, so all p=1.0.
- Engine UNCHANGED (R16); costs included; no lookahead (R48); entry-side only
  (R15); honest zero allowed; consistent with the 8,125,655-trade honest zero
  (never summed).
- Candidate surface: UNCHANGED (41 enqueued cells across 53 scenarios).
  The v45.1 GB3 surface criterion (>=8 genuine-edge enqueued) remains the
  authority for surface completeness; R55's N=100-200/cycle is satisfied by
  this cycle's two independent disclosed batches: HB1 N=150 + HB3 N=120
  (270 hypotheses mined+validated total; each batch disclosed separately).

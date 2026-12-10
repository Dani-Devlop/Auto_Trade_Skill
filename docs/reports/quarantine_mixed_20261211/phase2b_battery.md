# PHASE 2B — Battery report (B3/B4 gates + B6 promotion checks)

- real replay trades (stage1+stage2): **725,565**
- perturbation-battery real replays: **2,863,226**
- TOTAL real replays: **3,588,791**
- Monte Carlo equity paths: 2000 (SEPARATE, never summed with real replays)
- trial disclosure: N = 3045 cells + 36 perturbation runs

| scenario | n | WR | PF | DD% | DSR | MinBTL | PBO | AR1 | PF-shock | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| SITR-dull-market-breakout | 74608 | 0.302 | 0.657 | 100.0 | 0.0 | None | 0.7626 | 0.0265 | 0.5813 | **RETIRED** |
| TY-04 | 74608 | 0.302 | 0.657 | 100.0 | 0.0 | None | 0.7626 | 0.0261 | 0.5813 | **RETIRED** |
| LIE-channel-break | 133762 | 0.334 | 0.590 | 100.0 | 0.0 | None | 0.001 | 0.0471 | 0.5368 | **RETIRED** |
| OP-breakout-momentum | 77054 | 0.338 | 0.635 | 100.0 | 0.0 | None | 0.3837 | 0.0341 | 0.5814 | **RETIRED** |

Promotion bar UNCHANGED (WR>=55%, PF>=1.5, DD<=15%, costs incl, >=200 occ, >=2 symbols, >=2 regimes).

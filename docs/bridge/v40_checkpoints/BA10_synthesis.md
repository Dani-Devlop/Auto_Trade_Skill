# v40 BA10 — SYNTHESIS: DEEP RESEARCH MARATHON REPORT (final checkpoint)

- Window: 2026-12-18 ~13:05-14:00 UTC (~1h, sandbox-first R38; device SSH down whole phase — ONE bounded probe, no hammering; daemons assumed autonomous rc0).
- Commits: 7798344 (prereg) → a0824cc → ... → this commit. All artifacts sha-pinned below.

## Missions BA0-BA10 executed (all checkpoints in docs/bridge/v40_checkpoints/)
| mission | verdict (one line) |
|---|---|
| BA0 sync | SSH DOWN (banner reset) → sandbox-first per R38; TG queued; re-probe end |
| BA1 cross-asset | prereg 6f1a1100fe92c601; 108 Track T tests → **12 gate+BH survivors queued** (UNBOUND); Track S 363 pairs research-only (3 aligned EG+Joh+sim); D2 2904 tests **BH k=0 honest negative** |
| BA2 regime atlas | GMM3/HMM4 causal-fit; **family-regime interaction = largest campaign structure**: XAU A-pullback PF 0.78 quiet (n=317) vs 3.31 strong; XAG pullback OPPOSITE (2.79 quiet) |
| BA3 microstructure | 48+8 tests; U2 BTC short-imbalance t=-3.66 (research-only); U1 persistence = mechanical; **0 stage-2 → NO Track U (honest zero)** |
| BA4 seasonality | 879 tests; E1/E3/E4 **dead**; E2 2/462 (XAU-Sep +0.304%/d t=4.45; CHFJPY-Jul; tiny-n disclosed); **no enqueue** |
| BA5 power (R39) | cadence is the binding constraint: A HOPELESS-negative (auto-REJECT ~12-28), E negative, F/K/H34 underpowered (2027-03..06), G drought (2028-01), T verdicts 2027-05..2028-02 |
| BA6 tails (locked) | XAU-XAG lambda 0.313 (ONE risk unit); BTC-ETH 0.525; correlated ruin MC 20k paths **0.0000**, DD95 19.9% at 0.35x rung |
| BA7 cost frontier | **costs NOT binding** — negative cells stay negative 1x→8x; frontier = expectancy |
| BA8 data quality | feeds CLEAN (0 OHLC violations, 21 histdata syms + broker M1 + binance m1); broker-vs-yahoo overlap insufficient → device task queued |
| BA9 G/A fork | defaults = keep accruing both; owner forks documented (RETIRE A/G, REGIME-GATE A, T-pruning) |
| BA10 synthesis | this report + playbook v4 + integrity + dashboard + final TG |

## Scientific progress (honest)
1. **Positive**: Track T cross-asset lead-lag filters (12 survivors, engine-compatible); regime atlas (allocation-grade structure); 3 pair-cointegration leads; U2 microstructure edge; 2 month effects; tail-dependence map; ruin-proof book at rung sizing.
2. **Negative (recorded verbatim)**: h1 lead-lag return predictability DEAD after BH (2904 tests); seasonality DOW/TOM/session-open DEAD (813 tests); funding-slope and liquidity-premia edges DEAD (30 tests); costs exonerated as the bottleneck.
3. **Corrections caught by my own checks** (all pre-result, R10-clean): stage-2 N 16→8 arithmetic slip; two-sided p-value tail bug (CDF→erfc) affecting BA3/BA4 BH (rerun); U2 feed-mismatch (2026-m5 vs 2024-25 taker) rebuilt self-consistent; BA4 mean/t unpack swap. Four bugs, zero fabricated results.

## Integrity (BA10)
- git fsck clean; prereg shas verified post-commit: BA1 6f1a1100fe92c601, amendment-1 5e81432fede74ec3, Track T queue 069e7230cf32f34b.
- v39 integrity suite (45 checks) is **device-fetch-dependent** (/tmp/v37fetch) → **SKIPPED with reason** (SSH down); queued for SSH recovery together with broker-vs-yahoo cross-feed and monitor reconcile.
- Repo-side structural checks PASS; PASS SET=0 preserved (nothing promoted, nothing executed).

## Queued device-side tasks (bounded, on SSH recovery)
1. fetch state + integrity suite + monitor reconcile vs counters 2026-12-18T10:29:30Z; queue-flush TG.
2. Track T enqueue patch (EXACTLY the committed 12-cell queue; UNBOUND lesson-26 semantics).
3. Broker-vs-yahoo cross-feed validation with full overlap (BA8 residual).
4. Regime-atlas re-run on device-era data if owner authorizes regime-gating (needs NEW pre-reg).

## STOP
Marathon complete. STOP after cycle-1. Awaiting owner words (list unchanged; playbook v4 §1).

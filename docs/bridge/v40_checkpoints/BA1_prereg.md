# v40 BA1 — CROSS-ASSET STRUCTURE: PRE-REGISTRATION (committed BEFORE eval)

- Generated: 2026-12-18T13:18:50Z (sandbox, R38 — device SSH down since ~10:30Z, research sandbox-first)
- Owner words: KEEP BAR; KEEP F AS RESEARCH; AUTHORIZE DEEP RESEARCH; AUTHORIZE CROSS-ASSET + REGIME + MICROSTRUCTURE + SEASONALITY PREREG; AUTHORIZE POWER ANALYSIS; CONTINUE ACCRUAL
- File of record: `data/preregistration/v40_ba1_prereg.json` (miner asserts sha16 before running — R10)

## Declared families

### Track T — cross-asset lead-lag entry filter (engine-compatible)
- 7 leads {XAUUSD, XAGUSD, EURUSD, USDJPY, SPXUSD, BTCUSDT, ETHUSDT} x 6 registry bases x k {4,12,24} = 126 combos
- minus 18 exact AE4 F1/F2 combos (never re-tested, never double-counted) => **N=108 declared**
- keep-rule: `side * ret(lead, k at entry) > 0`; missing lead => drop (structural, disclosed)
- Gate verbatim from v36 frozen: `n>=50 AND pf>=1.5 AND pf>=1.2*base.pf AND dd<=15 AND cost2x.pf>=1.5 AND cost2x.expR>0 AND shuffle.pf<filt.pf AND p_t<=0.05 AND BH-reject(alpha .05 within 108)`
- P1 SPRT = forward-only (documented); P2 cost-2x; P3 shuffle (seed 1234); P4 BH-FDR; P5 DD + FULL B6 + R14 rider
- Survivors => Track T cells, SANDBOX QUEUE until device SSH recovery; lesson-26 UNBOUND semantics; n>=30/cell verdict gate unchanged

### Track S — pair stat-arb cointegration scan (RESEARCH-ONLY, no enqueue, no promotion)
- Panel FX+metals h1 (histdata, complete 2024+2025): 21 syms (EURCHF excluded: 2025 file missing) => 210 pairs
- Panel crypto 1h (binance): 22 syms => 231 pairs; total 441 pairs, 882 declared tests (2 methods)
- Method: log-price inner-join, overlap>=70%; train 70% / test 30% with 48-bar embargo; EG-coint p (train) + Johansen trace 5% (train); declared reversion sim on test (|z|>=2 entry / z<=0.25 exit / |z|>=4 stop / 480-bar time stop / both-legs engine costs)
- Classification-only (research): test n>=20 AND pf>=1.5 AND expR>0 AND dd<=15. Engine construct does NOT exist; any future forward use requires owner word AUTHORIZE NEW HYPOTHESIS + NEW pre-reg (R13/R25/R26)

### Matrix D2 — lead-lag return correlation matrix (diagnostic)
- Same two panels, ordered pairs, lags {1,2,4,8} h1, NW-HAC(8) t, BH-FDR within panel, shuffle attribution 200 draws => 3528 declared diagnostic tests

## Honesty
- No orders; no bar lowering; no fabrication. Honest zeros recorded verbatim. Near-misses (one failing leg) disclosed per AE4 precedent.

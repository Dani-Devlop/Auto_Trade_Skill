# v40 BA3 — MICROSTRUCTURE (checkpoint)

- Prereg frozen in-script header BEFORE eval; artifact `data/battery/v40_ba3_microstructure.json`; script `scripts/v40_ba3_micro.py`. Sandbox-first (R38).
- **Corrections disclosed verbatim (both caught before any affected claim):**
  1. Stage-2 declared-N arithmetic slip 16→8 (assert caught before any stage-2 result existed; R10-clean).
  2. Feed-mismatch (AF2 class): sandbox `data/historical` crypto m5 covers **2026** while taker files cover **2024-25** — original U2 pairing invalid; U2 rebuilt on SELF-CONSISTENT closes from the taker CSVs (OHLCV columns), aligned 1:1 to the ratio grid.
  3. Two-sided p-value bug (CDF instead of upper tail) fixed to `erfc(z/sqrt2)`; BH rerun. BA1 unaffected (g1.pvalue_t uses the correct tail).

## Stage 1 — 48 declared diagnostics (BH alpha .05 within 48; gate |NW t|>=3 AND shuffle-beats)
- BH rejected rank k=13; **13 survivors**:
  - **U1 taker-ratio persistence (12)**: BTC/ETH autocorr t = 1186/564/353/147/26/10 (lags 1,2,3,6,12,24). **HONEST CAVEAT: mechanical** — the 12-bar rolling window induces autocorrelation in the smoothed feature; the i.i.d. shuffle null is trivially beaten by any smoothed series. Recorded as FEATURE BEHAVIOR, not tradable alpha. No enqueue.
  - **U2 imbalance→forward return (1)**: BTC H12 slope **negative** t=-3.657 (BH rank 13, shuffle-beats): 1h-forward returns fall when the rolling taker-buy ratio is elevated — consistent with short-term mean reversion / liquidity-taking exhaustion. ETH same sign, weaker (t=-1.9). NOT enqueue-capable: the only engine constructs are crypto pullback bases with OOS PF 0.60-0.64 < 1.5 (stage-2 confirms).
- U3 funding slope→fwd ret (20 tests): max |t|=2.04 (BTC 4d) — **no survivor** after |t|>=3 + BH.
- U4 liquidity quintile premia (10 tests): max |t|=1.78 — **no survivor**.

## Stage 2 — 8 declared enqueue-mining leg (v36 gate verbatim; constructed crypto bases BTC/ETH m15 pullback long)
- **0 survivors, 0 near-misses**: base OOS PF 0.6036 (BTC) / 0.635 (ETH) — every filter leg fails pf>=1.2x_base and pf>=1.5. M-U2-BTC thr0/0.05 dropped ALL entries (taker coverage 2024-25 vs base 2024-25 — entries before ratio warmup; disclosed).
- **No Track U enqueue** (honest zero). U2 BTC short-imbalance edge recorded as research-only lead for a potential future AUTHORIZE NEW HYPOTHESIS fork (would need its own pre-reg + a viable crypto base).

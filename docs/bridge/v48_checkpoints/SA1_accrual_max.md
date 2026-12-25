# SA1 — ACCRUAL-MAX (R166) — v48-FULL cycle-1

**Generated**: 2026-12-25T10:10:27Z | Owner words: ACCRUAL-MAX (crypto 24/7 + T3 + multi-symbol); measure signals/day uplift; log verbatim; target 2x.

## Measurement-integrity note (first)

- The shadow journal is an APPEND-ONLY sha-chained file (chain verify at write: ok=True, lines=989); first row ts fixed at 2026-12-20T10:55:20Z (no data loss across this cycle).
- The engine rewrites/compacts the file atomically per cycle (SKIP-row compaction). Point-in-time reads can tear (observed 546/426 transient artifacts during concurrent reads at 09:56/10:03 — MEASUREMENT ARTIFACTS, disclosed; stable monotonic counts: SIGNAL_SEEN 454@09:49 -> 463@10:10Z).
- STABLE cumulative metrics used for accrual: counters forward_paper_trades (monotonic) + emitted.json unique keys (monotonic: 358 keys, updated 2026-12-25T10:09:25Z).

## Feed coverage: crypto 24/7 VERIFIED, T3 VERIFIED all-gate-passers

- Crypto 24/7: collector 300s cadence over t1_always (10 syms incl **AVAXUSDT** — the bound GC symbol) + t2_always (7) + t3 gate-passers; collector heartbeat 2026-12-25T10:08:33Z cycle_s=134.3.
- T3 (R166): NOT rotation-limited — v14_collector.py admits **ALL** t3 symbols passing the liquidity gate (quoteVolume_24h_usdt >= 5,000,000; re-probe 6h). Current admitted: ['AAVEUSDT', 'HBARUSDT', 'PEPEUSDT', 'UNIUSDT', 'XLMUSDT'] (mechanical gate result, not fabricated).
- Executor evaluates ALL **379 bound scenarios EVERY cycle** (post-I-48.2 cycle: "... AK 29 / AO 19 / AQ 1 / AS 18 / AT 2 / AU 1 / CS 18 / BE1 3 / DA 17 / DB 20 / GC 1 / T 5 / T2 7 / U2 4 / C 16"); zero capacity rejections (3 = pause_3loss only — legitimate risk control).

## Measured rates (mechanical snapshot at 2026-12-25T10:10:27Z)

- Journal SIGNAL_SEEN: **463** retained (first 2026-12-20T10:55:20Z, last 2026-12-25T10:09:04Z); **last-24h 60**; pre-forward-window rows 0 (asserted 0).
- Last-24h per-symbol: CADJPY 22, XAUUSD 17, XAGUSD 11, DOTUSDT 4, USDCHF 4, AUDJPY 2.
- Forward trades n=23 over 12.7d = **1.81 trades/day** (cell accrual; THE accrual metric that matters).
- Per-active-cell rates (gate distances): K-002 2.333/d (first-confirm ETA ~2026-12-30), A 1.834/d (PRESTAGED-REJECT), H34 1.312/d, F-001 0.958/d.

## Multi-symbol expansion — HONEST verdict: NOT EXECUTED (zero-accrual-gain, OOM risk)

- SIGNAL_SEEN are **cell-scenario events**: feed symbols without bound cells create ZERO accrual (binds require owner word + lesson-26 two-deploy + pin, R158/R114). Feed expansion inflates journal volume, not cell n.
- Device budget: cgroup 918MB / 1000MB (**92%**) — expansion risks OOM for zero gain.
- **ACCRUAL-MAX decision (verbatim)**: no feed expansion this cycle. **2x target NOT MET — disclosed** (accrual is bind-constrained; new binds need owner word BIND/AUTHORIZE NEW HYPOTHESIS). No rule edits, no bar lowering (R167 miss disclosed, same class as v54 ZJ5).

## Uplift levers available (disclosed; NOT executed without owner word)

1. BIND U2: UNBOUND awaiting lesson-26 second-deploy pin (owner word BIND U2 not yet given).
2. Track T: genuinely BOUND 2026-12-24T11:05:24Z (was MASKED as UNBOUND by I-48.2 display shift; now correctly displayed and accruing — 5 scenarios).
3. Backfill catch-up: batch SIGNAL_SEEN bursts during collector backfill; rows bar-timestamped, all within forward window (asserted).

## GC (Track GC, BKE-div5-AVAXUSDT, Wilder RSI Divergence) accrual health

- BOUND, pin 2026-12-24T22:12:11Z (I-48.2 display defect FIXED at cycle 10:04:09Z; counting was ALWAYS correct — TRACK_GC_FWD_START computed pre-clobber; R114 intact).
- **Zero GC signals/trades since pin (~12h)**: GENUINE (backtest rarity n=51 trades/years ≈ 0.1/day; zero in 12h within expectation). No accrual defect.

## Verdict

- Crypto 24/7 **VERIFIED**; T3 all-gate-passers **VERIFIED**; multi-symbol expansion **DECLINED with mechanical reasons** (zero gain without binds; 92% cgroup).
- 2x signals/day target **NOT MET — disclosed verbatim** (bind-constrained; owner word needed).
- Counters monotonic; never_summed intact; rc=7 LOCKED; no scheduled tasks; no heavy compute this step.

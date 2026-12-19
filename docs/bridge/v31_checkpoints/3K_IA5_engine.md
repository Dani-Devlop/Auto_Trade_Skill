# PHASE 3K (v31) — 3K_IA5 ENGINE ALGORITHMIC IMPROVEMENT (parallel + memory + accuracy)

Owner word: ENGINE IMPROVEMENT. Engineering-only: NO research verdicts, NO enqueue, NO counters.
v10 engine UNTOUCHED (all committed research traces to it); v313k is the opt-in fast path.

## DELIVERED (commit at HEAD)
- scripts/v313k_engine.py — parallel_map (fork pool, deterministic order, unpicklable-fn serial
  fallback, BLAS thread pinning per worker), npy-cache + memmap lazy loading (sha256-fingerprinted
  source cache at data/universe/npy_cache/, gitignored: derived/rebuildable), Kahan-compensated
  equity/kahan_sum, max_drawdown, load_series_safe (explicit issue reporting), parity_check_series.
- scripts/v313k_engine_bench.py — benchmark protocol DECLARED IN CODE BEFORE measurement; 2 reps
  each, both reported verbatim (no min/median selection).
- data/battery/v313k_engine_bench.json — committed results.
- tests/test_v313k_engine.py — 23 tests (parity, edges, accuracy, parallel, audit guard).

## BENCHMARK RESULTS (verbatim, nproc=2 / 3GB sandbox, workers=2)
| Workload | Serial | Parallel/Fast | Speedup | Parity |
|---|---|---|---|---|
| B1 parse-load 21 m15 series | 3.015s | 2.405s (fork pool) | 1.25x | EXACT |
| B1 warm memmap load (npy cache) | 3.015s | 0.035s | **86.78x** | EXACT |
| B2 replay 40 m15 registry scenarios (4 syms) | 4.058s | 2.909s | 1.40x | EXACT (metrics) |
| B3 DiagGMM k=3 EM, 8 h1 series | 1.699s | 1.272s | 1.34x | EXACT (mll) |

HONEST SPEEDUP DISCLOSURE: owner target "2-4x" assumes >=4 cores. This sandbox has nproc=2, so the
Amdahl ceiling is ~2x and measured parallel speedups are 1.25-1.4x — reported verbatim, no inflation.
The dominant REAL win on this hardware is the memory path: warm memmap load is 86.78x vs re-parse
(parse elimination). In-cycle fix disclosed: first B3 run measured 1.0x due to BLAS oversubscription
(workers x BLAS threads); fixed via _worker_init thread pinning; final numbers above.

## ACCURACY HARDENING
- kahan_sum: compensated accumulation; property-tested vs math.fsum (20 random batches, 500 elems,
  rel 1e-12) and on the classic large-accumulator cancellation case (naive loop loses the 1e4 tail;
  disclosed: py3.12 builtin sum() is itself Neumaier-compensated, so tests use an explicit naive loop).
- equity_curve_kahan: log-space compensated compounding; identity vs exp(fsum(log1p)) rel 1e-12.
- load_series_safe: explicit issues (missing_files / parse_failed:<file> / all_parts_invalid /
  cached_fallback) instead of silent None (None semantics IDENTICAL to v10).
- Edge cases covered by tests: empty input, single item, malformed fingerprint inputs, exception
  propagation from workers, concurrency (5x repeat pool create/destroy), audit fail-closed.

## PARITY CONTRACT (F-3 precedent)
load_series_safe + npy-cache + memmap paths are BIT-IDENTICAL to v10_battery.load_series on real
fixtures (XAUUSD m15, EURUSD h1, AUDJPY m30, NOSUCH both-none): ts/o/h/l/c/v array_equal, same n,
same None cases. Tests enforce before any harness may adopt the fast path.

No orders; counters untouched EXACT 8,125,655 fwd_demo=0 never_summed.

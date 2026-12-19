# HB2 — PARALLEL EXECUTION SCALE (PHASE 3K v36k) — CYCLE-1 RESULTS

- Status: RUN COMPLETE — multi-core batch executor implemented; benchmark + parity committed; **8-core 2-4x target NOT verifiable in this sandbox (2 vCPU) — PENDING_DEVICE_RUN with the committed script**
- Code: `scripts/v36k_parallel_mine.py` (ProcessPoolExecutor, fork start method, copy-on-write series preload, chunked `ex.map`)
- Benchmark artifact: `data/battery/v36k_parallel_bench.json`
- Workload: the exact committed HB1 grid (prereg `v36k_mining_prereg_hb1.json`, N=150 variants, 162,737 trades) — engine UNCHANGED.

## Benchmark (this sandbox, verbatim)

| metric | value |
|---|---|
| OS cpu_count / sched affinity | 2 / 2 |
| workers | 2 |
| sequential (preloaded cache) | 4.72 s |
| parallel (ProcessPool, workers=2) | 3.38 s |
| **speedup** | **1.40x** |
| parity sequential vs parallel | TRUE (all 150 variants metric-identical) |
| parity parallel vs committed HB1 results | TRUE (n / win_rate / profit_factor / expectancy_R / max_dd_pct all equal) |

- Honest reading: 1.40x on 2 vCPU (fork+pickle overhead ≈ the Amdahl tax at tiny per-task runtime ~30 ms). R56's "verify 2-4x on 8-core" CANNOT be verified here — the sandbox has 2 cores. The owner device can verify with the committed command:
  `/usr/bin/python3 scripts/v36k_parallel_mine.py --workers 8` → device run PENDING_DEVICE_RUN (checkpoint discipline: no claimed device numbers).
- No verdict re-assembly in the parallel path: HB1 verdicts remain the authoritative results (the bench reuses `v36k_mine_hb1` primitives verbatim and asserts metric parity against the committed artifact instead of re-deciding).

## Design notes (committed)

1. Series are preloaded in the parent before pool creation; workers inherit via fork copy-on-write (no per-worker reload).
2. Deterministic: `run_variant` is pure; permutation stage untouched (0 candidates in HB1 → permutation not exercised; parity asserted on all computed metrics).
3. `--workers N` exposed for device scaling tests; exit code 1 on any parity failure (a parallel result that differs from sequential is a HARD FAIL, never silently accepted).
4. No counters touched; no enqueue; no orders (R1/R52); demo LOCKED.

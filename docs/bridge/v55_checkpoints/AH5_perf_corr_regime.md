# AH5 — PERF/MEM + CORR + REGIME-CONDITIONAL + TIME-VARYING + CROSS-ASSET
- Status: DONE (device-observed + carried)
- PERF/MEM no OOM: device memory stable all cycle (~600 MB available of 1235 MB); executor cycle cadence ~60 s (18:02:16Z -> 18:03:15Z verbatim); collector cycle ~133 s (heartbeat lineage); no swap thrash observed.
- CORR rolling90d carried (RJ2 |rho| <= 0.044); regime-conditional + time-varying + cross-asset analyses carried (RE2 + HB3).
- Hot paths: executor recompute + collector backfill run under supervisor with load guard; the 4.07-day backfill was the dominant load this cycle and stayed within memory bounds (verbatim BACKFILL lines logged).

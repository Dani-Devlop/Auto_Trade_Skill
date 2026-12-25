# SA3 — FOCUS NEAR-CELLS / GATE ACCELERATION (R167) — v48-FULL cycle-1

**Generated**: 2026-12-25T10:15:18Z | Near-cells: K-002 (13 to 30), A-017853 (8, PRESTAGED-REJECT), F-001 (15), H34 (21), E-024378 (20)

## Zero-missed-trigger audit — root cause found for FX/metals staleness: MARKET HOLIDAY (not a defect)

- **Evidence**: direct device fetch of Yahoo GC=F 15m (1d range) at 2026-12-25T10:15:18Z returns 15 bars with **last_ts=2026-12-24T18:00:00Z** — that is the official COMEX/CME early close (13:00 ET, Christmas Eve). Dec 25 = market holiday; FX/metals sessions CLOSED. Yahoo publishes no bars because the UNDERLYING MARKET IS CLOSED.
- **Device behavior CORRECT**: AF5 COVERAGE guard fired verbatim (`yah_XAUUSD_m15: last bar 16.2h old (threshold 6h) — silent chunk gap suspected; retry+sha next cycle`) for XAUUSD/XAGUSD/SPXUSD; collector keeps cycling (2026-12-25T10:13:31Z, cycle_s 131.6, backfills 21); yahoo fetch honors Retry-After/backoff; bars auto-resume + backfill repairs the gap (kind=pause_gap_backfill verbatim in backfill_log) when the venue reopens. No hotfix needed — collection honoring the market calendar is correct behavior.
- **Impact (honest ETA honesty)**: FX/metals near-cells (K-002 XAUUSD, H34 XAGUSD, F-00x JPY pairs) cannot accrue while their markets are closed; SA2 calendar ETAs may slip ~1-2d (K-002 ~2026-12-30 -> possibly ~2026-12-31). Crypto 24/7 cells unaffected: latest bnc_BTCUSDT_m1 file age 1 min (live).
- EURJPY mapping verified: EURJPY=X -> 5m TF (bars yah_EURJPY_m5_20261225.csv.gz, last write ~05:17Z — consistent with FX holiday close); F-001 EWMAC-EURJPY accrual +8 overnight happened BEFORE the holiday close (bars present through Dec 24 evening).

## Acceleration levers (mechanical, no fabrication)

1. Executor evaluates every bound cell EVERY cycle (379 scenarios; no starvation; zero capacity rejections) — verified at SA1/SA2.
2. Collector coverage guards (AF5) actively detect and repair gaps (crypto pause-gaps backfilled continuously: PEPE/UNI/XLM verbatim entries at 10:11:31Z).
3. NO signal injection possible by design (signals are strategy triggers on real bars; injecting = fabrication — forbidden). Signal "allocation" = ensuring feed completeness + exhaustive evaluation, both VERIFIED.
4. New binds (the only true accrual accelerant) require owner word — not given this cycle (SA1 verdict carried).

## Verdict

- Near-cells: feed coverage **VERIFIED with holiday-pause root cause** (FX/metals paused by market calendar, auto-resume armed; crypto continuous).
- Zero-missed-trigger assurance: **crypto VERIFIED live; FX/metals VERIFIED-paused with mechanical evidence** (last_ts 2026-12-24T18:00:00Z = official early close).
- K-002 remains the FIRST-CONFIRM CANDIDATE (n=17, dist 13); A-017853 prestaged-REJECT armed (R50 fire-on-live-cross only).
- rc=7 LOCKED; counters monotonic; no orders; no scheduled tasks; no fabrication.

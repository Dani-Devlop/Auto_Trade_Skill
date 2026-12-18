# v40 BA8 — DATA-QUALITY CROSS-VALIDATION (checkpoint)

- Artifact `data/battery/v40_ba8_dataquality.json`; script `scripts/v40_ba8_dataquality.py`. Sandbox-feasible scope declared in-script; skipped items disclosed.

## A) Broker M1 vs collector Yahoo (XAU/XAG/CHFJPY m15+ht1)
- **INSUFFICIENT OVERLAP**: broker M1 snapshot = 82-min window (2026-12-16 18:59-20:20, n=82-92 bars); yahoo collector stores are daily files 12-13..16 → only 0-2 common h1 buckets, 0 m15 buckets. **No divergence verdict possible on sandbox.** Cross-feed validation with full overlap = QUEUED device-side task (bounded, when SSH returns). No artifact fabricated.

## B) Broker M1 internal integrity — CLEAN
- 3 symbols x 82-92 bars: **0 OHLC violations, 0 dup-ts, 0 gaps>3x median; zero-range share 0.0**; 1 unsorted ts in XAUUSD (flagged; single-bar ordering, harmless for aggregation, noted).
- snapshot-vs-live files: 0 overlapping ts (live = later window; append-only continuity; no double-feed check possible locally — device-side).

## C) histdata m1 2025 integrity (21 symbols) — CLEAN
- **0 OHLC violations across all 21 symbols**; 0 dup-ts; 0 unsorted.
- zero_volume_share = 1.0 for FX/metals (histdata m1 has no volume column — KNOWN FEED PROPERTY, not an artifact).
- gaps>3x median: 229-465/year per symbol = weekend/holiday closures (structural, expected).
- (2024 files: same structure, inherited from the v10 verification; 21 files checked for 2025.)

## D) Binance m1 forward bars (collector store) — CLEAN
- 5 BTCUSDT daily files checked (n=425-1439): 0 OHLC violations, 0 gaps>3x, 0 dups.

## Verdict
- **No feed artifact detected on any sandbox-feasible check.** R35 regression suites unaffected (no failure to feed in).
- Remaining cross-feed validations (broker-vs-yahoo full overlap; Yahoo-vs-histdata 2024-25 era archive) are device-side tasks — queued for SSH recovery, bounded.

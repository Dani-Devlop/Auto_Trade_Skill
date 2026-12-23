# WI DATA INTEGRITY + REPRODUCIBILITY — v49.1 cycle-1 (owner words: DATA INTEGRITY, REPRODUCIBILITY)

## WI1 PROVENANCE + SURVIVORSHIP + CORP-ACTIONS/rollover
- Sources: Binance m1 (T1/T2 + T3-gated), Yahoo 15m/1h/1d, weekly COT (+2wk
  merge) — provenance table in the artifact. Survivorship: registry is the
  PRE-REGISTERED universe (no post-hoc symbol additions). FX/metals: no
  splits; crypto: continuous spot; futures rollover = provider-dependent
  (monitored via gap detection; no local adjustment applied — disclosed).

## WI2 TZ/DST + GAPS + QUALITY SCORES (34 series, 678,139 rows audited)
- tz contract: ALL ts UTC epoch seconds — 0 violations; DST = UTC-only epoch
  math (no DST surface).
- ROW-LEVEL CLEAN: 0 NaN/inf, 0 OHLC-violating rows (collector append
  validation holds — the WE3-KJ upstream defense confirmed on real stores).
- Flagged (structural, disclosed, NOT corruption): 419 gap transitions =
  weekend/session closures (FX/metals Fri->Sun) + collector pause-gaps
  (auto-backfilled live: pause_gap_backfill rows verbatim); 413 monotone
  flags = ~1/file cross-file boundary overlaps (context vs bars warmup
  ranges) — handled by the loader's strictly-increasing merge contract.
- Quality scores per (symbol,tf) committed; worst XAUUSD_h1 91.53 (weekend
  gap density), all >= 91.5; NO quarantine events (nothing bad to quarantine —
  honest).

## WI3 DEPENDENCY/SEED/IMAGE PINNING + ENV MANIFEST
- data/forward/reports/v49_wi3_env_manifest.json: device py/numpy/requests +
  image (ejtraderLabs Alpine, cgroup) + canonical /usr/bin/python3 (v31
  PATH-divergence immunity) + sandbox py/numpy/pytest + SEEDS REGISTRY
  (1234/20261223/20261224/7) + spec sha16 pins (AK/AO/AP/AQ).
- NO unpinned drift: stochastic artifacts declare seeds in preregs.

## WI4 REBUILD-FROM-SCRATCH + DETERMINISTIC PARITY
- Fresh double-rebuild of the TRACKAK-008 filter from registry + raw series:
  IDENTICAL row sets (54 rows) — rebuild determinism proven.
- default_rng(7) boot parity: identical.
- WC replay parity: 0/2048 universe cells mismatched vs committed mines.
- Executor counters: idempotent per-cycle recompute (design, verbatim).

## WI5 DATA-LINEAGE LEDGER
- raw (collector stores) -> clean (loader contracts incl K-2 disclosure) ->
  feature (vb.indicators + C1 fam_cond paths) -> signal (registry replay ->
  cells ledger -> signals_inbox -> hash-chained shadow journal); invariant:
  no branch writes orders (rc=7 structural lock); provenance pinned by
  MANIFEST.sha256 + audit chain. Committed in the artifact.

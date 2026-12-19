# PHASE 3K (v31) — 3K_IA8 REGRESSION HARDENING v2 (owner word REGRESSION HARDENING)

Suite: 379 baseline -> 428 tests, ALL PASS (canonical invocation: 3 standalone scripts run
separately — paths 7/7 PASS, merge 16/17 PASS same disclosed device-fetch skip since v39, order
module main()). No regressions introduced; 2 in-cycle test bugs caught+fixed before commit
(Kahan counterexample was a known Kahan-failure case, replaced by the classic large-accumulator
demo with the py3.12-compensated-builtin disclosure; unpicklable closure in a pool test).

## NEW COVERAGE (+49 tests)
- tests/test_v313k_engine.py (23): bit-identical parity vs v10 on real fixtures, npy-cache
  fingerprints, Kahan vs fsum property tests, equity identity vs exp(fsum(log1p)), drawdown,
  parallel determinism/serial-fallback/exception-propagation/concurrency, worker BLAS pinning,
  audit record() fail-closed + chained appends, repair scheme (core-verbatim + verifiable chain).
- tests/test_v313k_edge.py (26): malformed CSV.gz (header-only/short-rows/non-numeric/empty/
  <300-rows/NaN-bar -> None), load_series_safe parse_failed + all_parts_invalid reporting,
  equity fail-loud on ruin (r=-150 @1%) + deep-loss survival (-> 0.01 exact),
  validate_features guards (NaN / zero-variance / tiny) — WITH THE DISCLOSED FINDING that the
  IC1-lineage DiagGMM silently propagates NaN weights on constant features (latent, never
  triggered in committed runs; guard added, test documents the raw behavior), max_drawdown
  monotonic decline, bh_fdr empty/all-ones, dwell_trans empty/single-run, replay_fast zero-signal
  -> [], apply_masks kill-session zeroing, indicators tiny-series raises (documented v10 guard
  boundary), parallel 1000-item chunking + repeat-pool stability, 200k-element accumulation
  (memory pressure), IA3 pool_task determinism + CI ordering property.

## CONTRACTS DOCUMENTED (not changed)
v10 engine semantics UNTOUCHED (all committed results trace to it); every edge behavior asserted
is the ACTUAL behavior probed before writing the test (no aspirational asserts).
Counters untouched; no orders.

# AG3 — DATA INTEGRITY + REPRO + BROKER REALISM + SAFEGUARDS
- Status: DONE
- DATA: reseed sha-verified (AA3); collector backfill integrity (malformed/header lines skipped verbatim; gap backfills logged with row counts e.g. "BACKFILL LTCUSDT m1 1798140660..1798480800 rows=5670"); manifest+sha committed by pusher per cycle.
- REPRO: RJ3 deterministic repro parity carried; RB2 mining re-run determinism (identical 10 survivors) carried.
- BROKER REALISM: cost engine 0.10% lineage + funding p90 handling; GA0 WS/REST latency measured; slippage buffers carried.
- SAFEGUARDS: locked (AE3); no keys in repo; .env 600 x2 + .sshpw 600 on device; secret scan CLEAN.

# MA8 REAL BACKFILL STORES (v75) — 20261231T123215Z
- binance: 48/49 coins M15 x 30d fetched (1 failed disclosed in manifest); bars total in manifest; endpoint api.binance.com/api/v3/klines; provenance + per-symbol first/last in data/backfill/v75/manifest_v75.json
- histdata: INDEX reachable but form-download NOT automated within bounded budget -> disclosed verbatim; FX warmup continues on carried histdata 199-file stores (QA4)
- WARMUP-ONLY law: these stores never sum with forward counters (carried)

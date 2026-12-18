# v45.1 GB1 SHADOW SANDBOX VALIDATION (MOCK_SANDBOX_VALIDATION)

Engine: scripts/v45_shadow_engine.py. Signals: SYNTHETIC (mock_inbox seed 20261219, labeled MOCK_SANDBOX). Quotes: REAL committed exchange M1 bars (data/forward/bars bnc_* crypto; label EXCHANGE_M1; spread MODEL_DEFAULT_SPREAD for crypto since no demo SYMBOLINFO exists for them in the committed snapshots).

This is an ENGINE VALIDATION record only - it is NOT a demo track record. The REAL-DEMO sustained record (real broker demo quotes from the MT5 bridge wire, >=24h or >=50 signals) is produced ON DEVICE after the v44 REBUILD deploy; until then its status is PENDING_DEVICE_RUN.

R52: no orders anywhere; forward_demo_trades untouched; rc=7 lock active.

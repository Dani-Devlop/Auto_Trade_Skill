# v36k HB1 SHADOW SANDBOX EXTENSION (MOCK_SANDBOX_EXTENSION)

Cycle-1 final pass, 2026-12-19. Engine: scripts/v45_shadow_engine.py UNCHANGED
at HEAD. Inbox: 40 synthetic signals (schema identical to engine mock_inbox;
seed 20261219; keys MOCK|<sym>|20261219|i) appended by the sandbox helper
scripts/v36k_hb1_inbox.py because the engine's device-default MOCK_SYMS
(XAUUSD/EURUSD/XAGUSD) have NO exchange M1 bars in the sandbox and the device
bridge is down (device last seen 2026-12-18T10:29:30Z). Quotes: REAL committed
exchange M1 bars (data/forward/bars bnc_* BTCUSDT/ETHUSDT/XRPUSDT; label
EXCHANGE_M1; spread MODEL_DEFAULT_SPREAD — no demo SYMBOLINFO for crypto in
committed snapshots). Fills: 27 (conservative fill model, risk caps 0.25% /
3-concurrent / 7-day / 3-loss pause, kill-switch DD15 armed).

Result: equity 3000.00 -> 3019.5356, max DD 0.254%, WR 44.44%, PF 1.176,
journal 107 lines chain verified (sha256 chain). rc=7 refusal re-proven live:
ATS_ALLOW_REAL_ORDERS=1 -> FATAL rc=7 exit (R52 structural lock).

THIS IS AN ENGINE VALIDATION EXTENSION RECORD ONLY - NOT a demo track record
and NOT production proof. The REAL-DEMO sustained record (real broker demo
quotes from the MT5 bridge wire M1 + SYMBOLINFO median spreads, >=24h or
>=50 signals, risk manager + kill-switch, tamper-evident journal) is produced
ON DEVICE after the owner deploys deploy/Dockerfile (HB0: PENDING_OWNER;
device down 23h+). Status: PENDING_DEVICE_RUN.

R52: no orders anywhere; forward_demo_trades untouched; rc=7 lock active.
Counters untouched; never_summed (historical 8,125,655 NOT combined).
Negative expectancy of synthetic signals is expected and validates the ENGINE
(not edge): per-symbol sum_r BTCUSDT +0.84 / XRPUSDT -5.09 / ETHUSDT +6.91.

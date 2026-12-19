# HB1 DEVICE SHADOW RECORD — cycle-1 final pass status

Phase 3K (v36) · 2026-12-19 · R52 / R59 · checkpoint dir docs/bridge/v36_checkpoints/

## Verdict: REAL-DEMO sustained record = PENDING_DEVICE_RUN (honest, not claimable)

The mission asks for a sustained real-demo shadow record (>=24h or >=50
signals) on REAL BROKER demo quotes (bridge wire M1 + SYMBOLINFO median
spreads). That record can only be produced ON DEVICE. Per HB0: the device is
down (last seen 2026-12-18T10:29:30Z, 23h+ stale, zero pusher commits) and the
rebuild is PENDING_OWNER. **No REAL-DEMO record is claimed** — fabricating one
would violate the honesty contract.

## What was delivered instead (engine validation extension, labeled)

- Sandbox shadow cycle extended on the UNCHANGED engine at HEAD:
  `data/forward/shadow/validation_1219/` (README + journal + summary +
  track_record + pnl_curve + inbox).
  - 40 MOCK_SANDBOX synthetic signals over REAL committed exchange M1 bars
    (BTCUSDT/ETHUSDT/XRPUSDT, label EXCHANGE_M1, MODEL_DEFAULT_SPREAD);
  - 27 fills, equity 3000.00 -> 3019.5356, max DD 0.254%, WR 44.44%, PF 1.176;
  - sha256 journal chain verified (107 lines); kill-switch armed (DD15), not
    fired this cycle;
  - risk caps exercised: 0.25% sizing, 3 concurrent, 7/day, 3-loss pause.
- Engine rc=7 lock re-proven LIVE: `ATS_ALLOW_REAL_ORDERS=1` -> FATAL rc=7
  (structural R52 refusal).
- Prior record (`data/forward/shadow/validation/`, 2026-12-18: 72 sig / 31
  fills / 175-line chain) untouched — the two records are separate, both
  labeled MOCK_SANDBOX, never merged into any forward counter.

## Why the inbox was built by a helper (disclosed)

`--mock-inbox` uses device-default MOCK_SYMS (XAUUSD/EURUSD/XAGUSD); no
exchange M1 for those exists in the sandbox, so it appended 0 signals. The
helper (`/home/z/my-project/scripts/v36k_hb1_inbox.py`, sandbox-side, not a
repo script) emits the exact same signal schema/label over symbols that DO
have committed exchange M1 (crypto). The engine itself was NOT modified
(R16); the inbox is a documented engine input path.

## Production-proof path (unchanged, single blocking item)

Owner deploys `deploy/Dockerfile` -> GB8 checklist -> pipeline children start
(shadow 5-min supervised) -> bridge wire M1 + SYMBOLINFO snapshots feed the
SAME engine on-device -> pusher commits shadow artifacts -> this checkpoint's
PENDING_DEVICE_RUN flips to a REAL-DEMO record at >=24h or >=50 signals
(R52). rc=7 stays locked the whole time (no real orders).

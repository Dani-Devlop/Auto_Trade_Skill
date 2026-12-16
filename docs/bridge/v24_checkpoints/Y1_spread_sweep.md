# Y1 — On-device broker spread sweep (v24.1 cycle-1)

Date: 2026-12-16, session=london (UTC 11:53–11:56). Read-only (R1): only ACCOUNT + SYMBOLINFO (+ bounded CONFIG subscription probe). NO TRADE strings exist in any client used.

## Route
Public ZMQ resets (v23 evidence) → ALL broker reads ON-DEVICE via SSH
(`root@tramway.proxy.rlwy.net:53142`), client `/root/src/zmtp_ro_client.py`
lineage (pure-stdlib ZMTP 3.1 NULL). New sweep tool: `/root/src/v24_y1_sweep.py`
(mirror: `scripts/v24_y1_sweep.py`), CONFIG probe: `/root/src/v24_y1_config_probe.py`.

## Findings (verbatim numbers from snapshots)
1. ACCOUNT: server=MetaQuotes-Demo, currency=USD, balance=3000.0, equity=3000.0,
   trading_allowed=1, bot_trading=1 — demo asserted (no account number stored/printed).
2. First sweep: EURUSD live (spread=3 pts, bid=1.07012); **XAUUSD/XAGUSD/CHFJPY
   bid=0.0/ask=0.0/spread=0** — Market-Watch subscription gap (quotes flow only for
   subscribed symbols; EURUSD was subscribed via chart).
3. Bounded CONFIG probe (1 attempt, R8): CONFIG {symbol, chartTF=M1} per the 3
   zero-quote symbols → all replied `error:false ... ERR_SUCCESS`
   (function=ScriptConfiguration). Stream frames drained: 0.
4. Post-CONFIG re-sweep — REAL quotes flow, subscription persisted:
   - EURUSD: spread=3 pts (point 1e-05, digits 5), bid=1.07027 ask=1.07030, swap L/S −0.7/−1.0
   - XAUUSD: spread=15 pts (point 0.01, digits 2), bid=3657.26 ask=3657.41, swap L/S −12.6/−4.6
   - XAGUSD: spread=6 pts (point 0.001, digits 3), bid=42.051 ask=42.057, swap L/S −2.3/+0.2
   - CHFJPY: spread=9 pts (point 0.001, digits 3), bid=185.938 ask=185.947, swap L/S −0.5/−0.1
5. swap_long/swap_short ARE exposed per symbol (upgrades the v23 "swap UNAVAILABLE"
   blocker for swap; commission remains NOT-EXPOSED by EA v3.04).

## Session coverage (honest)
This cycle-1 sweep sampled the **london** session only (16 records: 5 sweep + 6 probe
+ 5 re-sweep). Asia/NY/overlap session snapshots accumulate in the same append-only
JSONL across future cycles; per-session spread stats are NOT yet claimable.

## Artifacts
- `data/forward/broker/broker_spread_snapshots.jsonl` (append-only; AD-017 isolated namespace)
  sha256=c5ca92e2be71b8a8dbba15b1971c26cf325b58b86f99da2788a3572ea23edb38
- on-device: `/root/src/broker_spread_snapshots.jsonl` (source of truth), sweep+probe tools in `/root/src/`
  (mirrored to `scripts/bridge/v24_y1_sweep.py`, `scripts/bridge/v24_y1_config_probe.py`)
- no secrets: ACCOUNT replies reduced to server/currency/demo assert; no login/name/token stored

## Session-2 sweep (added post-initial commit)
- 2026-12-16T13:03:50Z, session=**london_ny_overlap** (4/4 symbols live):
  EURUSD 3 / XAUUSD 15 / XAGUSD 8 / CHFJPY 7 pts; ACCOUNT demo asserted.
- Session coverage now: london + london_ny_overlap (asia/ny/late accumulate in later
  cycles). Spreads stable within ±2 pts across the two sessions sampled today.

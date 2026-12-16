# v26.1 V3/V4 — AUDITOR FETCH + BROKER SOURCE (ISOLATED) STATUS

## V3 auditor (cycle-1)

- Device pipeline runs 24/7 (supervisor + children verified alive after restarts).
- Sandbox SFTP-fetched /root/forward_state/data/forward (2.71MB tar, 2026-12-16T18:21Z) into repo data/forward: bars (incl. 11 new 15m day-files), context (9 rewritten stores), cot, trades, counters.json, cells_v14.jsonl, manifest.json, checkpoints.json, backfill_log.jsonl, heartbeats, postmortems. Device-text logs/ and heartbeat/tg flags stay device-local (operational, not audit artifacts).
- Broker wire fetched to repo data/forward/broker/bars/: M1_{EURUSD,XAUUSD,XAGUSD,CHFJPY}.csv + bridge_alive.json + auditor_fetch_v26.json (fetch metadata, m1_file_age_s=6).
- Counters recomputed by the ENGINE only (idempotent recompute); nothing hand-edited. historical 8,125,655 never summed; Track C (51) never counts toward pass-set.
- Daily accrual TG from device: first canonical send "tg_daily: sent (766 chars)" (flag 2026-12-16). Disclosure: one earlier SANDBOX test-send (780 chars, pre-fix test-root numbers) reached the owner chat during the live send-path test.
- Failure disclosed: tg_daily SyntaxError on device 18:12-18:25Z (child crash-loop 8x, bounded backoff contained blast radius; fixed in b816354).

## V4 broker stays ACTIVE + ISOLATED (prereg_v22_broker_source ACTIVE, owner-worded)

- instance-3 terminal64.exe /config:mt5_login_agentbridge.ini running (pid 4183).
- Closed-M1 wire: all 4 M1_*.csv age 6s at fetch (18:21Z) — broker bars land in data/forward/broker/bars/ ONLY (isolated namespace; R9/AD-017).
- Resub loop: 900s cycle, symbols_ok=4/4, spread snapshots appending to /root/src/broker_spread_snapshots.jsonl (XAUUSD/XAGUSD/CHFJPY/EURUSD SYMBOLINFO asks/bids).
- **Counted-trade source remains EXCHANGE FEEDS** (Binance/Yahoo) for all ACTIVE pre-regs. Broker series = cost calibration + cross-check ONLY. Switching counted source to broker requires NEW pre-reg + owner word (unchanged from v26.1 mission).
- Verbatim anomaly (UNTESTED hypothesis, monitored): bridge_alive.json last full write 12:04:27Z while bridge_alive.json.tmp refreshed 18:17Z; operative freshness = M1 files <10s. Not root-caused this cycle.

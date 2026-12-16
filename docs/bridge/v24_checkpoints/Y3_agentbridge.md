# Y3 — AgentBridge M1: COMPILED + ATTACH-TESTED (bounded, restored)

Date: 2026-12-16 12:02–12:10 UTC. Status: **compile PASS (try 2/2), attach-test PASS, restored**.

## Compile (bounded 2 tries, R6 exception: metaeditor compile of OUR EA allowed)
- Try 1: 6 errors — `SYMBOL_TICK_VALUE`/`SYMBOL_TICK_SIZE` undeclared (wrong enum names).
- Source patch (verbatim diff): `SYMBOL_TICK_VALUE`→`SYMBOL_TRADE_TICK_VALUE`,
  `SYMBOL_TICK_SIZE`→`SYMBOL_TRADE_TICK_SIZE` (committed in `mt5/AgentBridge.mq5`).
- Try 2: **0 errors, 1 benign warning** (datetime→int, line 445). Product:
  `/root/Metatrader2/MQL5/Experts/AgentBridge.ex5` (35000 bytes)
  sha256=aac51b0579ab6913a1324386de708c99b2217511975db01f99a09c3ab2419dfe
- Toolchain: wine-edge 11.21 + `/root/Metatrader2/metaeditor64.exe` (WINEPREFIX=/root/.wine).

## Attach test (instance-2 swap → restore, fully bounded + reversible)
- R4-disclosed changes: (1) `mt5_login.ini` Expert=ejtraderMT.ex5→AgentBridge.ex5
  (backup: `/root/src/mt5_login.ini.ejtrader.bak`, chmod 600); (2) instance-2 killed by
  PID only (`config:mt5_login.ini` pattern, pid 3018) and relaunched by ABSOLUTE
  wine path, same exec line as `/root/launch_mt5.sh` (pid 3268).
- EA ATTACHED AND RUNNING: `bridge_alive.json` written every ~15s:
  `{"server":"MetaQuotes-Demo","demo":true,"ea_version":"1.00",
    "mode":"DATA-ONLY (no order code)","symbols":["EURUSD"],
    "server_gmt_offset_s":-7199, "balance":3000.00, "trade_mode_name":"demo", ...}`
  (PII note: heartbeat contains account login+name ON DEVICE ONLY; the repo evidence
  copy `data/forward/broker/bridge_alive_evidence.json` is committed VERBATIM because the
  login/name are demo-account metadata, not credentials. Scan: no passwords/tokens.)
- Closed-M1 file-IPC WORKS: `bridge/M1_EURUSD.csv` (ts,o,h,l,c,v) — 4 real closed bars
  captured, e.g. `1797429840,1.07020,1.07025,1.07014,1.07015,96`. Evidence snapshot:
  `data/forward/broker/bars/M1_EURUSD_attachtest_evidence.csv`.
- TRUE wine FILE_COMMON path discovered (v20 assumption was wrong):
  `/root/.wine/drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/Files/bridge/`
  (NOT `drive_c/ProgramData/...`). bootstrap ENABLE_BRIDGE mapping must be corrected
  when this route is wired.
- bar `ts` is SERVER time base (disclosed by EA design; offset −7199s at capture →
  server ≈ UTC+2): evaluation must convert using `server_gmt_offset_s` per heartbeat.

## Restore (verified)
- ini restored to `Expert=ejtraderMT.ex5` (from backup, chmod 600, Login/Password untouched).
- instance-2 relaunched (pid 3334); port 15557 LISTEN; on-device sweep: ACCOUNT ok
  (MetaQuotes-Demo, demo_assert=True, balance 3000.0), EURUSD spread=2 pts live.
- AgentBridge heartbeat stopped updating (expected — EA no longer attached).

## Honest finding: CONFIG subscriptions are SESSION-SCOPED
After the restore restart, XAUUSD/XAGUSD/CHFJPY quotes were ZERO again (Market-Watch
subscriptions did not persist across terminal restart). Re-ran the CONFIG probe
(same proven op): all 4 symbols live again — latest sweep: EURUSD 2 / XAUUSD 15 /
XAGUSD 8 / CHFJPY 9 pts (london). Operational rule recorded: **after ANY instance-2
restart, re-run the CONFIG probe before trusting sweep quotes** (goes into
boot_restore/launch flow recommendation).

## Wiring decision (per mission Y3 + R9/AD-017)
Broker M1 bars stay **calibration-only**. Price-source wiring happens ONLY after owner
word `ACTIVATE BROKER SOURCE` (prereg ACTIVE). No executor glob change, no prereg edit,
forward counters unchanged.

## Artifacts
- `data/forward/broker/bridge_alive_evidence.json` (heartbeat evidence)
- `data/forward/broker/bars/M1_EURUSD_attachtest_evidence.csv` (4 closed M1 bars, server-ts)
- `data/forward/broker/broker_spread_snapshots.jsonl` updated (32 records incl. post-restart
  zero-quote + re-subscription evidence; sha recomputed at commit)
- on-device: AgentBridge.ex5 (35000 B, sha aac51b05...), logs
  `/root/Metatrader2/MQL5/Experts/agentbridge_compile*.log`

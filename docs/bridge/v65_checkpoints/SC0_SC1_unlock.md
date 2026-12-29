# v65 SC0-SC1 — GATE + UNLOCK 15558 (R232/R234): ATTACHED, PONG, orders_enabled=true, TINY 0.01

## SC0 — gate (all TRUE, verbatim probes 2026-12-29)

- **BRIDGE_OK**: `15557 PONG {status:PONG, demo:true, utc:19:44:54Z}`; ACCOUNT
  `{error:false, broker:MetaQuotes Ltd., server:MetaQuotes-Demo, login:10013976002,
  trade_mode:"demo", trading_allowed:true, bot_trading:true, balance:3000.0,
  equity:3000.0}`; M1 XAGUSD freshness: last broker-stamped bar 1798580640 +
  server_gmt_offset_s(-7200) => age ~87s < 120s (R230). SYMBOLINFO XAGUSD:
  digits=3 point=0.001 bid 41.055 ask 41.063 => **pip = 10*point = 0.01** (EA
  formula verbatim: pip = 10*point when digits in {3,5} else point).
- **AUTONOMOUS_DEMO**: v65 owner words EFFECTIVE (EXACT) + device
  phase7_owner_words.json (ACCEPT_WALK_FORWARD + TINY_SIZE_ACK, 2026-12-29T07:50:00Z).
- **TINY-SIZE-ACK**: same words + phase7_tiny_config.json (0.01 lots, 3% daily
  loss, hard cap 0.01) + client A3 (MAX_LOTS=0.01) + EA G3 (InpMaxLots=0.01).
- pass_set.json: pass_set=4 (A2 gate), run_sha256 ede5732cadd0b9f7... ✓.

## Incident disclosure — cold MT5 restart (19:52:57Z) required mid-unlock

The Navigator panel became a click-through ghost after the SA1 window-restore
chaos (chrome painted, body empty, clicks passed to the chart — verbatim
screenshots in the SA checkpoint dir). Three recoveries failed (panel
close/reopen, edge-drag, undock) => decision: cold restart (the ONE proven
remedy; boot-durable posture re-proven): `supervisorctl stop metatrader` ->
`wineserver -k` + `pkill -f "terminal6[4]"` (the plain pkill matched the SSH
session itself — exit 255, v64 lesson re-confirmed) -> `supervisorctl start
metatrader`. Verbatim journal: `'10013976002': authorized on MetaQuotes-Demo
through Access Point EU 1` (auto-login via common.ini v55 AA2 credential — the
SA0 placeholder ini NOT needed at runtime, exactly as designed) +
`ATS_Bridge: INIT OK (EURUSD,M1)` 19:52:57.889 auto-INIT from the profile +
`trading has been enabled, demo account - hedging mode`; 15557 PONG 19:54:37Z.
One-click panel RE-APPEARED after restart (profile restore) => SA1 re-closed
via the same context-menu toggle (disclosed: SA1 must be re-verified after
every terminal restart; the persistent fix (global Options>Trade checkbox) was
not reachable via wine menus this cycle — owner fork).

## SC1 — unlock executed (all R232 preconditions met), evidence verbatim

UI automation (real-pixel coordinates, 1920x1080; the 1568px scaled-screenshot
lesson applied throughout):

1. Navigator reopened (View menu -> Navigator; the post-restart tree paints
   normally). Tree: Expert Advisors -> Free Robots -> ATS_Bridge /
   **ATS_BridgeV9Order** / eTraderMT.
2. First double-click hit ATS_Bridge (row offset math error) => MT5 prompt
   "Do you really want to attach 'ATS_Bridge' instead of 'ATS_Bridge' to chart
   EURUSD,M1?" — **answered No** (DATA bridge untouched; 15557 PONG re-verified
   19:57:37Z).
3. XAUUSD,M1 tab activated (caption verified "XAUUSD, M1: Gold vs US Dollar").
4. ATS_BridgeV9Order double-click at (100,258) => attach dialog:
   - **Dependencies**: Allow DLL imports ✓ ticked (695,508).
   - **Inputs** (verbatim rows): bind host `*`; REP port `15558`; hard TINY cap
     (TINY_SIZE_ACK) `0.01`; max open positions with Magic `1`; order magic
     `700700`; R234 survivor symbols `USDJPY,XAUUSD,XAGUSD`;
     **"MLST be set true at attach (owner VNC …)" false -> true** (double-click
     toggle; the InpEnableOrders input, comment-displayed).
   - **Common**: ATS_BridgeV9Order **9.00** / Dani-Devlop / "P7 TD5 guarded
     DEMO-ONLY order bridge (ZMQ_REP 15558; TINY 0.01 cap)"; Allow Algo
     Trading ✓ ticked (780,679). OK (1075,726).
5. Probe verbatim (20:02:04Z):
   - `ORDER15558: {"status":"PONG","demo":true,"orders_enabled":true,"max_lots":0.01,"port":15558}`
   - `DATA15557: {"status":"PONG","ea":"ATS_Bridge",...,"demo":true,...,"utc":"2026-12-29T20:02:04Z"}`
6. Guards armed: EA G1 demo-only / G2 orders_enabled=true / G3 lots<=0.01 /
   G4 symbols USDJPY,XAUUSD,XAGUSD / G5 max 1 magic position (Magic 700700);
   client A1-A6 unchanged; runner safeguards G-AUTH / G-LOSS 3% / G-FAT 2% /
   G-SIZE / G-CB / G-ONE.

## Runner defects found and fixed during launch (all committed)

1. G-AUTH compared trade_mode=="0" but the DATA bridge ACCOUNT returns
   `"trade_mode":"demo"` (the ORDER bridge A5 uses "0") => accept either,
   fail otherwise; + ACCOUNT retry x3 with PING-demo fallback (REQ/REP can
   transiently wedge right after the EA rebind — observed trade_mode None once).
2. The per-bucket evaluation fired once at the bucket START when the collector
   store tail lags 1-2 buckets (Yahoo 15m cadence) => completed-bar check
   correctly refused ("store tail=1798572600, expected 1798573500" verbatim) =>
   reworked to re-check every 10s WITHIN the bucket until the tail reaches
   bucket-900, one conclusive verdict per bucket, "signal pending, order not
   placed" verbatim logged once per bucket.

## Watch window (SC2)

`v65_order_runner.py --watch-minutes 85` (pid verified, log
/root/forward_state/logs/v65_runner.log) covers bucket closes 20:15 .. 21:15Z.
On the first valid engine signal: safeguards -> ONE 0.01-lot dispatch via the
UNCHANGED guarded client; if none: "signal pending, order not placed" verbatim
per bucket; after dispatch attempt (fill or not): circuit-breaker + re-lock per
R232/SC3.

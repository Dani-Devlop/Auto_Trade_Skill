# v64 RB0-RB4 — MT5 BRIDGE VERIFICATION (R230 GATE) — **BRIDGE_OK** (cycle-1, 18:16:56Z)

Probe artifact: `/root/forward_state/data/forward/reports/v64_rb_bridge_probe.json`
(pusher-whitelisted; reaches origin). Client: pyzmq REQ on tcp://127.0.0.1:15557,
device-side. All replies verbatim below.

## RB0 — 15557 LISTEN

`tcp 0 0 0.0.0.0:15557 0.0.0.0:* LISTEN` — repeatedly verified: 18:03Z (post UI
attach), 18:06:27Z (post clean-exit auto-attach), 18:15:04Z (post drill PASS).
PASS.

## RB1 — broker Connected + account balance visible

ACCOUNT reply verbatim:
```json
{"error": false, "broker": "MetaQuotes Ltd.", "currency": "USD",
 "server": "MetaQuotes-Demo", "login": 10013976002, "trade_mode": "demo",
 "trading_allowed": false, "bot_trading": true,
 "balance": 3000.0, "equity": 3000.0, "margin": 0.0, "margin_free": 3000.0,
 "margin_level": 0.0, "server_gmt_offset_s": -7199,
 "utc": "2026-12-29T18:16:56Z"}
```
Corroboration: terminal log `authorized on MetaQuotes-Demo through Access Point EU 1
(ping: 1.09 ms, build 6416)` (16:59:55Z boot; identical at 17:03Z boot);
screenshot 18:0xZ shows Market Watch quotes flowing + `Balance: 3,000.00 USD,
Equity: 3,000.00, Free Margin: 3,000.00`. PASS.

DISCLOSED: `trading_allowed=false` = terminal-level AutoTrading button state OFF
(per-EA Allow Algo Trading = true). Irrelevant to the DATA-ONLY gate; MUST be toggled
ON before any RC1 order (recorded as an RC1 precondition, not an RB blocker).

## RB2 — M1 bars fresh (<120s)

M1 EURUSD count=3 reply verbatim:
```json
{"error": false, "action": "M1", "symbol": "EURUSD", "count": 3,
 "server_gmt_offset_s": -7199, "utc": "2026-12-29T18:16:56Z",
 "bars": [[1798575180,1.06307,1.06307,1.06297,1.063,50],
          [1798575240,1.063,1.06305,1.06299,1.063,37],
          [1798575300,1.063,1.06301,1.06292,1.06297,58]]}
```
Age derivation (offset-explicit): device epoch at probe = 1798568216 (18:16:56Z,
device clock == sandbox clock within 3s). MT5 bar epochs are SERVER-time-rendered
(server = UTC+2 per `server_gmt_offset_s=-7199`): last closed bar UTC epoch =
1798575300 − 7199 = 1798568101. Age = 1798568216 − 1798568101 = **115.1s < 120s**.
PASS. (Probe's raw `dev_now − bar_epoch = −7083.9s` artifact = missing offset
correction in the probe client; disclosed, not an EA defect. Bars are 60s-spaced,
volume>0, live Monday FX session.)

## RB3 — round-trip ping/pong

`{"action":"PING"}` → `{"status":"PONG","ea":"ATS_Bridge","version":"1.00",
"repo":"Auto_Trade_Skill","phase":"PHASE 3S (v45)","port":15557,"demo":true,
"server":"MetaQuotes-Demo",...}` — **latency 14.9 ms** (ACCOUNT 11.8 ms, M1 15.7 ms).
REQ/REP lockstep confirmed. PASS.

## RB4 — VERDICT

**BRIDGE_OK** — RB0 ✓ RB1 ✓ RB2 ✓ RB3 ✓. R230 gate satisfied: demo trading
preconditions (R232: exact words AUTONOMOUS_DEMO + TINY-SIZE-ACK + BRIDGE_OK) are now
ALL satisfied; RC unlock may proceed under R232 with re-lock after ONE 0.01-lot order.
15558 (order bridge) is intentionally DARK until RC1 attach (not part of the R230
data-gate). No orders placed in RA/RB missions; counters untouched.

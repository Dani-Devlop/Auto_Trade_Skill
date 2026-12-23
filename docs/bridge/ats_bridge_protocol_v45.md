# ATS_Bridge.mq5 — ZMQ DATA bridge protocol spec (PHASE 3S / v45)

- Repo: https://github.com/Dani-Devlop/Auto_Trade_Skill
- Phase: PHASE 3S (v45), SA0 — authored in-repo BEFORE any device action (R104)
- Source: `mt5/ATS_Bridge.mq5` (repo-committed; the ONLY EA built for this role)
- Pins: `tests/test_v45_ats_bridge.py`
- Round-trip probe: `scripts/bridge/ats_bridge_rt_test.py` (stdlib-only REQ client)
- Status at authoring: **AUTHORED-UNTESTED** (compile = SA1 on device, attach = SA2 by
  owner via VNC). If compile/attach fails after bounded tries the bridge stays
  `WAITING_FOR_EA` and the file-IPC fallback (`mt5/AgentBridge.mq5`, v24 Y3 artifact)
  stands. Nothing faked.

## 1. Role and scope

`ATS_Bridge.mq5` is a **read-only demo-data bridge**: it answers JSON queries from the
device-side tooling over ZeroMQ and never places orders. It exists because the
deployment image's native `ejtraderMT` EA is THIRD-PARTY and is **never attached**
(R104); its archived source (`docs/bridge/evidence/ejtraderMT.mq5`) was used only as a
reference for the MQL5 `Zmq.mqh` API shapes that are known to compile inside this
image. The earlier in-repo EA `mt5/AgentBridge.mq5` (file-IPC contract of
`scripts/v14_mt5_bridge.py`, compiled once on the retired device per v24 Y3) remains
in the repo untouched as the file-IPC fallback; this EA is the ZMQ bridge required by
the v45 mission ("ZMQ REQ/REP on 15557 + DLL").

## 2. Wire format

- Transport: ZMTP 3.1, NULL security mechanism, one `ZMQ_REP` socket bound on
  `tcp://*:<SysPort>` with `SysPort = 15557` (inputs `Host="*"`, `SysPort=15557`).
  `Host != "*"` makes the EA CONNECT instead of BIND (unused in this campaign).
- Client side: `ZMQ_REQ` lockstep (REQ -> REP, one request then exactly one reply).
- Requests and replies are **single JSON text frames**.
- Request shape: `{"action":"<CMD>", ...}` with per-action fields below.
- Reply shape: single JSON object, `error:false` on success, or
  `{"error":true,"error_code":"...","action":"..."}` on failure. Unknown actions —
  including any order-like action — always get `error_code =
  "unknown_or_forbidden_action"`; there is **no order code path in the EA** (V8):
  no `OrderSend`, no `OrderClose`, no `CTrade`, no trade/position functions, no
  `TRADE` action handler.

## 3. Actions

| Action | Request | Reply (key fields) |
| --- | --- | --- |
| `PING` | `{"action":"PING"}` | `{"status":"PONG","ea":"ATS_Bridge","version":"1.00","repo":"Auto_Trade_Skill","phase":"PHASE 3S (v45)","port":15557,"demo":bool,"server":"...","server_gmt_offset_s":int,"utc":"..."}` |
| `ACCOUNT` | `{"action":"ACCOUNT"}` | flat: `error:false, broker, currency, server, login, trade_mode ("demo"/"contest"/"real"), trading_allowed, bot_trading, balance, equity, margin, margin_free, margin_level, server_gmt_offset_s, utc` (key-compatible with `scripts/bridge/zmtp_ro_client.py`) |
| `BALANCE` | `{"action":"BALANCE"}` | `error:false, balance, equity, margin, margin_free, utc` |
| `LISTSYMBOLS` | `{"action":"LISTSYMBOLS"}` | `{"status":"CONNECTED","data":[names...],"count":N,"utc":...}` (cap 2000 names) |
| `SYMBOLINFO` | `{"action":"SYMBOLINFO","symbol":"EURUSD"}` | `error:false, action, symbol, utc, data:{broker_symbol, description, digits, point, bid, ask, last_tick_time_msc, spread_median_points, spread_median_price, spread_samples_used, median_fallback, spread_current_points, trade_mode, volume_min, volume_max, volume_step, tick_value, tick_size}` |
| `M1` | `{"action":"M1","symbol":"EURUSD","count":5}` | `error:false, action, symbol, count, server_gmt_offset_s, utc, bars:[[open_ts,o,h,l,c,tick_volume],...]` |
| anything else | any | `{"error":true,"error_code":"unknown_or_forbidden_action","action":"<as received>","utc":...}` |

## 4. M1 wire format (closed bars only)

- `bars` rows are `[open_ts, o, h, l, c, tick_volume]`, oldest -> newest.
- `open_ts` = epoch seconds of bar OPEN in **SERVER time** (raw, never silently
  converted; `server_gmt_offset_s = TimeGMT()-TimeCurrent()` is echoed in each reply
  so consumers can classify transparently — same disclosure contract as the file-IPC
  `AgentBridge.mq5`).
- Bars are read with `CopyRates(sym, PERIOD_M1, 1, want, rates)` — start shift `1`
  means the currently forming bar is NEVER included; only CLOSED M1 bars are served.
- `count` is clamped to `[1, MaxM1Bars]` (input `MaxM1Bars=512`, bounded memory).

## 5. SYMBOLINFO median spread (R102 / SA3 feed)

- The EA samples the most recent `SpreadSamples` ticks (input, default 50) via
  `CopyTicks(sym, ticks, COPY_TICKS_ALL, 0, SpreadSamples)`.
- Per-tick spread in points = `(ask - bid) / point` for ticks with positive
  bid/ask; the reply reports the **median** (`spread_median_points`) plus the same
  median expressed in price units (`spread_median_price = median_points * point`).
- Even sample counts average the two middle values; `spread_samples_used` is always
  disclosed.
- If no usable ticks are available yet (fresh attach, market closed), the EA falls
  back to `SymbolInfoInteger(SYMBOL_SPREAD)` and sets `median_fallback:true` so
  consumers never confuse fallback with measured medians.
- SA3 consumes `spread_median_points` / `spread_median_price` to switch the shadow
  cost model from `MODEL_DEFAULT` to REAL broker spreads (R102); `MODEL_DEFAULT`
  rows stay labeled and are excluded from R96 evidence.

## 6. DLL + include provenance (R104)

- The EA `#include <Zmq/Zmq.mqh>` and links against the **image-native**
  `Libraries/libzmq.dll` + `Libraries/libsodium.dll` that ship inside the deployment
  image (Alpine ejtraderLabs/Metatrader5-Docker used since the v42 rebuild; the same
  pair the image ships for `ejtraderMT`, evidenced in `docs/bridge/BRIDGE_NOTES.md`
  section 3). The DLLs are **never downloaded at runtime**; their sha256 is recorded
  in the SA1 deploy manifest on the device and committed repo-side.
- No other DLLs, no third-party EA, no third-party include beyond the image-native
  `Zmq/Zmq.mqh` are used. JSON parsing/serializing is hand-rolled inside the EA
  (same style as `mt5/AgentBridge.mq5`) to keep the include surface minimal.
- Compile happens ON the device from the device's own git pull of THIS repo
  (`/root/ats`), with the source sha256 cross-checked against the origin blob before
  compilation; metaeditor64 runs detached with pid capture and full orphan cleanup
  per R105 (busybox `ps` hides wine children — `/proc` scan is authoritative);
  anonymous-memory delta before/after is logged per R98.

## 7. Deploy + attach + verify

1. **Compile (SA1, agent):** copy `ATS_Bridge.mq5` from the device repo pull into the
   MT5 data dir `MQL5/Experts/`, compile with `MetaEditor64.exe /compile` (R105
   hygiene), verify `.ex5` size > 0, record paths + sha256s in the deploy manifest.
2. **Attach (SA2, owner via raw VNC `ballast.proxy.rlwy.net:25873`):** Navigator ->
   Expert Advisors -> `ATS_Bridge` -> drag onto an **EURUSD M1** chart; in the attach
   dialog enable **Allow Algo Trading** and **Allow DLL imports** -> OK. (The EA
   reads data only; the DLL + algo flags are what libzmq needs to bind a socket.)
   Defaults: `Host=*`, `SysPort=15557`, `SpreadSamples=50`, `MaxM1Bars=512`.
3. **Verify (SA2, agent — R87 health-only + R106 round-trip):**
   - `15557` LISTENs (terminal64.exe owner);
   - broker M1 flow visible (Experts journal / `M1` replies carry fresh bars);
   - `scripts/bridge/ats_bridge_rt_test.py 127.0.0.1:15557 <out.json>` — PING,
     ACCOUNT, BALANCE, LISTSYMBOLS, SYMBOLINFO, M1; asserts reply JSON parses,
     `SYMBOLINFO.data.spread_median_points` present, `M1.bars` rows are 6-wide with
     monotonic `open_ts`; **zero order functions** exercised (the client has no
     code path to send any order action — R1/R106);
   - transcript committed scrubbed (no secrets, no credentials).
4. Health-only rule (R87): the agent never enters credentials, never touches the
   login, never trades; it only verifies ports, replies and journal lines.

## 8. Tests

`tests/test_v45_ats_bridge.py` pins: file existence; header provenance
(repo + phase); comment-stripped no-order-code scan (`OrderSend`, `OrderClose`,
`CTrade`, `Trade.mqh`, `PositionsTotal`, `OrdersTotal`, `HistorySelect`,
`"TRADE"` all absent); ZMQ REP + `tcp://%s:%d` + port 15557 + `<Zmq/Zmq.mqh>`;
the six read-only actions present and nothing else; `CopyRates(sym, PERIOD_M1, 1, ...)`
closed-bar semantics; median-spread implementation (`CopyTicks`, `ArraySort`,
`spread_median_points`, `median_fallback`); spec doc tokens (this file); the
round-trip client sends only the six allowed actions and never `TRADE`; and
`mt5/AgentBridge.mq5` (file-IPC fallback) remains untouched.

## 9. Honesty

- Nothing in this spec is verified until SA1/SA2 evidence exists on disk.
- Historical honest zero **8,125,655** is never summed with forward counters;
  this bridge serves DATA only and cannot change that (no order code, R1/V8).
- Any failure (compile error, attach refusal, port absent) is documented verbatim;
  bounded retries only; `WAITING_FOR_EA` remains the honest state otherwise.

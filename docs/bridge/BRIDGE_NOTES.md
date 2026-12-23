# BRIDGE_NOTES — Railway ejtraderMT ZMQ bring-up (MASTER v20)

- Author: Dani-Devlop (owner) + agent session 2026-12-15
- Container: Railway `rep-a7119862-23dea795ce37-0-0`, image `gmag11/metatrader5_vnc:2.4`, Alpine, Wine 4.0.3, ~1.2 GB RAM
- Scope: PREP + READ-ONLY TEST ONLY. NO orders sent, none possible (pass-set=0, R1 enforced in test client).
- Honesty contract: every claim below traces to a verbatim log line or a file on disk. Failures documented verbatim.

## 1. End-state summary (as of 2026-12-15 ~11:52 UTC)

| Item | State | Evidence |
| --- | --- | --- |
| SSH (tramway.proxy.rlwy.net:53142) | OK | session logs |
| supervisord services (slim/x11vnc/metatrader) | untouched, RUNNING | `supervisorctl status` |
| Instance 1 (supervisord, `/root/Metatrader`, build 4885) | running, **cannot login** (server rejects build) | `'[MT5-LOGIN-SCRUBBED-v48-R122]': authorization on MetaQuotes-Demo failed (Old version)` was observed on the fresh container before instance 2 existed (same build, same config path) |
| Instance 2 (`/root/Metatrader2`, build 6410) | **logged in, automated** | `'[MT5-LOGIN-SCRUBBED-v48-R122]': authorized on MetaQuotes-Demo through Access Point BR 1` |
| Hedging | **TRUE** (server-confirmed) | `'[MT5-LOGIN-SCRUBBED-v48-R122]': trading has been enabled, demo account - hedging mode` |
| Server | MetaQuotes-Demo (owner .env value used in login config) | login config + auth line |
| Balance = 3000 / Leverage = 100 | **UNVERIFIED** — EA not attached; ejtraderMT protocol exposes balance/leverage only after attach; GUI reading possible on VNC | pending |
| EA ejtraderMT attach | **NOT attached** — no chart can be created (see §4); ports 15555–15558 not listening | `netstat -tlnp` |
| ZMQ read-only test (M5) | STAGED, BLOCKED on EA attach | `/root/src/zmq_ro_test.py` |

Note on the pre-existing mismatch: container `Config/common.ini` carried a stale `Login=5036223239` while owner `.env` specifies `MT5_LOGIN=[MT5-LOGIN-SCRUBBED-v48-R122]`. The startup config for instance 2 uses the owner value; the journal confirms login as `'[MT5-LOGIN-SCRUBBED-v48-R122]'`. The stale value is a leftover from an earlier session and is now moot for instance 2.

## 2. System changes performed (R4 — verbatim list)

1. `apk add --no-cache xdotool imagemagick` — 12 packages installed (`xdotool 3.20160805.1-r2`, imagemagick + deps). OK: 546 MiB in 203 packages.
2. `cp -a /root/Metatrader /root/Metatrader2` — 166 MB copy (new MT5 data dir for a second, independently launched instance).
3. `/root/Metatrader2/mt5_login.ini` written (chmod 600) — contains owner login/server/password from `/root/.env`; used as `/config:` startup file. **This file holds the MT5 password in cleartext — flag for the persistence proposal (§7) and rotation policy.**
4. Instance-2 LiveUpdate applied: build 4885 → 6410 (405 MQL5 files updated; terminal restarted itself once — instance-2 only, not a supervisord service).
5. Manual process management of instance 2 only (kill/relaunch with same args; never touched supervisord-managed processes; never restarted the container; sshd never dropped).
6. Instance 1: only GUI interaction was clicking "Later" on its LiveUpdate dialog (no restart accepted).
7. Chart profile switched on instance 2 from `Default` to `Euro` via Profiles popup (no chart could be restored anyway, see §4).

No other system/package/config changes were made.

## 3. ejtraderMT v3.04 protocol (extracted from `/root/Metatrader/MQL5/Experts/ejtraderMT.mq5`, 966 lines, verbatim source archived at `docs/bridge/evidence/ejtraderMT.mq5`)

- ONE socket: `Socket sysSocket(context, ZMQ_REP)`, bound `tcp://*:%d` with `SYS_PORT = 15557` (input `HOST="*"`; if HOST != "*" it CONNECTS instead of binds).
- `OnInit` → `EventSetMillisecondTimer(1)`; `OnTimer` polls `sysSocket.recv(request, true)` (non-blocking) and dispatches `RequestHandler`.
- Requests are single JSON text frames: `{"action": "<CMD>", ...}`.
- Dispatch table (verbatim actions):
  - `CONFIG` — registers `{"symbol","chartTF"}` subscription; enables price streaming.
  - `ACCOUNT` — reply JSON: `error, broker, currency, server, trading_allowed (TERMINAL_TRADE_ALLOWED), bot_trading (ACCOUNT_TRADE_EXPERT), balance, equity, margin, margin_free, margin_level, time`.
  - `SYMBOLINFO` — `{"action":"SYMBOLINFO","symbol":...}` (handler in `Include/ejtraderMT/SymbolsInfo.mqh`).
  - `LISTSYMBOLS` — `{"status":"CONNECTED","data":[names...]}` over `SymbolsTotal(false)`.
  - `LISTSYMBOLSDETAILS` — `[symbol, expiration, assetType]` rows.
  - `BALANCE` — `balance, equity, margin, margin_free`.
  - `HISTORY` — historical bars push (uses `HistoryInfo.mqh`).
  - `TRADE` — **order module. FORBIDDEN under R1 (demo/read-only only, pass-set=0). Our client never sends this action; no code path in `zmq_ro_test.py` can.**
  - `POSITIONS`, `ORDERS` — position/order lists.
  - `CALENDAR` — economic calendar (`Calendar.mqh`).
- Replies via `InformClientSocket(...)` → `workingSocket.send(replyMessage, true)`.
- Streaming caveat: once subscribed via `CONFIG`, the EA pushes `{"status":"CONNECTED","symbol","timeframe","data":[...]}` frames through the SAME REP socket on new bars/ticks — this breaks naive REQ/REP alternation. Read-only calibration does NOT send `CONFIG`.
- Leverage/hedging are NOT exposed by this EA version's `ACCOUNT` reply (hedging was confirmed from the server login line instead; leverage remains GUI-verifiable only).
- Compiled artifacts present in image: `Experts/ejtraderMT.ex5` (266 KB, May 2025), `Indicators/ejtraderMTIndicator.ex5`, `Libraries/libzmq.dll` + `libsodium.dll`, includes `Include/Zmq/Zmq.mqh`, `Include/ejtraderMT/*`.

## 4. What is broken (verbatim failures, honest)

1. **Login on build 4885 rejected by broker:** `Network '[MT5-LOGIN-SCRUBBED-v48-R122]': authorization on MetaQuotes-Demo failed (Old version)` — MetaQuotes-Demo requires a newer terminal build. Instance 1 (supervisord-managed, stays on 4885) therefore CANNOT login until updated. We did NOT restart it (R2).
2. **Chart subsystem failure on MT5 6410 + Wine 4.0.3.** Every chart-creation path failed identically with `Chart error loading chart []`:
   - startup profile restore (every boot);
   - loading saved profile `Euro` (4 consecutive errors — its chart entries cannot be restored);
   - Market Watch right-click → `Chart Window` on the live EURUSD row;
   - Market Watch double-click;
   - consequently `[StartUp] Expert` EA auto-attach never runs (no chart host, and no EA-journal line ever appears — MT5 6410 logs nothing about `Expert=` at all).
   - Working hypothesis (labeled as hypothesis, not fact): build 6410 prints `unstable and unsupported Wine 4.0.3 ... please upgrade to Wine 11.0 or later`; the chart subsystem requires newer Wine/GDI bits. The empty `[]` in the error is consistent with chart creation dying before symbol assignment.
3. **`[StartUp] Expert` ignored by MT5 6410.** Four ini variants tested by relaunch (`Expert=ejtraderMT`, `Experts\ejtraderMT`, `ejtraderMT.ex5`, `Experts\ejtraderMT.ex5`, with `ExpertSymbol=EURUSD`, `ExpertPeriod=M1`): zero EA-journal lines, zero port binds. Config itself IS applied (`Startup successfully initialized from start config "Z:\root\Metatrader2\mt5_login.ini"`, `launched with Z:\root\Metatrader2\mt5_login.ini`) and auto-login works — only the Expert directive is ineffective on this build.
4. **Menu automation on Wine 4.0.3:** menubar submenus never expand under synthetic input (hover, click, mnemonic `n`, `Return`, Right/Left sequences all verified against screenshots); MT5 popup menus DO work (Profiles popup, MW context menu rendered correctly). Window suffered a full white-screen repaint hang after MW double-click; recovered by relaunching instance 2.
5. **Ports:** `netstat -tlnp` shows only `:22 (sshd)`, `:5900 (x11vnc)`, `127.0.0.1:22346 (wineserver MCP)`. **15555–15558 never listened** during the whole session.
6. x11vnc currently runs with `-nopw` (no VNC password) — security gap to fix at image rebuild (§7).

## 5. Human VNC steps to finish M2/M3 attach (the ONLY remaining manual step)

VNC: `shortline.proxy.rlwy.net:37847` (desktop login root; MT5 instance 2 window title: `[MT5-LOGIN-SCRUBBED-v48-R122] - MetaQuotes-Demo: Demo Account - Hedge - MetaQuotes Ltd.`). Login is ALREADY DONE — do not re-login on instance 1.

1. On the instance-2 window, create a chart: `File → New Chart → Forex → EURUSD`.
   - If the Journal again prints `Chart error loading chart []` → chart creation is Wine-blocked; stop and rebuild the image with Wine 11 per §7 (then everything can be automated end-to-end).
2. `Ctrl+N` → Navigator → expand `Expert Advisors` → double-click `ejtraderMT` on the EURUSD chart.
3. In the attach dialog enable `Allow Algo Trading` and `Allow DLL imports` → OK. Confirm the EA label/smile on the chart.
4. Verify from SSH: `netstat -tlnp | grep 15557` must show `terminal64.exe` bound on `0.0.0.0:15557`; instance-2 Experts journal (`/root/Metatrader2/MQL5/Logs/`) should print `Bound 'System' socket on port 15557`.
5. Tell the agent → it runs `python3 /root/src/zmq_ro_test.py` (M5: ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO only; TRADE is never sent — R1).

## 6. AD-017 disclosure (honesty / no silent mixing)

`ejtraderMT` ZMQ EA is NOT the repo's `AgentBridge.mq5` file-IPC design. Until a NEW pre-registration **AD-017** is written and committed, this bridge is used for READ-ONLY calibration/evidence only. Broker bars fetched through this EA must NOT be mixed into any candidate series (Track A/B/C) or compared against forward counters. Historical replay counts (8,125,655) and any future forward counters remain strictly separate; pass-set stays 0; no bar lowering without owner words.

## 7. Persistence baking (PROPOSAL ONLY — committed as `docs/persistence_baking_proposal_v20.md`, NOT applied, no redeploy performed)

Short list: sshd under supervisord; VNC password at build time; **Wine 11.x (hard requirement for MT5 6410 charts)**; broker login baked via startup config; python3 + pyzmq baked; EA auto-attach re-tested after Wine fix (`[StartUp] Expert` currently ignored on 6410); `/root/src` synced to a private GitHub repo; memory limits (~1 GB guard); credential hygiene (mt5_login.ini + .env, chmod 600, rotation).

## 8. Artifacts

- `/root/src/BRIDGE_NOTES.md` (this file), `/root/src/.checkpoints/M1..M5.md`, `/root/src/zmq_ro_test.py`, `/root/src/relaunch2.py`, `/root/src/m1_decode.py`, `/root/src/zmq_test_result.json` (written by M5 when it runs)
- Screenshots + decoded logs + EA source: repo `docs/bridge/`
- Instance-2 journal: `/root/Metatrader2/logs/20261215.log` (UTF-16LE)
- Instance-2 EA journal: `/root/Metatrader2/MQL5/Logs/` (empty until EA attaches)

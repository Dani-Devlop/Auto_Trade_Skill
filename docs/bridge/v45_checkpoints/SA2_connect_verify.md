# SA2 — CONNECT VERIFY (R87 health + R106 round-trip) — 2026-12-23 09:35Z

## Verdict

**SA2 COMPLETE — ATS_Bridge bridge LIVE and R106 round-trip PROVEN end-to-end on DEMO.**

Owner attach breakthrough verified live: 15557 LISTENING, EA journal shows INIT OK,
and the committed stdlib REQ client completed 6/6 assertions (RT_RC=0) with REAL
broker demo data. Zero order functions; only the six read-only actions sent.

## R87 health evidence (verbatim, device poll 09:35Z)

| Check | Evidence |
| --- | --- |
| 15557 LISTEN | `/proc/net/tcp local=00000000:3CC5 st=0A` (authoritative, R19) AND `netstat: 0.0.0.0:15557 LISTEN` |
| terminal | `terminal64.exe /portable` pid 43008 (supervisor metatrader RUNNING, uptime 0:28:51) |
| EA journal | `ATS_Bridge: bound 'System' socket on port 15557 (tcp://*:15557)` + `INIT OK — DATA-ONLY ZMQ bridge v1.00; actions PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1; NO order code (V8)` (final bind 09:10:33.695Z after owner attach window 09:07–09:10Z; two earlier bind/deinit cycles during owner attach, disclosed verbatim from journal) |
| supervisor roster | pipeline_loop RUNNING pid 8712 (uptime 8:50:39); pusher RUNNING pid 14; sshd RUNNING; x11vnc RUNNING; dr_boot EXITED (oneshot, Dec 22 11:20 PM); **dbus + envstart FATAL — pre-existing image services since boot, disclosed, no action** |
| ex5 provenance | device `ATS_Bridge.ex5` sha256 `ef04b17f...` == SA1 deploy manifest (R104) |
| probe provenance | device `scripts/bridge/ats_bridge_rt_test.py` sha256 `53ad38f0...` == origin blob (commit c3bb9bc) (R104) |
| counters | device `data/forward/counters.json`: historical_replays_total_all_phases = **8,125,655**, forward_demo_trades = **0**, never_summed = true, forward_start 2026-12-12T16:53:54Z |
| pipeline | heartbeat fresh 09:35:09Z; device git HEAD 7c4d33fc at 2026-12-23T09:30:55Z (pusher live, ≤10min cadence) |
| R98 memory | memory.current 727,023,616 B; oom_kill **7 → 7 constant** |

## R106 round-trip (transcript sha256 `392674ff...`, committed verbatim + by device pusher)

Handshake OK; peer `Socket-Type: REP`. All six queries, latencies 42.7–49.6 ms:

| Assert | Result | Detail |
| --- | --- | --- |
| ping_pong | PASS | status=PONG, ea=ATS_Bridge, version=1.00 |
| account_demo | PASS | trade_mode=demo, server=MetaQuotes-Demo, **login=[MT5-LOGIN-SCRUBBED-v48-R122]**, balance=3000.0 USD, equity=3000.0, margin=0.0, bot_trading=true |
| symbolinfo_spread | PASS | EURUSD spread_median_points=**2.0**, spread_median_price=**0.0002**, samples_used=**50**, median_fallback=**false** |
| m1_bars_shape | PASS | 5 bars, each `[open_ts,o,h,l,c,tick_volume]` 6-field |
| m1_ts_monotonic | PASS | oldest→newest strictly ascending |
| no_order_actions_sent | PASS | only PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1 |

Broker M1 flow freshness: bridge returns server-time epochs with
`server_gmt_offset_s=-7199` disclosed; last closed bar open (server) 1798025640 →
true UTC ≈ 74 s before the query — **fresh broker M1 flowing** (R87 broker-M1
check satisfied by the bridge itself).

## Disclosures

- Mission text login digit-drop: "1001397602" (10) vs live account **[MT5-LOGIN-SCRUBBED-v48-R122]**
  (11) — account reply authoritative; recorded in the prompt-verbatim adjudication.
- EA journal shows two earlier unbind/rebind cycles (deinit reason=1) during the
  owner attach window 09:07–09:10Z before the final stable bind — verbatim recorded,
  no action.
- dbus/envstart FATAL are pre-existing image services (not part of the ATS stack);
  disclosed honestly, no action taken.
- Sandbox `.env` perms were found 755 after sandbox recycle → restored to 600 at
  session start (contents untouched).

## TG

SA2 report sent via canonical `reporter.send_telegram` path → `{'ok': True,
'status': 200, 'messages': 1}` (scrubbed; no secrets, R94).

## Invariants

counters EXACT 8,125,655 / fwd_demo=0 / never_summed; pass-set=0; rc=7 LOCKED;
no orders; no scheduled tasks (R97). STOP not yet honored (cycle continues per
mission SA3..SA10).

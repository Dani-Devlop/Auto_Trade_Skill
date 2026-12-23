# SA0 — EA LOCATE/AUTHOR + COMMIT BEFORE DEVICE ACTION (R104) — 2026-12-23

## Verdict

**SA0 COMPLETE — AUTHOR path executed (locate found no ZMQ bridge EA of ours).**

## SA0 locate evidence (both trees grepped)

Sandbox clone (origin/main 8c1d6e4 after fast-forward from stale 712e611; device pusher had
76 checkpoint commits ahead — pulled, no divergence, `--ff-only` clean):

- `*.mq5`/`*.mq4` inventory: exactly TWO files in the whole repo:
  - `mt5/AgentBridge.mq5` — OUR file-IPC DATA bridge (v15 §5.1 authoring, v24 Y3 compile
    on the RETIRED device). Grep for `zmq|15557`: **no ZMQ code, no 15557, no DLL** — it
    implements the `scripts/v14_mt5_bridge.py` FILE-IPC contract (FILE_COMMON csv/json),
    which is a DIFFERENT transport than the v45 mission's "ZMQ REQ/REP on 15557 + DLL".
  - `docs/bridge/evidence/ejtraderMT.mq5` — image-native THIRD-PARTY EA source, archived
    verbatim as evidence (BRIDGE_NOTES §3). Mentions ZMQ/15557 but is **NOT our bridge**
    and is NEVER attached (R104). Not a candidate.
- Device tree grep identical (`/root/ats` mirror of origin/main; verified again at SA1).

=> Mission branch applies: **"if NOT found: AUTHOR ATS_Bridge.mq5 from spec"**. The ZMQ
bridge EA was ABSENT; authored fresh from the committed protocol spec below.

## Authored artifacts (same commit, per R104)

| File | Role |
| --- | --- |
| `mt5/ATS_Bridge.mq5` | The ZMQ DATA bridge EA (v1.00). Header names repo + PHASE 3S (R104). |
| `docs/bridge/ats_bridge_protocol_v45.md` | Committed protocol spec: wire, actions, M1 wire, median-spread feed, DLL provenance, deploy/attach/verify, honesty. |
| `tests/test_v45_ats_bridge.py` | 10 pins (see below). |
| `scripts/bridge/ats_bridge_rt_test.py` | R106 round-trip probe — stdlib-only ZMTP REQ client (framing = committed `zmtp_ro_client.py` implementation), sends ONLY PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1; no TRADE path exists in the file. |

## Protocol implemented (spec §2–§5)

- ZMTP 3.1 NULL security, one `ZMQ_REP` bound `tcp://*:15557` (inputs `Host="*"`,
  `SysPort=15557`, `SpreadSamples=50`, `MaxM1Bars=512`, `DebugLog=false`).
- REQ/REP lockstep, single JSON text frames, 1 ms non-blocking timer poll.
- Actions (READ-ONLY, demo data only): `PING`, `ACCOUNT` (flat, key-compatible with
  `scripts/bridge/zmtp_ro_client.py`), `BALANCE`, `LISTSYMBOLS`, `SYMBOLINFO` (median
  spread over `CopyTicks` samples: `spread_median_points` / `spread_median_price`,
  `spread_samples_used`, disclosed `median_fallback` fallback to `SYMBOL_SPREAD`),
  `M1` (last N CLOSED M1 bars via `CopyRates(sym, PERIOD_M1, 1, ...)` — forming bar
  NEVER served; rows `[open_ts_server_epoch,o,h,l,c,tick_volume]` oldest->newest;
  `server_gmt_offset_s` echoed — same server-time disclosure contract as AgentBridge).
- Any unknown/order-like action => `{"error":true,"error_code":"unknown_or_forbidden_action"}`.
- NO ORDER CODE (V8): no OrderSend/OrderClose/CTrade/trade-position functions; nothing
  trades; read-only demo data only.

## Pins (tests/test_v45_ats_bridge.py) — 10 PASS

string-aware comment stripper (a naive `//` regex would eat `tcp://` inside string
literals — disclosed lesson in-test): header provenance (repo+phase); identifier scan on
comment+string-stripped code for OrderSend/OrderClose/CTrade/Trade.mqh/PositionsTotal/
OrdersTotal/HistorySelect = zero hits, plus `"TRADE"` literal scan on strings-intact
code = zero; ZMQ REP + `tcp://%s:%d` + 15557 + `<Zmq/Zmq.mqh>` + recv/send shapes;
action surface == exactly {PING, ACCOUNT, BALANCE, LISTSYMBOLS, SYMBOLINFO, M1};
`CopyRates(..., PERIOD_M1, 1, ...)` closed-bar semantics + `no_history` honest reply;
median-spread implementation (CopyTicks/ArraySort/`spread_median_points`/
`spread_median_price`/`median_fallback`/`SYMBOL_SPREAD`); spec-doc tokens; rt-client
sent-action set == allowed set and never TRADE; file-IPC `AgentBridge.mq5` untouched
(separate fallback, no Zmq include).

## Suite impact

- New tests: +10 (10/10 PASS standalone).
- Full canonical suite: **512 passed / 0 failed** in 238.5s (was 502/0; +10 new only;
  the two standalone v39 scripts remain excluded per standing procedure:
  `--ignore=tests/test_merge_integrity_v39.py --ignore=tests/test_paths_v39.py`).

## Honesty

- `ATS_Bridge.mq5` is **AUTHORED-UNTESTED**: never compiled, never attached (sandbox has
  no MT5). Compile happens ONLY on the device at SA1 under R105 hygiene; attach is the
  OWNER's manual VNC step at SA2. Until then the bridge status stays WAITING_FOR_EA and
  the file-IPC fallback (AgentBridge.mq5, v24 Y3 artifact) stands. Nothing faked.
- DLL provenance (spec §6): `libzmq.dll` + `libsodium.dll` + `Include/Zmq/Zmq.mqh` are
  image-native (same pair the image ships for ejtraderMT, BRIDGE_NOTES §3); never
  downloaded at runtime; sha256s recorded at SA1 into the deploy manifest.
- No device action was taken in SA0 (R104 order honored: commit FIRST).
- Honest zero 8,125,655 untouched; pass-set=0; rc=7 locked; no orders; no scheduled
  tasks (R97).

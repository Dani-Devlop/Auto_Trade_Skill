# v79.2 WA3 — 15557 PONG + 15558 PONG + M1 AGE + ROUND-TRIP

Date: 2027-01-01 06:34:44Z. Executor: autonomous agent (paper/demo only).

## 15557 DATA bridge: PASS

- PING x3 (compact JSON, no space): `{"status":"PONG","ea":"ATS_Bridge","version":"1.00","repo":
  "Auto_Trade_Skill","phase":"PHASE 3S (v45)","port":15557,"demo":true,"server":"MetaQuotes-Demo",...}`
  latency 17ms / 26ms / 27ms (round-trip, localhost ZMQ REQ/REP).
- M1 served: EURUSD / XAUUSD / GBPUSD bars returned (error:false, bars arrays).

## 15558 ORDER bridge: ALIVE; info-verbs REJECTED by attached build (disclosed)

- `{"action":"PING"}` x3 -> `{"error":true,"error_code":"unknown_or_forbidden_action"}` (95-99ms)
- ACCOUNT / POSITIONS -> same structured rejection (x2 each).
- RULING (verbatim honesty): the attached EURUSD,H1 EA (program name per journal: ATS_BridgeV9Order;
  ex5 sha16 191bdae6973f0911 = ATS_BridgeV9Order.ex5 == ATS_BridgeV9OrderV2_attach.ex5 binary-copy)
  is an ORDERS-ONLY attach-variant: it answers with V9Order-family structured errors but does NOT
  implement PING/ACCOUNT/POSITIONS (ALL committed repo sources 9.00/9.10/V2/V2_dedup DO implement
  them — parity divergence disclosed). Its INIT LOG carries the expected contract verbatim:
  `V9ORDER bound tcp://*15558 demo=true orders_enabled=true max_lots=0.01 (guards G1-G5 armed)`.
- ORDER-verb truth: UNTESTED while market closed (no orders into a closed market; R291 smoke is the
  designated ORDER-verb proof at FX reopen ~2027-01-03T22:00Z).
- R288 note: redundant variants present on device (V2_attach == V9Order binary twin sha16
  191bdae6973f0911; dedup_attach ex5 sha16 47defddd23ecd98d built 12-31 06:41 but NOT the attached
  one). Archive action -> WA4.

## M1 age + market-closed semantics (R301 stage-1, honest)

- EURUSD last completed M1 bar: ts 1798761540 = 2026-12-31T23:59:00Z (computed on-device).
- device now 2027-01-01T06:36Z -> bar age 23,849s (~6.6h): FX MARKET CLOSED (year-end holiday).
- VERDICT: `age<120s` gate CANNOT pass while market closed — check DEFERRED to FX reopen
  ~2027-01-03T22:00Z (holiday-aware, per WC3). Bridge freshness is instead evidenced by:
  EA PONG round-trip 17-27ms + M1 verb serving bars + last bar exactly at session close.
- XAUUSD/GBPUSD last bars also at 2026-12-31T23:59:00Z boundary (metal session 1h offset
  disclosed in raw recon).

## Round-trip summary

| probe | result |
|---|---|
| 15557 PING x3 | PONG 17/26/27 ms |
| 15558 PING x3 | structured unknown_or_forbidden_action 95/99/98 ms (responder ALIVE) |
| 15557 M1 x3 syms | bars served, 7-66 ms |
| ORDER round-trip | deferred to WB smoke (market closed) |

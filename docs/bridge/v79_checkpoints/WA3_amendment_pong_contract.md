# v79.2 WA3 AMENDMENT — 15558 CONTRACT FULLY VERIFIED (corrects WA3 "orders-only" ruling)

Date: 2027-01-01 06:44:10Z. Amends: WA3_pong_m1_roundtrip.md (ruling superseded; path kept verbatim).

## Root cause of the earlier "orders-only variant" mis-ruling (verbatim honesty)

- My ad-hoc probes used `zmq.Socket.send_json(obj)` whose DEFAULT serialization is
  `json.dumps(obj)` — WITH a space after each colon (`{"action": "PING"}`).
- The attached EA's minimal parser rejects spaced JSON -> generic
  `unknown_or_forbidden_action` for EVERYTHING (incl. correctly-shaped ORDER probes).
- Frame-format matrix (verbatim): compact no-space -> **PONG**; spaced -> reject;
  compact+CRLF suffix -> PONG; pipe/no-action/upper-no-quotes -> reject.
- Production code NEVER had this bug: dispatcher `zreq` sends
  `send_json(obj, separators=(",", ":"))`; force harness sends
  `json.dumps(obj, separators=(",", ":"))` — both compact, both verified against this contract.
  Pipeline transport contract was never at risk; fault was probe-tooling only.

## Corrected evidence (compact JSON, verbatim device replies)

- PING -> `{"status":"PONG","demo":true,"orders_enabled":true,"max_lots":0.01,"port":15558,
  "version":"9.10","max_open":1,"allow_syms":"USDJPY,EURUSD,GBPUSD,AUDUSD,NZDUSD,USDCAD,USDCHF,
  AUDJPY,EURJPY,GBPJPY,CADJPY,CHFJPY,XAUUSD,XAGUSD"}` — 14 symbols = R259 v2 allowlist EXACT.
- ACCOUNT -> `{"status":"OK","data":{"login":"10013976002","server":"MetaQuotes-Demo",
  "currency":"USD","balance":3000.00,"equity":3000.00,"trade_mode":"0"}}` — numeric confirmation:
  balance/equity 3000.00 (owner carried state CONFIRMED), login 10013976002 CONFIRMED,
  trade_mode 0 (demo) = dispatcher G2 input verified at the source.
- POSITIONS -> `{"status":"OK","data":[]}` — zero open positions (clean slate for smoke test).
- The attached build IS the canonical 9.10 protocol family (WA3's sha/binary notes stand; the
  "orders-only" characterization is WITHDRAWN). Init-log contract and PONG now agree.

## Carried quirks (disclosed, no action)

- EA-reported `server_gmt_offset_s` = 23384 (~6.5h, unusual but broker-declared); engine
  `bridge_m1` adds it to bar timestamps consistently (single source of truth = EA declaration);
  staleness gates use the same offset — internally consistent, no change made (R290).

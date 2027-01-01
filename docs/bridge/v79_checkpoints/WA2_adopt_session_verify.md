# v79.2 WA2 — ADOPT-LIVE SESSION VERIFY (R290: verify-only, no restart/override)

Date: 2027-01-01 06:34-06:38Z. Executor: autonomous agent (paper/demo only).

## VERDICT: PASS — session adopted via journal+Experts-log evidence; ZERO restart/override actions

## Journal evidence (verbatim, UTF-16-decoded /root/Metatrader/logs/20261231.log)

- `expert ATS_Bridge (EURUSD,M1) loaded successfully` (19:09:19)
- `'10013976002': authorized on MetaQuotes-Demo through Access Point EU 2 (ping: 0.89 ms, build 6416)` (19:09:36)
- `'10013976002': previous successful authorization performed from 152.55.185.63 on 2026.12.31 21:06:20`
- `'10013976002': trading has been enabled, demo account - hedging mode`  -> DEMO + HEDGING confirmed
- `'10013976002': balance management has been disabled - demo account`
- `expert ATS_BridgeV9Order (EURUSD,H1) loaded successfully` (21:09:22)

## Experts-log evidence (verbatim, MQL5/Logs/20261231.log)

- `ATS_Bridge: bound 'System' socket on port 15557 (tcp://*:15557)`
- `ATS_Bridge: INIT OK - DATA-ONLY ZMQ bridge v1.00; actions PING/ACCOUNT/BALANCE/LISTSYMBOLS/SYMBOLINFO/M1; NO order code (V8)`
- `V9ORDER bound tcp://*15558 demo=true orders_enabled=true max_lots=0.01 (guards G1-G5 armed; DATA bridge 15557 untouched)`

## Active account + balance + hedging

- active login: 10013976002 (journal-authorized; matches owner VNC-verified carried state);
  server MetaQuotes-Demo; build 6416; mode: demo, HEDGING; trading enabled.
- balance/equity 3000, 0 positions: carried verbatim from owner VNC screenshots (v79.2 CARRIED);
  numeric device-side re-read deferred (attached 15558 build rejects ACCOUNT verb — see WA3;
  will be confirmed as a side-effect of the WB1 smoke deals capture at market open).

## .env reconcile (record ONLY; no switch — R290)

- /root/.env: MT5_LOGIN=5061039758, MT5_SERVER=MetaQuotes-Demo (+ MT5_PASSWORD/MT5_INVESTOR keys present).
- /root/Metatrader/mt5_attach.ini (launch config): Login=5061039758, Server=MetaQuotes-Demo.
- ACTIVE session: 10013976002 (owner-established via VNC after launch).
- DIVERGENCE DISCLOSED: launch-config/.env carry the OLD login; active session is the owner's
  manual one. NO config-login override performed (R290). Any future automated relogin would hit
  5061039758, NOT the active account — flagged PENDING-OWNER (switch .env/ini ONLY on owner word).

## Security incident disclosure (transcript-only)

- One WA2b probe printed the ini Password VALUE into the session transcript (sed redaction missed
  UTF-16 encoding). NOT committed anywhere; all committed artifacts carry keys/shapes only.
  Recommend credential ROTATE at next owner word (fork table entry). Lesson: UTF-16 files must be
  decoded before redaction (fixed in WA2c/wa2d probes; password-line-present boolean only).

## R290 compliance

- NO metatrader restart; NO wineserver -k; NO config-login override; NO profile rewrite.
- supervisord metatrader pid 40987 continuous (11:25h -> 11:27h across probes).

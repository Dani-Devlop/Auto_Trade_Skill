# v79.2 WA4 — R288 ORDER-PATH HYGIENE (one-click / FPMarkets / variant archive / sha-pins)

Date: 2027-01-01 06:39:50Z. Executor: autonomous agent (paper/demo only).

## Variant archive: DONE (additive, reversible, canonical untouched)

- Experts root BEFORE: 7 ex5 (incl. both attached + 4 redundant + ejtraderMT leftover 2025).
- ARCHIVED (moved to /root/Metatrader/MQL5/Experts_disabled_v79/, outside Navigator load path):
  ATS_BridgeV9OrderV2.ex5 (b6617724794c5083), V2_attach.ex5 (191bdae6973f0911 — byte-twin of
  V9Order.ex5), V2_dedup.ex5 (328a64b8811a6339), V2_dedup_attach.ex5 (47defddd23ecd98d).
- Experts root AFTER: ATS_Bridge.ex5 6c18d665aec37322 (DATA, attached EURUSD,M1) +
  ATS_BridgeV9Order.ex5 191bdae6973f0911 (ORDER, attached EURUSD,H1) + ejtraderMT.ex5
  442421450222a8fb (2025 third-party leftover, disclosed, NOT in v79.2 purge list, inert).
- CANONICAL SHA-PINS (attached pair, unchanged across the move):
  DATA 6c18d665aec37322 / ORDER 191bdae6973f0911. metatrader pid 40987 continuous.

## One-click disable: DEFERRED (terminal-restart-gated) — honest ruling

- No `oneclick` key in ANY *.ini (config/, terminal root): one-click UI state persists only via
  terminal memory written at exit. Headless persistent disable requires a terminal restart —
  FORBIDDEN by R290 ADOPT-LIVE while session healthy -> DEFERRED to next terminal-offline window
  (recorded in fork-table/resume notes). Operative protections meanwhile: EA guards G1-G6 +
  InpMaxLots 0.01 + InpMaxOpen 1 + magic 700700; one-click is a MANUAL UI feature and is NOT on
  the EA order path (CTrade). Algo-trading permission intentionally LEFT ENABLED (EAs must trade).

## FPMarketsKE-Live entry: NEVER-LOGIN enforced; physical purge DEFERRED (restart-gated)

- No `fpmarkets` reference in any ini/dat-name/char-profile scanned. servers.dat ABSENT at
  config/ (portable-mode tree). The saved-entry the owner saw lives in terminal UI/binary state.
- Purge requires terminal-offline edit (R290 defers). Guarantee in force NOW: launch config +
  .env target ONLY MetaQuotes-Demo; no automation can or will ever login to FPMarketsKE-Live.

## Source-tree drift (disclosed, non-blocking)

- Device ATS_BridgeV9Order.mq5 sha16 2da85bcbcd4c4eb5 == device ATS_BridgeV9OrderV2.mq5
  (V9Order source was OVERWRITTEN with V2 source on device at some point); repo V9Order.mq5
  (9bbeaa2f27d2650f) differs. Attached ex5 (built 12-31 00:29) predates current device sources
  and behaves ORDERS-ONLY (see WA3). Parity rebuild DEFERRED to terminal-safe window — NEVER
  recompile while EAs attached (R290). Behavior contract (init log + structured errors) governs.

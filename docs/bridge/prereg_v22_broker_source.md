# PREREG v22-broker-source-1 — Broker as ADDITIONAL forward source (isolated namespace)

Committed: 2026-12-16 (phase 2N-v23), AFTER W5 B4 PASS. JSON of record:
`data/preregistration/prereg_v22_broker_source.json` (this doc mirrors it; JSON wins on conflict).

## 1. What is pre-registered
The MT5 demo broker (MetaQuotes-Demo, ejtraderMT EA v3.04 ZMQ bridge, tcp://15557) becomes a
**candidate ADDITIONAL forward data source**, isolated in `data/forward/broker/`. It adds a
second, independent quote feed next to the existing exchange-feeds pipeline
(`data/forward/bars/` = Binance/Yahoo under prereg_v13/prereg_v14, untouched).

AD-017 STRICT (R9): broker data is calibration/evidence ONLY. The executor glob contract
(bars/ + context/ only) keeps the broker namespace invisible to candidate scoring until a
FUTURE activation revision explicitly wires it in. No silent mixing, no retroactive inclusion,
no history backfill (the EA exposes no RATES action; HISTORY params were never archived and
are never guessed).

forward_start is UNCHANGED: 2026-12-12T16:53:54Z (epoch 1797094434).

## 2. Evidence this prereg is based on (all committed under docs/bridge/v23_checkpoints/)
- W1/W1b diagnosis; W2 wine restored to persistent /root/wine-edge (wine-11.21, exit 0);
- W3/W4: instance-2 relaunched by ABSOLUTE persistent wine path; journal: `Bound 'System'
  socket on port 15557`, `authorized on MetaQuotes-Demo`, `demo account - hedging mode`;
- W5 B4 PASS (on-device localhost): ACCOUNT server=MetaQuotes-Demo balance=3000.0 demo,
  bot_trading=1, LISTSYMBOLS=13135 symbols, EURUSD spread=3 points; raw+parsed saved in
  `b4_result_local.json` (0 account-number leakage hits after scan);
- W5 public route FAILED 2/2 (ConnectionReset on ZMTP greeting via tramway:15557) —
  classified bridge=UP-LOCAL / PUBLIC-UNREACHABLE; owner-side Railway mapping inspection.

## 3. Cost calibration (real broker costs replace assumed FX for broker-namespace series only)
- spread: REAL from SYMBOLINFO snapshots (first evidence EURUSD spread=3 points, 5 digits).
- commission/swap: NOT exposed by v3.04 safe actions → recorded UNAVAILABLE, never guessed;
  conservative floor kept until measurable.
- Any broker-namespace evaluation re-prices candidates at 1x and 2x calibrated costs
  (FULL B6 cost-inclusive bar), both reported.

## 4. Promotion rules unchanged
Per-candidate n>=200 FORWARD occurrences under the FULL B6 bar (costs included, FORWARD data
only); DSR/PSR at N_confirm=3 on forward returns; PBO/MinBTL disclosed; ±20% perturbation;
>=2 symbols AND >=2 regimes; counters increment only on real forward occurrences; historical
8,125,655 real replays NEVER summed with forward counters; MC 10,000 separate; Track C never
counts toward promotion. PASS SET = 0 today; nothing votes/executes.

## 5. Honest blockers (disclosed, no workarounds fabricated)
1. EA v3.04 has no RATES action → broker M1 bars cannot be pulled this phase; the namespace
   starts with quote-snapshot evidence only. RATES requires an EA upgrade (owner decision).
2. Public ZMQ path resets ZMTP data (Railway proxy) → sandbox-side collection blocked until
   the owner fixes the mapping or approves an on-device collector process.
3. Commission/swap unavailable from safe actions.

Activation state: **PREREGISTERED-NOT-ACTIVE** — broker series accrual begins only per a
future activation revision committed BEFORE any broker data lands in evaluation.

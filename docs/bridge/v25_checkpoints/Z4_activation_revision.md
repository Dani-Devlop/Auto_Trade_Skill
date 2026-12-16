# PREREG v22-broker-source — ACTIVATION REVISION 1 (owner word: ACTIVATE BROKER SOURCE)

Date: 2026-12-16 (PHASE 2P v25, cycle-1). Owner word **ACTIVATE BROKER SOURCE** given in the
PHASE 2P message: "OWNER WORDS EFFECTIVE THIS MESSAGE: ACTIVATE BROKER SOURCE ; AUTHORIZE
TRACK D FAST-TF PREREG."

This is the "future activation revision" foreseen by prereg_v22_broker_source.md §5
("activation state: PREREGISTERED-NOT-ACTIVE — broker series accrual begins only per a
future activation revision committed BEFORE any broker data lands in evaluation").
**This revision is committed BEFORE any activated broker series is wired into evaluation.**
The original prereg document is NOT edited (R10) — this separate revision extends it.
JSON of record: `data/preregistration/prereg_v22_broker_source_activation.json`.

## 1. Activation scope (what becomes permitted NOW)

1. Broker namespace `data/forward/broker/` becomes an ACTIVE ADDITIONAL forward data
   namespace: broker M1 bars accrue continuously, starting 2026-12-16T17:01Z (first
   instance-3 bars), and are SFTP-pulled into `data/forward/broker/bars/`.
2. The executor MAY read broker series ONLY for the pre-registered Track A/B symbols
   (EURUSD, XAUUSD, XAGUSD, CHFJPY) at TFs derivable from broker M1 (M1 native; m15/h1/h4
   via the same UTC left-closed bucket rules as the exchange-feed stores) and ONLY as an
   ADDITIONAL source (see §3 — counted-trade source is NOT switched for any ACTIVE pre-reg).
3. Broker quotes (SYMBOLINFO spreads via instance-2 ejtraderMT) remain the cost-calibration
   feed (cost_model_broker.json lineage, v24 Y1/Y2 artifacts).

## 2. What does NOT change (bar + pre-reg integrity)

- Track A/B/C pre-registrations are UNCHANGED (R10): no retroactive edit, no bar lowering.
- Track A/B/C counted trades CONTINUE to be generated from the exchange-feed stores
  (`data/forward/bars/` + `context/`, Binance/Yahoo) exactly as pre-registered. The broker
  series does NOT silently become the trade source for any already-ACTIVE pre-reg.
- pass-set=0; no orders (R1); forward_demo_trades stays 0; V8 rc=7 guard unchanged.
- Historical 8,125,655 replays never summed with forward counters; AD-017 isolation of the
  broker namespace remains (separate directory tree; executor glob contracts for exchange
  stores unchanged).
- Any FUTURE switch of a counted-trade source to broker series requires a NEW pre-reg
  revision naming the source switch BEFORE its forward_start (Track D pre-regs created in
  Z3 explicitly declare exchange feeds as their forward source; broker = cross-check only).

## 3. Wiring implemented this cycle (R4 system changes, on-device, verbatim)

1. **instance-3 (NEW)**: `/root/Metatrader3` (essential-tree copy from /root/Metatrader2)
   running `/portable` with `mt5_login_agentbridge.ini` (Expert=AgentBridge.ex5,
   ExpertPeriod=M1, ExpertParameters=agentbridge_v25.set with
   `InpSymbols=EURUSD,XAUUSD,XAGUSD,CHFJPY`). EA writes closed-M1 bars per symbol to the
   wine FILE_COMMON `bridge/M1_<SYM>.csv` (ts,o,h,l,c,v; ts is SERVER time; convert with
   `server_gmt_offset_s` from heartbeat; −7199s observed ≈ UTC+2). Launch script
   `/root/launch_mt5_inst3.sh` (kill-pattern `config:mt5_login_agentbridge.ini`, unique;
   instance-1 supervised + instance-2 untouched). Verified live: all 4 M1 files appending
   from 17:01Z, demo account asserted (heartbeat masked on transfer).
2. **Re-subscription loop (NEW)**: `/root/src/v25_resub_loop.sh` — every 900s re-runs the
   proven CONFIG probe for the 4 Track A/B symbols on instance-2 (session-scoped
   subscription per Y3 finding) + appends one spread snapshot to
   `/root/src/broker_spread_snapshots.jsonl` (append-only, same lineage as v24 Y1).
3. **boot_restore.sh EXTENDED**: idempotent v25 block appends instance-3 relaunch +
   resub-loop ensure after any redeploy (`sh /root/boot_restore.sh` still one line).
4. **SFTP pull (sandbox-side, this session + per session)**: `scripts/v25_z4_broker_pull.py`
   copies `bridge/M1_*.csv` → `data/forward/broker/bars/` and the heartbeat →
   `data/forward/broker/bridge_alive_evidence.json` (login/name masked before commit).

## 4. Data-honesty notes (disclosed, no fabrication)

- Broker M1 history: NONE (EA exposes no RATES/HISTORY action; no backfill — the namespace
  starts at activation time; the Y3 attach-test 4-bar evidence file stays clearly labeled
  `M1_EURUSD_attachtest_evidence.csv` and is NEVER mixed with live accrual).
- Exchange feeds remain the PRIMARY counted-trade source; broker series accrues as
  cross-check evidence. Cross-check diffs (close deltas, gap counts) are reported, not
  silently reconciled.
- Commission remains NOT-EXPOSED by EA v3.04 safe actions; conservative bands stay in
  cost_model_broker.json (unchanged).
- Demo broker (MetaQuotes-Demo): spreads on demo can differ from live brokers; every number
  traceable to snapshots; no live-cost claim.

## 5. Evidence

- instance-3 launch + 4-symbol M1 accrual: on-device `/root/src/mt5_inst3.log`, FILE_COMMON
  bridge dir listing (17:01Z mtimes), heartbeat (PII-masked) →
  `data/forward/broker/bridge_alive_evidence.json`.
- AgentBridge.ex5 sha256=aac51b0579ab6913a1324386de708c99b2217511975db01f99a09c3ab2419dfe
  (compile provenance: v24 Y3, try 2/2, 0 errors 1 benign warning).
- v22 prereg of record: docs/bridge/prereg_v22_broker_source.md (NOT edited; activation via
  this separate revision per its own §5 clause).

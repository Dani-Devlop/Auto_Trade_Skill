# XA3 ACCRUAL-ACCELERATION + XA4 SUSTAINED-100 + XA5 RECONCILE + XA6 BIND PARITY — v50.1 cycle-1

## XA3 ACCRUAL-ACCELERATION (R146/R147) — HONEST
- Broker crypto symbols: UNAVAILABLE on MT5 demo — carried verbatim from WJ1
  (SYMBOLINFO poller failures for BTC/ETH/XRP) and re-cited this cycle; EXCHANGE
  source labels stay MODEL_DEFAULT-spread (disclosed).
- Crypto 24/7 coverage (real computable signals): Binance m1 collector runs
  24/7 (T1 10 + T2 7 symbols always; T3 liquidity-gated). XA3 EXPANSION:
  8 new T3 candidates added to data/forward/v14_universe.json (UNIUSDT
  AAVEUSDT HBARUSDT XLMUSDT FILUSDT ATOMUSDT SEIUSDT ETCUSDT) with the
  EXISTING $5M 24h-quoteVolume gate UNCHANGED (admission stays dynamic +
  gate-checked). Universe version pinned:
  2I-v14-forward-universe+v43_ea1+v50xa3_t3accel.
- Live verification (Binance REST, 2026-12-23T22:17Z): UNIUSDT 15.4M qVol
  spread 2.28bps; AAVEUSDT 7.3M 2.16bps; HBARUSDT 4.7M 2.20bps; XLMUSDT 4.0M
  8.71bps; FILUSDT 2.1M 2.26bps; ATOMUSDT 1.3M 10.48bps; SEIUSDT 1.1M 3.26bps;
  ETCUSDT 1.0M 20.26bps. Real spreads recorded (no fabricated liquidity).
- DEVICE DEPLOY: universe uploaded to BOTH trees (repo /root/ats/data/forward/
  AND state /root/forward_state/data/forward/ — the collector reads the state
  tree via --root; first restart attempt discovered the state-tree copy was
  the live one — disclosed); collector restarted gracefully (SIGTERM R19
  by-pid-file; supervisor fail-open per R5 under load1>8 defers — two restart
  cycles observed, both documented).
- RESULT VERBATIM (collector.log): "T3 gate: 3/13 admitted
  (AAVEUSDT,PEPEUSDT,UNIUSDT)" at 2026-12-23T22:33:39Z — 2 NEW symbols live
  (UNIUSDT, AAVEUSDT) vs 1/5 before (PEPEUSDT only).
- HONEST UPLIFT DISCLOSURE (R146): raises collector/shadow 24/7 coverage +
  SIGNAL accrual surface ONLY. It does NOT raise bound-track forward-trade
  accrual (no registry cells exist on the new symbols; AJ/AK/AO/AQ bases are
  XAUUSD/XAGUSD/CHFJPY). Executor composition UNCHANGED 299. Lower TF already
  at the m1 floor. NO bar/n-gate lowering; NO fabricated signals; counters
  monotonic; never_summed preserved.

## XA4 SUSTAIN-100 (R123) — SUSTAINED-100 MET (if-branch record)
- Basis (mechanical, carried from the leg-24h window): SIGNAL_SEEN events with
  quotes_label BROKER_DEMO_M1 in the CANONICAL live journal
  /root/ats/data/forward/shadow/shadow_journal.jsonl from window start
  2026-12-22T14:00:06Z.
- RESULT: 188 window signals; FIRST = 2026-12-22T14:00:06Z (window start);
  CROSS-100 = 2026-12-23T19:04:46Z; last = 2026-12-23T22:21:26Z.
  => >=100 REAL-quote signals SUSTAINED: record commits per R123 if-branch.
- Chain verify: engine-native journal_verify => {"ok": true, "lines": 1153,
  "detail": "chain verified"} (canonical scheme; GENESIS 0x64).
- Window P&L honesty (R52/R94): 25 window EXITs (11 wins / 14 losses),
  sum_pnl +3.9215 USD — machinery executes on real quotes; NOT an alpha
  demonstration. Latency/slippage fields absent from EXIT records (n=0) —
  latency/slippage attribution lives in the quote snapshots (WD6 carried);
  XE3/XE4 refresh follows this cycle.
- WA2 continuity disclosed: 84/100 at 17:44Z -> 100 crossed 19:04:46Z (+16 in
  80min = 12/h); window total 188 by 22:21Z (thin-holiday + burst mix within
  the disclosed 33/h burst range). Journal line-count 1369 (WA2, 18:00Z) ->
  1153 (this cycle, chain-verified): rotation/prune event disclosed; the
  window-start event is present as first, so window-basis counts are intact.

## XA5 DAILY RECONCILE + SHADOW AUDIT — MISMATCH=0
- Fresh reconcile run (device CLI, 2026-12-23T22:2xZ): "reconcile OK: shadow
  n=47 fwd=21 res=116 broker_bal=3000.0" — mismatch_count=0.
- Broker demo account balance 3000.0 (MetaQuotes-Demo). No REAL orders exist
  to reconcile (pass-set=0, rc=7 LOCKED, demo 0).
- Carried hygiene disclosure (v48 VA3 verbatim): live shadow journal lives in
  the repo tree (engine loop module-default paths); the state-tree shadow
  copy is stale (n=47); fix requires owner word (R16/R92).

## XA6 BIND PARITY (miner == executor) — ZERO MISMATCH
- AO: all 19 cells rebuilt via the SHARED module v49_families_m.fam_cond on
  the miner data path and compared vs the frozen spec filt_oos VERBATIM:
  19/19 identical (n exact; wr/pf/exp_R/dd 4dp as authored). Zero tolerance.
- AQ: band-formula rebuild (the IDENTICAL expressions the WH5 miner loop and
  the executor _track_aq_keep use) vs spec: identical (n=86, PF 5.7999,
  exp_R 1.419, dd 1.21).
- Executor-side mechanical parity pins: tests/test_v50_ao_aq_bind.py
  (AQ exec-vs-miner formula sweep 192 cells zero-mismatch; shared-module
  import-alias pins; spec sha16 fail-closed asserts).
- Artifact: data/forward/reports/v50_xa6_bind_parity.json (WI4 pattern).
- Post-poison-fix re-verify: parity re-run AFTER the XD1 wrappers landed —
  still 19/19 + AQ identical (clean-data semantics preserved; see XD doc).

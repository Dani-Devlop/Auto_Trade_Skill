# SA3 — REAL-QUOTE SHADOW SWITCH (R102) — 2026-12-23 09:43–09:55Z

## Verdict

**SA3 COMPLETE — shadow quote path switched to REAL broker SYMBOLINFO medians +
wire M1, poller LIVE in the supervised shadow child, rc=7 re-proven.**

## Delivered (commit 7c332a6 BEFORE device action, R104)

- `scripts/bridge/v45_sa3_quote_poller.py` — one poll cycle: per-symbol
  SYMBOLINFO median spread → engine-compatible snapshot row
  (`kind/name/derived.spread_price_units` exact `load_spreads()` contract +
  `source: ATS_Bridge_v45_sa3_R102` provenance) + bridge wire M1 →
  `data/forward/broker/wire/M1_<SYM>.csv` with
  `ts = server_epoch + server_gmt_offset_s` TRUE-UTC conversion (matches the
  exchange-M1 epoch domain of signals_inbox). First poll backfills the
  EA-capped 512 bars (~8.5h; `MaxM1Bars=512` clamp disclosed); steady polls 5
  bars; dedupe by ts; universe `--symbols` > `$ATS_QUOTE_UNIVERSE` >
  union(recent signals_inbox, DEFAULT 10 FX/metals); per-symbol error
  tolerance; exit 3 only if ALL symbols fail (engine still runs, R5 fail-open
  spirit). ONLY PING/SYMBOLINFO/M1 sent (R1/R106); zero order identifiers
  (tokenize string-stripped scan pinned).
- `scripts/pipeline_loop.sh` shadow child patched: poller `--once` precedes
  EACH engine `--run` in the 5-min loop (order pinned in tests).
- `tests/test_v45_sa3_quote_poller.py` 8/8 (no-order pin, snapshot schema,
  true-UTC offset conversion, dedupe+steady count, backfill override, error
  tolerance, universe resolution, pipeline order).

## Device execution (verbatim)

1. Device `git pull --ff-only` → 7c332a6; shas verified device==origin:
   poller `296de391...`, pipeline_loop `7079755b...`.
2. Manual poller `--once`: **ok=12, snap_rows=12, wire_rows=6144** (512×12
   backfill), elapsed 3.88s, POLLER_RC=0. Universe 15 = 12 broker FX/metals +
   3 inbox crypto (BTCUSDT/ETHUSDT/XRPUSDT) correctly FAILED ("SYMBOLINFO
   error" — not on this FX broker, tolerated, disclosed).
   Real medians (all `median_fallback=false`, samples 50): EURUSD 0.0002,
   XAGUSD 0.008, XAUUSD 0.15, CHFJPY 0.009, …
3. Manual engine `--run`: `n=47 equity=2954.0067 dd=1.74% halted=False
   journal=chain verified`, ENGINE_RC=0 (no new signals pending at that
   moment — first real-quote-labeled rows journalize on the next new signal;
   pre-switch rows stay labeled MISSING/NO_FILL_DATA and are NEVER R96
   evidence, R102).
4. rc=7 adversarial re-proof: `ATS_ALLOW_REAL_ORDERS=1 … --run` → **exit 7**
   with verbatim stderr `FATAL rc=7: ATS_ALLOW_REAL_ORDERS set; shadow engine
   must never run under a real-order unlock (R52)`.
5. Supervised restart `pipeline_loop` ONLY (metatrader untouched — 15557 still
   LISTEN `00000000:3CC5 st=0A` after restart; roster = 11 instances, single
   supervisor pid 45813, 10 children all PPID=45813, pid files rewritten;
   R98 memory 747,667,456 B, oom_kill 7→7 constant).
6. Guard deferral disclosed: children GUARD_DEFER (host load1 27–37,
   Railway multi-tenant) → GUARD_DEFER_CAP fail-open after 5 ticks per R5;
   **quote_poller.log LIVE at 09:54Z: `ok=12 … wire_rows=60`** — the child
   poller is operating in the 5-min loop (snapshots + wire stay fresh).

## R102 labeling state (honest)

- Fills priced from the new files label `BROKER_DEMO_SPREAD` /
  `BROKER_DEMO_M1` (engine QuoteBook, committed). Pre-switch journal rows
  (`quotes_label: MISSING`, `NO_FILL_DATA` / MODEL_DEFAULT era) remain
  labeled and are excluded from R96 sustain evidence.
- First real-quote-labeled SIGNAL_SEEN/ENTRY rows: **awaiting the next new
  executor signal** (poll at SA4 interim; disclosed verbatim there if not yet
  observed at cycle end — labels are armed, no fabrication).

## DEVICE EVENT DURING WINDOW (cross-ref)

GB2 kill-switch FWD_DD fires (K-001 new breach + two RA3-frozen re-fires;
RA3 retirements.json runbook gap) → executor halted pre-compute. Agent took
NO switch action (R95/R99). Full verbatim disclosure + proposed runbook:
`SA6_killswitch_event_20261223.md`; owner alerted via TG (ok=True status=200).

## Invariants

counters EXACT 8,125,655 / fwd_demo=0 / never_summed; pass-set=0; rc=7 LOCKED;
no orders; no scheduled tasks (R97).

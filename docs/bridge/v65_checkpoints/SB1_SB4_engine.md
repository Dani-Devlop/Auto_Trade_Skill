# v65 SB1-SB4 — v14_retarget SIGNAL ENGINE BUILT, PARITY-PROVEN, EVALUABLE (R233)

## SB1 — faithful live port (DONE, commit this doc + scripts/v14_retarget.py)

Chosen cell (SB0, 524be70): **TRACKAS-007 / XAGUSD / V10-000507 /
atr_trail_trend__p1__R3__long__D1BIAS / m15 / range / long / bias=d1 / R3 /
fam_cond("BL","d1rng_ext")**.

`scripts/v14_retarget.py` imports the FORWARD EXECUTOR's and the battery's OWN
functions — nothing re-implemented:
`load_forward_series / _v52_gap_ok / _track_as_feature / _track_as_keep /
TRACK_AS_CELL_BY_ID / TRACK_AS_FWD_START` (v14_executor) +
`indicators / d1_bias_map / apply_masks / replay_fast / gate_filter / RISK /
LEV_CAP` (v10_battery) + `PRIMITIVES[atr_trail_trend]` (p2b_primitives).
The evaluate() chain is call-for-call the executor's Track AS per-cycle block
(m15 load warmup=600 allow_derive_m15 -> indicators -> bias via d1 (600) ->
primitive -> apply_masks -> replay entry-time conditions -> bind filter ->
fam_cond BL).

**LIVE-EDGE ADAPTER (the ONLY new logic, disclosed):** replay_fast skips
`i >= n-1`, so a signal on the just-closed bar cannot be produced by the raw
replay (the collector stores only closed+aligned bars, R48). evaluate() applies
the EXACT replay entry-time conditions to i = n-1 (the last stored bar) with
entry = live broker reference price (broker plane via the bridge at dispatch);
ALL decision features are store-plane, bars <= signal bar (no-lookahead,
R220 completed-bar: entry_ts = signal_bar_ts + 900 = the current live bucket).

**Fail-closed ladder (each => "no signal", reason verbatim in diag):**
insufficient bars / stale store tail / pre-bind entry / dirr != +1 / warmup /
bias plane None / predicate None-or-False / LEV_CAP skip / already-emitted
dedup (state file). The order layer (v65_order_runner) additionally refuses
when bias is None (the validated cell includes D1BIAS).

## SB1-ENABLER — data repair (R161 standing owner word "AUTHORIZE DATA BACKFILL")

Verbatim blocker found (2026-12-29 device probe): `TRACKAS-007 forward_bars: 0,
"insufficient forward/context bars yet"` — XAGUSD m15 stores began 2026-12-27
(760-bar warmup unmet); the v52/v54 standing disclosure ("fail-closed
zero-accrual until data repair; owner word AUTHORIZE DATA BACKFILL remains the
unlock") names exactly this repair.

`scripts/v65_gap_repair.py` (collector's own fetch_yahoo/R48/append_rows/
manifest_update/backfill_log functions; --root rebound to the live DATA tree
/root/forward_state/data/forward):

1. **m15 760 rows** [2026-12-13, bind 12-24T11:05:24) — warmup ONLY, strictly
   pre-bind: excluded from counting BY CONSTRUCTION (AS bind filter).
2. **h1 143 rows** [2026-12-13, 2026-12-27) — feature continuity
   (_v52_gap_ok(h1,320,3600) would otherwise fail forever on the 65h hole);
   h1 generates no trades.
3. **d1 6 rows** [2026-12-13, bind) — BL/bias context.
4. **bias context +1048 d1 rows** [2020-01-01, 2024-03-04) into the CONTEXT
   file — DISCLOSED DEFECT FOUND: the executor's bias d1 load
   (warmup_d1=600, skip_header=True) could never return a series on this
   device (usable rows 262 < 600) => `bias None => the D1BIAS mask was
   silently INERT` in every prior AS cycle; the same probe shows
   raw_trades 16 (bias inert) -> 0 (bias enforced) — the validated cell's
   bias gate is now actually applied.
5. **fwd d1 3 rows** (12-24/12-28/12-29) into `yah65_XAGUSD_d1_20261224.csv.gz`
   (sacrificial header first line; skip_header=True eats it) — DISCLOSED
   DEFECT #2: the bias d1 load also failed `len(fwd) < 2` because every 1-row
   d1 day file loses its only row to the K-2 skip_header behavior.
6. **NOT done (deliberately):** m15 rows inside the counted window
   [bind .. 2026-12-27) are NOT backfilled — that would create
   retroactively-counted candidate trades (R114 spirit). The hole stays a
   disclosed data hole; owner fork.

All repairs are REAL public Yahoo SI=F data (the store's standing feed for
XAGUSD; GC=F/SI=F futures-proxy disclosure carried), duplicate-safe, R48
closed+aligned guarded, provenance in `data/forward/backfill/v65_provenance.json`
+ `backfill_log.jsonl` (kinds v65_sb_gap_repair_R161 / v65_sb_bias_context_R161 /
v65_sb_bias_fwd_R161), manifest sha12 per file. Zero forward counters touched.

## SB2 — parity miner==executor + regression pins (DONE)

`--parity`: path A = WA/miner chain (v32_ghij_gates.run_rows + executor-
identical bind/predicate) vs path B = executor inline chain — identification
tuples (entry_ts, side, entry, exit, hold) **byte-identical sha16 pins**
`4f53cda18c2baa0c` == `4f53cda18c2baa0c`, PASS. Pins artifact committed:
`data/battery/v65_retarget_pins.json` (module sha16s, prereg refs, idempotency
rule: re-runs must reproduce the pins; drift => fail-closed no-signal).
At pin time kept=0 (the bias gate suppresses all 16 raw entries) — the pins
are the idempotency anchors; any future kept-trade set must re-pin via a new
committed artifact (append-only discipline).

## SB3 — wiring (DONE, order layer)

`scripts/v65_order_runner.py` (device) = watch loop + safeguards + dispatch:
- per m15 bucket close: `v14_retarget.py --evaluate --entry-price <bridge ask>`
  (broker plane via DATA bridge SYMBOLINFO XAGUSD; digits/point => EA pip
  formula pip = 10*point if digits in {3,5} else point, verbatim from
  mt5/ATS_BridgeV9Order.mq5);
- on signal: safeguard gates (below) then dispatch via the UNCHANGED guarded
  client `phase7_tiny_order.py --order --key TRACKAS-007 --symbol XAGUSD
  --side BUY --lots 0.01 --sl-pips <(entry-1.5*ATR_store)/pip> --tp-pips
  <3*(entry-SL)/pip> --signal-file phase7_signal_v14_retarget.json`
  (A1-A6 guards intact; R3 = 3R: tp_dist = 3*sl_dist exactly, engine
  sl_dist_store = 1.5*ATR(signal bar), tp_dist_store = 4.5*ATR);
- safeguards (R234): daily-loss 3% vs the day-start balance snapshot;
  circuit-breaker (any non-ORDER_OK reply stops all dispatches this cycle);
  fat-finger (|broker_ask - engine_ref_store|/ref > 2% refuses — plane
  divergence sanity); max-size hard 0.01 (client A3 + EA G3);
- no-lookahead note: the order is placed at the live price seconds after the
  signal bar closes; the engine entry o[i+1] is the bucket-open price —
  slippage vs engine entry is logged verbatim at fill.

## SB4 — recent-bars sanity vs prereg expectation (DONE, honest)

Live-engine replay over the repaired stores (2026-12-29 19:42Z):
series_n=771 (ctx 600 + fwd 171), raw engine entries 16 -> **kept 0 after the
frozen BL/d1rng_ext predicate + enforced D1BIAS**; with the bias plane inert
(the pre-repair defect) the same bars yielded 16 raw candidates — the
counterfactual is disclosed, never counted. Read: on the last ~5.5 days of
real XAGUSD data the FULL validated rule fires ZERO trades (cadence consistent
with the WA cell: 59 OOS trades over ~13.8 months of OOS windows ≈ 1 entry per
~5.7 days... the kept-0 over 5.5 days is within expectation; the d1rng_ext
gate (today's range in the 95th percentile of 200 days) is a rare regime by
construction). The WA grid numbers (exp_R 2.2841 / pf 16.3515 / dd 0.5 /
n=59) are the 2020-2025 histdata-plane validation and CANNOT be re-produced on
the 5.5-day forward store — the sanity check is structural (rule fires rarely,
all gates active, parity pinned), NOT a performance re-validation. The SI=F
futures-proxy plane (level differences vs broker XAGUSD) is the standing v26
disclosure; decision features are relative (ema/atr/adx/bias/pct-rank) so the
level difference does not gate-flip mechanically, disclosed.

## Next

SC gate check -> unlock 15558 -> bounded monitoring window (real signals only;
if none: "signal pending, order not placed" verbatim) -> re-lock per R232.

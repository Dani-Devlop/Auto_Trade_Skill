# v27.1 cycle-1 AUDIT checkpoint (A1–A6) — 2026-12-17T04:25+08 / device 2026-12-16T20:25Z

Role: AUDITOR of live on-device pipeline (device runs it; auditor never re-runs/rebuilds). All numbers below read
directly from fetched artifacts (`data/forward/`, fetched 2026-12-16T20:24:17–23Z device time). PASS SET = 0.
No orders executed (R1: pass-set=0, rc=7 lock intact). No bar lowered. No fabrication. Track D RETIRED (R12).

## A1 DEVICE HEALTH — VERDICT: HEALTHY (no R5 alert)

Verified over SSH (read-only):
- 3 wine MT5 terminals UP: pid 2773 `terminal64.exe /portable` (base), pid 4136 `terminal64.exe /portable
  /config:mt5_login.ini` (instance-2, ejtraderMT ZMQ), pid 4183 `terminal64.exe /portable
  /config:mt5_login_agentbridge.ini` (instance-3 AgentBridge, broker M1, isolated).
- wineserver uptime 1h50 CPU; container uptime 186,190s (~51.7h, no redeploy during window).
- Port 15557 LISTEN (owner pid 16/wineserver = instance-2 bridge, UP-LOCAL read via device SSH only).
- Pipeline children (started 2026-12-16 ~18:16–18:23Z, matching v26.1 deploy): `pipeline_loop.sh` (4 subshells),
  `v14_collector.py --resume --root /root/forward_state` (CPU 0:43), `forward_execution.py --cycle-seconds 60
  --no-collector` (CPU 0:00, rc=0 each cycle).
- Executor log tail (verbatim): `2026-12-16T20:22:16Z v14 executor: 35 scenarios (A 3 / B 14 / C 18),
  forward_start=2026-12-12T16:53:54Z, warmup=600`; `2026-12-16T20:22:17Z counters: forward_paper_trades=0
  research_trades=51 (demo 0; historical 8,125,655 never summed)`.
- Heartbeat `/root/forward_state/heartbeat` = 2026-12-16T20:22:41Z at probe time 20:23:10Z → 29s old. FRESH.
- Disk: 5.0G/24.6G (20%). RAM: 685/1235 MB used, 308 free. OK.
- boot_restore.sh present (3168 bytes, Dec 16 18:17), idempotent one-liner intact.
- resub loop alive: `{v25_resub_loop.}` pid 3666; `/root/src/v25_resub_loop.log` updated 20:08Z.

Anomalies observed (verbatim, benign, no action taken):
1. First-pass health script flagged 4 DEAD; all were probe artifacts, re-verified clean (wine grep pattern wrong
   for busybox ps; heartbeat parser misread `date -u`; `ps -eo etime` unsupported by busybox; broker path is
   `/root/src/`, not `/root/forward_state/broker/`).
2. `pipeline_loop.log` shows tg_daily restart cadence 1280s → 2560s → 3600s (18:40:30Z, 19:01:51Z, 19:44:31Z),
   each exit rc=0 with `tg_daily: already sent today (2026-12-16), skip`. Dedup guard working; backoff benign.
3. `/root/forward_state/collector_heartbeat.json` read empty at 20:23 probe; `forward_service_heartbeat.json`
   fresh (see A2). Non-blocking; heartbeat file itself fresh.

## A2 AUDITOR FETCH — counters monotonic, no double-count, historical never summed

Fetched `/root/forward_state` (bars/context/cot/trades/counters/cells/manifest/checkpoints/backfill/
heartbeats/universe) + broker wire (`M1_{EURUSD,XAUUSD,XAGUSD,CHFJPY}.csv`, `bridge_alive.json`) →
`data/forward/` committed this commit. 2.78 MB state tar; unpack clean.

- counters.json: `forward_paper_trades=0` (unchanged vs HEAD 18:47:28Z fetch), `research_trades=51` (unchanged),
  `historical_replays_total_all_phases=8125655` CONSTANT (never summed — verified identical in both fetches),
  `forward_demo_trades=0`, `track_b_status=ACTIVE`, scenario lists A3/B14/C18 identical to HEAD.
- forward_service_heartbeat.json (verbatim): `collector_rc=0, executor_rc=0, cycles=126, cycle_s=1.8,
  consecutive_failures=0, degraded=false, mode="PAPER (research, V8) — no order code"`.
- collector heartbeat: `{"utc":"2026-12-16T20:24:23Z","cycle_s":10.0,"backfills_this_cycle":17,
  "t3_admitted":["PEPEUSDT"]}` — 15m Tier-3 admission working (v26.1 P1 data fix live on device).
- Monotonicity: per-scenario first→last n across 15,365 cells rows: 0 violations.
- Double-count: counters engine-written idempotent; cell n derived from forward bar scanning (no trade-file
  summation for A/B; Track C has own npz namespace, never counted into A/B).
- Forward window elapsed: 4.15 days (forward_start 2026-12-12T16:53:54Z → 2026-12-16T20:25Z).

## A3 PRE-REG INTEGRITY — INTACT (registry cross-check exact)

Registry cross-check (data/scenarios/registry_v10.json) vs forward executor cells:
| cell | symbol | tf | session | regime | intel_gate | registry match |
| --- | --- | --- | --- | --- | --- | --- |
| V10-017850 | XAGUSD | h4 | all | all | CGATE | EXACT |
| V10-017900 | CHFJPY | h4 | kill_ny | all | CGATE | EXACT |
| V10-017853 | XAUUSD | m15 | kill_ny | all | none | EXACT |
All 14 Track B cells likewise exact (squeeze_break / vol_breakout_lowvol, registered session/regime filters).

Evidence-pool TF-mismatch resolution (CAVEAT from v26.1, resolved with artifacts, NO silent fix, NO pre-reg edit):
- The v11 evidence pool for pullback_ma__p1__be1r_t__long is `n=1361 = 103 (CHFJPY h4) + 545 (XAGUSD h4) +
  713 (XAUUSD m15)` — i.e., the m15 XAUUSD cell IS part of the registered historical pool. The "historical H1
  WR57.6/PF1.92" figures are the FAMILY AGGREGATE over the 3 registered cells, not an H1-only number.
- Honest per-symbol historical baselines for forward comparison (data/battery/v11_sizing_ladder.json,
  per_symbol_cells, verbatim):
  - XAUUSD m15: n=713, WR=0.5358, PF=1.4872, exp_R=0.4766
  - XAGUSD h4:  n=545, WR=0.6239, PF=2.3112, exp_R=1.9851
  - CHFJPY h4:  n=103, WR=0.6019, PF=1.7797, exp_R=0.9867
  - Family aggregate: n=1361, WR=0.576, PF=1.9216, exp_R=1.1193; cost_2x PF=1.8101; pool_verdict=candidate;
    pass_full_bar=False (v11 historical verdict — Track A is a forward TEST of a near-bar candidate; PASS SET=0
    remains truthful).
- XAUUSD m15 historical PF 1.4872 is itself below the FULL bar PF>=1.5 at symbol level — the aggregate was
  carried by XAGUSD/CHFJPY. Disclosed verbatim; this is the pre-reg as registered, not a defect to fix silently.
- Forward m15 cell vs its OWN symbol baseline (n=11, GATED n<30 VARIANCE — no verdict possible):
  WR 0.4545 vs 0.5358 hist; PF 0.3298 vs 1.4872 hist; exp_R -1.96 vs +0.4766 hist. Small-n; retirement
  conditions R1–R6 fire at fwd>=200/100 per pre-reg. Owner fork options in A8.

## A4 PERFORMANCE TREND (n<30 = VARIANCE; no verdicts; NO bar lowering)

Forward elapsed 4.15 days. Cell states (latest executor snapshot, verbatim):
| cell | sym/tf | fwd_bars | n | WR | PF | exp_R | DD% | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V10-017850 | XAGUSD h4 | 17 | 0 | — | — | — | — | awaiting (H4 cadence) |
| V10-017900 | CHFJPY h4 | 17 | 0 | — | — | — | — | awaiting (H4 cadence) |
| V10-017853 | XAUUSD m15 | 254 | 11 | 0.4545 | 0.3298 | -1.96 | 28.25 | GATED n<30 VARIANCE |
| V10-022206 | CHFJPY m15 | 263 | 2 | 0.0 | 0.0 | -1.06 | 2.12 | GATED n<30 VARIANCE |
| V10-022208 | XAGUSD m15 | 258 | 5 | 0.0 | 0.0 | -1.09 | 5.35 | GATED n<30 VARIANCE |
| V10-022211/212 | CHFJPY h1 | 69 | 0/0 | — | — | — | — | awaiting |
| V10-022223 | XAUUSD m15 | 254 | 2 | 0.0 | 0.0 | -1.02 | 2.04 | GATED n<30 VARIANCE |
| V10-022226/227 | XAUUSD h4 | 17 | 0 | — | — | — | — | awaiting |
| V10-026129/130 | XAUUSD h4 | 17 | 0 | — | — | — | — | awaiting |
| V10-026133 | XAUUSD h1 | 72 | 1 | 0.0 | 0.0 | -1.00 | 1.00 | GATED n<30 VARIANCE |
| V10-026134/168/169 | XAUUSD h1 | 72 | 0 | — | — | — | — | awaiting |
| V10-026179 | XAGUSD m15 | 258 | 0 | — | — | — | — | awaiting |

Signals/day + honest projected date to n=200 (linear extrapolation from real forward accrual only; wide error
bars at n<30, dates recomputed each cycle):
- V10-017853 XAUUSD m15: 2.65/day → n200 ≈ 2027-02-26 (gated; PF trend must recover vs hist 1.49 for any pass)
- V10-022208 XAGUSD m15: 1.21/day → ≈ 2027-05-27 (WR 0/5 — variance)
- V10-022206 CHFJPY m15: 0.48/day → ≈ 2028-01-31
- V10-022223 XAUUSD m15: 0.48/day → ≈ 2028-01-31
- V10-026133 XAUUSD h1: 0.24/day → ≈ 2029-03-21
- Portfolio: no cell unlocked (n>=30) yet → fwd_paper counter stays 0 by design; per-cell n>=30 unlocks the
  portfolio-level paper rung per v26.1 gate. No cell >=30 → no EARLY-FAIL verdicts (R10: no bar lowering).
- H4/H1 cells: 0 signals in 4.15 days is CONSISTENT with slow-TF cadence + session/regime/intel filters (H4 =
  17 bars elapsed; XAGUSD h4 historically 545 trades over the multi-year pool window). Not starvation (bars
  present; engine evaluating every cycle). Honest note: m15 cells dominate early accrual; H4/H1 accrual may
  need months. Verbatim disclosure stands.

Track C (research, NEVER counted into A/B): n=51, WR=0.3529, PF=0.4553, exp_R=-1.1638, DD 6.26% at rung 3k,
equity 2826.06 — unchanged in window (slow-TF research scenarios).

## A5 STARVATION RELAPSE — 0/17, no relapse

- All 17 Track A/B cells have forward_bars > 0 (17/69/72/254/258/263 as above) → STARVED_CELLS = 0/17 ✓.
- Context coverage: h1_context=3, m15_context=3, d1_context=3 files (XAUUSD/XAGUSD/CHFJPY) — meets h1>=2400 /
  m15>=1200 / d1>=700 context floors per v26.1 V1 (exact row counts in manifest.json, sha-manifested).
- 15m feed growing: 11 m15 day-files in bars/ (SI=F, CHFJPY=X wired via Yahoo 15m, chunked resume-safe).
- Binance m1 today: 17 symbol files; sample BTCUSDT 1224 rows at 20:24Z = complete for elapsed UTC day (1440
  rows/day pace) → no m1 starvation.
- Backfill: 544 gaps logged today in backfill_log.jsonl, ALL `kind=pause_gap_backfill ... still_forward=true`
  (Railway pause gaps backfilled + logged per v26.1 rules — gap fills remain FORWARD, disclosed, never silent).
- Tier-3 admission live: `t3_admitted:["PEPEUSDT"]` in collector heartbeat.

## A6 BROKER — ACTIVE + ISOLATED (counted source STILL exchange feeds)

- instance-3 AgentBridge M1 fresh 4/4 symbols: last closed M1 bar epoch 1797459780 in all four files — SERVER
  time encoding (UTC+2, `server_gmt_offset_s=-7199`) = 2026-12-16T20:23Z = 1 minute before fetch. Real-time.
  Buffer rows: XAUUSD 215 / EURUSD 209 / XAGUSD 205 / CHFJPY 205.
- bridge_alive.json stale (utc 2026-12-16T12:04:27Z, 8.3h) — KNOWN cadence anomaly (carried from v26.1,
  verbatim; M1 stream freshness is the operative liveness proof; alive-file cadence NOT a data failure).
- Spread snapshots: `/root/src/broker_spread_snapshots.jsonl` updated 20:24Z (SYMBOLINFO via device-local
  15557, verbatim last record kind=SYMBOLINFO endpoint=127.0.0.1:15557) — cost-calibration feed ONLY.
- Isolation: broker artifacts in separate namespace (`data/forward/broker/wire/`), NEVER merged into counters;
  counters engine-written from exchange feeds (Binance/Yahoo). Counted source STILL exchange (R9, AD-017).
  No new pre-reg; no owner word to switch counted source; none requested.

## A7/A8 — weekly TG sent (scrubbed); owner fork options (A8, decision support ONLY — agent does not decide)

Fork options if owner wants action (all require owner words; agent takes NONE autonomously):
1. KEEP BAR (default): continue accrual; PF/WR trend re-evaluated per-cell at n>=30 gate.
2. FIX PREREG MISMATCH: surface-only today — registry cross-check shows m15 WAS registered and IS in the
   historical pool (no actual mismatch found vs registry); if owner still wants a NEW-TF pre-reg (e.g.
   pullback_ma XAUUSD H1 forward cell to mirror the family's native-TF evidence), that is a NEW pre-reg +
   PRE-TEST gate P1–P5 (R13), never a retroactive edit (R10).
3. ACCEPT_HONEST_ZERO: clean stop, keep as research tool (V7 fork; not recommended by agent — accrual is
   healthy and gated n>=30 verdicts are ~days-to-weeks away for m15 cells).
Agent recommendation on record: option 1 (KEEP BAR) — cheapest, keeps all pre-registered options open.

## Compliance snapshot (this checkpoint)

R1 pass-set=0, no orders (module rc=7 locked). R2 no redeploy/rebuild; nothing stopped. R3 no secrets printed.
R4 changes verbatim in this file. R5 no death → no alert. R6 wheels-only (paramiko via pip wheels in sandbox;
device untouched). R8 bounded (single fetch, single probe round). R9 broker isolated. R10 no bar lowering, no
retroactive pre-reg edit; mismatch surfaced only. R11 demo ladder untouched. R12 no fabrication; PASS SET=0.
R13 any Track E/regime candidates go through PRE-TEST gate before forward enqueue. R14 order module build-only,
mock-tested, locked (B5).

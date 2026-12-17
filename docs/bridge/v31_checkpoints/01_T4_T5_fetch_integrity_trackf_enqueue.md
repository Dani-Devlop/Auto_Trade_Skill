# v31 T4/T5 — G2/C7 AUDITOR FETCH + INTEGRITY + F4 TRACK F ENQUEUE (2026-12-17)

## T4 — G2/C7 fetch (sha-verified, bounded whitelist per V1)

- Device tar sha256 `3f62e01ebf91818be94f9c61032ebbcdca5672553ecf650a8afbc75bb1307924`
  == local sha (byte-identical SFTP). 14/14 artifacts fetched into repo `data/forward/`:
  manifest, checkpoints, backfill_log, counters, cells_v14, postmortems, collector +
  forward-service heartbeats, v14_universe (state-tree copy), selfcheck_latest, 2x COT,
  forward_state_filelist (251 entries). Raw bars/trades/broker/mt5 stay VPS-local (V1).
- Deploy note (disclosed): the collector/executor read `v14_universe.json` from the
  STATE tree (`/root/forward_state/data/forward/`), which the tarball refresh preserves
  by design. First post-refresh context fetch therefore ran with the OLD mapping (3
  tickers, no 5m) — m5 contexts absent in that pass (verbatim: no m5 lines in
  v31_m5_context.log). Fix: patched universe SFTP'd to the state tree + collector child
  restarted BY PID FILE (`kill -TERM $(cat pids/collector.pid)`; graceful stop logged
  09:40:05Z "signal 15 -> graceful stop (checkpoints persist)"; respawn 09:42:42Z).
  Second context fetch fetched all 5 m5 contexts (600 bars each, verbatim lines).

## Integrity audit (every number traces to fetched artifacts)

- **Counters monotonic** vs previous committed snapshot (2026-12-16T20:24:17Z):
  forward_paper_trades 0 -> 0 OK; research_trades 51 -> 51 OK; forward_demo_trades
  0 -> 0 OK (V8 lock); historical_replays_total_all_phases 8,125,655 -> 8,125,655 OK
  (NEVER summed, flag true); track_e 0 -> 4 (growth, OK); track_f 0 -> 0 (new ns, OK).
  No decrease in any counter. No double-count: per-cell n == trades_forward for all 27
  tracked cells (0 violations); per-cell sums == counters (F 0==0, E 4==4).
- **STARVED 0/27** (A/B/E/F tracked cells all forward_bars>0): legacy 0/17 unchanged;
  Track E 5/5 fed; Track F 5/5 fed (978 forward m5 bars/cell at fetch time).
- **Contexts intact**: 30 context stores tracked in manifest, including the 5 NEW m5
  stores (yah_{EURJPY,AUDJPY,CHFJPY,GBPCHF,USDJPY}_m5_context.csv.gz, 600 bars each).
- **Track E bound to own start 2026-12-16T21:29:11Z** (v28.1 fix): per-cell ledger shows
  4 counted trades since bind (V10-024378 XAGUSD m30: n=4, WR 0.75, PF 85.45, expR
  +0.215 — n<30 = VARIANCE zone, NO verdict per gate).
- **Track F bound to own start 2026-12-17T09:32:37Z** (v31 F4 bind, first executor
  cycle after the refresh, observed verbatim): all 5 cells n=0 counted (honest zero —
  m5 cadences ~0.06-0.12/day per mining outlook; first trades expected within days;
  nothing before the bind counts). Bound ts recorded in counters.track_f_bound_utc;
  cells rows carry per-cell stats only (same schema convention as Track E rows —
  bound ts lives in counters + trades-file metadata, not cells rows).
- **Health**: forward service cycles=15 consecutive_failures=0 executor_rc=0
  collector_rc=0 degraded=False; collector cycle 55.0s, 17 backfills/cycle; children
  alive via PID files (supervisor 2723, collector 2907, executor 2738, tg_daily 2912).
- **Gaps**: 125 pause_gap_backfill entries today (2026-12-17), all still_forward=true —
  the outage window (2026-12-16 21:36Z -> 2026-12-17 09:03Z container restart) was
  backfilled verbatim per symbol/tf; none hidden.
- **selfcheck_latest.json** is the 09:32:36Z first-run snapshot (one anomaly: the
  then-current heartbeat still showed the pre-fix crash-loop counters, 22 consecutive
  failures — fixed at 09:32:37Z; next selfcheck runs overwrite with healthy state).
  Disclosed verbatim; not a current defect.

## T5 — F4 ENQUEUE TRACK F (owner word; execution summary)

- v31 refresh: tarball 21,679,422 bytes sha256
  `c4e4f93f28ebd16b9cd1df59b6563a3aebea610998e3cc5408b15a85a49c1616` (codeload main @
  51fbf99), 17/17 pre-swap checks OK, R19 exact-PID kills from /proc argv-match
  snapshot (2409/2413/2414/2417/2420/2421; no pkill -f anywhere; zero self-match;
  zero respawn), swap done, prev preserved at /root/ats_prev_v31.
- Executor line VERBATIM: first post-refresh cycle 09:32:37Z
  `45 scenarios (A 3 / B 14 / E 5 / F 5 / C 18), forward_start=2026-12-12T16:53:54Z,
  warmup=600, f_bound=UNBOUND` -> binding commit 10f42fc sets
  TRACK_F_FORWARD_START_UTC=2026-12-17T09:32:37Z -> subsequent cycles log
  `f_bound=2026-12-17T09:32:37Z` (bounded single-file SFTP patch, disclosed).
- Track F accrual: m5 bars from Yahoo FX 5m (5 pairs; checkpoints last_ts fresh to the
  minute; 20 day files 12-14..12-17); per-cell n=0 (honest zero at ~0.1/day cadence).
- Disclosed deviations: (1) state-tree universe patch + collector restart (above);
  (2) context one-shot ran twice -> duplicate rows in legacy context stores (executor
  dedups by ts; harmless, bounded); (3) TONUSDT m1 context FAIL 0 rows (verbatim,
  collector logged; TON is not an A/B/E/F/C counted cell — research m1 store only);
  (4) selfcheck daemon relaunched (dead since ~09:03Z container restart).

Status: T4 + T5 COMPLETE. Track F accruing. PASS SET=0. No orders. Historical 8,125,655
never summed. C never counts. Awaiting owner words.

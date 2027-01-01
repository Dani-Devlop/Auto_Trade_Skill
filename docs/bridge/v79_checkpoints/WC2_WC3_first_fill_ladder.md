# v79.2 WC2/WC3 — FIRST STRATEGY FILL (pending verbatim) + LADDER + HOLIDAY ETA

Date: 2027-01-01 06:5x-07:0xZ.

## WC2 — first valid strategy signal -> order: PENDING (verbatim)

- Pipeline LIVE end-to-end for evaluation: engine emits -> inbox -> dispatcher gates ->
  (order) -> deals. Evidence: engine cycles 222-227 (emitted=64 backlog harvest + fresh
  emissions cycles 225/227); G8 entry-quality scored a fresh signal 0.585 >= 0.45 DEMO;
  G5 staleness SKIPs recorded verbatim; G3b EA-symbol gate now synced to live 14-symbol truth.
- NO order placed yet: every signal so far is stale-backlog (bar epochs 2026-12-30/31,
  pre-close) -> G5 SKIP by design; market CLOSED since 2026-12-31T23:59Z (EA would refuse
  with no quotes anyway — orders into closed market forbidden by WB0/R291 discipline).
- VERBATIM: **"signal pending, order not placed"** (watcher per-minute marker events
  recording; 782 historical pending markers in decisions.jsonl lineage).

## WC3 — ladder counters + holiday-aware ETA (verbatim)

- ladder_counters.json (verbatim head): {schema v701-ladder-counters, utc_init
  2026-12-30T21:17:53Z, demo_tests: 0, wins: 0, losses: 0, expectancy_R_sum: 0.0,
  max_dd_pct: null, milestone_target: "R253: evaluate vs 60-70% profitable at milestones;
  if short => +1000 learning loops within watch; honest ETA",
  note: "recomputed idempotently from decisions+deals each run; historical replays NEVER
  summed (carried law)"}.
- Ladder n=0 honest. 60-70% milestone evaluation: NOT REACHED (no fills yet).
- +1000 loops rule: engine loop ALIVE at 60s/cycle (24h bound, deadline 2027-01-02T06:44:58Z;
  re-arm on next cycle = bounded, R97-safe). Loops during market-closed produce no NEW
  bars => no signals => honest zero accrual continues.
- HOLIDAY-AWARE ETA (verbatim honesty): FX reopens ~2027-01-03T22:00Z (~2.6 days out).
  At ~1 emit/h/eligible-cell during open-market hours, first gate-passing fill is
  EXPECTED within the first 1-24h of reopened trade flow, but the honest ETA for
  n>=30 ladder reads on OCCURRENCE COUNT, not wall-clock: at historically observed
  ~5-15 eligible signals/day across the 33 computing cells, n>=30 lands ~2-6 days
  after reopen (~2027-01-05..08) IF live edge persists; day-for-day slip law applies
  to any dark gap. Crypto 24/7 feed noted; FX/metals are the ladder universe now.

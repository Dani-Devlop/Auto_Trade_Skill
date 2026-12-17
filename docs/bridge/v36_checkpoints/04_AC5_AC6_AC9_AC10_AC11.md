# v36 AC5/AC6/AC9/AC10/AC11 — OPS + FORKS (verbatim record)

## AC5 sequential monitor (daily)

P1 SPRT regen (data/forward/reports/v32_p1_sequential_status.json): 37 counted cells
(A3/B14/E5/F5/G2/K2/H34 1/L2 1/M1/N1) ALL HOLD — no CONFIRM, no REJECT, no DD breach.
Closest to WR-confirm: V10-024378 (E base) n=5 dist 3.19. Bounds ln_A=+3.4657,
ln_B=-1.5841. L2/M/N included via scenarios_meta membership (track_of BEFORE the FAMS
catch). Device alert child (v34_alerts.py) carries the same membership + sigma 3.0
pins for L2/M/N.

## AC6 accrual + integrity

- Bounded fetch: device tar sha 53cff20852422eb0bdbb2d7bb28bb391fe487b7ba84481827ece585723502436
  (sha-verified local==device), 44 files -> repo data/forward + /tmp/v36fetch.
- INTEGRITY v36 46/46 PASS (data/forward/reports/v36_integrity_out.json): never-summed
  flag, historical 8,125,655 CONSTANT, demo 0, monotonic all 10 track counters, no
  double-count E/F/G/K/H34/L2/M/N (cell sums == totals), E/L2/M/N membership AUTHORITY,
  binds F/G/K/H34 + L2 21:35:08Z + M/N 21:52:16Z (observed verbatim), executor
  L2/M/N literals + log tokens, 53-scenario count, accrual bars>0 all counted cells,
  backfill active (pause_gap_backfill rows, still_forward true), counters fresh.
- Counters snapshot (fetch 2026-12-17T21:56:02Z): fwd_paper 0 | research 51 (C never
  counts) | E5 F2 G0 K0 H34-0 L2-0 M-0 N-0 | demo 0 | hist 8,125,655 never summed.
- Dashboard regen 20.2KB (docs/dashboard/index.html) incl L2/M/N tables + cards.
- z7 n30 readiness regen: 32 cells tracked, 0 ready (pre-existing quirk disclosed:
  A cells not present in a track_a_cells_forward key — A is covered by P1 membership).
- Starved: 0 (all counted cells forward_bars>0).
- Device processes verified alive post-refresh-4: pipeline supervisor, collector,
  executor, alerts, selfcheck, tg daily (scheduled child).

## AC9 F FORK — default stands (verbatim)

Owner word RETIRE F ABSENT => Track F remains KEEP-AS-RESEARCH per standing fork
(v35.1 record: n=2 forward trades, bars 5910+, WIDE VARIANCE, R22 owner fork; F cells
do not gate anything; UNDERPOWERED-RESEARCH posture unchanged).

## AC10 REBUILD — not triggered

Owner word REBUILD NOW ABSENT => no rebuild; deploy/Dockerfile switch NOT performed;
source stays GitHub tarball; /root volume preserved (R2).

## AC11 decision support

No counted track REJECTed; ruin/PBO block nothing accruing (R14 rider applies to
future PROMOTION of high-PBO sets, not to accrual). No forced decision; standing
options menu unchanged (see 99_phase_summary). PASS SET=0; no orders; demo 0.

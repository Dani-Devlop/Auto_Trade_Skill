# VA0 AJ BIND — v48 cycle-1 (owner word: AJ BIND)

## Deploy A (machinery live, UNBOUND)
- Patch: scripts/v14_executor.py — _track_aj_scenarios() builder (registry base
  VERBATIM copy, id->TRACKAJ-00N, missing base skipped+logged verbatim), assembly
  block after AD, meta init "track_aj": [], composition log "/ AJ %d" +
  "aj_bound=%s", counters persistence (track_aj_trades_forward / cells_forward /
  bound_utc / note). py_compile rc=0. Backup: /root/forward_state/heal_backup_v48/
  v14_executor.py.pre_aj_bind.
- Spec: data/preregistration/trackaj_cells_v471.json sha16 25876d975839b407
  (asserted fail-closed at executor load). 9 cells = BH-FDR survivors of v47.1 UG1
  N=1024 J-grid (prereg ca2a6bff4eb5a59b commit e70649a BEFORE run R13; target >=10
  => 9 BELOW target disclosed verbatim R55).
- First post-patch cycle observed VERBATIM (executor.log):
  2026-12-23T15:05:37Z v14 executor: 250 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 /
  K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 / AG 3 /
  Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / T 5 / T2 7 / U2 4 / C 16) ...
  aj_bound=UNBOUND
- Composition VERBATIM: 241 + 9 = 250. No base skipped (3 bases present:
  V10-002209 XAUUSD m30, V10-022785 XAUUSD h1, V10-024378 XAGUSD m30).

## Deploy B (bind pin, lesson-26)
- TRACK_AJ_FORWARD_START_UTC = "2026-12-23T15:05:37Z" (verbatim comment in code).
- Bound cycle VERBATIM: 2026-12-23T15:07:05Z ... aj_bound=2026-12-23T15:05:37Z
  (250 scenarios).
- Counters persisted: track_aj_bound_utc=2026-12-23T15:05:37Z;
  track_aj_trades_forward=0; track_aj_cells_forward: all 9 cells (001..009).
  Trades counted ONLY from bind instant (R114 monotonic; never retroactive).

## Data-availability disclosure (R121 verbatim)
- Initial cycles: TRACKAJ-001..006 (base V10-024378 XAGUSD m30) replayed
  "insufficient forward/context bars yet" (fail-closed skip, row note verbatim;
  ledger recorded only replayed cells). Root cause: yah_XAGUSD_m15_context.csv.gz
  MISSING from state context/ (m30 derives from m15: ctx 600 m15 bars -> 300 m30
  warmup buckets). Repaired VA1 (see VA1_accrual_max.md). After repair all 9 AJ
  cells present in ledger with 0 counted trades (bind window ~20 min, no
  qualifying filter-passing entries yet — honest zero, NOT a malfunction).

## Invariants (R121)
- kill-switch armed (active=false, persisted) + halt-guard unchanged; rc=7 LOCKED;
  pass-set=0; forward_demo_trades=0; never_summed=true; historical 8,125,655
  untouched; staging+bind != promotion (R25); no bar movement (R10).

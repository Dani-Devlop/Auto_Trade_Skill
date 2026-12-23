# WA0 AK BIND — v49.1 cycle-1 (owner word: BIND AK)

## Deploy A (machinery live, UNBOUND)
- Patch: scripts/v14_executor.py (12 surgical anchors, each matched EXACTLY
  once, fail-closed) — import v48_families_k as ffk48 (SHARED with miner,
  parity by construction); AK spec load block (sha16 b44ee00f9d619f2e asserted
  fail-closed at executor load; TRACK_AK_IDS / TRACK_AK_CELL_BY_ID);
  _track_ak_feature / _track_ak_keep / _track_ak_scenarios builder (registry
  base VERBATIM copy, id->TRACKAK-00N, missing base skipped+logged verbatim);
  meta init "track_ak": []; assembly block after AJ; composition log "/ AK %d"
  + "ak_bound=%s"; pools ledger dict; cycle-loop bound-row filter (UNBOUND =>
  trades=[] lesson-26; per-cell keep via ffk48.fam_cond; bool(v) is True
  np.bool_ trap carried); counters persistence (track_ak_trades_forward /
  track_ak_cells_forward / track_ak_bound_utc / track_ak_note full provenance).
  py_compile rc=0. Backup:
  /root/forward_state/heal_backup_v49/v14_executor.py.pre_ak_bind (213,181
  bytes -> 221,762).
- Spec: data/preregistration/trackak_cells_v48.json sha16 b44ee00f9d619f2e
  (frozen v48 VE1 staging). 29 cells = BH-FDR survivors of v48 VE1 N=1024
  K-grid (prereg 23f43a0aa70454d3 commit 98da4f5 BEFORE run R13; 7 bases x 16
  NEW K-series tags KA..KP x 4 ks; target >=10 => 29 MET; mechanical
  enumeration order, no selection either direction).
- First post-patch cycle observed VERBATIM (executor.log):
  2026-12-23T17:24:11Z v14 executor: 279 scenarios (A 3 / B 0 / E 5 / F 5 /
  G 2 / K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 /
  AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / T 5 / T2 7 / U2 4 /
  C 16) ... ak_bound=UNBOUND
- Composition VERBATIM: 250 + 29 = 279. NO base skipped (all 7 bases present:
  V10-017853, V10-017850, V10-024378, V10-002209, V10-019305, V10-022785,
  V10-019311 — none of the 3 DD-breach-retired C cells is an AK base).

## Deploy B (bind pin, lesson-26)
- TRACK_AK_FORWARD_START_UTC = "2026-12-23T17:24:11Z" (verbatim comment in code).
- Bound cycle VERBATIM: 2026-12-23T17:32:07Z ... ak_bound=2026-12-23T17:24:11Z
  (279 scenarios).
- Counters persisted: track_ak_bound_utc=2026-12-23T17:24:11Z;
  track_ak_trades_forward=0; track_ak_cells_forward: all 29 cells (001..029).
  Trades counted ONLY from bind instant (R114 monotonic; never retroactive).

## Test pins (R117)
- tests/test_v49_ak_bind.py NEW: spec sha16 + mechanical ids 001..029 + frozen
  survivor gates (n>=50 / pf>=1.5 / dd<=15 / p_t<=0.05); bind pin constant;
  builder/assembly/counters/composition pins; parity-by-construction (executor
  delegates to ffk48.fam_cond = the SAME module the miner imported; deterministic
  synthetic-series spot-check + fail-closed None semantics + KC side-conditioned);
  counters note provenance pins. tests/test_v48_aj_bind.py: INERT pin moved to
  BOUND WITH owner-word evidence (v48 VG1 precedent).

## Invariants (R133/R121)
- kill-switch armed + halt-guard unchanged; rc=7 LOCKED; pass-set=0;
  forward_demo_trades=0; never_summed=true; historical 8,125,655 untouched;
  staging+bind != promotion (R25); no bar movement (R10); shadow rc=7; NO
  scheduled tasks (R97).

# XA0 BIND AO + XA1 BIND AQ + XA2 HOLD AP — PHASE 3X-FULL (v50.1) cycle-1

Owner words effective: BIND AO ; BIND AQ ; HOLD AP (2026-12-24 message; executed
2026-12-23T22:11Z-22:15Z device-UTC). Precedent: Track E/F/G/K/H34/L2/M/N/P/R/
AC/AD/AJ/AK lesson-26 mechanical bind. NO promotion (R25); kill-switch/halt-guard
armed; rc=7 LOCKED; pass-set=0; counters monotonic from bind instant (R114);
never retroactive; never summed with historical 8,125,655.

## XA0 BIND AO (R133) — composition 279 -> 298 VERBATIM
- Spec: data/preregistration/trackao_cells_v49.json sha16 9a2171488842fd5b
  (asserted fail-closed at executor load). 19 cells = BH-FDR survivors of
  v49.1 WH2 N=1024 O-grid (16 bases x 16 NEW tags OA..OP x 4 ks; prereg
  v49_wh2_mining_prereg_m1.json sha16 cb66f2894ea04ad8, commit 7313d2c BEFORE
  run R13; target >=10 => 19 MET; 9 tags OA OC OG OH OI OJ OM OO OP / 8 bases).
- Deploy A (machinery UNBOUND): scripts/v50_xa0_ao_patch.py, 13 surgical
  anchors each matched EXACTLY once (fail-closed), py_compile rc=0. Import
  v49_families_m as ffm49 (SHARED with the miner, parity by construction; sha16
  4da3b1237ae1da1b verified identical device vs repo). Backup:
  /root/forward_state/heal_backup_v50/v14_executor.py.pre_ao_bindA
  (222,031 -> 229,691 bytes).
- First post-patch cycle VERBATIM (executor.log):
  2026-12-23T22:11:25Z v14 executor: 298 scenarios (A 3 / B 0 / E 5 / F 5 /
  G 2 / K 1 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / Z 2 / W 37 / V 46 / X 2 /
  AG 3 / Y 59 / AA 10 / AB 1 / AC 25 / AD 2 / AJ 9 / AK 29 / AO 19 / T 5 /
  T2 7 / U2 4 / C 16) ... ak_bound=2026-12-23T17:24:11Z, ao_bound=UNBOUND ...
  Composition VERBATIM: 279 + 19 = 298. NO base skipped (registry pre-check:
  all 8 AO bases present device-side, incl. V10-005713 — none missing).
- Deploy B (bind pin): TRACK_AO_FORWARD_START_UTC = "2026-12-23T22:11:25Z"
  (backup v14_executor.py.pre_ao_bindB_2026-12-23T221125Z). Bound cycle
  observed VERBATIM: ao_bound=2026-12-23T22:11:25Z (grep of latest
  299-scenario line — AO bound BEFORE AQ machinery added; sequence preserved).
- Counters (live repo-tree counters.json 22:14:57Z): track_ao_bound_utc=
  2026-12-23T22:11:25Z; track_ao_trades_forward=0; track_ao_cells_forward:
  TRACKAO-001..019 all 0 (per-cell mechanical ledger live from bind instant).

## XA1 BIND AQ (R133) — composition 298 -> 299 VERBATIM + SPEC DEFECT DISCLOSED
- SPEC DEFECT CAUGHT BEFORE BIND: trackaq_cells_v49.json authored base_sid as
  truncated "V10" — the WH5 survivor id is SEAS-11_15-weekday-V10-024378
  (source_results data/battery/v49_wh_research_runs.json wh5 survivors[0];
  WH5 prereg bases_registry = 7 V10 sids, only V10-024378 matches). Corrected
  to V10-024378 BEFORE bind; stats/gates/ord_rule/conventions UNTOUCHED;
  disclosure field added inside the spec; sha16 c0c05035a5248197 ->
  a196cc8b38f78f2a. Zero data impact; caught by XA1 pre-bind verification.
- Spec (corrected): 1 cell TRACKAQ-001 = entry-time filter UTC hour-band 11-15
  x dow-class weekday on base V10-024378 (predicates pure ts-derived:
  hr=(ts//3600)%24, dow=gmtime(tm_wday)<5, inb=(hr>=lo and hr<hi); IDENTICAL
  to the WH5 miner loop — parity by construction; no features, no learned
  weights; computability "device-computable (ts-derived only)").
- Deploy A (machinery UNBOUND): scripts/v50_xa1_aq_patch.py, 10 anchors each
  EXACTLY once, py_compile rc=0. Backup ...pre_aq_bindA (229,957 -> 237,578).
- First post-patch cycle VERBATIM (executor.log):
  2026-12-23T22:15:06Z v14 executor: 299 scenarios (... / AK 29 / AO 19 /
  AQ 1 / T 5 ...) ... ao_bound=2026-12-23T22:11:25Z, aq_bound=UNBOUND ...
- Deploy B (bind pin): TRACK_AQ_FORWARD_START_UTC = "2026-12-23T22:15:06Z".
  Bound cycle observed VERBATIM: ao_bound=2026-12-23T22:11:25Z,
  aq_bound=2026-12-23T22:15:06Z (grep of latest 299-scenario line).
- Honesty flags carried: single-survivor class (98 tested, 1 survivor) =
  exploratory-grade (R113 discipline); WH8-style theory-driven deterministic
  entry-time hypothesis; forward accrual is the verdict authority (frozen B6
  bar on LIVE counters at n>=30; no early promotion).
- track_aq_* counters: appear from first post-pin cycle (same mechanism as
  track_ao_*; verified pattern live for AO).

## XA2 HOLD AP (R118) — INERT, no device change
- Track AP (5 ensemble cells, spec sha16 bbe6bb9bc52449aa) stays STAGED INERT
  UNBOUND. Owner word HOLD AP effective. No executor patch, no counters, no
  spec change. R118 caveat carried verbatim: ENSEMBLES ARE DERIVATIVE of AK
  (base-edge inheritance — the filters ARE the staged AK survivors); no new
  information beyond AK; same frozen B6 bar. AP activation remains gated on
  owner word BIND AP + the R148 confirmatory-only ensemble rule (ensembles may
  combine ONLY confirmatory-validated or forward-confirmed edges; AP members
  are AK survivors — AJ/AK carry SPA-consistent FAIL, 7 SERIES-PENDING, so AP
  stays HELD under R145/R148 until a member edge is forward-confirmed R142).

## Invariants (unchanged)
- forward_start 2026-12-12T16:53:54Z; warmup 600; f/g/k/h34/l2/m/n/p/r bound
  values verbatim carried; z/w/v/x/ag/y/aa/ab/ac/ad/t/t2/u2 UNBOUND.
- forward_paper_trades=21 research_trades=116 (22:14:57Z live); demo 0;
  historical 8,125,655 never summed; pass-set=0; rc=7 LOCKED; no REAL orders.
- Audit: seq 96 (XA0_AO_BIND) + seq 97 (XA1_AQ_BIND) appended to the audit
  chain sandbox-side (canonical repo ledger; chain verify pass) — see
  99_final commit for chain state.

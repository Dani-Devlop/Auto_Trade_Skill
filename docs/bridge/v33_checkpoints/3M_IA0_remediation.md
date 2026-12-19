# 3M_IA0 — R15 CONVENTION REMEDIATION (prereg 1a448c0 BEFORE run; executed verbatim)

Generated: 2026-12-19T17:50:00Z (UTC). Finding disclosure: 3M_00_phase_open.md
(commit e4f719b). Prereg: docs/preregistration/v33_remediation_prereg_ia0.json
(commit 1a448c0). All affected cells UNBOUND (n=0) — pre-binding correction; counters
EXACT 8,125,655 / fwd_demo=0 / never_summed untouched; no orders (R1).

## WHAT RAN
- `scripts/v33_remediation_rerun.py` (C1/C2 library `scripts/v33_conventions.py`):
  re-ran the 3L IE3 mining grid **N=228** (prereg v313l_mining_prereg_ie3.json
  sha-verified UNCHANGED; gates/seed 1234/IS 0.75/BH alpha 0.05 asserted identical —
  R10: ONLY the feature-completion convention changed).
- C2 self-parity PASSED: the bias-at-entry row replication of base V10-005713 with the
  ORIGINAL vb.d1_bias_map reproduces `ab1.registry_rows` EXACTLY (row count + pnl),
  then the corrected bias was substituted. Bases: 5 bias=any used registry_rows
  UNCHANGED; V10-005713 (the only bias-d1 base) rows regenerated under C2.
- Output: `data/battery/v33_ia0_remediation_mine.json`.

## RESULT (mechanical, zero selection)
- **Survivors v1=47 -> v2=37** (12 removed, 2 added; 27 unchanged).
- Removed (no longer pass gates/BH under the leak-free convention): FDChigh-002209,
  FDChigh-017853, FE4aligned-002209, FE4aligned-017853, FH424-002209, FH43-017853,
  FLLA12-002209, FLLX4-002209, FM2aligned-002209, FR62-005713, FR62-017853, FR66-002209.
- Added (pass under the corrected convention): FLLX4-017850, FVPp>66-017850.
- v2 by base: 017850=18, 017853=10, 002209=4, 024378=4, 005713=1; tags 23 distinct.
- Interpretation guard (disclosed): the removed cells were the leak-inflated tail; the
  27 unchanged + 2 new cells are the leak-free gate-passing set. Historical-replay
  evidence is NOT forward proof (SPRT judges forward; staging != promotion R25).

## STAGING AMENDMENTS (this commit, mechanical)
- `data/preregistration/trackw_cells_v313l_v2.json` sha16 **8c8ab987b6f97171** (37 cells,
  prereg enumeration order, removed/added carried verbatim).
- `scripts/v14_executor.py`: TRACK W loads the frozen spec v2 (single source of truth);
  `_track_w_keep` corrected to C1 on every leaky family (LLX/LLA/O1/H4/R6/VP/AD/E5/E4/
  M2/VS/AT — GP/SE/DW verbatim-safe UNCHANGED); staged bias-d1 W cells replay with C2
  bias-at-entry (matches miner evidence; **bound tracks keep engine semantics UNCHANGED**,
  R10/R50); `_track_z_ref_state_at` corrected to C3 (last completed d1 day at entry —
  matches the 3L atlas semantics exactly, which was verified SAFE by analysis in the
  prereg refinement; NO atlas re-run needed).
- Tests: test_v313l_trackw (spec v2 pins, parity vs remediation run — ALL 37 cells keep
  count + PF EXACT), test_v313l_trackz (C3 expectation, independent C1 formula),
  test_v43_t2 (composition 106 -> 96).
- Pins: registry-sync EXPECTED track_w 47->37, EXPECTED_TOTAL 90->80; rotate-verify
  composition pin 106->96 (device-tail drift reported, not assumed away); tg_daily
  wording; alerts unchanged (labels only).

## AUDIT VERDICTS (S4, recorded per prereg)
- U2 (4 cells, per-bar volgate): SAFE — replay-side per-bar gate, no row-filter.
- T2/T5 (registry-verbatim copies, no entry filters): SAFE.
- F/K/H34/M/N/P/R/G staging: SAFE (per-bar/replay-side; bases verified bias=any).
- Track E V10-005713: Class-B historical pool-evidence contamination DISCLOSED (bound;
  forward honest — live partial-day bias carries no future info; semantics unchanged).
- Track L2 gate: Class-A-family historical contamination DISCLOSED (bound; forward
  fail-closed conservative; unchanged).
- 8.1M honest zero: UNAFFECTED (leaks are evidence-inflating; pass-set=0 stands —
  F-3 precedent logic verbatim).

## INTEGRITY AFTER REMEDIATION
- Canonical pytest **448/0** (+ paths 7/7, merge 16/17 same disclosed skip).
- Executor composition: **96 scenarios** (A3/B0/E5/F5/G2/K2/H34-1/L2-1/M1/N1/P1/R1/
  Z2/W37 + staging T5/T2-7/U2-4 + C18).
- Counters: historical 8,125,655 EXACT (never summed); fwd_demo=0; pass-set=0; rc=7.

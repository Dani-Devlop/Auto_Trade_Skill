# PHASE 6C-FULL (v56.1) — MISSION RB CHECKPOINT: COMPLETED-BAR FIX + RE-QUALIFY + BIND 10 + PARITY (cycle-1)

Generated: 2026-12-28T08:0xZ. Sandbox-side (device PENDING per RA0; executor
activation fires at device return). Additive-only; NO bar lowering; counters
untouched (fwd23/demo0/hist8,125,655 never_summed); rc=7 LOCKED; no orders.

## RB0 — FIX all higher-TF reads to completed-bar; A/B red-team proof; pins ✓
- Canonical module `scripts/v561_completed_bar.py` (single source; fail-closed
  None before first completed bar; R220 semantics: bar j qualifies iff
  open+period <= ts).
- Corrected E-series predicates `scripts/v561_families_e_completed.py`
  (sha16 7b48f1d579f9c877) mechanically derived from the frozen
  `v54_families_e.py` (sha16 3b4d889ea0322884 — == spec pin) by replacing ONLY
  `_d1_j` with the canonical helper (builder `scripts/v561_make_e_completed.py`
  asserts PREDICATES_IDENTICAL_EXCEPT_D1J byte-exact).
- A/B red-team proof: the RB1 dual-run IS the proof at cell level —
  `data/battery/v561_rb01_eseries_requal.json` carries per-cell forming-bar vs
  completed-bar legs (e.g. TRACKDA-004/005 EF d1_up3 pf 3.1979 -> 0.9288;
  TRACKDA-007 EC d10_ext n 73 -> 21; TRACKDA-001 EJ prs_dn pf 3.0453 -> 0.7949)
  plus forming-violation audit counts for d1-reading tags. Carried v54.3
  examples (ZH pf 6.051->0.725, ZB 3.42->1.61, ZJ 3.58->0.78) unchanged.
- Regression pins `tests/test_v561_completed_bar.py`: 7/7 PASS (forming bar
  never returned; boundary completed; fail-closed None; property test;
  parity with frozen v543_families_z._d1_j; negative control proves the flawed
  lookup violates; corrected E-module delegates to canonical).

## RB1 — RE-QUALIFY E-series (R221) ✓ — 9/17 REQUALIFIED, 8/17 VOID
- Per-bound-cell re-qualification (fixed set; NO BH re-selection) under the
  VERBATIM frozen gates (50/1.5/1.2/15/1.5/0.05/0.05/1234):
  - REQUALIFIED_COMPLETED_BAR (9): TRACKDA-002 (EJ prs_up, corr pf 2.7192
    n=103), TRACKDA-006/012/013 (EC), TRACKDA-008 (EK), TRACKDA-009 (EI),
    TRACKDA-014 (EB), TRACKDA-015 (EE), TRACKDA-017 (EO).
  - VOID_I546_FORMING_BAR (8): TRACKDA-001/003/004/005/007/010/011/016 —
    retire/freeze verbatim (TRACKDA_VOID_IDS pinned in the executor; skip
    logged verbatim; forward counters unaffected — track_da_trades_forward=0
    at void time).
- Engine determinism: original legs reproduce the bind-time spec metrics
  EXACTLY (parity mismatches 0/17).
- 5 non-d1 tags (EB/EE/EI/EK/EO): corrected legs == original legs (n
  identical) — I-54.6 "5/17 safe" empirically confirmed.

## RB2 — RE-RUN mining completed-bar; confirm 10 honest ✓
- `scripts/v543_te1_mine_z1.py` deterministic re-run (prereg sha16 asserted
  pre-run): N=5120, 75 gate-passers, 10 BH-FDR survivors — identical to the
  v54.3 v2 run and to the staging spec on (base, tag, k)
  (`data/battery/v561_rb2_confirm.json`; id-string difference is a cosmetic
  double "V10-" prefix in the runner id, disclosed).

## RB3 — BIND 10 honest (forward-only) ✓ (code+tests; device activation PENDING_DEVICE)
- Track TZ = the 10 Z survivors bound as FORWARD-ACCRUAL-ONLY
  (`scripts/v561_rb3_bind_trackz.py`, v54-ZC2 AA0 pattern EXACT: 13 fail-closed
  anchors, backup, py_compile OK). Namespace NOTE: track_z was already taken
  by the v40-era GS2 cells => the new track binds as **track_tz** (disclosed).
- Composition 379 - 8 (DA voids) + 10 (TZ) = **381**.
- lesson-26 mechanical bind: TRACK_TZ_FORWARD_START_UTC=None (UNBOUND) until
  the first post-patch cycle is observed verbatim in device executor.log, then
  pinned by the bind commit; trades counted ONLY from that instant (R114).
- Kill-switch/halt pools + attribution + m-fields + counters
  (track_tz_trades_forward) + composition/binds log wired; spec sha16
  77a25d0aa0a1e7a5 asserted fail-closed.

## RB4 — PARITY miner==executor (re-qualified + new) ✓
- Re-qualified DA keeps switch to the corrected module
  (`fec.fam_cond`; `fe54.fam_cond` no longer called by the executor) — the 9
  REQUALIFIED cells are bound with the SAME completed-bar semantics that
  re-qualified them.
- TZ keeps call the frozen `v543_families_z.fam_cond` (sha16 eabb3db61a62c224)
  — parity by construction with the TE1 v2 miner; RB2 re-run reproduced the
  staged legs exactly.
- Pins `tests/test_v561_rb3_rb4_bind.py`: 14/14 PASS (bind anchors, void list
  == artifact, unbound start, namespace, pools, fmt, counters, parity).
- First-cycle live parity observation queued PENDING_DEVICE (lesson-26).

## Files
scripts/v561_completed_bar.py | v561_families_e_completed.py |
v561_make_e_completed.py | v561_rb01_eseries_requal.py | v561_rb3_bind_trackz.py |
v14_executor.py (patched) | tests/test_v561_completed_bar.py |
tests/test_v561_rb3_rb4_bind.py | data/battery/v561_rb01_eseries_requal.json |
data/battery/v561_rb2_confirm.json | data/battery/v543_te1_mining_runs.json (rerun)

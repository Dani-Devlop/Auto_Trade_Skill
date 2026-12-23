# XD POISONING FIX + RESOURCE BUDGET — v50.1 cycle-1

Owner words: POISONING FIX ; RESOURCE BUDGET. Carried: WE3-KJ-POISON-PASS
(v49.1 WE3 disclosed + quarantined + pinned); WI2 collector quarantine
(upstream defense); R143.

## XD1 KJ POISONING FIX (R144) — FIXED fail-closed, parity preserved
- Root cause (v49.1 WE3, verbatim): KJ's 4-state ext logic evaluates NaN/inf
  comparisons to False => ext_between could return True on poisoned bars.
- FIX (owner word POISONING FIX):
  1. KJ-specific guard (v48_families_k): non-finite 120-bar window extremes
     (rh/rl) or close => None.
  2. Module-level fail-closed WRAPPER on v48_families_k.fam_cond AND
     v49_families_m.fam_cond: the frozen predicate logic moved to
     _fam_cond_core BYTE-IDENTICAL; the wrapper downgrades any True verdict on
     a bar with non-finite o/h/l/c at j, or atr/adx14/rsi14 at j, or cached
     _prep EMA values at j, to None (skip). False/None verdicts pass through
     unchanged (conservative direction: missed entries preferred over false
     entries on bad data).
- PARITY PRESERVED (proofs):
  - finite-grid identity: KA/KJ/OA verdicts byte-identical to the pre-fix
    frozen logic recomputed inline (guards never fire on finite inputs);
  - 19/19 AO cells + AQ cell spec rebuild zero-mismatch AFTER the fix
    (v50_xa6_bind_parity.json re-run);
  - tests/test_v50_xd_poison_fix.py: 5/5 (poison-never-True, wrapper
    fail-closed, clean parity, False/None pass-through, sweep artifact pin).
- v471_families (J-series/AJ): already CLEAN (no wrapper needed — disclosed).

## XD2 PREDICATE POISON SWEEP — 2,688 cases, CLEAN
- Method: synthetic finite base + single-field NaN/inf injection at the eval
  bar (7 fields x 2 modes x 64 tag-ks per module; h/l also poisoned inside the
  120-bar window interior). WE3 criterion: poison-pass = True CAUSED by poison
  (clean verdict not True). Clean-True verdicts surviving poison are legitimate
  (predicate insensitive to that field).
- RESULT: v48_families_k (KA..KP, AK bound) 896 cases CLEAN;
  v49_families_m (OA..OP, AO bound) 896 cases CLEAN; v471_families (J-series,
  AJ bound) 896 cases CLEAN. Artifact: data/battery/v50_xd_poison_sweep.json.
- DEVICE SYNC: patched modules uploaded (v48_families_k sha16 c3b8e0184d73d645,
  v49_families_m sha16 b5fc981e75df241e); executor observed healthy post-sync
  (299-scenario cycle 2026-12-23T22:37:13Z, no traceback).

## XD3 RESOURCE BUDGET (R143) — observed, guards carried
- Device: cgroup ~1GB/2vCPU (host loadavg NOT the container budget — disclosed
  measurement caveat); executor cycle ~70s at 299 scenarios (22:20:04 ->
  22:21:13 -> 22:22:23 verbatim gaps); collector cycle ~2-3min with 17-18
  backfills/cycle.
- LOAD GUARD OBSERVED LIVE: restart defers under load1>8 (ticks 0-5) then
  FAILS OPEN per R5 — three defer episodes this cycle (load1 22-30). Device
  health maintained: no OOM, no kill, counters intact; heartbeat fresh
  (repo-tree 22:26:20Z; the state-tree heartbeat-write FileNotFoundError is
  the CARRIED hygiene divergence, R16/R92 owner-word required — benign,
  historical, disclosed).
- Headroom policy carried: heavy compute STRICTLY sandbox-side (R101 — all
  research runs this cycle executed sandbox-side); device runs light children
  only. RSS spot: executor child 8.2MB between cycles.
- Memory watchdog (memory_watch_v44.log) + OOM-drill precedent carried
  (R101/OOM moved sandbox).

## XD4 WI2 QUARANTINE enforcement — carried, upstream defense intact
- Collector validation = upstream poison defense (WI1 34 series/678k rows
  audited 0 NaN/inf, 0 bad OHLC — v49.1 carried). No poisoned store rows
  observed live this cycle (WE3 exposure precondition absent). Quarantine
  registry (quarantine_mixed_20261211) untouched; resurrection policy R140.

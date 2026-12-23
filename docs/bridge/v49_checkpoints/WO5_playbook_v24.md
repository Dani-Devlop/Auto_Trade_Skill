# WO5 PLAYBOOK V24 — v49.1 lessons addendum (carries v23 L27-L29)

- L30 PREREG CONSTRUCTION DEFECTS ARE CAUGHT BY IDENTITY ASSERTS: WH2 prereg
  v2 shipped 15 of 16 tags (OM omitted by a hand-built list); the
  module-vs-prereg identity assert failed BEFORE the run -> v3 generated
  from the module TAGS (single source of truth). Rule: prereg family lists
  are ALWAYS generated from the module, never hand-typed.
- L31 TAG-COLLISION PROOFS WORK PRE-RUN: WH2 v1 (M-series) aborted by the
  mechanical collision proof (M taken by 3L). Rule: prefix choice is a
  MECHANICAL scan of all prior prereg tags, not a guess.
- L32 TINY-N SR PATHOLOGY: per-trade Sharpe on n<=12 cells with
  near-degenerate std produces SR up to 22,914 — any max-SR null over an
  UNFILTERED universe is noise-dominated. Rule: DSR/deflation universes
  must gate on the same minimum-n as the survivor gate (disclosed dual
  variant).
- L33 BUSYBOX PS PITFALL: `ps -p <pid>` is unsupported on Alpine busybox ->
  false "dead" readings in drills. Rule: drill tooling uses
  `ps aux | awk` + pid-file cross-check; verify tooling before trusting
  incident output.
- L34 SPA-CONSISTENT IS THE STRICT LEG: on N=1024 universes the consistent
  Hansen SPA rejects essentially always (max-stat dominates) even when PBO
  passes. Rule: report all three SPA variants + White RC; a class that
  fails consistent-SPA is NOT defense-cleared regardless of other legs.
- L35 CGROUP HEADROOM AT SCALE: 279 scenarios => ~940MB of the ~1GB cgroup
  mid-cycle (94% budget). Rule: heavy compute stays sandbox-side (R101);
  any new per-cycle cache must be budgeted; per-cycle process restarts
  clear caches (design dependency — do not convert the executor to a
  long-lived process without a memory budget review).
- L36 LOCAL-ONLY FIXES DO NOT SHIP: the AK parity test fix was applied in
  the sandbox clone but the DEVICE commit carried the pre-fix file
  (df97791). Rule: every test fix is verified by a FULL-SUITE run against
  the COMMITTED tree (WO1 cadence), not the working copy.

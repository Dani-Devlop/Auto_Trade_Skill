# SC1+SC2 — RED-TEAM RE-RUN + CHAOS KILL-DRILLS — v48-FULL cycle-1

**Generated**: 2026-12-25T10:28:52Z

## SC1 RED-TEAM (R175) — fresh poison sweep PASS (guards reject)

- Tool: v50_xd_poison.py — **I-48.4 portability fix applied this cycle**: ROOT was hardcoded to the sandbox-side path (/home/z/my-project/repo-work/...), making the device copy fail on write (FileNotFoundError, fail-visible). ROOT now derived from __file__; py_compile OK; committed with disclosure.
- Fresh sweep (2026-12-25T10:28:07Z, data/battery/v50_xd_poison_sweep.json):
  - XD1 KJ guard: synthetic finite base + single-field NaN/inf injection at eval bar incl 120-bar window interior -> **poison_never_true=true (fail-closed), finite_parity preserved** (20 poison cases).
  - XD2 module sweeps: v48_families_k (Track AK bound) **CLEAN zero poison-pass** (896 cases, gaps=0); v49_families_m (Track AO bound) **CLEAN** (896); v471_families J-series (Track AJ bound) **CLEAN** (896).
- Gap-guard/backfill vectors: exercised LIVE this cycle by the holiday event — AF5 COVERAGE guard flagged stale FX/metals stores (threshold 6h) and SKIPPED a malformed d1 context line verbatim ("header/malformed line skipped") — fail-visible, no poisoned bars admitted (SA3 + executor log evidence).
- Honesty: this sweep's module set is prereg-fixed (K/M/J families); **Track GC primitive NOT in this sweep** (disclosed; GC guard discipline = spec/module sha16 fail-closed asserts + parity verification at bind).
- Carried: lookahead/alignment audits (v53.2 BD1: AA1 window 0 off-grid, 28 pre-existing disclosed) unchanged.

## SC2 CHAOS (R176) — kill-drills fresh PASS (counters intact, binds survive, no new OOM)

| drill | action | result |
|---|---|---|
| collector child | kill -9 pid 71574 | **revived pid 71837 within 10s** (while-loop parent); collection resumed |
| executor cycle child | kill -9 pid 27367 (v14_executor --once) | service loop reran cycle; executor log progressed 10:27:14Z; next full composition line `379 scenarios` confirmed |
| pusher child | kill -9 pid 71791 | **revived pid 28006 within 12s**; push-gate stayed FRESH (commits continued) |

- Counters integrity before/after drills: fwd 23 / res 131 / demo 0 / hist 8,125,655 / never_summed True — **identical, monotonic-intact, zero drift**.
- Binds survive: post-drill cycles show **379 scenarios (GC 1 present)**.
- No orphans introduced (loop parents own children; duplicate-collector state pre-existing, disclosed in v54); no NEW OOM: cgroup memory.events oom_kill=60 is CUMULATIVE since cgroup start (historical heavy-compute disclosures carried); drills evidenced no new OOM (counters stable + processes revived + cadence resumed).
- MT5 terminal: supervised RUNNING throughout (DATA-ONLY).

## Verdict

- Red-team: **PASS** (guards reject poison; gap-guard live-validated).
- Chaos: **PASS** (3 drills; restart+no-orphan+counters intact+binds survive).
- rc=7 LOCKED; counters monotonic; no scheduled tasks; no fabrication.

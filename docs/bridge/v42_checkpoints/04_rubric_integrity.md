# 04 — PA8 RUBRIC + INTEGRITY (repo-side close evidence)

## Integrity (all re-run on this cycle's tree)

- Canonical pytest: **488 passed / 0 failed** (237s; tests/ scoped with the two
  STANDALONE v39.1 scripts excluded per 3H adjudication — module-level
  sys.exit, run standalone).
- Production check v2: **31/31 PASS** (device-gated pending: 1).
- Production check v313l: **21/21 PASS** (device-gated pending:
  shadow:rc7-locked — honest).
- Monotonicity / constant: counters 8,125,655 EXACT, fwd_demo=0,
  never_summed=true, forward_start 2026-12-12T16:53:54Z (carried, untouched).
- Secret scan: re-run at audit time (see 99 + ledger seq).
- Merge integrity: UNRUNNABLE_DEVICE_DARK (fetch source is the device;
  unchanged disposition from 3H cycle).

## Rubric — honest recompute (R89)

Canonical v321_rubric_2w: **77.0 UNCHANGED**.

R89 discipline applied verbatim: infra credit is granted ONLY after
probe+reseed+accrual are VERIFIED. This cycle has: probe = auth-rejected
(PENDING_OWNER), reseed = NOT RUN (device blocked), accrual = NONE (no live
cycle). Therefore ZERO device components credited. The sandbox arm and the
repo-side integrity runs earn no rubric credit either (unchanged discipline).
Single blocker remains OWNER ROTATE (+6.0 => 83.0); ladder carried:
+ device soak/accrual => 86.0 IN BAND (85-90); + REAL-DEMO shadow sustained
=> 90.95; ceiling 94.95.

## Dashboard + playbook

- Dashboard rebuilt (canonical v45_dashboard_build -> docs/bridge/dashboard_v2/).
- Playbook v15 -> v16 (section 11 addendum — 3P cycle-1: takeover pending
  owner credential delivery; everything else carried).

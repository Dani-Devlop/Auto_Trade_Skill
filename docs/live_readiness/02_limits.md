# 02 — Trading limits (BUILD-ONLY)

## Hard limits (mirrored in code)

| Limit | Value | Enforced by | Constant |
| --- | --- | --- | --- |
| Risk per trade | 0.25% of equity (demo/shadow) | shadow engine sizing | RISK_FRAC (v45_shadow_engine.py) |
| Forward evidence rung | 0.10% (pre-registered) | executor equity walk | prereg_v14 track_a rung_frac |
| Max concurrent symbols | 3 | shadow engine + executor | MAX_CONCURRENT_SYMBOLS / LIMITS |
| Max entries per UTC day | 7 | shadow engine + executor | MAX_ENTRIES_PER_DAY / LIMITS |
| Consecutive-loss pause | 3 losses -> 240 min cooldown (shadow), executor pause-after-3 | both engines | PAUSE_AFTER_CONSEC_LOSSES |
| Kill-switch (ruin gate) | 15.0% DD from session peak | kill-switch + engine HALT | KILL_SWITCH_DD_PCT / LIMITS.kill_switch_dd_pct_at_rung |
| Max hold (shadow fills) | 480 M1 bars -> labeled close | shadow engine | MAX_HOLD_BARS |

## Weekly limit (operational, this package)

Soft weekly stop: if the trailing 7-day sum of R across the demo/shadow
namespace is <= -6R, the operator MUST stop discretionary activity and review;
the kill-switch file is the enforcement mechanism (owner or the auto triggers
write it). Rationale: 6R at 0.25% risk = 1.5% account drawdown — a third of
the ruin gate, early enough to matter, late enough to avoid noise-triggering.

## Session/market limits

- No new entries during known low-liquidity windows is NOT enforced by code in
  this package (the pre-registered cells carry their own session masks from the
  engine); this package adds NO new market filters (R15/R16: entry-side
  semantics locked).

## What the limits do NOT touch

- Counted forward evidence: the executor's pre-registered rung, gates and
  counters are UNCHANGED (R10/R16/R45). The limits above govern the
  demo/shadow execution namespace and any future owner-authorized demo/live
  execution — never the evidence accrual semantics.

## Breach behavior

Any limit breach inside the shadow engine journals a SKIP event with the
reason (DAILY_CAP, MAX_CONCURRENT, LOSS_PAUSE, HALTED) — observable in the
sandbox validation journal where all three skip reasons fired (GB1 evidence).
Kill-switch breaches journal a HALT event and exit code 4 from the engine.

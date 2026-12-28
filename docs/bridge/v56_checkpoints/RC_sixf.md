# PHASE 6C-FULL (v56.1) — MISSION RC CHECKPOINT: SIX-F ANTI-TRAP (additive, R222-gated) (cycle-1)

Generated: 2026-12-28T08:1xZ. Sandbox-side. Prereg-first (R13):
docs/preregistration/v561_rc_sixf_prereg.json (sha16 56f172633320f9dc asserted
BEFORE run). Additive-only; stricter-only; NO orders; counters untouched;
rc=7 LOCKED.

## Evaluation design
- 19 bound forward-only cells (9 RB1-requalified Track DA + 10 Track TZ);
  cell trades = frozen entry filters on rows_oos (held-out, engine OOS flag);
  defenses = post-entry-filter vetoes; metrics OFF vs ON per defense;
  pre-declared R222 rule: ENFORCED iff PASS (exp_R_ON>0 AND dd_ON<dd_OFF AND
  n>=30) on >= 2/3 of evaluated cells; else MONITOR_ONLY.

## RC0 — F1 crowding/decay
- decay-retire (roll W=50 exp<=0, no re-entry): PASS 5/17 evaluated
  (TRACKDA-008, TRACKDA-017, ZErun_2_3-V10-000116, ZHovl_wide, ZBbody_up_big)
  => fraction < 2/3 => **MONITOR_ONLY** (honest; disclosed verbatim).
- crowding proxy (burst density + eq-vs-price corr): recorded per cell
  (monitor metrics, no filter claim).

## RC1 — F2 liquidity-aware
- sweep veto (L=12 wick sweep + close-back): PASS 8/17 (all six Z-environment
  cells + 3 Z-series cells) => < 2/3 => **MONITOR_ONLY**.
- stop offset from clusters (k*ATR, capped): DESIGN + STATIC PINS ONLY —
  **OFF** until a full re-replay pnl proof (no pnl claim without re-replay;
  disclosed).

## RC2 — F3 spoof/passive/thin
- spoof proxy + thin floor: **NOT_EVALUABLE_NO_VOLUME on all 19 cells** —
  the historical store carries zero-filled volume (R45 metals + FX volume
  absent) => fail-open by data availability, disclosed per cell. Stays
  MONITOR_ONLY; re-runs automatically when real volume data lands.

## RC3 — F4 regime-shift veto + stress
- v541 regime_shift_veto (slope_win=30, thresh=2.0): FAIL 17/17 (ON did not
  reduce DD on these low-DD cells without hurting n) => **MONITOR_ONLY**
  (honest zero; stays OFF for enforcement). Kill-switch/daily-loss remain
  armed executor-side (carried R211); device chaos drills PENDING_DEVICE.

## RC4 — F5 adversarial
- market-attack chaos generators (flash/sweep/spoof/stale) implemented +
  signature-pinned synthetically (tests/test_v561_sixf.py); device-side
  kill-drills + no-orphan checks PENDING_DEVICE.

## RC5 — F6 divergence alert
- live-vs-shadow expectancy/slippage divergence detector (consecutive-window,
  escalating de-risk signal) implemented + pinned; MONITOR_ONLY (alert layer;
  never blocks alone).

## RC6 — VALIDATION LEDGER (R222 honest zero this cycle)
- data/battery/v561_rc6_defense_ledger.json: ALL five candidate vetoes =>
  MONITOR_ONLY (pass fractions: F1 0.294, F2 0.471, F3 spoof/thin n/a,
  F4 0.0). NO defense ENFORCED without proof — no inflation, no bar lowering.
- Layer invariants machine-checked: places_no_orders / stricter_only /
  r222_gated_enforcement / rc7_compatible = True.
- Pins tests/test_v561_sixf.py: 19/19 PASS (incl. enforcement-ledger honest-
  zero pin + negative controls).

## Files
scripts/v561_sixf.py | scripts/v561_rc_validate.py |
data/battery/v561_rc_validate.json | data/battery/v561_rc6_defense_ledger.json |
docs/preregistration/v561_rc_sixf_prereg.json | tests/test_v561_sixf.py

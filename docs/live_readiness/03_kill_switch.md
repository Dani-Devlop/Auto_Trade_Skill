# 03 — Kill switch design (BUILD-ONLY)

## Principle

The kill switch is a FILE, not a daemon. `data/forward/kill_switch_state.json`
with `"active": true` halts the next executor cycle BEFORE any trade
computation (executor v45.1 patch, verbatim log line "cycle halted BEFORE
trade computation"). Because the executor is recompute-only, halting cycles
cannot corrupt counters; resuming is always safe.

## Triggers

| Trigger | Source | Constant |
| --- | --- | --- |
| MANUAL | owner creates `<state>/KILL` (one line: reason) — works even if every daemon is dead | none |
| SHADOW_DD | shadow track record max_dd_pct >= 15.0 | SHADOW_DD_TRIGGER |
| FWD_DD | any counted DD-track cell at n>=30 with max_dd_pct (rung) > 15.0 — mirrors the v39.1 P1 DD-breach=reject declaration | FWD_DD_TRIGGER, FWD_DD_MIN_N=30 |

R50 boundary: the FWD_DD trigger fires ONLY on the live cross (a cell actually
reaching n>=30 with DD>15%). It never pre-applies a verdict; the A-track
auto-REJECT remains owned by the pre-staged v44 gate-actions engine (R50),
which writes the retirement switch — the kill-switch trigger here is the
execution-halting backstop for ANY counted track.

## Evaluation loop

`scripts/v45_kill_switch.py --run` is wired as a 5-min supervised child
(pipeline_loop.sh, GB2 wiring). On fire: writes the state file, sends a
scrubbed Telegram alert (non-blocking), exit 1. Idempotent: an already-active
state exits 2 without rewriting.

## Clearing

Owner words only: `--clear --reason "<owner words>"` (or delete the state file
via VNC console). The clear action records the owner words VERBATIM in the
state note and Telegram. The KILL manual file must be deleted separately.

## What it does NOT do

- Does not flatten open simulated positions (the shadow engine walks them to
  their labeled exits; the executor recomputes without new entries).
- Does not enable/disable anything else (R53 BUILD-ONLY: enabling demo/live
  execution requires owner words beyond this component).
- No order path exists in the script (rc=7 guards; test-scanned).

## Fire drill (device, post-GB8)

1. `echo "drill" > /root/forward_state/KILL`
2. Next kill-switch cycle (5 min) -> state active + TG alert.
3. Next executor cycle -> verbatim halt line in executor log, no new cells row.
4. Owner: delete KILL file, `--clear --reason "drill complete"`.
5. Next executor cycle -> normal. Record drill UTCs in the daily report.

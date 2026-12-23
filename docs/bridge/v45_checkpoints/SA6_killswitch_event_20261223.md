# KILL-SWITCH EVENT 2026-12-23 — FWD_DD auto-fires + RA3 runbook gap (verbatim)

Discovered during the SA3 window (2026-12-23 09:43–09:55Z). READ-ONLY response:
NO clear, NO retirements write by the agent (R95/R99: kill-switch decision and
clear are owner words). Executor remains halted pre-compute until owner speaks.

## Verbatim trigger lines (kill_switch.log, device)

```
TRIGGER FIRED: FWD_DD: V10-022762 n=44 dd_at_rung 72.3800 > 15.0 (v39.1 P1 DD-breach=reject, R50 live cross)
TRIGGER FIRED: FWD_DD: V10-019296 n=51 dd_at_rung 48.2900 > 15.0 (v39.1 P1 DD-breach=reject, R50 live cross)
TRIGGER FIRED: FWD_DD: TRACKK-001-ML-SHORT-XAUUSD n=68 dd_at_rung 16.8700 > 15.0 (v39.1 P1 DD-breach=reject, R50 live cross)
```

Total `TRIGGER FIRED` lines in log: 85. `TG alert FAILED` lines: 3 (rate-limit
from re-fire spam; owner received the majority).

## K cell last ledger row (cells_v14.jsonl, verbatim)

```json
{"scenario": "TRACKK-001-ML-SHORT-XAUUSD", "symbol": "XAUUSD", "tf": "m15",
 "family_id": "pullback_ma__p1__be1r_t__short", "forward_bars": 672, "n": 68,
 "win_rate": 0.6912, "profit_factor": 5.2739, "expectancy_R": 1.5608,
 "max_dd_pct": 16.87, "trades_file": "TRACKK-001-ML-SHORT-XAUUSD.npz",
 "trades_forward": 68}
```

## State machine facts (v45_kill_switch.py, committed+tested)

- The 5-min child NEVER auto-clears: no-trigger + active state → rc=2
  "owner clears with --clear". `--clear` records the owner reason verbatim + TG.
- FWD_DD evaluates last rows per scenario from cells_v14.jsonl over
  DD_TRACKS=(track_a,track_e,track_f,track_k,track_h34), n>=30, dd>15,
  EXCLUDING cells named in any list-valued key of retirements.json.
- `retirements.json` is ABSENT device-side (checked /root/forward_state and
  /root/ats/data/forward) → the two RA3-era frozen cells re-fire on EVERY
  evaluation.

## RUNBOOK GAP disclosed (RA3 follow-up)

RA3 (2026-12-22, owner word "KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach
rejections verbatim; KEEP BAR)") cleared the switch and froze the two V10
DD-breach cells in composition/docs — but the verbatim rejections were never
persisted as a device-side `retirements.json`. Consequences, all verbatim:

1. Executor halt bursts: 345 `KILL-SWITCH ACTIVE` executor messages since
   **2026-12-22T19:15:31Z** (state utc 19:15:08Z), re-activating after every
   clear; latest burst since 2026-12-23T09:43:38Z.
2. TG re-alert spam every 5-min evaluation + 3 failed sends (rate limit).
3. Halts block TRADE COMPUTATION/EXECUTION only — signal enqueue continues
   (H34 inbox rows 05:44/06:59/07:14Z today), counters regen continues
   idempotently (counters.json generated_utc 2026-12-23T07:42:02Z, EXACT
   8,125,655 / fwd_demo=0 / never_summed), collector/shadow unaffected.
4. The frozen V10 cells' dd GREW after freeze (V10-019296 34.22 → 48.29 at
   n=51) because freeze = composition removal, not ledger exclusion.

## NEW breach (pre-declared rule, first live cross)

TRACKK-001-ML-SHORT-XAUUSD (track_k) crossed n>=30 (n=68) with live
dd_at_rung 16.87% > 15.0 — the v39.1 P1 "DD-breach=reject" rule fired via the
committed, tested kill_switch engine. Per R95/R99 the agent does NOT apply the
retirement or clear the switch without owner words.

## Proposed runbook (AWAITS OWNER WORDS — not executed)

Owner word shape (same as 3R): "KILL-SWITCH CLEAR PER RUNBOOK". Exact steps
the agent will execute on that word:

1. Write `/root/forward_state/data/forward/retirements.json`:
   `{"frozen_dd_breach": ["V10-019296", "V10-022762"],
     "track_k": ["TRACKK-001-ML-SHORT-XAUUSD"]}` (three DD-breach rejections
   applied verbatim; counters FROZEN, never rewritten; K cell composition
   242 → 241 at next rotate-verify).
2. `PY /root/ats/scripts/v45_kill_switch.py --clear --reason "<owner words>"`
   (records the words verbatim + TG).
3. Verify: next child evaluation = "no trigger; state clean"; executor resumes
   compute next cycle; kill-switch state active=false; TG confirmation.
4. KEEP BAR unchanged (no gate value moves).

Without owner words the executor stays halted (honest, safe default), SA4
real-quote TRADE accrual stays at zero (signal enqueue + shadow labels still
live), and SA5 close-out proceeds on the last completed post-clear cycle
artifacts (counters generated_utc 2026-12-23T07:42:02Z).

## Invariants

counters EXACT 8,125,655 / fwd_demo=0 / never_summed; pass-set=0; rc=7 LOCKED;
no orders; no scheduled tasks (R97); kill-switch state untouched by agent.

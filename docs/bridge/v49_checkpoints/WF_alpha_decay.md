# WF ALPHA-DECAY LIFECYCLE — v49.1 cycle-1 (owner word: ALPHA-DECAY)

## WF1 DECAY MONITOR (rolling expectancy/Sharpe)
- 34 active cells monitored from the committed cells ledger (cumulative-diff
  reconstruction: exact per-trade R ONLY from single-trade row transitions;
  multi-trade rows marked approx and EXCLUDED from triggers).
- ALL active cells have n<=21 (retired DD-breach cells 44-68 are FROZEN) =>
  rolling-30 inference NOT statistically valid anywhere: verdicts
  "INSUFFICIENT-FORWARD-N" verbatim; monitor ARMED (mechanical).
- Compute-site disclosure: first device attempt OOM-killed by the cgroup
  (R101 violated by the initial design — corrected to sandbox-side streaming;
  no partial state written; device untouched).

## WF2 DECAY-RETIREMENT PREREG (committed BEFORE any live cross)
- docs/preregistration/v49_wf2_decay_retirement_prereg.json: eligibility >=30
  EXACT forward trades; trigger = TWO consecutive non-overlapping 30-trade
  windows each with mean exp_R < -0.5; action = DECAY_REJECT writes ONLY
  retirements.json (counters frozen, never rewritten); LOW POWER disclosed
  (trip-wire, not an edge detector); conservative (retire-only, R10-safe).

## WF3 RETIREMENT POLICY (verbatim + applied)
- DD-breach (v39.1): first n>=30 checkpoint with DD@rung>15% -> REJECT.
- Decay (WF2): two consecutive losing windows -> DECAY_REJECT.
- Gate-fail (B6): n>=30 verdict gate failing WR>=55/PF>=1.5/DD<=15/costs incl/
  >=200 occ/>=2 sym & >=2 regimes -> gate-fail retirement.
- Applied to date (4): V10-019296 (n=51 dd48.29), V10-022762 (n=44 dd72.38),
  TRACKK-001-ML-SHORT-XAUUSD (n=68 dd16.87), Track B pool (owner word v38).
- All frozen; NO resurrection without NEW prereg + owner word (R140).

## WF4 LIFECYCLE LEDGER
- Full enqueue->bind->accrue->gate->promote/retire table per track committed in
  data/battery/v49_wf_decay_lifecycle.json (wf4_lifecycle): A/E/F/G/K/H34/L2/M/
  N/P/R accruing with binds; AJ (9 cells) + AK (29 cells) bound this campaign;
  B RETIRED; C 16 active; UNBOUND staged classes untouched (nothing counts).

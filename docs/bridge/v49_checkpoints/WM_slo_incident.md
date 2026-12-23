# WM SLO / ERROR-BUDGET / INCIDENT + CONTINUOUS IMPROVEMENT — v49.1 (owner words: SLO/INCIDENT, CONTINUOUS IMPROVEMENT, DECISION SUPPORT)

## WM1 SLOs + ERROR BUDGETS
- 6 SLOs committed with current measurements: push-gate <=10min; sustain
  uptime >=99% weekly (halt => clock pause disclosed); OOM=0 (hard);
  restart latency <=10s nominal / <=5min under load; journal + audit chain
  integrity ok=true (hard, any break = SEV1). Error budgets defined per SLO
  (breach => alert, not silent).

## WM2 INCIDENT RUNBOOK + SEVERITY MATRIX + ON-CALL
- SEV1 = invariant violation (STOP CAMPAIGN + immediate owner TG); SEV2 =
  pipeline/push-gate down >30min or reconcile mismatch; SEV3 = degraded-but-
  recovering. On-call = owner (single-operator infra disclosed). Runbook:
  preserve state -> verbatim evidence -> stop BY PID FILE -> restore from
  git/mirror -> WK5 verify checklist -> postmortem entry + commit.

## WM3 ANOMALY DETECTION (live metrics)
- 5 detectors with thresholds: fill-rate drift (2-day <50% median), slippage
  outliers (>3x p90), DD spikes (>10% shadow / 15% cell gate), decay (WF2
  trip-wire), signal-rate collapse (<5/day x3d). Status: DD/decay ACTIVE
  (kill-switch/autofire/gate path); others = logic committed, integration at
  next alerts cycle (disclosed, not silently claimed live).

## WM4 HYPOTHESIS BACKLOG
- 7 queued items (AO/AP/AQ binds on owner word; series-backed WC for older
  tracks; swap collection; fat-finger impl at rung2; non-root user; A-REJECT
  watch) + prioritization (owner words > gate integrity > defense-closure >
  hygiene) + dead-family policy (R140).

## WM5 CONTINUOUS-IMPROVEMENT LOOP
- Weekly loop anchored to phase cadence: gates/decay/costs/defense review ->
  backlog update -> next prereg. Next-cycle candidates listed (A-REJECT fire
  ~2026-12-28; sustain-100 completion; H34/K-002 first n>=30 ~13.8d).

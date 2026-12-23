# v47.1 UJ — OBSERVABILITY + KNOWLEDGE + DECISION (UJ1..UJ7)

## UJ1 DASHBOARD (v3.5 addendum; no scheduled tasks R97)
docs/playbook.md -> v22 (see below); dashboard index updated with a v47.1 addendum block
(sustain 24h MET + signal/skip ledger split + AJ staged + A4.2 drift + gate distances). The
dashboard remains a build-time HTML artifact regenerated per cycle (no device real-time server
needed; no cron created — R97).

## UJ2 SLO + INCIDENT RUNBOOK (committed as design, no scheduled tasks)
SLOs:
- mirror freshness (device pusher -> origin): <= 10 min (R93 push-gate; absence of the
  "v46 R107 mirror v2: N artifact(s) synced" line across > 2 cycles = alert-worthy).
- sustain uptime: executor + shadow engine RUNNING >= 99% of wall-clock in the sustain window;
  any halt pauses the clock and is logged verbatim (R108).
- OOM = 0 device oom_kill delta per cycle (R98/R116).
- journal chain: verified on EVERY shadow run (fail => TG, halt new evidence writes).
Incident runbook: (1) detect via logs/selfcheck/alerts; (2) fail-open deferrals logged (R5);
(3) kill-switch halt is BY DESIGN (flatten + block; owner notified); (4) reconcile mismatch =>
TG + read-only investigation; (5) DR: restart-only (R91) / reseed-from-mirror / NEVER Redeploy
without owner word (R92); (6) all actions logged verbatim, counters monotonic.

## UJ3 MONITORING/ALERTING (manual, R97) — existing device loops + UA4 rules (A4.1-A4.4) wired
as the anomaly layer; alert routing: TG scrubbed (R94) on anomalies, gate fires, reconcile
mismatch; NO new scheduled tasks created (selfcheck wired INTO the existing supervised pipeline,
effective next restart).

## UJ4 PLAYBOOK v22 — docs/playbook.md updated: section "v47.1 cycle-1 findings":
F9 secret-scan legacy findings (42 credential-adjacent strings in historical evidence —
disclosed, not scrubbed, owner decision); F10 A4.2 crypto NO_FILL_DATA drift (broker symbol
absence; remediation = scope constraint, not fake fills); F11 p_ruin model-difference (iid vs
correlated; REFUSE stands on legs 2+3); F12 mining 9/1024 = below-target enqueue with full
multiplicity honesty; F13 AJ two-deploy bind (inert deploy, bind later); F14 load-guard
deferral under host load 30+ (failing open, R5).

## UJ5 KNOWLEDGE CONSOLIDATION (R119) — docs/knowledge/strategy_taxonomy.md created:
every strategy family tagged to source (book/paper/mining) + edge attribution + provenance
rows for all enqueued tracks (A/B/E/F/G/H34/K/T/T2/U2/W/V/X/AG/Y/AA/AB/AC/AD/AJ); the taxonomy
records where each family's edge CLAIM came from and its current evidential status (counted
forward n / gates / verdict), with honest zeros listed.

## UJ6 PUSH GATE (R93) — proof recorded in the FINAL audit append: origin freshness <= 10min at
final push; all cycle artifacts (checkpoints/rubric/science/mining/spec/tests/manifests) on
origin/main before the STOP.

## UJ7 DAY-30 CONTINGENCY (2027-01-11) + DECISION FORKS (do not decide beyond ruin default)
- Day-30 ladder (carried): (1) >=1 CONFIRM => first-confirm delivery + PROPOSE (owner words
  AUTONOMOUS DEMO path); (2) all honest-zero => ACCEPT_HONEST_ZERO / RETIRE F / RAISE FORWARD N /
  AUTHORIZE NEW HYPOTHESIS (owner decides); (3) ruin default: PASS SET remains 0, forward
  accrual continues, nothing promotes automatically.
- Forks refreshed with cycle-1 distances (UB4): A-017853 reject-cross ETA ~2.5-5 days (fires
  REJECT, not CONFIRM); H34/K-002 ~7-14 days; AC/AD/AG/AJ after bind.
- DECISION SUPPORT for the owner (no decision taken beyond defaults): the earliest decisive
  event is the A-017853 n>=30 REJECT cross; first CONFIRM still requires a cell to cross n>=30
  with ALL gates passing — no cell is currently on that path.

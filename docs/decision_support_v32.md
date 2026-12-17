# DECISION SUPPORT (v32.1 H12) — options for the OWNER (agent does NOT decide beyond
# the delegated ruin default; no bar lowering; no fabrication)

## Open decisions this cycle

### 1. Track F is UNDERPOWERED (flag, R22 owner fork)
- Observed: 1 trade in ~4h across 5 cells (first trade TRACKF-005-USDJPY 2026-12-17).
  Pre-reg cadence ~0.1/day → projected n200 ≈ 2000d ≫ 180d bar.
- Options:
  a) **KEEP F** (default): zero cost, tiny footprint; sequential P1 will REJECT-or-CONFIRM
     each F cell mechanically at n≥30 — patience is paid once, not forever.
  b) **RETIRE F**: free 5 scenario slots; ledger records the retire verbatim.
  c) **RAISE FORWARD N** (owner word): add m5 universe breadth for F-family re-mining.
  d) **LOW-CADENCE FORK** (owner word): reclassify F as UNDERPOWERED-RESEARCH permanently.
- Agent default if no word: KEEP (R22 says no auto-retire).

### 2. Early-fail policy (informational)
- 017853 (A, n=11): forward DD 28.25% > 15% bar in VARIANCE zone. Pre-reg retirement NOT
  met (n<30). Options: keep accruing (default, P1 will act at n≥30) / owner early-retire
  (would be an owner-level bar decision, not agent).
- 019296 (C-track): research EARLY-FAIL PF 0.4553 n=51 — C never counts; no action needed.

### 3. PBO / promotion path
- Track E set PBO 0.705 → strict bar (n≥300 + PSR + sub-periods + stress) — no E promotion
  inside the window even on full pass (price of rigor, disclosed).
- Track A/B standard bar (set PBO 0.114) unchanged.
- Track G: own PBO measured at ITS gate time (pre-registered); its forward count starts now.

### 4. Ruin-gate delegated default (R17 — the ONLY delegated decision)
- If at gate time NO rung passes (bar + ruin<1% w/ REAL tail) for a candidate: the agent
  will record ACCEPT_HONEST_ZERO (or tiny-size w/ owner ack if a rung within 2x of the bar
  exists) — pre-committed, no owner round-trip needed.
- Not triggered this cycle (0 counted cells ruin-evaluable; all n<30).

### 5. New deployments observed this cycle (for the record)
- Track G enqueue (owner-authorized via REHYDRATE H3): 47 scenarios live, bound 13:13:52Z.
- O1 hardening (owner word OPS HARDENING): boot_restore pin + selfcheck asserts.
- NOT done (would need words): REBUILD NOW (deploy/ proposal ready), Track H/I/J enqueues
  (gates FAILED — honest negatives), any demo/live unlock (PASS SET=0).

## Awaiting owner words (exactly as v32.1 lists)
CONNECT MT5 / AUTONOMOUS DEMO / CONNECT LIVE / AUTONOMOUS LIVE / PROMOTE RELAXED /
RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW /
RAISE FORWARD N / AUTHORIZE NEW HYPOTHESIS / TINY-SIZE-ACK / RETIRE F / REBUILD NOW.

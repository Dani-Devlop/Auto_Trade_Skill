# SA6 — GATES LIVE + FIRST-CONFIRM STATUS — 2026-12-23T10:08Z (live device ledger)

## Verdict

**NO new gate CONFIRM; ONE live DD-breach EVENT (track_k, already disclosed
with owner runbook proposal); A pre-staged REJECT NOT fired (n=20 < 30);
distances refreshed from the LIVE device ledger (the origin counted-state
mirror is stale-at-outage — see SA5 disclosure).**

## Gate distances (live cells ledger, verbatim rows)

| Cell (gate id) | n | dd% | dist to n>=30 | Status |
| --- | --- | --- | --- | --- |
| A-017853 (V10-017853) | 20 | 28.25 | 10 | **PRE-STAGED REJECT armed** (v39.1 P1: at n>=30 with dd>15 → auto-REJECT; gate_actions `A_reject_candidates=0` honest no-op at n=20) |
| A-017850 | 0 | — | 30 | unbound |
| A-017900 | 2 | 2.31 | 28 | accruing |
| E-024378 (V10-024378) | 0 | — | 30 | unbound (E track total counter 1 = V10-002209) |
| E V10-002209 | 1 | 2.01 | 29 | accruing |
| F-001 | 7 | 7.25 | 23 | accruing |
| F-002 | 2 | 0.48 | 28 | accruing |
| F-003 | 2 | 1.03 | 28 | accruing |
| F-005 | 2 | 0.91 | 28 | accruing |
| H34-001 (REGDIV-XAGUSD) | 8 | 5.29 | 22 | accruing; CONFIRM needs n>=30 + all five computable legs — not close |
| K-001 (ML-SHORT-XAUUSD) | **68** | **16.87** | **CROSSED** | **FWD_DD FIRED** via committed kill_switch engine (pre-declared v39.1 P1 DD-breach=reject); rejection application + clear AWAIT OWNER WORDS (R95/R99) — see `SA6_killswitch_event_20261223.md` |
| K-002 | 6 | 3.92 | 24 | accruing |
| G-001/G-002 | 6/3 | — | — | research-only (R47; excluded from gates) |
| AC/AD/V/W/X/Y/AA/AB/AG/T/T2/U2/P/R/L2/M/N/Z | 0 | — | — | UNBOUND (lesson-26) |

## Engine status (verbatim)

- gate_actions (hourly): `2026-12-23T09:50:07Z no gate crossed (honest
  no-op): A_reject_candidates=0 H34_n=8`
- autofire (hourly): roster emitted at 09:50:11Z (F/E rows verbatim in log)
- kill_switch (5-min): FWD_DD active on three cells (K-001 new + two RA3
  frozen re-fires) — executor halt; owner TG'd with runbook proposal.

## ETAs

All ETAs SUSPENDED while the executor halt persists (accrual frozen —
composition stays 242). Post-clear, at the recent active rates: A ~2–3d to
the n=30 checkpoint (DD-breach REJECT expected per pre-declared rule),
H34 ~5–6d, K-002 ~6d, F cells ~7d+.

## No un-authorized actions

No PROPOSE delivered (no CONFIRM); no REJECT applied by the agent (R50/R95);
the only gate-class event (K FWD_DD) is disclosed with an exact runbook
awaiting owner words.

## Invariants

pass-set=0; rc=7 LOCKED; no orders; no scheduled tasks (R97).

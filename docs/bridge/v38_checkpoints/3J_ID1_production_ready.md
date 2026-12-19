# 3J ID1 — PRODUCTION-READY VERIFICATION (end-to-end consolidation)

generated_utc: 2026-12-19T17:35:00Z. Every claim traced to a committed artifact; UNTESTED
device-side items labeled OWNER-PENDING (R51/R54 — no inflation).

| Component | Status | Evidence (committed) |
|---|---|---|
| Signal engine (mining->registry->executor) | VERIFIED | v10 battery engine UNCHANGED; U2 executor patch smoke-tested (57 scenarios, T2 intact, gate parity EXACT 0.0); pytest 379/0 at HEAD |
| Forward executor patch (Track U2) | STAGED / DEVICE-APPLY PENDING | commit f8dd28e; UNBOUND binds (lesson-26); counters namespace; scenario count 53->57 post-patch |
| Demo pipeline signal->risk->order(mock)->journal->halt | VERIFIED (MOCK) | v36k HB5 rehearsal PASSED rc=0 identical trace + rc=7 refusal exit-7 verified live (carried; engine UNCHANGED since) |
| Kill-switch | VERIFIED (MOCK-proven) | DD 18.9561% >= 15% FIRED -> ORDER_CLOSE flatten -> 1 entry blocked post-halt; 37-line sha256 chain verified (carried) |
| Shadow engine | VERIFIED (sandbox) / DEVICE PENDING | sandbox shadow validations 12-18 (n31, chain verified) + 12-19 (n27, chain verified, equity 3019.54 DD 0.254%); DEVICE sustained (>=24h or >=100 signals) NOT MET — zero device shadow commits |
| Portfolio | LOCKED (honest refuse stands) | v36m IB3 deep artifacts unchanged; investable=0; R53/R58 |
| Risk gauges | VERIFIED | IC4 260 pools + counted-track carry; S5 terminal 0.000x at 1% risk; VaR99 worst 1.5961R |
| Dossiers | COMPLETE 10/10 | 9/9 (A/B/E/H34/K/T/T2/F/G + index) + NEW U2 pre-activation dossier |
| Runbooks | CARRIED | RB1-RB7 + GB8 (live-readiness 8-doc locked R53); rebuild runbook = deploy/Dockerfile via Railway dashboard (owner word effective) |
| Monitoring | CARRIED + REFRESHED | selfcheck_latest + heartbeats (frozen at device touch, disclosed); dashboard v2.2 regen from committed JSONs |
| Integrity | GREEN | pytest 379/0 (2 in-cycle regressions caught+fixed, disclosed); paths 7/7; merge 16/17 (same disclosed SSH-blocked skip); secret scan clean 2,312 files; audit chain verified |
| Rubric | 76.0 BELOW BAND (honest) | v383j rubric + scorer --check; single blocker OWNER DEPLOY +6.0 -> 82.0 |

## Verdict

**PRODUCTION-READY (sandbox side) — ACTIVATION BLOCKED ONLY ON DEVICE** (owner deploy +
per-track pass-set>0 words). Nothing runs unsupervised; no REAL orders ever (R1); rc=7
LOCKED (R52); demo activation LOCKED (R49); promotion LOCKED (R25). The single blocking
dependency for the 80-85 band remains the owner Railway deploy of deploy/Dockerfile.

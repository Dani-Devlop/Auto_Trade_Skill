# v43 EA2 — ACCRUAL-MAX (checkpoint)

## Gap log (honest)

- Agent-side observation gap at cycle start: SSH unreachable (banner reset x3, bounded probe R19) — agent could NOT observe device accrual this cycle. Counted data at risk: **NONE** — device-side collectors/executor are autonomous (owner-attested relaunch 15:44:56Z), stores are append-only, and ingestion is resume-safe with idempotent recompute (any pause gap is backfilled on resume and logged verbatim in device `backfill_log.jsonl`).
- The v41.1 queued device tasks remain queued (bind-ts commit, broker-vs-yahoo reconcile, monitor reconcile) — now joined by EA0's checks (46-scenario line, T bind evidence).

## Signals/day raised: EA1 delivery (+7 T2 cells)

Honest cadence ESTIMATES for the Track T2 cells, derived from the COMMITTED v40 mining stats ÷ engine-exact OOS spans (computed read-only via `v35_ab1_walkforward.registry_rows`; artifact `scripts/v43_ea2_cadence_est.json`):

| base | OOS span | base n/day | T2 cell | filt n | est/day = filt_n/span |
|---|---|---|---|---|---|
| V10-017850 | 100.2d (2025-07-02..10-10) | 1.21 | T-002 (k4) 73 → **0.73/d**; T-003 (k12) 76 → **0.76/d** |
| V10-017853 | 182.1d (2025-07-02..12-31) | 1.03 | T-006 (k12) 99 → **0.54/d**; T-007 (k24) 114 → **0.63/d** |
| V10-005713 | 166.2d (2025-07-04..12-17) | 0.61 | T-008 (k4) 51 → **0.31/d**; T-010 (k4) 55 → **0.33/d** |
| V10-024378 | 178.6d (2025-07-03..12-28) | 1.69 | T-009 (k4) 126 → **0.71/d** |

- **Aggregate T2 ≈ 4.0 signals/day (ESTIMATE)** — the largest single accrual-max delivery of the campaign; mining cadence ≠ forward cadence (regime drift, session differences, ES/FX proxy session coverage) — disclosed as ESTIMATE, never counted as data.
- Combined with the enqueued T cells (~1.5/d est, v41.1 CA3) and H34/L2/K/M/N/P/R, the counted surface grows accordingly once T binds (pending device observation) and T2 binds (pending deploy + observation — lesson-26 two-deploy each).
- Higher-cadence variants beyond EA1: still **HONEST NONE** (v41.1 CA3 verdict stands; no new pre-reg mined this cycle — AUTHORIZE NEW HYPOTHESIS remains with the owner; quiet-gate XAG fork still declared-not-mined).

## Backfill

- Device-side: automatic on resume (collector resume-safe; gaps logged verbatim). Nothing to fabricate; no retroactive fills invented.
- Sandbox-side: the 4 new lead series were fetched fresh through the REAL collector path (context 2400 bars h1 + forward since 2026-12-12T16:53:54Z) — forward rows 110/112/112/8608, all closed+aligned (guard effective). These are FIXTURE verification data (isolated), NOT counted data.

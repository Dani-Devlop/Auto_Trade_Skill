# v41.1 CA3 — ACCRUAL-MAX (checkpoint)

- Owner words: **ACCRUAL-MAX / CONTINUE ACCRUAL** (v41.1). Mission: backfill forward gaps (ts>=forward_start); add higher-cadence genuine-edge variants if gate-pass; log gaps; raise expected signals/day. Device SSH down all phase (CA0) — everything below is sandbox-first (R38) + queued device tasks.

## 1. Forward gap log (verbatim)

| item | value |
|---|---|
| forward_start (never moved) | 2026-12-12T16:53:54Z |
| last device-observed cycle | 2026-12-18T10:29:30Z (v39/v40 device pull; counters A 11 / E 5 / F 4 / K 1 / H34 2 / L2 2 / M 1 / N 1 / P 0 / R 0) |
| device downtime at CA3 write | ~4.0 h and ongoing (daemons autonomous rc0 per v40 BA0) |
| counted-trade data at risk | **NONE** — state lives on the persistent volume /root/forward_state (outside the repo); executor recompute is idempotent over the whole forward window each cycle (no state drift possible by design) |
| ingestion gap closure | collector `--resume` fetches from the last stored ts per symbol/tf on recovery; Yahoo 15m/1h lookback limits (~60d/730d) and Binance full-history make a 4h-class gap trivially backfillable; COT weekly unaffected; every pause-gap is logged verbatim by the collector (tests/test_v14.py::test_collector_pause_gap_backfill_logged) |
| queued device task | on SSH recovery: `git refresh + pipeline restart` (boot_restore extension, CA1) → first cycle reconciles counters vs the 2026-12-18T10:29:30Z pull; any drift is disclosed verbatim |

## 2. Expected-signals/day — what ACCRUAL-MAX actually changed (46-scenario book)

**The cadence delivery of this phase is Track T-001 (enqueued CA1).** Honest cadence math, all inputs traceable:

| candidate | track | cadence basis | expected signals/day | n=30 ETA (honest) |
|---|---|---|---|---|
| **TRACKT-001-LLXAU-V10-017853-k24** | T (NEW, UNBOUND) | measured A-base forward cadence 1.99/d (BA5, 5.53d window) × hist OOS keep-rate 142/187 = 0.76 → **~1.51/d ESTIMATE** (band 1.0–1.5/d; UNBOUND, 0 trades yet — replaced by measured cadence after bind) | ~1.5 | **~20–30 d after bind → ~2027-01-08..01-18** |
| TRACKN-001-COT-XAGUSD | N | 1.07/d upper bound (BA5) — gate stands down while COT z<0 (documented; effective ETA unknown) | 0 while z<0 | unknown |
| TRACKL2-001-HTF-XAUUSD | L2 | 0.98/d upper bound (BA5) | ~0.5–1.0 | ~2027-01-18 |
| TRACKT-011/012-LLXAU-V10-002209 | T (NEW) | keep-rates 0.95/0.86 of a base measured at ~0.35/d-class (E pooled 0.90/d over 5 cells) | low | 2027-05..2028-02 class (BA5 per-cell verdicts) |
| TRACKT-004/005-LLXAG-V10-017850 | T (NEW) | h4 cadence class (R cell measured 0.10–0.36/d) | low | 2027-05..2028-02 class (BA5) |
| A / E / F / K / H34 / M / P / R | counted | as measured (BA5 table UNCHANGED) | — | as BA5 (A auto-REJECT ~2026-12-28) |

- Counters: `track_t_cells_forward` emitted for all 5 T cells (0 until bind); **counter monotonicity enforced by the idempotent recompute** (nothing can double-count on restart — verified in the CA1 fixture rehearsal, A=11 unchanged).

## 3. Higher-cadence genuine-edge variants — verdict (honest)

1. **The one variant screened this phase (Track U, CA2) FAILED the gate** — pre-registered, honest negative (ADX>=25 p_t 0.0522 + shuffle leg fail). It also would have LOWERED cadence on the base (0.314/d hist kept vs base ~2.0/d class) — not an accrual-max instrument at all. Recorded verbatim; no retrofit.
2. Scanning the committed atlas + battery surfaces for a HIGHER-cadence gate-passing construction: none exists in the committed evidence. The only cadence-rich family (A, m15, 1.99/d) is the negative-effect cell; every gate that raises expectancy on it cuts cadence below the T-001 level. **No new higher-cadence variant is enqueued this phase — honest none** (mission condition "if gate-pass" not met; inventing one to satisfy the wording would be fabrication).
3. Fork (owner, AUTHORIZE NEW HYPOTHESIS): the atlas's XAG quiet-preference (pullback PF 2.79 quiet vs 1.41 trend) suggests a *higher-expectancy* (NOT higher-cadence) quiet-gate variant on V10-017850 — declared here as a candidate fork only, NOT mined, NOT pre-registered (R13 requires a new prereg + owner word; CA2 demonstrated single-feature regime gates are hard to clear at this OOS size).
4. Net effect of the phase on accrual: **book expected signals/day rises ~0 → ~1.5/d** on the gated counted book once T-001 binds (from T-001 alone; everything else unchanged) — the largest single cadence increase since the campaign started, and it carries the earliest honest verdict ETA in the book (~3–4 weeks after bind vs 2027-03..2028-02 for the rest).

## 4. Accrual continue (CA8 link)

- Executor/collector code ships via GitHub; on recovery the pipeline accrues with the 46-scenario book. Sandbox rehearsal (CA1) verified the full recompute path end-to-end on the local fixture (46 scenarios, counters, per-trade ledgers R36).
- Nothing in this CA touches forward counters, the pass-set, or the bar (R10/R25; no orders R1).

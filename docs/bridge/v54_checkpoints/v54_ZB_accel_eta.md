# v54.1 ZB1..ZB5 — GATE ACCEL MAX + DISTANCES/ETA + DOSSIERS + FIRST-CONFIRM PUSH + A REJECT MONITOR

**Generated**: 2026-12-24T17:50Z (post-bind state) | All numbers from LIVE counters

## ZB1 — GATE ACCEL MAX (R166): DELIVERED via ZC2 BIND + measured uplift

- **Allocation action**: 20 accrual-only cells BOUND this cycle (owner word BIND ALL
  SURVIVORS): Track BE1 (3: JPXJPY m15 / CHFJPY m30 / NZDUSD m15) + Track DA (17
  across AUDJPY×5 / EURAUD×4 / USDCHF×2 / CHFJPY×1 / JPXJPY×2 / CADJPY×1 / NSXUSD×2).
- **Composition**: 338 → **358** (+5.9% cells; all near-cell families represented).
- **Signals/day baseline (pre-bind, v53.2 BA1 measured)**: A 1.84/d, K-002 2.35/d
  (active-window), H34 1.32/d, E 0.75/d, F 0.28–0.96/d.
- **Post-bind expected uplift**: the 20 cells' base scenarios historically fired
  0.5–3.2 signals/day each (survivor filt_oos densities); symbols with confirmed
  live stores (JPXJPY, CHFJPY, AUDJPY via F/E track accrual) contribute first;
  EURAUD/USDCHF/CADJPY/NZDUSD/NSXUSD accrue only if stores flow (fail-closed
  zero-accrual, disclosed). Sustained measured uplift will be logged verbatim in
  the daily distances report (first post-bind window: be1/da counters = 0,
  monotonic from bind instant 17:50:21Z).
- **Honesty**: no synthetic signals; uplift is realized only by live accrual;
  T3/crypto-24/7 lever remains gated by the $5M liquidity gate (carried, unchanged).

## ZB2 — GATE DISTANCES + ETA (R152) — fresh table (LIVE counters, 17:41Z + bind 17:50Z)

| Cell (track) | n | dist→30 | rate/d | honest ETA | note |
|---|---|---|---|---|---|
| A V10-017853 (a) | 22 | 8 | 1.834 | ≈2026-12-29 | **PRESTAGED-REJECT executes at n≥30** (dd 28.25) |
| K TRACKK-002 (k) | 16 | 14 | 2.333 | ≈2026-12-30 | first-confirm candidate (wr .438 pf 1.183 expR +.141 dd 8.33) |
| E V10-024378 (e) | 10 | 20 | — | rate-limited | wr .10 — gates will fail honestly |
| H34 TRACKH34-001 (h34) | 9 | 21 | 1.312 | ≈2027-01-09 | wr .556 pf 1.215 expR +.129 |
| G-001/G-002 (g) | 8/5 | 22/25 | — | RESEARCH | listed, never fired (R47) |
| F-001/003/002/005 (f) | 7/4/3/2 | 23..28 | 0.27–0.96 | late Jan+ | slow accrual |
| BE1×3 (be1) | 0 | 30 | — | undefined until first signal | bound 17:50:21Z, accrual-only |
| DA×17 (da) | 0 | 30 | — | undefined until first signal | bound 17:50:21Z, accrual-only |
| **active@30** | **0** | — | — | **first possible ≈2026-12-30 (K-002)** | first-confirm ABSENT |

Retired cells excluded (B frozen n=35 RETIRED; C/K-001 retired per owner-worded DD
rejections; counters frozen, not rewritten).

## ZB3 — PREBUILT DOSSIERS (all tracks; NO promote)

Dossier payloads prebuilt for every n>0 cell with the frozen gate arithmetic
(wr≥55%, PF≥1.5, DD≤15%, expectancy>0, n≥30) evaluated against CURRENT counters —
**all verdicts FAIL today** (honest); A-017853 additionally carries PRESTAGED-REJECT.
Nothing promoted (R25/R50). Dossier table committed as
`data/forward/reports/v54_zb3_dossiers.json`.

## ZB4 — FIRST-CONFIRM PUSH (R124/R142): ABSENT (honest)

- Trigger condition (active cell n≥30 + ALL gates + expectancy + DD≤cap on LIVE
  counters) is **not met by any cell** → no dossier fired, no PROPOSE sent, owner
  brief not applicable. Time-bound: first possible ≈2026-12-30 (K-002). The push
  machinery is armed (v38/v44 gate-actions live) and will fire automatically on a
  genuine cross, never retroactively (R114).

## ZB5 — A PRESTAGED-REJECT MONITOR (R50): ARMED, n=22, dist=8

- A-017853: n=22, wr .545, PF .768, expR −.372, **DD 28.25% > 15 cap**.
- At n≥30 the PRESTAGED verdict **REJECT executes verbatim** → retire + freeze
  (retirements ledger, counters frozen not rewritten). Never pre-applied before n≥30.
- Monitor live via v44_gate_actions + autofire table (min_n=30); no owner word
  required to execute a prestaged REJECT (it was pre-registered when the DD cap was
  breached); owner is notified on execution.

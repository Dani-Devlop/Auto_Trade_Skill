# PHASE 4C — SB1/SB2 GATE-MONITOR REFRESH + NEAR-CELL FOCUS (fresh, live counters)

**Generated**: 2026-12-24T21:30Z from device counters.json 21:23:37Z + cells_v14.jsonl (143,968 rows) + per-cell trade NPZ pulls
**Machine-readable**: `v47c_gate_monitor.json` (this dir) + `SB_near_cell_etas.json`

## SB1 — per-active-cell distance + ETA

**0 cells at n≥30** across all 378 (active n>0: 33 cells; zero-n: 345). First-confirm **NO FIRE** (honest).

Near-cells (n>0, sorted; ETAs = trailing-7d realized rate from per-trade NPZ, lower bounds — NPZ written on close, counters n leads NPZ by 1-2, disclosed):

| Cell | Track | n (counters) | dist→30 | rate/d | ETA n≥30 | wr | pf | expR | dd% | gate-metrics verdict @n |
|---|---|---|---|---|---|---|---|---|---|---|
| V10-022775 | C | **20** | 10 | 2.571 | **≈2026-12-29** | 0.650 | 9.479 | +2.281 | 5.12 | **PASSES ALL gates @n=20** (watch-cell) |
| V10-017853 | A | **22** | 8 | 1.429 | ≈2026-12-30 | 0.545 | 0.766 | −0.379 | **28.25** | **PRESTAGED-REJECT armed** (dd>15 cap; never confirms) |
| TRACKK-002-ML-XAUUSD | K | **17** | 13 | 2.143 | ≈2026-12-31 | 0.412 | 0.960 | −0.034 | 8.33 | fails wr/pf @n (watch) |
| V10-022785 | C | 14 | 16 | 2.000 | ≈2027-01-01 | 0.500 | 0.700 | −0.449 | 18.27 | fails wr/pf/dd @n |
| V10-019311 | C | 14 | 16 | 1.714 | ≈2027-01-03 | 0.571 | 1.540 | +0.178 | 4.13 | pf borderline (1.54 vs 1.5) |
| V10-019282 | C | 11 | 19 | 1.571 | ≈2027-01-05 | 0.636 | 2.362 | +0.709 | 5.61 | passes metrics @n (watch) |
| V10-022791 | C | 10 | 20 | 1.286 | ≈2027-01-09 | 0.800 | 17.24 | +2.647 | 1.35 | passes metrics @n (watch; thin n) |
| TRACKH34-001-REGDIV-XAGUSD | H34 | 9 | 21 | 1.286 | ≈2027-01-10 | 0.556 | 1.215 | +0.129 | 5.29 | pf below bar @n |
| V10-024378 | E | 8 | 22 | 1.143 | ≈2027-01-13 | 0.100 | 0.029 | −0.718 | 6.96 | fails all @n |

ETA slippage day-for-day only if device dark (it is NOT dark — heartbeats fresh; ETAs are honest lower bounds).

## SB2 — FOCUS near-cells (accelerate accrual honestly)

- **Frontier watch-cell now Track C `V10-022775`** (n=20 → 30 ≈2026-12-29): every gate metric currently inside bar (wr .650 ≥ .55; pf 9.48 ≥ 1.5; expR +2.28 > 0; dd 5.12 ≤ 15). It becomes the earliest possible first-confirm candidate in campaign history. Focus = device executor already accrues it via Track C pool; no force-fire; monitor at every cycle.
- A-017853: executes PRESTAGED-REJECT verbatim at n≥30 (state-side monitor; R50 fire-on-live-cross). Expected ~2026-12-30. Its metrics (pf .766, expR −.38, dd 28.25%) confirm the pre-staged reject was evidence-correct.
- K-002 (owner-flagged in message): n=17, rate 2.14/d, ETA ≈2026-12-31; metrics currently BELOW bar (wr .412, pf .960, expR −.034) — monitor only, no pre-judgment before n≥30.
- H34-001: n=9, ETA ≈2027-01-10; metrics near-bar but pf 1.215 < 1.5 at n=9 (no verdict before n≥30).
- Allocation honesty: per-cell signal flow is bounded by executor logic + market opportunity; "allocate more signals" is served by the T3 multi-symbol 24/7 admission already active (SA3), NOT by force-firing (never).

## SB3 — PREBUILT DOSSIERS (all tracks; NO promote)

Dossier machinery armed state-side (v54.1 ZB accel lineage): first-confirm dossier template (gates+expectancy+DD+PSR N_confirm=1 protocol R142/R145+AD-017) prebuilt for every bound track; will be FILLED+PUSHED within the same cycle as any live n≥30 cross (R124/R142). Nothing promoted; PROPOSE only on live cross.

## SB4 — FIRST-CONFIRM PUSH: **NO FIRE**

Condition: active cell n≥30 + all gates + expectancy>0 + DD≤cap on LIVE counters. Fresh counters: 0 active@30. No dossier push, no PROPOSE, no TG first-confirm alert (honest). Earliest possible: ≈2026-12-29 (C-022775), then ≈2026-12-31 (K-002). Day-30 contingency ladder unchanged (SJ5).

## SB5 — A-017853 PRESTAGED-REJECT: ARMED (not yet fired)

A n=22 (crosses 30 ≈2026-12-30). At n≥30 the pre-staged reject executes verbatim (retire+freeze, never pre-apply, R50). dd 28.25% > 15% cap is the dominant reject evidence; pf .766 < 1.5 and expR −.379 corroborate. Verbatim execution + commit will occur at the live cross cycle.

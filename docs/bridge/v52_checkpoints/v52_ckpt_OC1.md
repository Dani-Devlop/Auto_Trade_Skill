# PHASE 5A (v52) OC1 — GATE MONITOR (holiday-aware) + F-001 WATCH

## Source of truth: hourly autofire child (v38_ad8_autofire) — verified fresh
`n_cells_counted=363 | at/above n=30: 0 | confirm-candidates: none` (verbatim,
2026-12-26T09:51:29Z). 31 cells n>0.

## v52 digest (reports/v52_gate_monitor.json, read-only)
Top active cells (n / dd% / eta_days-to-30 / holiday note):
| track | cell | n | dd | eta | note |
|---|---|---|---|---|---|
| track_a | V10-017853 | 22 | 28.25 | 5.0 | PRESTAGED-REJECT armed (R50); ETA +1.47d FX-closed slip |
| track_k | TRACKK-002-ML-XAUUSD | 17 | 8.33 | 6.6 | eta +1.47d slip |
| track_f | TRACKF-001-EWMAC-EURJPY | 15 | 14.86 | 9.0 | **DD WATCH 14.86 vs bar 15.0 (margin 0.14)** |
| track_as | TRACKAS-015 | 13 | 7.04 | — | rate below 30-gate horizon |
| track_e | V10-024378 | 10 | 6.96 | — | |
| track_h34 | TRACKH34-001-REGDIV-XAGUSD | 9 | 5.29 | 20.0 | H34 CONFIRM pre-staged |
| track_as | TRACKAS-003 | 8 | 8.28 | — | |
| track_cs | TRACKCS-006/007/008 | 8/8/6 | ~6.5 | — | |

Holiday adjustment: FX-cell ETAs slip **+1.47 days** (reopen 2026-12-27T22:00Z
= Mon 01:30 Tehran). Crypto cells: no closure adjustment.

## F-001 watch (explicit, OF5 decay-retirement pre-registered)
TRACKF-001 dd 14.86 vs hard bar 15.00 — margin 0.14. Retirement is
PRE-REGISTERED: dd>=15% at any checkpoint → retirement switch, verbatim log,
no owner word required (declared in the bar, R50-family semantics). Monitor
runs hourly via supervisor child `v52_gatemon` (new) layered on autofire.

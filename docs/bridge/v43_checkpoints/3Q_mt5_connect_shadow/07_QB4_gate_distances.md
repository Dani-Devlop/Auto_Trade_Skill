# 3Q cycle-1 checkpoint 07 — QB4 GATE DISTANCES DAILY (2026-12-22T20:29Z, device-side run)

`v313l_gate_monitor.py --resume 2026-12-22` EXECUTED ON DEVICE (live state); report mirrored: `data/forward/reports/v313l_gate_distances.json` (device pusher). Verbatim output:

```
3L IC4 GATE DISTANCES (device dark 105.8h; last data 2026-12-18T10:42:25Z)
  V10-017850 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-017853 n=11 dist=19 rate=1.92/d eta≈2026-12-31 [PRESTAGED-REJECT armed]
  V10-017900 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-002209 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-005713 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-016567 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-023912 n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  V10-024378 n=5 dist=25 rate=0.87/d eta≈2027-01-19
  TRACKF-001-EWMAC-EURJPY n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  TRACKF-002-PEF-AUDJPY n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  TRACKF-003-PEF-CHFJPY n=2 dist=28 rate=1.91/d eta≈2027-01-05
  TRACKF-004-PEF-GBPCHF n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
  TRACKF-005-PEF-USDJPY n=2 dist=28 rate=1.91/d eta≈2027-01-05
  TRACKH34-001-REGDIV-XAGUSD n=2 dist=28 rate=3.32/d eta≈2026-12-30
  TRACKK-001-ML-SHORT-XAUUSD n=1 dist=29 rate=1.66/d eta≈2027-01-08
  TRACKK-002-ML-XAUUSD n=0 dist=30 rate=0.00/d eta≈n/a(rate0)
R50: fire-on-live-cross only; no verdicts pre-applied; no orders
```

## Honest reading (QB1 + QB4)

- **NO GATE FIRE** today: 0 cells at n≥30, no CONFIRM ⇒ no dossier delivery (QB2 idle), no PROPOSE.
- **A-017853 n=11, dist=19, PRESTAGED-REJECT armed** — if it crosses with the pre-staged reject verdict, QB3 executes verbatim (remove A3, freeze counters) and is reported immediately.
- **ETA honesty**: distances are FROZEN, not slipping — the executor is halted by the pre-registered kill-switch (QA1 pending), so accrual rate is effectively 0 until the owner's word. The printed ETAs (2026-12-30 … 2027-01-19) assume the historical accrual rate RESUMES on the resume date; they are conditional projections, not promises. All other cells: n=0, rate 0 — their windows never opened (no qualifying cycle yet under their bind rules, R88).
- Closest to fire: H34-001 (dist 28, fastest historical rate 3.32/d), F-003/F-005 (dist 28), A-017853 (dist 19 but PRESTAGED-REJECT armed — a "fire" here is a retirement, not a promotion).
- gate_actions device log agrees: `no gate crossed (honest no-op): A_reject_candidates=0 H34_n=0`.

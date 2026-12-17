# v32.1 — MISSION H: H1 7-FAMILY MONITOR + H2 RUIN VERDICT TABLE (cycle-1)

Artifact: `data/forward/reports/v32_h1_h2_monitor.json` (script `scripts/v32_h1_h2_monitor.py`).
Inputs: fetched state (tar sha 3a624a05...), counters generated 2026-12-17T12:50:48Z (NOW pinned
to that ts for reproducibility). C never counts. n<30 = VARIANCE; n>=30 & (PF<1 or WR<50) = EARLY-FAIL.

## H1 — per-track accrual (verbatim from artifact)

| Track | cells | n_total | age_d | n/day agg | proj days to n200 agg | counts |
| --- | --- | --- | --- | --- | --- | --- |
| A | 3 | 11 | 4.831 | 2.277 | 83.0 | YES |
| B | 14 | 19 | 4.831 | 3.933 | 46.0 | YES |
| E | 5 | 5 | 0.640 | 7.812 | 25.0 | YES |
| F | 5 | 0 | 0.138 | 0.000 | null | YES |
| C | 18 | 104 | 4.831 | 21.528 | 4.5 | **NO (research)** |

Per-cell highlights (n/day, proj n200):
- A: 017853 (XAUUSD m15) n=11, 2.28/day, proj 83d; 017850/017900 n=0.
- B leaders: 022208 n=8 (1.66/day, 116d), 022206 n=6 (1.24/day, 157d), 022223 n=3; 8 cells n=0.
- E: 024378 (XAGUSD m30) n=5, 7.81/day, proj 25d — fastest counted cell; 4 E cells n=0.
- F: 0 trades in 0.138d; bars accrue (1035/cell). **UNDERPOWERED-RESEARCH flag**: observed 0;
  pre-reg cadence ~0.1/day => n200 ~2000d >> 180d; owner fork (R22: no auto-retire).
- Gate counts: counted EARLY-FAIL: none (019296 flag is C-track informational); VARIANCE: all
  counted cells (n<30). No verdicts issued — correct per gate.

Gaps: backfill_log counted 771 gap lines today (collector auto-backfill active; gaps stay visible
until filled per never-fabricate design; verified 0 empty context stores).

## H2 — ruin verdict table (REAL tail; rungs 0.25/0.5/0.75/1.0%; DD bar 15%)

- **Evaluable counted cells: 0** — every counted cell n<30 and executor saves per-trade npz only
  at n>=30/cell (disclosed semantics). Verdict per counted candidate: NOT-EVALUABLE-VARIANCE.
- Continuation is the default. ACCEPT_HONEST_ZERO is a gate-evaluation-time decision (R17),
  NOT applicable yet. No exit change (R15); tail handled by sizing only (C4).
- REAL-tail machinery live-tested on the ONLY existing forward npz (V10-019296, C-track, n=51,
  NEVER COUNTS, informational MC 20k paths seed 20260917):
  - rung 0.25%: DDmax 31.52%, P(DD>=15%)=54.00%, P(DD>=50%)=0.00%, repo-ruin(bal<=0)=0%
  - rung 0.50%: DDmax 53.72%, P(DD>=15%)=95.41%, P(DD>=50%)=0.14%
  - rung 0.75%: DDmax 69.91%, P(DD>=15%)=99.38%, P(DD>=50%)=16.14%
  - rung 1.00%: DDmax 80.18%, P(DD>=15%)=99.89%, P(DD>=50%)=51.19%
  - measured worst -7.66R, p5 -6.32R — **p5 matches the v28.1 D1 battery family tail (-6.32R)
    exactly** (cross-validation of R-column semantics).
  - repo ruin definition (bal<=0) is structurally unreachable in the multiplicative equity model
    (finite R) — disclosed verbatim; the operative gate metric is P(DD breaches) per rung.
- Battery REAL-tail reference (historical, labeled): pullback_ma__p1__be1r_t__long p5 -6.32R,
  worst -16.60R (v28.1 D1/C4: single worst trade at 0.10% rung = 1.66% equity — intentional halt).
- Flags (3, verbatim in artifact): 017853 forward DD 28.25% > 15% (VARIANCE zone, no auto-retire
  R15, consistent v28.1 D6); 019296 research EARLY-FAIL (C never counts); TRACKF-* UNDERPOWERED.

PASS SET=0. No orders. Historical 8,125,655 never summed. MC informational, never summed.

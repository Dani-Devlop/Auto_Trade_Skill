# v44 FA5 — SEQUENTIAL + AUTO-FIRE DAILY (checkpoint, 2026-12-19 cycle)

Run basis (honest): sandbox execution of the UNCHANGED autofire engine
(`v38_ad8_autofire.py`) against the LAST-KNOWN device mirror (device push
2026-12-18T10:37Z; SSH sandbox-blocked, device-side runs supersede via
pusher). Artifact refreshed: `data/forward/v38_autofire_latest.json`
(generated 2026-12-18T17:04:55Z).

## Headline

- **counted cells: 23 | at/above n=30: 0 | confirm-candidates: none**
  (honest zero; SPRT/DD/PF/ruin constants UNCHANGED, pre-registered P1).
- fires 0; G listed-but-never-fired (RESEARCH, owner word v41.1, R47);
  B retired frozen (v38 AD1); C never counts.

## Boundary distances (closest first; eta at last-known cadence, run
2026-12-18T17:04Z)

| cell | track | n/30 | eta_days | projected date | event |
| --- | --- | --- | --- | --- | --- |
| V10-017853 | track_a | 11/30 | 10.4 | ~2026-12-29 | **auto-REJECT-in-waiting** (v39.1 DD-breach pre-declaration, dd already 28.25% last-known) — FA3 pre-staged |
| TRACKH34-001-REGDIV-XAGUSD | track_h34 | 2/30 | 12.1 | ~2026-12-30 | **closest CONFIRM candidate** — FA4 pre-staged |
| TRACKF-003-PEF-CHFJPY | track_f | 2/30 | 18.4 | ~2027-01-06 | accrual |
| TRACKF-005-PEF-USDJPY | track_f | 2/30 | 18.4 | ~2027-01-06 | accrual |
| TRACKK-001-ML-SHORT-XAUUSD | track_k | 1/30 | 25.2 | ~2027-01-12 | accrual |
| V10-024378 | track_e | 5/30 | n/a (no usable rate) | — | accrual |
| A-017850 / A-017900 | track_a | 0/30 | — | — | accrual |
| E-023912/005713/016567/002209 | track_e | 0/30 | — | — | accrual |
| Track T (5) / T2 (7) | t/t2 | UNBOUND count 0 | — | — | bind-ts commit rides first observed post-patch cycle (lesson-26; device-side v44_fa0_verify surfaces it) |

## CONFIRM/REJECT flags this cycle

- CONFIRM flags: NONE (no cell at n>=30 — mechanically impossible to flag).
- REJECT flags: NONE fired (A's auto-REJECT stays below-bar, R24/R50 intact —
  the pre-staged engine was live-rehearsed to a no-op against the exact
  n=11 dd=28.25% shape).
- Closest two events are both pre-staged and engine-enforced: A auto-REJECT
  ~2026-12-29, H34 CONFIRM-or-noop ~2026-12-30.

## Daily monitoring posture

- Device-side: `v38_ad8_autofire.py` hourly child (read-only) +
  `v44_gate_actions.py` hourly child (writes ONLY on live crossing, R50).
- Agent-side: this daily shape (headline + distances + flags) from the
  freshest committed mirror; device fetch re-attaches at the first SSH
  window (post-rebuild supervised sshd path).

# v43 EA3 — SEQUENTIAL + AUTO-FIRE DAILY (checkpoint)

## Sequential / auto-fire run (last-known state; device fetch SKIPPED-with-reason)

- `v38_ad8_autofire.py` (wired into the pipeline as an hourly read-only child, v41.1 CA9) executed sandbox-side against the LAST-KNOWN device counters (repo pull, pre-T-bind snapshot; SSH down — disclosed):
  - **counted cells: 23 | at/above n=30: 0 | confirm-candidates: none** (honest zero)
  - boundary distances (n of 30, eta_days at last-known cadence):
    - A-017853 (track_a): **n=11**, dd already 28.25% — the pre-declared v39.1 auto-REJECT (DD-breach, checkpoint 03) fires mechanically at first n>=30 (~2026-12-28/29); NOT fired early (R24 intact).
    - TRACKH34-001 (XAGUSD regdiv): **n=2**, eta ~11.8d (~2026-12-30)
    - TRACKF-003/005 (CHFJPY/USDJPY PEF): n=2 each, eta ~18d
    - TRACKK-001: n=1, eta ~24.4d
    - E-cells V10-024378 n=5; A-017850/A-017900, E-023912/005713/016567/002209: n=0
    - T (5 cells) / T2 (7 cells): **UNBOUND count 0** (lesson-26: bind ts commit queued; T2 additionally pending deploy)
  - fires 0; G excluded from counted books (RESEARCH per R47) — verified verbatim in the autofire logic (listed-but-never-fired).
- Artifact: `data/forward/v38_autofire_latest.json` (local run; device-side run will supersede on next reach window).

## Daily monitoring posture (locked)

- Auto-fire remains an hourly read-only child on device; agent-side daily summary = this report shape (per-track boundary distance + closest confirm + flags), with the device fetch re-attached at the first SSH window.
- CLOSEST CONFIRM ordering (honest): H34 (~2026-12-30 at last-known cadence) → F-003/005 (~mid-Jan) → K-001 (~mid-Jan); T-001/T-002 enter the book post-bind (~1.5/d and ~0.73/d est → n=30 ETAs ~20-30d and ~41d after their respective binds); A is an auto-REJECT-in-waiting, not a confirm candidate.
- NO bar was lowered; SPRT/DD/PF/ruin bundle constants UNCHANGED (pre-registered P1).

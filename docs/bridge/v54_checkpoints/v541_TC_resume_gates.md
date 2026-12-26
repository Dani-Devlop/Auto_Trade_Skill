# PHASE 6A-FULL (v54.1) — MISSION TC CHECKPOINT (TC0-TC5)
Generated: 2026-12-26T16:40Z.

## TC0 resume accrual — PENDING_DEVICE (honest ETA math done)
- Crypto is 24/7 but the accrual collector/executor live on the DEVICE (dark since
  2026-12-26T10:38Z plane / last write 10:34:36Z). Sandbox-side accrual is PROHIBITED
  (device-domain ownership, 3N provenance-incident precedent) — no fabricated counts.
- Resumption: device-side collector+executor at TB3 supervision start post-TA0.
- **ETA recompute (day-for-day slip, device-active-day lower bounds)** from
  canonical monitor `data/forward/reports/v313l_gate_distances.json` (re-run today):
  K-002 n=16 dist=14 rate≈2.29/d eta≈2027-01-01; H34-001 n=9 dist=21 rate≈1.29/d
  eta≈2027-01-11; V10-024378 n=10 dist=20 eta≈2027-01-19; F-001 n=7 dist=23
  eta≈2027-01-19; F-003 n=4 eta≈2027-02-12; F-002 n=3 eta≈2027-03-02; F-005 n=2
  eta≈2027-04-08; V10-023912 n=4 eta≈2027-03-14; rate-0 cells n/a.
  Carried-vs-mirror delta (K-002 n17 vs mirror n16; F-001 n15 vs n7) disclosed in
  TB2 — device authoritative at takeover, verdicts fire on LIVE cross only (R50).

## TC1 gate monitor hourly — REFRESHED (monitor canonical re-run)
- `scripts/v313l_gate_monitor.py` re-run 2026-12-26: NO FIRE (0 cells n>=30).
- Output committed: data/forward/reports/v313l_gate_distances.json.
- Hourly cadence is DEVICE-side (pipeline child) — PENDING_DEVICE; sandbox-side
  refresh runs per cycle (this cycle), no cron (R97).

## TC2 first-confirm push — NO FIRE (honest absence)
- 0 cells at n>=30 => first-confirm ABSENT (same as carried state). No dossier
  PROPOSE (R168: gates + confluence + expectancy + DD all required; nothing fires
  on distance). Awaiting live crossings post-resume.

## TC3 A prestaged-reject — ARMED (unchanged, never pre-applied)
- V10-017853 n=22 dd=28.25 (mirror verbatim); PRESTAGED-REJECT fires ONLY at live
  n>=30 checkpoint (R169). NOT applied (tested invariant carried).

## TC4 whale watchlist refresh + on-chain fwd + confluence fail-closed — CARRIED + FAIL-CLOSED
- Watchlist carried at origin: `data/onchain/watchlist.json` sha16 **d5a79388aa526ecb**
  (generated 2026-12-26T10:24:14Z; 60 HL whales + 9 CEX wallet groups;
  disclaimer: research input only per R203, labels UNVERIFIED-here).
- Sandbox live refresh ATTEMPTED and FAILED: v52 keyless collector hangs in sandbox
  (150s timeout kill; hardcoded device OUT path + slow sources). Per R202 fail-closed:
  features STALE-UNAVAILABLE => **on-chain confluence CANNOT fire on stale data**
  (stricter-only R201). Device-side collector resumes at TB3 (5-min cadence child).
- No fabricated "refresh" — the attempt + failure is the evidence.

## TC5 reconcile + shadow audit — OK (mismatch=0)
- Canonical `scripts/v45_reconcile.py` re-run: **reconcile OK** shadow n=47,
  counters fwd=23 res=117, broker_bal=3000.0, mismatch=0 (R157 bounded re-read
  logic present). Report: data/forward/reports/v45_reconcile.json.
- Device-side audit chain freshness resumes at TB3; repo ledger chain verified
  seq 144 this cycle (TE4).

## Mission verdict
TC1/TC4/TC5 refreshed sandbox-side with honest failures disclosed;
TC0/TC3 PENDING_DEVICE/ARMED; TC2 NO FIRE (honest).

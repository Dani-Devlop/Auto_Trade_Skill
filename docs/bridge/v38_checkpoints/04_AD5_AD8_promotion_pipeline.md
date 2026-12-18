# v38 AD5 + AD8 — PROMOTION PIPELINE + AUTO-FIRE (checkpoint 04)

Owner words: PROMOTION PREP; (AD8) N>=30 AUTO-FIRE. Build-only (R26), no promotion
(R25), no orders (R1), PASS SET=0.

## AD5 — dossier template (committed)

- `docs/promotion/dossier_G_L2_template_v38.md`: full G/L2 dossier skeleton with
  governing rules verbatim (B6 + n>=30 + P1 SPRT bounds + R14 PBO rider for G +
  v37 stress gates + ruin<1% w/ REAL tail), pre-filled HISTORICAL evidence from
  v38 AD2/AD4 (G ROBUST 5/5; L2 PARTIAL with CI/fold weaknesses verbatim),
  PLACEHOLDER forward metrics (filled only at fire from v38_autofire_latest.json),
  gate checklist, decision menu, and ready-to-paste StrategyAfterPassedBackTest
  registry row + per-strategy block (NEVER pasted before full bar + owner words).
- StrategyAfterPassedBackTest.md itself NOT touched (populate ONLY on promotion).

## AD8 — auto-fire deployed + first run (verbatim)

- `scripts/v38_ad8_autofire.py` deployed on device (/root/ats/scripts/), read-only,
  device-python 3.8-compatible. Writes ONE artifact: /root/forward_state/v38_autofire_latest.json.
- Fire rule pre-declared in the script header: any counted cell (A/E/F/G/K/H34/L2/M/N;
  B retired-frozen excluded; C never counts) reaching n>=30 runs the computable
  bundle: P1 SPRT both legs (P0 .50/P1 .55, alpha .025 beta .20 -> LN_A +3.4657 /
  LN_B -1.5844, Delta_R .10, sigma 3.0, DD-breach=REJECT) + DD<=15 gate +
  PF>1.2 gate + ruin proxy (circular block bootstrap block=20, 10k paths, seed
  20261218, RISK 1% basis: median DD<15% AND P(DD>=15%)<1%). Stress injection legs
  listed PENDING at n=30 (full harness at dossier stage) — disclosed.
- First run 2026-12-18T08:54:13Z: counted cells 21, at/above n=30: **0**,
  confirm-candidates: none. Closest cells (verbatim):
  ```
  V10-017853                  track_a   n=11  pf=0.3298  dd=28.25  eta_days=9.8
  TRACKH34-001-REGDIV-XAGUSD  track_h34 n=2   pf=0.0     dd=5.01   eta_days=7.4
  TRACKF-003-PEF-CHFJPY       track_f   n=2   pf=0.0     dd=2.9    eta_days=13.6
  TRACKF-005-PEF-USDJPY       track_f   n=2   pf=0.3373  dd=0.84   eta_days=13.6
  TRACKK-001-ML-SHORT-XAUUSD  track_k   n=1   pf=999.0   dd=0.0    eta_days=15.3
  V10-024378                  track_e   n=5   pf=0.0     dd=2.61   eta_days=None
  ```
- Monitoring note (honest): track_a cell V10-017853 forward n=11 PF 0.3298
  DD 28.25% — if DD persists >15% at n>=30, the pre-declared DD-breach REJECT
  fires. All counted n<30 = VARIANCE; no verdicts.
- Disclosure: counters carry *_bound_utc for F/G/K/H34/L2/M/N but not track_e
  (E bind 2026-12-16T21:29:11Z lives in the v27/v32 record and the P1 BINDS dict)
  -> E-cell ETA null until a future counters patch adds track_e_bound_utc
  (no data impact; no retroactive edit).
- AD7 integration: the daily sequential report (P1 regen) continues to carry
  per-track boundary distance; auto-fire adds the per-cell ruin/PF/DD bundle at
  the n>=30 crossing.

PASS SET=0. No orders. Next: AD6/AD7 accrual + integrity + sequential monitor.

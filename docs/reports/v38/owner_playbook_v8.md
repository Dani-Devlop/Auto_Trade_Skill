# OWNER PLAYBOOK v8 (PHASE 3J v38 — MASSIVE PRODUCTION PUSH, cycle-1)

Supersedes v7 (docs/reports/v36m/owner_playbook_v7.md). Reflects the v38 3J cycle-1
delivery (2026-12-19, sandbox; device applies via GitHub-as-transport R51 + owner
rebuild deploy). PASS SET=0. No bar lowering. No fabricated metrics. No orders
(R1/R52). Rubric: **76.0 (UNCHANGED, honestly)** — BELOW the 80-85% band; the band
requires ONE owner action: **DEPLOY REBUILD** via the Railway dashboard (owner word
effective; see §2).

## 0. Standing state (post-v38 3J)

- Counted forward n (frozen at device touch 36fc278, 2026-12-18T10:37:23Z; pusher
  silent 27h+ at cycle start, verified 2x): A 11/30 (auto-REJECT pre-staged, ETA
  ~12-29 + slip), E 5, F 4, K 1, H34 2 (CONFIRM pre-staged, ETA ~12-30 + slip),
  G/L2/M/N/P/R 0; T + T2 enqueued UNBOUND; B RETIRED frozen35; C research (never
  counts); demo 0; historical 8,125,655 (NEVER summed). **53 observed scenarios ->
  57 post-patch (Track U2 4 cells enqueued STAGED, binds UNBOUND lesson-26).**
- Owner statement recorded verbatim: "Device HEALTHY (53 scenarios rc0, supervised).
  Track E active (5 scenarios bound 21:52:16Z)" — E count 5 VERIFIED in counters.json;
  the 21:52:16Z stamp matches TRACKM/TRACKN binds; the GitHub pusher leg is
  demonstrably NOT committing (rebuild verification OWNER-PENDING).

## 1. v38 3J cycle-1 additions (all committed+pushed; audit seq 32-38)

- **IB1 MASSIVE MINING N=294** (16 NEW families CN..DC — primitives never mined
  before; prereg 4415f38 BEFORE run R13): 483,038 trades costs incl; **FIRST MINING
  SURVIVORS SINCE TRACK F — 2 BH-FDR ENQUEUE configs** (tsmom_daily D1 long +
  vol-percentile-40 gate; pooled n=828 WR 0.604/0.616 PF 4.62/4.46; OOS n=220 PF
  3.14 WR 0.541; p=0.000999; BH ranks 1-2 reject at q=0.10). Running total 1,144.
- **F-3 LATENT BUG DISCOVERED + FIXED**: the v36m-lineage harness silently dropped
  CANDIDATE verdicts (no append). Historical audit: ALL prior cycles verdict-COMPLETE
  (v45 24/24, HB1 38/38, HB3 20/20, v36m 86/86, v36m-regime 66/66) — prior honest
  zeros UNAFFECTED. First triggered by this cycle's CR-long configs. Fixed in
  v383j + v36m harnesses; completeness assert added.
- **IB2/IB3 Track U2 STAGED**: computability validated (D1 context 1900 bars; gate
  parity EXACT 0.0); executor patch committed (spec+builder+entry gate+UNBOUND
  forward_start+counters namespace+log line); pre-activation dossier written
  (docs/dossiers/DOSSIER_track_u2_v383j.md); NO promotion (R25) — forward SPRT
  (n>=30/cell) is the judge; regime-artifact caveat disclosed verbatim.
- **IC1 REGIME ATLAS v2**: 40 series w/ dwell+transition (XAUUSD_d1 dwell
  7.4/19.8/18.9 bars, persistence diag 0.865-0.952); expectancy ALL 16 families
  (CR positive in ALL states s0 +0.768R — not single-state); state-gated N=12
  **honest zero** (state-gate alone fails; U2 vol-gate stays the validated form).
- **IC2 MICROSTRUCTURE (research-only)**: taker-imbalance persistence REAL (ACF1
  0.165/0.171) but naive 5m signal net-of-cost -9.94/-10.00 bps -> 0 BH survivors;
  funding persistence 10/10 symbols; funding premia corr gate FAILS. Path-out
  documented (future prereg needs collector/executor extension + owner word).
- **IC3 PORTFOLIO**: honest refuse STANDS (device FULL ledgers pending; v36m deep
  artifacts unchanged; investable=0; LOCKED R53/R58).
- **IC4 RISK**: 260-pool refresh (worst DD 100%, median 41.33%, S5 black-swan
  terminal 0.000x at 1% risk — quantifies why pre-registered gates protect capital);
  counted-track metrics carried VERBATIM (device frozen).
- **ID5 INTEGRITY**: pytest 379/0 PASS at HEAD after the U2 patch (2 in-cycle
  regressions caught+fixed: count-log format arg + T2-era 53->57 assertion); paths
  7/7; merge 16/17 (same disclosed SSH-blocked skip); secret scan clean 2,312 files;
  audit chain 34->38 verified; dashboard v2.2 regen (v383j addendum).

## 2. What moves the needle (owner actions only)

| Action word | Effect | Rubric delta |
|---|---|---|
| **DEPLOY REBUILD** (Railway dashboard deploy of deploy/Dockerfile) | device returns; accrual+shadow+binds resume; U2 binds UNBOUND->first-cycle | **+6.0 -> 82.0 IN BAND** |
| CONNECT MT5 (gated pass-set>0) | demo orders enabled for confirmed tracks only | — |
| ACCEPT_HONEST_ZERO | freeze campaign, day-30 ladder rung-2 | — |
| AUTHORIZE NEW HYPOTHESIS | unlocks IC2 path-out prereg (crypto wiring) | — |

## 3. Awaiting gates (R50 — fire ONLY on live cross)

A auto-REJECT (ETA ~12-29 + slip day-for-day while device down); H34 CONFIRM window
(~12-30 + slip); F (~01-06); K (~01-12); U2 binds UNBOUND. Day-30 contingency ladder
(2027-01-11, 23d out) carried READY.

## 4. Discipline invariants (verified this cycle)

Counters EXACT 8,125,655 / fwd_demo=0 / never_summed; pass-set=0; rc=7 LOCKED;
prereg-before-run 4/4 (R13); no promotion (R25); no bar movement (R10); honest
labels on every artifact; zero fabricated signals/orders; educational software —
NOT financial advice.

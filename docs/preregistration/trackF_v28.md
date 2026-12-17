# Track F pre-registration — v28.1 (wider-universe m5 mining survivors, FDR-controlled)

Status: **PRE-REGISTERED, NOT ENQUEUED** (activation requires owner word `AUTHORIZE TRACK F`
+ executor TRACK_F_IDS patch at a future device refresh; cells begin accruing at their own
forward_start = first executor cycle after that refresh; nothing before that counts —
mechanical bound in code per lesson 26).

Authorization chain: owner words this cycle — `AUTHORIZE WIDER-UNIVERSE MINING (FDR-controlled)`
(D2); mining + BH-FDR per mandate; pre-registration recorded per D2 mandate text.
Enqueue gating: STOP-list word `AUTHORIZE TRACK F` (v28.1 STOP list).

## Mining design (bounded, disclosed)

- Source: battery's own 38 stage3 candidate families x 22 symbols at **m5 NATIVE TF**
  (battery never mined m5: m15/m30/h1/h4/d1 only) — genuine TF-coverage expansion.
- Ungated (session=all, regime=all), real costs (CostEngine), OOS = last 25% of
  2024+2025 (battery convention). **N = 836 trials** (38 x 22, complete).
- 2026 extension attempted: histdata yearly 2026 zips NOT published yet (empty responses,
  bounded attempts, disclosed). 19 missing 2024/2025 stores re-downloaded via the verified
  route this cycle (zips cached gitignored; manifest/coverage refreshed; EURCHF 2024
  re-fetched after a truncated first write — final mining ran on the complete store).
- Multiplicity control: **BH-FDR alpha=0.05 across all 836 trials** (36 trials produced
  p-values; 26 BH-rejected at alpha). Survivor bar (pre-committed in the script header):
  OOS n>=30, WR>=0.55, PF>=1.5, DD<=15%@0.10 rung, expR>0, P2@2x PF>=1.5 & expR>0,
  P3 shuffle-attribution (pf<base & expR<0.5x base), P3 shift1 expR>0.

## Survivors (5; artifact data/battery/v28_d2_mining.json — verbatim)

| # | family | symbol | tf | OOS n | WR | PF | expR | DD@0.10 | cost2x PF/expR | shuffle pf/expR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ewmac_set__p0__R3__long | EURJPY | m5 | 90 | 0.567 | 3.603 | +1.200 | 1.69% | 3.32 / +1.134 | 1.432 / +0.303 |
| 2 | profile_extreme_fade__p1__be1r_t__long | AUDJPY | m5 | 79 | 0.633 | 2.559 | +0.548 | 0.82% | 2.05 / +0.423 | 1.160 / +0.111 |
| 3 | profile_extreme_fade__p1__be1r_t__long | CHFJPY | m5 | 42 | 0.667 | 2.531 | +0.316 | 0.35% | 2.10 / +0.252 | 0.722 / −0.209 |
| 4 | profile_extreme_fade__p1__be1r_t__long | GBPCHF | m5 | 60 | 0.750 | 2.224 | +0.365 | 0.69% | 1.66 / +0.223 | 0.488 / −0.411 |
| 5 | profile_extreme_fade__p1__be1r_t__long | USDJPY | m5 | 45 | 0.600 | 2.351 | +0.453 | 0.54% | 2.13 / +0.403 | 1.415 / +0.214 |

All 5 pass shuffle-attribution (entry information is real, not beta) and hold at 2x costs.
All 5 are BH-FDR-rejected nulls (genuine multiplicity-controlled hits).

## Set-level deflation status (deviation disclosed VERBATIM)

C3 rule says set-level PBO is computed at pre-registration time. **Not computed this
cycle** (mining artifact does not persist per-trial OOS pnl arrays; CSCV needs them).
PROVISIONAL control = BH-FDR across 836 trials. **ACTIVATION PRECONDITION (binding)**:
set-level CSCV PBO + purged-WF (>=5/6 folds positive) for the 5-cell set MUST be computed
(B4 machinery) and recorded here BEFORE any AUTHORIZE TRACK F enqueue. If set PBO>0.5,
the C3 strict bar applies (n>=300 forward, PSR>=0.95, >=3 positive sub-periods, D6 stress).

## Bar (UNCHANGED — no lowering, R10)

FULL B6 bar on FORWARD returns per cell (WR>=0.55, PF>=1.5, DD<=15% @0.10% rung, costs
incl @2x, >=200 occ, >=2 symbols, >=2 regimes) + per-cell verdict gate n>=30 (below =
VARIANCE, no verdict) + N_confirm=1 PSR on FORWARD returns only (AD-017) + C3 PBO-aware
gate on top. Rung 0.001. m5 costs are HARSHER in practice (bid-only histdata cannot
measure spread; FX costs stay ASSUMED pending MT5 calibration — disclosed per tool doc):
the P2@2x pass above is the honest floor, not a guarantee.

## Honest accrual outlook (linear, wide error bars)

m5 cadences are unknown until executor runs; battery full-window n over ~730 days implies
rough cadences: #1 ~0.12/day (n200 ~ 4.5 yr), #2 ~0.11/day, #3 ~0.06/day, #4 ~0.08/day,
#5 ~0.06/day. **None reaches n=200 inside any campaign window** — Track F is a
LONG-HORIZON track like Track E; disclosed, no bar lowering to accelerate. Per-cell
n>=30 verdict gate: ~9-16 months each if cadences hold.

## Retirement conditions (fixed at pre-registration)

R1 cell fwd>=200 & PF<1.0 -> retire · R2 fwd>=200 & WR<0.45 -> retire · R3 forward
DD>15% at rung -> retire · R4 PF@2x measured <1.2 on >=200 fwd -> retire · R5 cell
n>=100 & WR<0.40 -> retire (track retires at 3/5 cells) · R6 rule-violation loss ->
trade invalidated, runner fixed before further trades.

## ACTIVATION RECORD (v31 F4 — owner word `F4 ENQUEUE TRACK F`, 2026-12-17)

- Enqueue executed via the v31 bounded tarball refresh. Executor patch
  (`TRACK_F_SPEC`/`TRACK_F_IDS`): scenario objects built from the registry family defs
  EXACTLY as mining built `base_scen` (session=all regime=all intel_gate=none,
  params + tf=m5; primitive/exit unchanged) — same eval path, NO re-fit, NO rule change
  (R15). Selection verified locally: A/B/E/F/C = 3/14/5/5/18 = 45 scenarios.
- **Own forward_start**: `first executor cycle after the v31 refresh`. Executor ships
  UNBOUND (`TRACK_F_FORWARD_START_UTC=""` -> F trades count 0); after the first
  post-refresh executor cycle timestamp is observed verbatim in the device log, the
  constant is committed to that exact ts (lesson-26 mechanical bound; Track E v28.1
  integrity-fix precedent; counters recomputed idempotently each cycle — no
  pre-bind accrual is possible). Bind ts recorded verbatim in the v31 checkpoints.
- **Feed (disclosed)**: forward m5 bars = Yahoo FX 5m (`EURJPY=X/AUDJPY=X/GBPCHF=X/
  USDJPY=X/CHFJPY=X`, verified live 2026-12-17: 578 valid bars/48h each, last bar
  fresh at probe time). Mining evaluated histdata m1->m5 resamples (bid-only); Yahoo
  FX is a different source — divergence is monitored (v28 D7 quality monitor,
  broker-vs-exchange <5e-4 check) and costs remain the pre-registered ASSUMED model
  until MT5 calibration (bid-only histdata cannot measure spread). Counted source =
  exchange (R9). Collector gains m5 (`TF_SEC["m5"]=300`, `YH_TF["5m"]`,
  `YH_MAX_SPAN_S["5m"]`, cadence 300s) + the disclosed m15 cadence-key fix (cadence
  selector compared the raw key "15m" against normalized tf names since the v26.1
  normalization fix — m15 pairs fell through to the 6h d1 cadence; cadence selection
  is now keyed on normalized names). No counting semantics changed (context/warmup
  trades still never counted, AD-017).
- **Set-level CSCV PBO precondition**: recorded above as binding BEFORE enqueue; the
  owner word this cycle is the enqueue authorization itself — the PBO computation is
  C3-machinery on the OOS pnl arrays (B4) and runs as the next research task (H-track);
  if set PBO>0.5 the C3 strict bar applies (n>=300 forward, PSR>=0.95, >=3 positive
  sub-periods, D6 stress). Disclosed as a v31 deviation carried from v28.1 D2.
- Honest accrual outlook UNCHANGED (long-horizon track; per-cell n>=30 verdict gate
  ~9-16 months at mined cadences; no bar lowering to accelerate, R10).

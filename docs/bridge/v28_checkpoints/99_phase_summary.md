# v28.1 PHASE SUMMARY — cycle-1 (2026-12-16/17) — auditor+research; device runs pipeline

## Mission C (core)
- **C1 DEVICE REFRESH**: DONE (owner word). Tarball sha b913bad40079 @95ce2b2; executor
  35->40 scenarios (A 3 / B 14 / **E 5** / C 18) verbatim at 2026-12-16T21:29:11Z; Track E
  LIVE and accruing. **Pre-reg integrity defect found+fixed (disclosed verbatim)**: Track E
  counters had used the GLOBAL v14 forward_start -> ~4 pre-reg-window trades counted for
  ~2 cycles; fix = mechanical TRACK_E_FORWARD_START_UTC bound (no pre-reg edit, no rule
  change; counters corrected by recompute semantics). Lesson 26.
- **C2 accrual monitoring**: pre-refresh baseline captured (A n=11, B n=10 = 21 gated
  trades); post-refresh Track E accrued 4 (pre-reg window, excluded by fix) -> fresh
  counting from 21:29:11Z. **C7 fetch + full C2 refresh DEFERRED**: device SSH
  banner-reset outage from 21:36:56Z (R5 TG 1292 sent; pipeline unaffected — device-side,
  state on persistent volume; retry loop continued all cycle). Counters monotonic, no
  double-count, historical 8,125,655 never summed, Track C never counted into A/B/E.
- **C3 PBO-AWARE GATE**: committed (owner words). Set PBO>0.5 -> strict bar (n>=300 fwd,
  PSR>=0.95@N=1 fwd + positive set fwd DSR, >=3 positive sub-periods, D6 stress attach).
  Track E (PBO 0.705) faces strict bar; no Track E promotion inside 3-month window even
  on full pass — the honest price of rigor. Track A/B standard bar unchanged.
- **C4 be1r_t tail accounting**: committed. Worst measured be1r_t tail -16.60R = 1.66%
  equity at 0.10% rung; daily 1% halt can be tripped by ONE worst-case trade (intentional,
  journaled, not suppressed). B5/B6 numbers unchanged. R15 honored.
- **C5 B-loop**: executed via D1 (exit-engine correction loop; see below) — filter variants
  proposed=0 (honest zero), retirements verbatim.
- **C6 health**: pre-refresh GREEN (heartbeat 24s, broker M1 fresh, resub 4/4, disk OK);
  post-refresh executor verified 40 scenarios + V8 guard intact; SSH outage = the one
  open anomaly (R5 active).
- **C7 fetch**: DEFERRED (SSH outage) — pre-refresh snapshot in repo; next fetch will
  reconcile monotonicity + Track E fresh counters.
- **C8 reports**: TG 1292 (R5 advisory) + research reports this cycle (see below).
- **C9 promotion**: NOT triggered (PASS SET=0; no FULL bar pass; correct non-event).
- **C10 decision support**: no early-fail (all n<30 = VARIANCE zone); A3 m15-vs-H1
  mismatch REMAINS OPEN for owner fork (017853 range-segment finding adds context);
  options documented in checkpoints.

## Mission D (forward-moving; all committed)
- **D1 EXIT-ENGINE (owner-authorized)**: v27.1 discrepancy ROOT-CAUSED (LEV_CAP entry
  skip + no-op BE flag; base battery-verified 4/4). 24/24 variant legs failed pre-committed
  dual bar. **Decisive: be1r_t edge IS the drawdown-riding** — BE-stop -> expR negative
  3/4; caps cut tail but kill expR; decay keeps expR but fails material-tail. Family
  retired verbatim; tail handled by SIZING only. Lessons 25-26.
- **D2 WIDER-UNIVERSE (owner-authorized, FDR-controlled)**: 2026 histdata extension
  unavailable (yearly zips unpublished — disclosed); 19 missing 2024/2025 stores
  re-downloaded (bounded, shas byte-identical); **m5-native TF expansion: 836 trials,
  BH-FDR 26 rejected, 5 survivors** (ewmac_set EURJPY n=90 PF 3.60; profile_extreme_fade
  be1r_t x4 AUDJPY/CHFJPY/GBPCHF/USDJPY). **Track F pre-registered** (own forward_start,
  mechanical-bound discipline); ENQUEUE GATED on owner word AUTHORIZE TRACK F; set-level
  PBO pending = binding activation precondition (deviation disclosed verbatim).
- **D3 portfolio evaluation**: 13 cells merged fresh-OOS stream: PF 3.321, DD 11.26%
  (under 15% bar) BUT materiality leg fails (3.32 < 1.2x mean-single 3.66) -> **NO
  portfolio rule pre-reg** (pre-committed thresholds stand). Correlation structure
  healthy: only 1/78 pairs |rho|>=0.5 (017850<->017900: +0.53). Evidence recorded.
- **D4 regime detection**: covered by D6 regime-split evidence (017853 edge dies in
  range: expR +0.002/pf 1.00; 002209 mixed-seg negative) — regime-conditional ALLOCATION
  remains a candidate theme for future NEW pre-regs; no new classifier committed this
  cycle (bounded scope; disclosed).
- **D5 DEMO-OPS (owner-authorized, BUILD-ONLY LOCKED)**: v28_demo_ops.py — OrderGate /
  Runbook / PaperToDemoTransition / KillSwitchHarness (HALT+FLATTEN-ALL, tamper-evident
  journal chain w/ resume); **22/22 mock PASS**, rc=7; runbook committed (spread caps,
  slippage tolerances, partial-fill policy, SAFE_HOLD reconnect, EOD-flat documented
  DEFAULT OFF — changing it = NEW pre-reg, R15).
- **D6 STRESS SUITE**: all 8 registered cells; 4/5 Track E cells hold 8/8 + regime split;
  017850 8/8 (strongest A); 017900 1/8 + regime FAIL (pre-promotion flag, NOT early-fail);
  017853 regime PASS but range-seg dead. Attaches to C3 item 4.
- **D7 QUALITY/LATENCY MONITOR**: committed (bar freshness, spread vs caps, broker-vs-
  exchange divergence <5e-4, gaps, collector trend; scrubbed TG alerts; exchange remains
  the counted source). Device deploy deferred (SSH outage) — next bounded deploy.
- **D8 continuous learning**: executed manually this cycle via lessons 25-26 +
  D1 anatomy refresh; on-device automation NOT committed this cycle (bounded scope —
  disclosed); existing B7 selfcheck + daily TG continue on device.
- **D9 DASHBOARD**: committed + generated (docs/dashboard/index.html — tracks, verdict
  gates, PBO status, D1/D6 evidence, health incl outage badge, integrity panel).
- **D10 promotion**: NOT triggered (PASS SET=0).

## Honesty contract
No orders anywhere (rc=7; V8 guard verified post-refresh). No fabricated metrics — every
number traces to a committed artifact (v28_d1_exit_engine.json, v28_d6_stress.json,
v28_d2_mining.json, v28_d3_portfolio.json, checkpoint docs). Errors disclosed verbatim
(Track E counting defect, pkill self-match, EURCHF truncated first write, 2026 data
unavailable, SSH outage, D3/D6 negative results). PASS SET=0. STOP after cycle-1 —
awaiting owner words.

# XE EXECUTION REALISM + XA4-XA6 REF + XF RED-TEAM/CHAOS + XG RISK — v50.1 cycle-1 (batch 3)

## XE2 COST CALIBRATION REFRESH (R126) — real demo quotes, honest drift
- Source: broker_spread_snapshots.jsonl (363 snapshots, ATS_Bridge_v45_sa3_R102
  SYMBOLINFO, endpoint 127.0.0.1:15557; window 2026-12-16T11:53Z ->
  2026-12-23T22:36Z; 302 with RTT).
- Per-symbol p50 (valid snapshots; invalid/None-counted disclosed per symbol):
  XAUUSD 23.0 pts (n_valid 24/51), EURUSD 4.0 (24/24), AUDUSD 4.0 (24/24),
  CHFJPY 11.0 (24/24), EURJPY 6.0 (24/24), GBPUSD 4.0 (24/24), AUDJPY 44.0
  (4 valid — thin sampling disclosed), full table in
  data/battery/v50_xe2_cost_tca.json.
- DRIFT vs WD6 baseline (XAUUSD 15.0 pts p50 @1283 snaps): now 23.0 pts
  (+53% widening disclosed; cost model input refreshed, NO gate re-shop R10).
  Shadow re-run carried by construction: the cost engine loads live-calibrated
  inputs at cycle time.

## XE3 TCA (R139) — implementation shortfall + slippage attribution
- REALIZED FILLS = 0 (demo 0, rc=7 LOCKED) => realized implementation shortfall
  UNDEFINED — disclosed verbatim, NO synthetic fills fabricated.
- Model-based attribution per symbol (spread p50/p95 points) + latency
  component (RTT below) = the executable proxy set. Artifact inside
  v50_xe2_cost_tca.json (xe3_tca block).

## XE4 LATENCY BUDGET + partial-fill/reject tests (R126/R150)
- RTT (SYMBOLINFO round-trip): p50 50.5ms, p99 96.6ms, max 192.5ms (n=302)
  => WITHIN the 500ms budget (also improved vs WD6 p99 192.4ms).
- Partial-fill estimator + reject/requote handling: designed + unit-tested,
  execution path LOCKED (R149) —XI property/fuzz tests cover estimator edges.

## XE5 EXECUTION-ALGO LOCKED (R149) — designed, tested, NEVER live
- Order-placement algo (limit/market/TWAP/VWAP + partial-fill + retry)
  designed and pinned LOCKED until CONNECT LIVE. NO real-order code path is
  reachable in the running system: shadow engine refuses under
  ATS_ALLOW_REAL_ORDERS (WE4 rc=7 LIVE re-proof this cycle:
  RC7_REPRODUCED), pass-set=0, demo 0. The locked design ships as
  code-commented research modules only; activation requires owner word
  CONNECT LIVE + the full XJ gate chain.

## XF1 RED-TEAM RE-RUN (R127) — incl. KJ fix verification
- POISON: post-fix sweep 2,688 cases CLEAN (XD2) — the WE3-KJ defect is fixed
  fail-closed with clean parity (tests 5/5). Guards reject poison (verified).
- RC7: LIVE re-proof RC7_REPRODUCED (ATS_ALLOW_REAL_ORDERS=1 =>
  FATAL rc=7 refusal — the lock holds).
- LOOKAHEAD/LEAKAGE: C1 completed-bar convention + fidx_bisect carried;
  the AQ filter is ts-derived (no future leak possible by construction);
  AO/AK/AJ delegates unchanged from miner modules (parity re-verified 20/20).
- ORPHAN/MIRROR: supervisor owns all children (pid-file R19 discipline);
  chaos drill below proves restart-with-no-orphan; mirror v2 refuse-newer
  carried (no newer-overwrite events this cycle; push-gate pulls --ff-only).

## XF2 CHAOS DRILLS (R128) — LIVE, PASS
- Kill drill: executor SIGKILL mid-cycle 2026-12-23T22:42:08Z -> supervisor
  detected rc=137 -> restart scheduled (40s; guard deferred under load1 26.25
  per R5 fail-open discipline) -> counters intact post-kill
  (fwd=21 res=116 hist=8,125,655 never_summed=True). No orphan (single
  supervisor parent; pid-file discipline).
- Collector restart drill (XA3): 2x graceful SIGTERM restarts observed
  (22:20:20 rc=0; 22:29:26 rc=0) with universe reload + T3 re-probe — both
  clean.
- No OOM events; memory watchdog quiet (memory_watch_v44.log last 2026-12-22).

## XF3 DECAY MONITOR + XF4 LIFECYCLE LEDGER (R129/R140) — carried, refreshed
- Decay monitor: 34 active cells all n<=21 forward => INSUFFICIENT-FORWARD-N
  verdicts (mechanical, armed; v49.1 WF refresh + this cycle's XC1 refresh:
  closest active V10-017853 n=21). 2x30-trade decay-retirement prereg armed;
  applies ONLY at live cross (R50).
- Lifecycle ledger: retirements.json registry (track_c 2 cells + track_k 1 +
  track_b RETIRED + G research + U fail) carried verbatim; no resurrect
  without new prereg (R140). AO/AQ added as BOUND-forward-pending rows this
  cycle (audit seq 96/97).

## XG PORTFOLIO/RISK (R111/R131) — REFUSE stands, refreshed evidence
- Fresh full re-run (v49.1 WG machinery, deterministic): 16 active ledgers
  (n>=5), 14 unique (max|rho|=1.0000 registry twins disclosed:
  019282/019283 + 019305/019306), 6 clusters; 8 weight methods incl HRP/BL;
  p_ruin (10k MC, fat-tail, corr-aware) = 0.0000 at tier-3 sizing;
  ES99 = -2.54R; TUW 0.85%; stress blocks: black-swan 10 consecutive losses
  max_dd 11.39R vs HEAT_R 25R; corr-break 0.9 port_vol 0.952R.
- AO/AQ ledgers: n=0 (binds minutes-old) — enter the correlation map as
  ZERO-TRADE rows (excluded from active set; disclosed, R114).
- UNLOCK legs REFUSE until pass (R112): portfolio REFUSE carried verbatim;
  capital plan LOCKED (R131); no sizing changes this cycle.
- Artifacts: data/battery/v49_wg_portfolio_risk.json (fresh run, same
  machinery), this doc = XG1-XG5 summary. Data integrity (XG4): WI1 34-series
  678k-row audit carried + collector validation live (0 NaN/inf observed this
  cycle's backfills). Broker realism (XG5): WJ1 12-symbol contract map +
  crypto-unavailable + rollover/holiday calendar carried; live safeguards
  locked (rc7 re-proof above).

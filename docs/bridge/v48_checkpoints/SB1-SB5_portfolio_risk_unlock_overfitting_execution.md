# SB1-SB5 — PORTFOLIO / RISK / UNLOCK / OVERFITTING / EXECUTION — v48-FULL cycle-1
**Generated**: 2026-12-25T10:24:22Z

## SB1 LEDGERS + CORR + CLUSTER (incl new binds)
- v45 corr fresh (state tree): {"tracks": ["TRACKAJ-001", "TRACKAJ-003", "TRACKAJ-004", "TRACKAK-011", "TRACKAK-025", "TRACKAO-007", "TRACKAO-016", "TRACKAS-003", "TRACKAS-015", "TRACKCS-006", "TRACKCS-007", "TRACKCS-008", "TRACKDA-006", "TRACKDA-013", "TRACKDB-009", "TRACKDB-016", "TRACKF-001", "TRACKF-002", "TRACKF-003", "TRACKF-005", "TRACKG-001", "TRACKG-002", "TRACKH34-001", "TRACKK-001", "TRACKK-002", "TRACKL2-001", "TRACKP-001", "forward_cells", "shadow"], "clusters": [["TRACKAJ-001"], ["TRACKAJ-003"], ["TRACKAJ-004"], ["TRACKAK-011"], ["TRACKAK-025"], ["TRACKAO-007"], ["TRACKAO-016"], ["TRACKAS-003"], ["TRACKAS-015"], ["TRACKCS-006"], ["TRACKCS-007"], ["TRACKCS-008"], ["TRACKDA-006"], ["TRACKDA-013"], ["TRACKDB-009"], ["TRACKDB-016"], ["TRACKF-001"], ["TRACKF-002"], ["TRACKF-003"], ["TRACKF-005"], ["TRACKG-001"], ["TRACKG-002"], ["TRACKH34-001"], ["TRACKK-001"], ["TRACKK-002"], ["TRACKL2-001"], ["TRACKP-001"], ["forward_cells"], ["shadow"]], "not_liveable": true}
- v321 LC fresh: ledgers=33 total_trades=339 clusters=16 p_ruin_10k_at_cap=0.9084 refuse_stands=True
- Fresh corr/clustering INCLUDES all new binds (29 tracks loaded from live counters). UNLOCK: **REFUSE until pass** (R112/R155). NPZ sample: [('TRACKAJ-001.npz', ['trades', 'allow_pickle'])]

## SB2 RUIN 10k MC + ES/CVaR + STRESS + CAPITAL
- **Fresh 10k-rep ruin MC: p_ruin at heat cap 0.03 = 0.9084 >> 0.01 frozen rule -> REFUSE** (carried 0.9092; fresh 0.9061 — same verdict, delta from updated cell data).
- Fresh pooled-trade tail (mechanical from TRACK*.npz): n=126 trades | CVaR5(mean worst5%)=-3.6524 | worst=-4.2560 | mean=0.8297
- Carried (YD2, artifacts committed): black-swan pooled -863.79 -> -1727.58; TUW 0.85%; WG3 fat-tail 10k p_ruin 0.0000 = WG MODEL tier (NOT live tier) — carried verbatim.
- STRESS + DD-CONTROL + tail-hedge design carried (kill_switch armed=False); CAPITAL locked (no changes; heat_acceptable=None).

## SB3 UNLOCK DIAGNOSE (R171) — blockers verbatim (refreshed)
1. pass-set=0 (0 active@30 on LIVE counters; nearest A-017853 dist 8 ~2026-12-29 but PRESTAGED-REJECT executes there; nearest confirmable K-002 dist 13 ~2026-12-30/+1d holiday slip);
2. FULL ledgers absent (CS/AS/AT/AU n=0 rows persist; demo trades 0);
3. overlap-days < 20 (per-track ENTRY-day mechanical count this cycle: mock:2d; track_c:1d; track_aj:1d — instrumented from bind; carried count unchanged).
**UNLOCK: REFUSE.** No post-hoc rule edits (R171).

## SB4 PBO/DEFLATED/SPA re-run on new binds — HONEST
- Carried fail-register intact (artifacts committed): AO wc6 FAIL (PBO 0.0397 PASS-leg; DSR_med -0.3086; SPA_c 1.0); AQ wc6 FAIL (SPA_c 0.446; DSR nan degenerate N=1; PBO NOT-COMPUTABLE disclosed); AD wc6 FAIL (PBO 0.1044 PASS-leg; SPA u/c/l 0.0220/1.0000/0.0000 -> SPA_consistent_p 1.0 FAIL) — artifact data/battery/v51_yd4_ad_defense.json.
- **Track GC (newest bind)**: SPA registration SERIES-PENDING per committed R158 registration (9b9170a; alpha 0.05; executes when forward series reaches pre-registered window). PBO/DSR for GC: NOT computable from committed artifacts — SG1 battery stores id/legs/verdict only (no per-variant return matrix committed); recomputing the matrix = new mining run requiring prereg-first (R13) — NOT fabricated. Disclosed.
- No gate relaxation; no re-run without prereg-first. All defense verdicts = FAIL/PENDING stands.

## SB5 COST CALIBRATION + TCA + LATENCY
- Broker spread snapshots: **1080** (was 95 at v53.2 — +985 fresh). Per-symbol stats (points): {"?": {"n": 28, "med": 6.0, "p95": 15.0}}
- Latency: n=1019 med=51.1ms (carried 46.5ms from v53.2 BC5).
- Cost model carried (rt-only formula + reprice algebra, conservative; cost_model_broker.json committed). **TCA: ENQUEUED until real entries exist** (0 demo fills — honest).
- Shadow re-run: shadow engine live on real quotes (SA0/SA1 evidence); equity 2936.7721 dd 2.3131%.

## Verdict
REFUSE stands (portfolio + unlock + defense). CAPITAL locked. No bar lowering. Counters monotonic; rc=7 LOCKED.

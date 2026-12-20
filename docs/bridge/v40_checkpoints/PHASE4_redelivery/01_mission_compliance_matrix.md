# PHASE 4 (v40) REDELIVERY — MISSION COMPLIANCE MATRIX (IA..IH -> committed evidence)

Message missions mapped to committed evidence: the ORIGINAL v40 BA cycle
(2026-12-18 13:19-13:56Z, same checkpoint path) where it pioneered the work, the
PHASE 3N (v39) cycle-1 (2026-12-20 12:04-12:40Z, `docs/bridge/v39_checkpoints/
3N_cycle1/`) which delivered the full deep-research continuation, and live monitor
refreshes at 16:28-16:29Z this cycle (`02_monitor_refresh.md`).

| Mission | Message target | Committed evidence (path / commit / utc) | Verdict now |
|---|---|---|---|
| IA0 rebuild deploy | verify device recovery; else verify + owner-pending | probe re-run `data/forward/reports/v46_ia_probe.json` (16:28:57Z: DARK 53.78h, origin==HEAD `8efce46` pre-push state, ahead 0/behind 0); runbook `deploy/REBUILD_RUNBOOK_v44.md`+`deploy/rollback.md` | **OWNER-GATED** (DEPLOY REBUILD re-logged; never faked R51) |
| IA1 device health post-rebuild | 10 assertions | checklist carried (`docs/bridge/v39_checkpoints/3N_cycle1/01_IA0_IA5_device.md` IA1) | UNVERIFIABLE_SANDBOX (device dark) |
| IA2 shadow child start | config+launch | config verified in-repo (rc=7 gate, risk manager, kill-switch, sha256-chain journal); device launch PENDING_DEVICE_RUN | PENDING_DEVICE_RUN |
| IA3 sustained shadow >=24h OR >=100 signals | REAL broker demo quotes (R72/R52) | DEVICE-side PENDING_DEVICE_RUN. SANDBOX arm cumulative **240 signals = 32 fills + 208 skips** (>=100 crossed sandbox-arm-only); journal **512 lines chain verified**; equity 2962.8811, max DD 1.4447%, halted=False; earlier sandbox-proven era (72sig/31fill) carried per message STATE | SANDBOX MET / DEVICE PENDING |
| IA4 shadow P&L verification | audit + chain | accounting audit PASS 240=32+208, 1:1 inbox keys, chain verified (`01_IA0_IA5_device.md` IA4) | PASS (sandbox; disclosed) |
| IA5 fill stats | rate/latency/slippage/triggers | distributions carried from committed 3M artifact (fill-rate 26.7% of 120-signal soak; hold mean 54.1 / max 208 bars); 3N extension 0 new fills (all risk-skipped) | CARRIED |
| IB1 gate-fire monitoring H34/A/E/F/K (+AA) | on CONFIRM deliver dossier+PROPOSE | monitor `scripts/v313l_gate_monitor.py` re-run 16:28:58Z — **NO FIRE** (0 cells n>=30; AA/AB/AC/AD UNBOUND n=0 lesson-26); machinery armed (R50/R25) | NO FIRE (honest) |
| IB2 auto-dossier delivery | on CONFIRM | prebuilt dossiers T-001/H34-001 (`docs/bridge/v45_checkpoints/GB5_dossiers/`); no CONFIRM => no delivery | ARMED |
| IB3 on A REJECT | pre-staged retirement verbatim | A-017853 auto-REJECT pre-declared v39.1 (DD-breach), fires ONLY at first live n>=30 checkpoint (R50); BA5 power table: A-017853 expR -1.96R HOPELESS-negative | ARMED (state-side) |
| IB4 gate distances daily | distances + honest ETA | refreshed 16:28:58Z: A-017853 n=11 dist=19 eta 2026-12-29; E-024378 n=5 dist=25 eta 2027-01-17; F-003/F-005 n=2 eta 2027-01-03; H34-001 n=2 dist=28 eta 2026-12-28; K-001 n=1 dist=29 eta 2027-01-06 (device-active-day ETAs; day-for-day slip while dark) | DELIVERED |
| IC1 regime atlas v6 | HMM/GMM clustering + expectancy | ORIGINAL v40 BA2: **GMM(3) fit-causal + HMM(4)** (smoothing disclosed) — XAU regimes quiet/trend/strong occ 50/34/16%, ADX 19/30/46, dwell 20.5/9.5/14.8 (`BA2_regime_atlas.md`, commit `2b6565e`); 3N: deterministic ADX-state class (prereg `8baf3e2a0a1ce901` BEFORE run `6567a11`) | MET (atlas lineage committed) |
| IC2 regime-aware variants, 2-3 enqueued | pre-reg; gates; enqueue | **Track AD 2 cells ENQUEUED** (spec `df66400fd5c96e27`, `data/preregistration/trackad_cells_v49.json`) — target 2-3 => 2 **MET** (3N IC, 12:20Z today) | MET (2) |
| IC3 transition analysis | transition model | dwell+transition committed in 3N IC (`03_IC_regime.md`, `data/battery/v49_nc_regime.json`) + BA2 dwell/transition fields | CARRIED |
| IC4 persistence study | dwell-time distribution | BA2 dwell 20.5/9.5/14.8 + 3N IC persistence committed | CARRIED |
| ID1-ID4 microstructure v6, 2+ enqueued | pre-reg; gates; enqueue | ORIGINAL v40 BA3: 13 BH-survivors (12 U1 mechanical persistence disclosed; stage2 0/8 => NO Track U enqueue); 3N: 6 NEW families NK-NP (prereg `0a3e5fb` BEFORE run) => **0/288 HONEST ZERO** (4th consecutive; cum 1,008 gated variants, 2 enqueued lifetime) | HONEST ZERO |
| IE1-IE6 portfolio | pre-reg if ruin passes; else refuse | ORIGINAL v40 BA6: tails LOCKED + correlated-ruin MC 20k (XAU-XAG lambda 0.313 df6; BTC-ETH 0.525); 3N IE: FULL ledgers 16/139 trades, **p_ruin 0.9045 10k => HONEST REFUSE** (INSENSITIVE; message's 0.813 was the earlier pool) | HONEST REFUSE |
| IF1-IF5 risk | VaR/CVaR/stress/ratios | 3N IF: byte-identical re-verify except utc+delta — VaR99 4.0349R, CVaR99 6.7551R; black-swan/regime-shift/corr-break blocks (corr-break bound DD 818.61%); BA6 tails carried | MET (carried) |
| IG1 production E2E | verification report | canonical v2 **31/31 PASS** (device-gated pending 1 honest NOT counted) + v313l **21/21**, re-run 16:28Z | MET (sandbox) |
| IG2 demo activation readiness | locked + MOCK rc=7 | canonical MOCK rehearsal PASS 12:37Z (kill-switch FIRED DD 18.9561%>15, flatten ORDER_CLOSE, journal 37 lines chain verified, counters untouched) + rc=7 adversarial re-proof | MET |
| IG3 live readiness package | locked until CONNECT LIVE | 9 docs verified LOCKED | MET |
| IG4 rubric push | assert band or missing+plan | **77.0 UNCHANGED** (R54 recompute-as-no-op: zero new evidence since 12:33:48Z canonical); floors 80/85 NOT reached; ladder + missing+plan in `00_receipt_version_ruling.md` R2.5 | SHORTFALL (honest) |
| IG5 dashboard v4 refresh | regenerate | dashboard rebuilt 12:37Z (`docs/bridge/dashboard_v2/index.html`) with current data (shadow P&L, composition 244, risk gauges); no new data since — no-op refresh honest | CARRIED |
| IG6 playbook v10 | new findings | playbook already at **v14** (v13->v14 at 3N IG6, section 9) — EXCEEDS requested v10; no new findings since | CARRIED (exceeded) |
| IH1 day-30 contingency | 2027-01-11 ladder | honest-zero ladder 4 rungs carried verbatim (`06_IG_IH_production_rubric_gates.md`); v40 BA5 power table quantifies the drought (A HOPELESS-negative; E negative at observed effect; F/K/H34 UNDERPOWERED) | CARRIED |
| IH2 decision support | forks; ruin default | G/A disposition forks committed at v40 BA9 (`abe49c1`); 7 forks restated at 3N IH6; defaults in force; ruin default = honest refuse | CARRIED |

## Notes

- Message STATE deltas disclosed in `00_receipt_version_ruling.md` R1-F3 (AA 1
  -> 10; tests 478 -> 488/0; playbook v9 -> v14; p_ruin 0.813 -> 0.9045;
  scenarios 48 -> composition 244).
- No research re-runs this cycle: R10/R13 + zero new data while device dark.

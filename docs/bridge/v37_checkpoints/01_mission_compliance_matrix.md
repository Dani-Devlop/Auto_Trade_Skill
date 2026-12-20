# 3N REDELIVERY — MISSION COMPLIANCE MATRIX (IA..IH -> committed evidence)

Every v37 mission item is mapped to its committed evidence. Cycle-1 evidence was
produced 2026-12-20 12:04-12:40Z (commits `fe8077c`..`6a3e9c7`); live monitors were
re-refreshed at 14:10Z this cycle (`02_monitor_refresh.md`).

| Mission | Message target | Committed evidence (path / commit / utc) | Verdict now |
|---|---|---|---|
| IA0 rebuild/rotate deploy | verify device recovery; else verify + owner-pending | `docs/bridge/v39_checkpoints/3N_cycle1/01_IA0_IA5_device.md`; probe re-run `data/forward/reports/v46_ia_probe.json` (14:10:18Z: DARK 51.46h, origin==HEAD `6a3e9c7`, ahead 0/behind 0); runbook `deploy/REBUILD_RUNBOOK_v44.md`+`deploy/rollback.md` | **OWNER-GATED** (REBUILD/ROTATE NOW re-logged; never faked R51) |
| IA1 device health post-rebuild | 10 assertions | checklist carried verbatim in `01_IA0_IA5_device.md` IA1 | UNVERIFIABLE_SANDBOX (device dark) |
| IA2 shadow child start | config+launch | config verified in-repo (rc=7 gate, risk manager, kill-switch, sha256-chain journal); device launch PENDING_DEVICE_RUN | PENDING_DEVICE_RUN |
| IA3 sustained shadow >=24h OR >=100 signals | REAL broker demo quotes (R52) | DEVICE-side PENDING_DEVICE_RUN (sandbox never substitutes). SANDBOX arm cumulative **240 signals = 32 fills + 208 skips** (>=100 crossed sandbox-arm-only); journal **512 lines chain verified**; equity 2962.8811, max DD 1.4447%, halted=False; +120 soak all risk-manager-skipped (118 DAILY_CAP + 2 LOSS_PAUSE, cap persisted same-day) | SANDBOX MET / DEVICE PENDING |
| IA4 shadow P&L verification | audit + chain | accounting audit PASS 240=32+208, 1:1 inbox keys, chain verified (`01_IA0_IA5_device.md` IA4) | PASS (sandbox; disclosed) |
| IA5 fill stats | rate/latency/slippage/triggers | 3N extension 0 new fills; distributions carried from 3M artifact (fill-rate 26.7% of 120-signal soak; hold mean 54.1 / max 208 bars) | CARRIED |
| IB1 gate-fire monitoring | on CONFIRM deliver dossier+PROPOSE | monitor `scripts/v313l_gate_monitor.py` re-run 14:10:19Z — **NO FIRE** (0 cells n>=30); machinery armed (R50/R25; no PROPOSE without fire) | NO FIRE (honest) |
| IB2 auto-dossier delivery | on CONFIRM | prebuilt dossiers T-001/H34-001 in repo (`docs/bridge/v45_checkpoints/GB5_dossiers/`); no CONFIRM => no delivery | ARMED |
| IB3 on A REJECT | pre-staged retirement verbatim | A-017853 auto-REJECT pre-declared, fires ONLY at first live n>=30 checkpoint (R50) — monitor never pre-applies | ARMED (state-side) |
| IB4 gate distances daily | distances + honest ETA | refreshed 14:10:19Z: A-017853 n=11 dist=19 eta 2026-12-29; E-024378 n=5 dist=25 eta 2027-01-17; F-003/F-005 n=2 eta 2027-01-03; H34-001 n=2 dist=28 eta 2026-12-28; K-001 n=1 dist=29 eta 2027-01-06 (device-active-day ETAs; day-for-day slip while dark) | DELIVERED |
| IC1-IC4 regime research | atlas + 2-3 enqueued | deterministic ADX-state transition-timing N=48 (prereg `8baf3e2a0a1ce901` commit `6567a11` BEFORE run) => 2 BH-FDR survivors => Track AD 2 cells ENQUEUED (spec `df66400fd5c96e27`) — target 2-3 => 2 **MET**; atlas+dwell+transition committed (`03_IC_regime.md`, `data/battery/v49_nc_regime.json`); IC5 honest defer (zero overlap coverage) | MET (2) |
| ID1-ID4 microstructure | 2+ enqueued | 6 NEW families NK-NP (prereg `0a3e5fb` BEFORE run) => **0/288 HONEST ZERO** (4th consecutive; cum 1,008 gated variants, 2 enqueued lifetime; Track AE NOT created) (`04_ID_micro.md`, `data/battery/v49_nd_micro.json`) | HONEST ZERO |
| IE1-IE6 portfolio | pre-reg if ruin gate passes; else refuse | FULL ledgers 16 tracks/139 trades; 90d corr + clusters + weights carried; **10k MC ruin p_ruin 0.9045 => HONEST REFUSE** (IE6; delta disclosed INSENSITIVE) (`05_IE_IF_portfolio_risk.md`, `data/forward/reports/v321_lc_portfolio.json`) | HONEST REFUSE |
| IF1-IF5 risk | VaR/CVaR/stress/ratios | byte-identical re-verify except utc+delta: VaR99 4.0349R, CVaR99 6.7551R; black-swan/regime-shift/corr-break stress blocks (corr-break bound DD 818.61%); Sharpe/Sortino/Calmar; IF5 descriptive allocation (`05_IE_IF_portfolio_risk.md`, `data/battery/v33_ib2_risk.json`) | MET (carried) |
| IG1 production E2E | verification report | canonical v2 **31/31 PASS** (device-gated pending 1 honest NOT counted) re-run 14:10Z; v313l inventory **21/21** (`data/forward/reports/v33_ic2_production_check.json`, `v313l_production_check.json`) | MET (sandbox) |
| IG2 demo activation readiness | locked + MOCK rc=7 | canonical MOCK rehearsal PASS 12:37Z (kill-switch FIRED DD 18.9561%>15, entries blocked after halt, flatten via ORDER_CLOSE, journal 37 lines chain verified, counters untouched) + rc=7 adversarial re-proof; helper shortfall disclosed (45/50 tooling note) | MET |
| IG3 live readiness package | locked until CONNECT LIVE | 9 docs verified LOCKED | MET |
| IG4 rubric push | assert band or missing+plan | **77.0 UNCHANGED** (R54; recompute-as-no-op: zero new evidence since 12:33:48Z canonical — identical inputs, identical output); floors 80/85 NOT reached; ladder + missing+plan in `00_receipt_version_ruling.md` R2.4 | SHORTFALL (honest) |
| IG5 dashboard refresh | regenerate | rebuilt 12:37Z (`docs/bridge/dashboard_v2/index.html`); no new data since — no-op refresh honest | CARRIED |
| IG6 playbook update | new findings | playbook v13->v14 section 9 committed 12:37Z (`docs/playbook.md`); no new findings since | CARRIED |
| IH1 day-30 contingency | 2027-01-11 ladder | honest-zero ladder 4 rungs carried verbatim (`06_IG_IH_production_rubric_gates.md`) | CARRIED |
| IH2 decision support | forks; ruin default | 7 decision forks restated, defaults in force; ruin default = honest refuse | CARRIED |

## Notes

- The v37 STATE's "tests 478/0" is the pre-AD count; current canonical count after
  Track AC/AD parity tests is **488/0** (recorded in rubric lineage + 3N FINAL).
- The v37 STATE's scenario list (48 scenarios, W_37) is the pre-3N-mining snapshot;
  current composition is **244 cells** (W37+V46+X2+AG3+Y59+AA10+AB1+AC25+AD2+Z2),
  pinned by `data/forward/reports/v39n_registry_sync.json` EXPECTED_TOTAL 228
  registry rows (drift vs stale device state recorded, expected until redeploy).
- No research re-runs this cycle: R10/R13 + zero new data while device dark.

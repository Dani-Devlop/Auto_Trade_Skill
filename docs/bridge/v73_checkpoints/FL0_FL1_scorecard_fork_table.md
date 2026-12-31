# v73 FL0 SCORECARD + FL1 FORK TABLE (cycle close 2026-12-31, SSH-dark disclosed)

## FL0 — real results (numbers verbatim from pre-dark harvest runs; sources committed 0e46948/7f2b8ba)

| dimension | result | source |
|---|---|---|
| Mining unique evaluated (pooled v68/v70/v70v2/v712/v75md) | **19,707** | data/research/v73_mining_results.json (device; numbers in TRUST_DOSSIER_v17) |
| Mining binding-bar passers | **188** (bar UNCHANGED 55/1.5/15/n30) | same |
| MD5 triage passers (triage-only 0/1.3/20/0.45) | 431 | same |
| v75 MD leg partial harvest | 3,410 evaluated → 39 binding passers ENQUEUED_WF; zero-delete ledger 5,811 lines; BH-FDR 9/2,425 q<=0.05 (disclosed normal-approx) | v75_md_harvest.json + watch_done.log |
| MD leg status at close | IN FLIGHT toward 12,000 (resume-safe); MF leg (12,000) queued; chain self-terminating | v75_mine_chain.sh |
| WF carried (OD0) | 140 evaluated / 28 gate-passers / CSCV PBO 0.0 / 26/28 artifact-grade / SPA honest non-rejection p~0.49-0.52 | v75_spa.json |
| WF-new (enqueued passers) | launched pre-dark (purged+embargo OD0-exact folds, crash-fixed, resume-safe); post-dark state on device disk | v73_wf_new.json |
| Repair ladder | prereg 9ff28d387e591548 committed BEFORE run; 200 cells selected (pool 13,898); launched pre-dark; post-dark state on disk | v73_repair_plan.json + v73_repair_results.jsonl |
| Paper-feeds fills | forward_execution n=9 (wr 0.5556 pf 0.7455 exp_R -0.4024, V8 rung 0.001) + track forward trades (f12 g11 k5 h34-11 aj18 ak60 ao14 db5 a12); demo fills **0 HONEST**; first demo fill PENDING verbatim (MT5 tier WAITING carried) | counters.json + v73_paper_fills.jsonl |
| Learning (FE) | demo_tests=0 → no TF/SL/TP tuning this cycle; retire dormant; scale @100 pending | ladder_counters.json |
| Knowledge (FG) | 204 templates (sha16 daf09d1ace9dad6a); 12,000+12,000 candidates non-overlap | v73_knowledge_results.json |
| Research (FF) | regime GMM-EM 40/42; lead-lag 5 pairs; seasonality; funding/events/ensemble HONEST ZEROS; meta-label thin NOT promoted; confirmatory insufficient-WF honest zero; decay carried | v73_research_results.json |
| Portfolio (FH) | CAPITAL LOCKED → REFUSE governing change (carried v45 + correlated-ruin MC 20k) | v73_portfolio_refresh.json |
| Defenses (FI) | cost-floor enforced (edge<=2x cost rejected, fail-closed); thresholds UNCHANGED (LIVE 0.65 / DEMO 0.45); 6F map carried | v73_defenses_results.json |
| Observability (FJ) | evidence set 11 files (source paths embedded); audit ledger 173 entries at pre-dark; dashboard refresh committed | v73_observability.json |
| Tests (FK0) | **959 passed / 0 failed** fresh-clone sandbox canonical (420.21s; env pins disclosed: device-domain series restore + core.abbrev 7) | sandbox run |
| Rubric (FK1) | 77.0 canonical UNCHANGED (recompute-as-no-op) | carried R54 |
| Counters | fwd_demo=0; 8,125,655 replays NEVER summed; pass-set=0; rc=7 LIVE LOCKED | counters.json |

## Device-plane incident (verbatim)

- ~13:09Z: SSH plane went dark (TCP open, banner reset) on reseau.proxy.rlwy.net:36034 AND carried yamabiko.proxy.rlwy.net:57900; VNC answers RFB → container alive; slim greeter showing → X session not logged in (container restart OR session logout — undetermined without exec).
- GUI recovery attempts 1-10 via VNC automation: login submitted = FAILED repeatedly; mechanics disclosed (click-focus works on username, NOT password field; tab does not switch fields; enter resets greeter; ghost-keystroke contamination from retried sends observed). No password guessing beyond the delivered .sshpw value (R87/R94 held). Desktop login PENDING_OWNER or SSH-plane recovery.
- Consequence: device-side background jobs state UNKNOWN post-dark (alive if session-crash-only, dead if container restart); all runs are RESUME-SAFE by design (grid skip-evaluated, ladder skip-attempted, wf skip-completed, watcher baseline-corrected).
- Recovery runbook (next prompt, idempotent): `sh device_run/v73_recover_fk_fl.sh` → relaunch-if-dead (chain/ladder/wf/watcher/engine/watchdog) → FK1 audit append + secret-scan → FK4 red-team subset → FK5 chaos → evidence commit + FL finalize + TG.

## FL1 — FORK TABLE (no auto-decide; owner words required)

| fork | trigger word | effect | evidence basis | risk |
|---|---|---|---|---|
| KEEP-PAPER-ARMED | KEEP-PAPER-ARMED | paper-feeds + watchers continue; next prompt harvests final mining/ladder/wf counts | dispatcher was ACTIVE pre-dark | none (paper only) |
| SCALE_UP_ACK | SCALE_UP_ACK | FE2 scale proposal @100 actionable AFTER gate | demo ladder n=0 | premature scale |
| ROTATE | ROTATE NOW | rotate ALL credentials incl. desktop/SSH pw (exposed in VNC cleartext this cycle) + leaked-in-history MT5_LOGIN + owner chat-id | this incident | service re-auth |
| RE-LOCK | RE-LOCK | re-assert LIVE rc=7 lock (already locked) | counters.json | none |
| ACCEPT_HONEST_ZERO | ACCEPT_HONEST_ZERO | zero pass-set formally accepted; binding bar stays | PASS SET = 0 | none (honest) |
| STOP | STOP_CAMPAIGN | stop all device processes | FL2 | loses forward feed |
| SSH/DESKTOP restore (queued) | owner-side Railway SSH service restart OR one-time VNC desktop login | restores exec → recovery runbook runs | this checkpoint | minimal |

Honesty: no fabricated metrics; every number above traces to a committed artifact or device file; binding bar 55/1.5/15/n30 UNCHANGED; LIVE rc=7 locked forever until separate owner word; no scheduled tasks created (R97; device crontab = base-image defaults only).

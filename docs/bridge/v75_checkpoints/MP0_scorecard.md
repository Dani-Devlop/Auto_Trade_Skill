# MP0 SCORECARD (v75 PHASE 10A-MEGA) — 20261231T123535Z (honest, verbatim-traceable)

| item | state | proof |
|---|---|---|
| wine-restore (RA/MB) | DONE: wine-11.21 via chroot wrapper; MB6 1920x1080 screenshot; bundle durable | MB2_MB3_wrapper.md; MB4_boot_bundle.md; MB3_wine_version.txt |
| headless-attach (RB/MC) | WAITING verbatim: config-login ignored x2 encodings; .chr injection ignored x2 (MQL5/Logs empty); no PONG; NO retry storm | MC_config_login_ea_attach.md |
| bridges PONG | 15557/15558 NO PONG (Again) verbatim | same |
| EA badges | not attachable headless on MT5 6416/wine 11.21 (silent ignore); owner ask queued, zero actions required | tier file v75_mt5_tier.json |
| paper-feeds (MI) | ACTIVE single-instance; per-minute; emitted=0 (holiday-thin, series_missing 4 disclosed) | MI_paper_feeds.md; engine_state.json |
| demo fills (RC/MJ) | 'signal pending, order not placed' verbatim; ladder n=0; no fabricated fills | MJ_first_fill.md; decisions.jsonl |
| ladder (MJ5) | demo_tests=0 wins=0 expectancy n/a (milestone not evaluable at n=0) | ladder_counters.json |
| mining (MD) | prereg 12,000 MD (sha pinned); partial 2,401+ evaluated; 30 binding-bar passers ENQUEUED_WF (registry unchanged); BH-FDR 10/1722 disclosed | v75_md_harvest.json; v75_md_enqueue.jsonl |
| mining (MF) | library 204 templates prereg-first; 12,000 MF candidates; grid queued behind MD (bounded 240min leg) | v75_mf_mining_prereg.json; chain log |
| repair (ME) | REPAIRABLE ladder = carried state (13,654 REPAIRABLE; attempts resume next cycle; no new repairs this cycle — capacity went to mining breadth) | LE_science_state.md carried |
| walk-forward (MG) | od0 carried 28/140 + CSCV PBO 0.0 verify-only; coverage 50+42+28, 3 gap disclosed; SPA honest non-rejection p~0.49; BH-FDR recompute 89/140 | v75_spa.json; v75_wf_coverage_audit.json |
| entry-quality (MH) | confluence prereg-pinned 0.10/0.05; thresholds 0.65/0.45 UNCHANGED; 56 advisory scores (42/10 pass) | v75_entry_scores.json |
| defenses/cost-floor (MM) | cost-floor pins 4/4; 6F map honest (2 NOT-WIRED disclosed) | v75_defenses_map.json; test_v75_cost_floor |
| tests (RD0/MN0) | 959 passed / 0 failed (origin 576def1, 425.62s, modern-python clean checkout) — carried 947/0 reconciled: 3 env failures root-caused verbatim (repo-work sys.path shadow x2 + EURGBP gap) -> conftest hygiene + 81-script ROOT repair committed | MN0 commit 576def1 |
| audit (RD1/MN8) | seq166-171 appended, chain verified (172 lines); rubric 77.0 UNCHANGED (single blocker OWNER ROTATE) | v36k_ledger.jsonl |
| dossier | v16 additive layer | TRUST_DOSSIER_v16.md |
| counters | fwd_demo=0; 8,125,655 replays NEVER summed; pass-set=0; rc=7 LIVE locked | counters.json |
| watchers (MP5) | mine chain (240min/leg), watchdog 24h, engine 24h, v70_watch 24h — bounded, self-terminating, no cron (R97) | forward_state/logs |

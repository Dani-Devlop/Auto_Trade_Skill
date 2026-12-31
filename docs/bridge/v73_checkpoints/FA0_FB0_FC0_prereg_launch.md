# v73 FA0/FB0/FC0 — PREREG-FIRST + LAUNCH (2026-12-31T13:02:52Z)

## FA0 prereg-first (carried, verified this cycle)
- Mining preregs committed BEFORE runs: 885349dc (library 204 templates sha16 daf09d1ace9dad6a; 12000 MD + 12000 MF candidates) then d28c8915 (prereg semantics aligned to v712 contract: candidate.prereg_sha16 == sha16(prereg json); pins rewritten accordingly).
- Chain runner `device_run/v75_mine_chain.sh` (MD 240min -> MF 240min, R97 self-terminating).
- Incident disclosed: two chain completions at 11:23:49Z/11:24:45Z rc=1 — MF leg hit prereg drift (pin b64cd8bc323d7aaa was the OLD candidate-file sha semantics). FIXED by d28c8915 BEFORE the current chain launch (12:35Z): current MF pin f95ae346e1e2c401 == sha256(file)[:16] verified. Current chain MD leg progressing (verified chunks in /root/forward_state/logs/v75_mine_md.log).
- MD partial harvest (12:34:31Z): 2401 evaluated -> 30 binding-bar passers ENQUEUED_WF (dedup, zero-delete ledger append); re-harvest at chain completion via bounded watcher.

## FB0 walk-forward launch
- `scripts/v73_wf_new.py`: purged+embargo WF (OD0-exact folds carried from v573 wa1; NO re-tuning) on ALL enqueued binding-bar passers (MD now; MF when its leg completes). BH-FDR + disclosed SPA. Output data/research/v73_wf_new.json. Budget 45min/call, resume-safe. Bounded watcher re-runs it at chain completion.

## FC0 repair plan prereg-first (NEW this commit)
- `docs/preregistration/v73_repair_plan.json` + `.sha16` (sha16 = 9ff28d387e591548): 200 repairable cells selected by disclosed proximity from carried grids; 5 rungs (tf_shift/regime_filter/session_filter/entry_confluence/param_tune); promotion ONLY = rung passes binding bar while base does NOT (no bar lowering). Committed BEFORE ladder launch.
- `scripts/v73_repair_ladder.py` engine-exact (v68_grid helpers), budget 95min, resume-safe.

## FD0-FD3 carried state verified (device probe)
- Dispatcher ACTIVE: /root/forward_state/v70_dispatch state.json dispatched=[], open_positions=[], decisions.jsonl ticking "signal pending" each 60s cycle (engine cycle 216 at 12:50Z).
- Paper-feeds: forward_paper_trades=9, track forward trades carried (f=12,g=11,k=5,h34=11,aj=18,ak=60,ao=14,db=5,a=12); forward_demo_trades=0 honest; never-summed law intact.
- First demo fill: PENDING verbatim (carried MJ checkpoint; MT5 tier WAITING — config-login and .chr attach silently ignored by MT5 6416 on wine 11.21; bridges down; paper tier unaffected R274; no retry storm MC3/MC11).
- Entry-quality thresholds pinned: DEMO 0.45 / LIVE 0.65 (advisory_only=true, carried MH).
- Ladder counters: demo_tests=0, wins=0, losses=0 (idempotent recompute, historical NEVER summed).

## Launch record
- Scripts deployed: v73_repair_ladder.py, v73_wf_new.py, v73_harvest.py, v75_mf_harvest.py, v73_watch_done.sh (bounded 9h self-terminating completion watcher, R97-compliant).
- Launches: repair ladder (nice 10, budget 95min), wf_new (nice 10, budget 45min), watcher (waits V75_MINE_CHAIN_DONE -> md/mf harvest + wf_new + final v73_harvest --final).
- Evidence aggregate: scripts/v73_harvest.py writes v73_mining_results.json, v73_wf_results.json, v73_paper_fills.jsonl, v73_paper_feeds.json, v73_learning.json, v73_research_results.json, v73_knowledge_results.json, v73_portfolio_refresh.json, v73_defenses_results.json, v73_observability.json (all values verbatim from device artifacts, source paths embedded).

# v46 TA0+TA1 — KILL-SWITCH CLEAR (R99/R107) + EXECUTOR RESUME

Owner words (verbatim): "KILL-SWITCH CLEAR PER RUNBOOK (apply DD-breach rejections verbatim; KEEP BAR)"

## Fire evidence (device-verified, matches owner message exactly)
- TRACKK-001-ML-SHORT-XAUUSD: n=68, dd_at_rung 16.87% > 15.0 (v39.1 P1, R50 live cross) — kill_switch_state.json FWD_DD trigger 2026-12-23T11:06:06Z; cells_v14 last row n=68 (current max-dd 22.12% — worse, disclosed)
- V10-019296 n=51 dd 48.29% + V10-022762 n=44 dd 72.38% — carried from v44 R99 (retirements.json r99_* provenance preserved untouched)

## Actions (state-side only; rc=7 lock intact; fwd_demo=0)
1. retirements.json device-side UPDATED atomically: +track_k [TRACKK-001-ML-SHORT-XAUUSD], r46_* provenance (owner words verbatim), fire evidence embedded; R107 persistence (survives restarts; executor + evaluator read it every cycle)
2. RB-4 runbook: KILL file absent; v45_kill_switch.py --clear --reason "<owner words verbatim>" -> active:false; evaluator --run -> "no trigger; state clean" (3 rejections verified)
3. Executor R107 post-filter PATCH (scripts/v14_executor.py, commit d149e79): retirement exclusion applied to EVERY track (v44 checked only C inline + A via retired_a — the K-track loop lacked the check, the retired cell kept accruing: THE STICK ROOT CAUSE, disclosed verbatim). Evidence: "v46 R107: cell TRACKK-001-ML-SHORT-XAUUSD RETIRED ... NOT selected" + "241 scenarios (... K 1 ...)" verbatim in executor.log 11:25:00Z/11:26:03Z.
4. kill-switch re-armed: FWD_DD 15% bar UNCHANGED on every non-retired cell; SHADOW_DD now reads BOTH state-tree AND live repo-tree shadow records, fires on the worse (stale-read disclosed + fixed; test-caught hermeticity fix e6ec8ab).

## Composition arithmetic (disclosed verbatim)
Owner arithmetic "239 = 242-3" double-counts the two C-cells already retired in v44: 242 was ALREADY post-RA3 (= 244 pre-RA3 minus 2). Post-TA0 pool = 241 = 244 - 3 rejections applied (2 carried + 1 new). Counters monotonic; frozen cells never rewritten; binds unchanged; fwd_demo=0; historical 8,125,655 never_summed=true intact. Evidence: executor.log 11:26:03Z; counters.json generated_utc 2026-12-23T11:29:51Z track_k_cells_forward {TRACKK-002: 8}.

Audit: v36k_ledger seq 84 (TA0 clear), 85 (R107 post-filter), 86 (mirror integrity) — chain verified.

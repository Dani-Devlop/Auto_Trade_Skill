# v70.2 OA — RESUME ADJUDICATION + MERGED-SCRIPT PREP (sandbox-side) 2026-12-30T16:0xZ

Owner prompt: PHASE 9A-FINISH (v70.2). Platform killed the v70.1-CONT sandbox
pre-device-session; ALL committed science carried (R250 verify-only). This
mission = OA0 adjudication + OA1 merged-script prep + OA2 pre-flight smoke.

## OA0 origin re-adjudication (verify-only, no re-runs)

| Item | Carried | Verified | Evidence |
| --- | --- | --- | --- |
| origin HEAD | >= f199563 | PASS EXACT | fetched origin/main = f199563 (12:46Z); 205b1c9 NA0, 19f3715 NB0+NB1, f160f6c NA2, 8fb2317 NB2, bcb115a NC2, 9bb7a2c ND1, f199563 NG0 all in history |
| registry v2 | 93 entries (90 par EXACT + 3 pass-set-window) | PASS | v70_paper_allowlist_v2.json counts {entries:93, par_exact:90, par_mismatch:0, par_missing:0, par_passset_window:3, pass_set_added:3, dual_ladder_cells:2} |
| audit chain | seq160 canonical | PASS | v36k_ledger.jsonl seq160 tail = v701_ng0_full_pytest_and_secret_scan; helper verify() re-run at OF1 |
| tests | 947/0 | PASS (log) | committed NG0 evidence; re-run gated to OF0 |
| MD prereg | 336725eda6c9d18a / 14,306 candidates | PASS | knowledge_candidates_v70.jsonl 14,306 rows all prereg_sha16 == pinned |
| spot-check TRACKAS-017 | (carried repair ladder) | not re-run | repair_ledger committed at 0a248cd (R250) |

## GRID3 divergence disclosed VERBATIM (NA0 divergence-1 class)

- f199563 committed `grid_v70_results.jsonl` = 4,594 rows (3,540 valid + 1,054
  error rows), **21 bar_pass=true**.
- `v701_grid3.log` (mtime 14:43Z) witnesses completion of the remaining todo:
  `done: eval=5782 bar=85 missing=56 conf=24 elapsed=3128s` (bar=85 is the
  CUMULATIVE bar-passer count; conf=24 confluence-rung).
- The ~14,250-row final file was never committed and did not survive the kill.
  **The log is the only witness. No fabrication of lost rows.**
- The killed session's uncommitted fixes are likewise not recoverable. They were
  RECONSTRUCTED in-tree, each disclosed in code comments:
  1. `v10_battery.load_series` loader-glob: crypto singles `{sym}_{tf}.csv.gz`
     in `data/historical` never matched `_*` glob (witnessed by the committed
     96 x series_missing_BTCUSDT_h1 error rows) -> additive CRY fallback; FX
     per-year matching unchanged. Post-fix: BTCUSDT h1 n=17,160 loads.
  2. `v68_grid.prim_key` + `spec_params`: candidates carry `p_*` fn-names while
     PRIMITIVES/registry keys are unprefixed -> alias fn-name->key + canonical
     `p2b_registry.P` spec-default merge under candidate params (engine-exact).
  3. `v68_grid.EXIT_BY_STYLE["sess"]="R3"` (session ORB/momentum = momentum
     family exit), prereg sha16 unchanged.
- DETERMINISM CHECK EXACT: re-eval of
  KN70-tec-trend-ema-pullback-1-m15-all-trend-USDCHF -> n=1209 wr=0.2382
  pf=0.8080 exp_R=-0.1609 == committed grid1 row (byte-equal metrics).
- ACTION: grid re-running FROM 0 into `grid_v70_results_v2.jsonl` (grid1 file
  archived byte-exact as `grid_v70_grid1_archive.jsonl` sha16 be84593c48c6872f,
  zero delete R214), 14,306 candidates, budget 150min, nohup; achieved-vs-target
  disclosed at budget-stop; deterministic re-computation from the same prereg'd
  inputs (not a re-tune; gates frozen).

## OA1 merged device script

`scripts/v702_device_merged.sh` (syntax-checked; ONE ssh session, R257/R260):
S0 probe -> S1 git pull device-wins (best-effort; payload install governs exact
bytes) -> S2 sha-verified install (dep_* no-overwrite-if-differ R214; installed
files archived .bak_v702) -> S3 py_compile -> S4 bridge PONGs pre -> S5 engine
smoke --once (flood-guard) -> S6 EA v2 compile (as-is, then committed dedup
variant `mt5/ATS_BridgeV9OrderV2_dedup.mq5` for the duplicate-#property defect)
+ attach via same-basename rebuild (v1 binary backed up; cold restart
bracket-trick capturing the live cmdline; PONG must carry allow_syms>=14 +
version 9.1x else FAIL-SAFE restore v1 binary + one restart) -> S6b PONGs post
+ POSITIONS -> S7 engine loop nohup bounded 24h (pgrep guard) -> S8 dispatcher
--once on LIVE loci + watcher harvest (cp -n, never double-count) + bounded 24h
extend if dead (R261) -> S9 replay proof on isolated copy (no dispatcher on
replay = no fabricated orders) -> S10 counters monotonic + ladder init +
journal chain -> S11 data stores report -> S12 device-evidence json.

NO order is placed by the script itself; demo orders only ever come from the
watcher-driven dispatcher on valid fresh-bar signals (R262). Bridge verbs
restricted to PING/POSITIONS (read-only).

## OA2 pre-flight smoke

- bash -n SYNTAX OK.
- 21 payloads staged (472K) with sha256 manifest
  (`z4a_staging/v702_payload_manifest.sha256`): engine, dispatcher, watch,
  allowlist builder, drought A/B, registry v2 json, parity json, EA v2 as-is +
  dedup, 11 dep_* files.
- Deploy runner: R257 single-session `v701_deploy_run.py` (upload all + one
  exec), timeout 1800s.
- Grid re-run continues sandbox-side during the device window (nohup pid
  tracked; log v702_grid_resume.log).

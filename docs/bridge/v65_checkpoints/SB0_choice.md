# v65 SB0 — TOP VALIDATED PASSER CHOICE (R233 prereg-verbatim)

## Chosen cell (artifact-verified, continuity with v64 RC0 selection)

**TRACKAS-007 / XAGUSD / base V10-000507 / family `atr_trail_trend__p1__R3__long__D1BIAS` / m15 / regime=range / dir=long / bias=d1 / exit_family=R3 / intel_gate=none**

## Basis (verbatim artifact rows)

Device `/root/ats/data/battery/v573_wa_run.json` sha16 `ede5732cadd0b9f7` (verified on device
2026-12-29) == `pass_set.json.run_sha256` prefix (schema phase7-td1-passset, pass_set=4,
prereg_sha16 `b7f1691b70023fe0`). Local clone at origin/main c803801 carries the identical
artifact (same bytes, same sha16).

`bh_survivors` (4 rows, verbatim from the artifact):

| cell | base | symbol | n_test | wr | pf | exp_R | dd_pct_at_rung | sharpe_pt | thin_n |
|---|---|---|---|---|---|---|---|---|---|
| TRACKAS-013 | V10-000582 | USDJPY | 58 | 0.7241 | 7.5405 | 1.8622 | 0.62 | 1.0334 | (absent) |
| TRACKAK-015 | V10-024378 | XAUUSD | 56 | 0.8393 | 15.4025 | 1.4870 | 0.27 | 1.0543 | (absent) |
| **TRACKAS-007** | **V10-000507** | **XAGUSD** | **59** | **0.8814** | **16.3515** | **2.2841** | **0.50** | **1.7432** | (absent) |
| TRACKAK-005 | V10-017850 | XAUUSD | 15 | 0.9333 | 367.5751 | 3.8443 | 0.02 | 1.0133 | true |

Owner message ordering ("TRACKAS-013 USDJPY / AK-015 XAUUSD / AS-007 XAGUSD / AK-005
XAUUSD-thin") mirrors the bh_survivors array order and is NOT exp_R-ranked. SB0 rule
(v65 mission): "highest held-out expectancy+lowDD". Ranking NON-thin survivors by exp_R:
**AS-007 2.2841** > AS-013 1.8622 > AK-015 1.4870. AK-005 (3.8443, lowest dd) is
**EXCLUDED**: `thin_n=true` (n_test=15 < 30) — prereg n>=30 gate + v64 RC0 precedent.
DD of the chosen cell is 0.50% (lowest among non-thin survivors) — "highest expectancy
+ low DD" satisfied simultaneously. Grid row (TRACKAS-007, XAGUSD): per_fold_n=[12,47],
p_t=0.0, bar_tests=18916.

## Family definition (registry_v10 verbatim, data/scenarios/registry_v10.json)

```json
{"primitive": "atr_trail_trend", "exit_family": "R3", "dir": "long", "bias": "d1",
 "klass": "trend",
 "params": {"atr_n": 14, "layers": 1, "mult": 2.5, "pyramid": true, "stop": "atr_trail",
            "tp_r": 0, "trail": true, "trend_ema": 50},
 "parent_cite": {"anchor": 11, "b1_id": "RSO-pyramid-trailing", "book": "livermore_rso"}}
```

Scenario (V10-000507): symbol=XAGUSD, tf=m15, session=all, regime=range,
intel_gate=none. Entry-side frozen predicate: `v51_families_q.fam_cond(tag="BL",
k="d1rng_ext", ...)` (trackas_cells_v51.json sha16 `c8939121535e2e80`; BL =
200-day daily-range percentile of the d1 bar containing the entry ts >= 0.95).

## Engine path that produced the validation (engine-exact chain, R233)

`v573_wa1_engine.rows_for` -> registry retarget (symbol swap ONLY) ->
`vb.load_series(XAGUSD, m15)` -> `vb.indicators` -> `v32_ghij_gates.run_rows`
(primitive -> d1_bias_map -> apply_masks -> replay_fast(R3) -> gate_filter) ->
`filter_rows` AS track (`ffq.fam_cond("BL","d1rng_ext",...)`) -> fold_eval.
Track AS is BOUND in the forward executor: 18 AS cells, as_bound
2026-12-24T11:05:24Z (executor log verbatim 2026-12-29T19:08:42Z, warmup=600).

## SB0 decision

BUILD v14_retarget FOR **TRACKAS-007 / XAGUSD** (base V10-000507). No re-ranking,
no parameter change, no re-mine — prereg-first, R233 faithful port. Committing
BEFORE the engine build (R13 prereg discipline).

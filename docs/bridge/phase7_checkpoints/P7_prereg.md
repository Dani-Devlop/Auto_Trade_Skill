# PHASE_7_FINAL — WALK_FORWARD + TINY_SIZE_DEMO — PREREGISTRATION (P7-PREREG)

Cycle opened: 2026-12-29T06:40Z. Committed BEFORE any data download or evaluation (R13 prereg-first).
Owner words logged VERBATIM: `ACCEPT_WALK_FORWARD` + `TINY_SIZE_ACK`.

## 0. BASELINE ADJUDICATION (honesty R51, no fabrication)
- TRUE origin/main at cycle open: `a6b3844` (2I-v14 forward checkpoint, 2026-12-29T06:36:11Z, pushed by device pusher).
- Session-summary claims of "v58 VH4 FINAL / rubric 88.5 / audit seq 150 / pytest 862 / fwd=9" were **NOT FOUND** anywhere in origin history (git log --all) — disclosed verbatim; they are NOT used as baseline.
- Canonical baseline used: repo working tree == origin `a6b3844`; `data/forward/counters.json`: hist replays **8,125,655**, fwd_demo_trades **0**, never_summed **true**, Track B RETIRED (frozen n=35); pass-set **0**; rc=7 **LOCKED**; rubric 77.0; audit ledger `data/forward/audit/v36k_ledger.jsonl` 82 entries (last seq 81).
- Device probe (SSH read-only 06:38Z): alive (pipeline_loop 9 children, pusher 300s, heartbeat fresh), MT5 `terminal64` **NOT running**, bridge 15557 **down**, wine drive_c present, disk 11% used.

## 1. MISSION (owner message, binding)
- WA0: load historical data for 15 FX pairs: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, NZDUSD, USDCHF, EURJPY, GBPJPY, EURGBP, AUDJPY, CADJPY, NZDJPY, CHFJPY, AUDCAD.
- WA1: for each strategy, test on historical data (target 1M tests per pair × 15 pairs = 15M total).
- WA2: measure expectancy / PF / DD / win-rate / Sharpe.
- WA3: accept if expectancy>0 AND PF>1.5 AND DD<15% AND wr>0.5 AND Sharpe>1.0.
- WA4: report verdict PASS or FAIL with honest metrics.
- TD0..TD9: demo gated on WA verdict=PASS (first-confirm → pass-set unlock → rung1 → size 0.01 lot → MT5 demo connect → first tiny trade → fill log → verify non-shadow → dossier v7 → commit/push/audit).
- LN0..LN6, SC0..SC4, FN0..FN2 as specified. Telegram on every checkpoint + failures + final.

## 2. STRATEGY SET (mechanical, non-cherry-picked, frozen)
All `registry_v10.json` scenarios (`data/scenarios/registry_v10.json`) whose `symbol` is one of the 15 pairs: **12,910 scenarios** (m15 2209, h1 4180, h4 4270, m30 2130, d1 121). Each scenario = strategy preset × pair × tf × session × regime × intel-gate cell. NO selection by past performance; NO new strategies invented; NO param re-optimization (fixed registered presets — walk-forward evaluates OOS, selection-free).

Engine: **ENGINE-EXACT** reuse of `scripts/v10_battery.py` (`indicators`, `apply_masks`, `replay_fast`, `gate_filter`, `metrics_and_save`, `CostEngine`, `run_scenarios`) + `p2b_primitives` (56 primitives, unchanged semantics). Engine code is NOT modified; only data span is extended (below).

## 3. DATA (WA0) — frozen plan
- Source vendor: histdata.com free ASCII M1 (same vendor already used by the v10 battery).
- Local store `data/universe/histdata/` currently holds 2024+2025 per-tf files for 13 pairs; **NZDUSD and AUDCAD have zero local files** (gap disclosed; their registry scenarios were previously not replayable — data-only blocker, honest).
- Download plan: M1 for all 15 pairs × years 2020..2025 where missing (13 pairs × 2020-2023 = 52 files; NZDUSD/AUDCAD × 2020-2025 = 12 files; existing 2024/2025 files for 13 pairs kept untouched).
- Derived timeframes m5/m15/m30/h1/h4/d1 resampled from M1 for the downloaded years, written as `{PAIR}_{tf}_{year}.csv.gz` (ts = bar OPEN time, UTC epoch seconds, aligned `floor(ts/N)`, d1 at 00:00 UTC; columns ts,open,high,low,close,volume — format verified against existing files).
- Provenance disclosure: 2020-2023 tf files are locally resampled from histdata M1; 2024-2025 tf files are histdata direct per-tf downloads. Convention validation: resample existing 2024 M1 → m15/h1/d1 and compare against the existing direct 2024 files (tolerance 1e-5 abs on OHLC); result recorded in WA0 integrity report; mismatch ⇒ STOP-and-disclose, files not silently mixed beyond disclosure.
- Data files are **gitignored** (stay local, per V1); only integrity JSON + results are committed.
- Integrity checks per file: monotonic ts, mode(diff)==60s, OHLC sanity (h≥max(o,c), l≤min(o,c)), row-count floor 200k/year (flag lower), year-coverage table per pair → `docs/bridge/phase7_checkpoints/P7_WA0_integrity.json`.

## 4. WALK-FORWARD PROTOCOL (frozen)
- Per pair: span = [first, last] M1 bar. Initial walk-forward warmup/train = first 6 months. OOS = consecutive NON-overlapping 3-month test blocks covering span_end (blocks truncated at span_end). Embargo 24h before each block start (no trade with entry in [block_start-24h, block_start) is counted OOS; fixed presets mean no train-side selection is performed at all).
- OOS evaluation per scenario cell: trades from engine replay whose entry ts falls inside any OOS block; all metrics computed on OOS trades ONLY. Full-history battery metrics also saved for transparency but NEVER used for acceptance.
- A "TEST" (owner WA1 counting) = one M1 bar decision-evaluation inside an OOS window, counted ONCE per pair (bar-level). Secondary counter: scenario-level OOS signal evaluations (summed across scenarios), disclosed. Trade counts separate. **NEVER summed with 8,125,655 historical replays** (separate ledger, never_summed discipline holds).
- Compute-budget honesty: achieved tests/pair vs 1M target disclosed verbatim in WA4; if a pair's achieved tests < 1M target, that is disclosed as a shortfall, never silently scaled.

## 5. METRICS + ACCEPT (WA2/WA3 verbatim + carried discipline, no lowering)
Per scenario cell on OOS trades: `expectancy_R` (mean net R, cost-incl: engine per-symbol spread/swap cost model), `profit_factor` (gross win / |gross loss|), `max_dd_pct` (compounding equity 10000×Π(1+0.01·R), same as engine), `win_rate`, `Sharpe` = mean(daily net R)/std(daily net R) × √252 on OOS days zero-filled (weekday grid), `n` = OOS trades, p = one-sample t-test (scipy.stats.ttest_1samp) of net R vs 0.
- Cell PASS = (n ≥ 30) AND (expectancy > 0) AND (PF > 1.5) AND (DD < 15%) AND (wr > 0.5) AND (Sharpe > 1.0) AND BH-FDR q < 0.05.
- BH-FDR: Benjamini-Hochberg across ALL cells with n ≥ 10 (alpha 0.05), single global family of tests.
- Family (strategy) PASS = ≥2 distinct pair cells PASS (carried ≥2-symbol rule).
- WA verdict = PASS iff ≥1 family PASS; else **FAIL** (honest zero allowed and reported verbatim).
- NO bar lowering under any result. Costs included (engine cost model, net-of-cost metrics only).

## 6. TD GATING (frozen mapping)
- WA FAIL ⇒ TD0 gate not met ⇒ NO demo order, NO pass-set change (pass-set stays 0), rc=7 stays LOCKED; dossier/runbook note that TD was attempted-and-gated; FN recommendation defaults to ACCEPT_HONEST_ZERO or CONTINUE (per FN0 criteria).
- WA PASS ⇒ TD sequence: first-confirm recorded; pass-set unlock requires the WA PASS artifact + owner words already logged (ACCEPT_WALK_FORWARD + TINY_SIZE_ACK); rung1 = first-confirm + dossier v7 update; position_size = 0.01 lot ONLY; MT5 demo connect attempt via SSH (device); first trade must be a REAL signal from a WA-PASS strategy via the existing gated executor (rc=7 real-order guard honored: demo only); fill logged (slippage/latency/commission); verified non-shadow (device-side journal + counters fwd_demo_trades +1); dossier v7 + commit/push/audit.
- If MT5 cannot be started/connected: TD4-TD7 honest status WAITING_FOR_EA (documented, not fabricated); no sandbox mock counts as a demo trade (R51/R89 zero-device-credit).

## 7. LN / SC / FN (frozen as-of-cycle-1)
- LN0: monitor demo trades (win/loss/DD/expectancy) — as-of-cycle-1 count disclosed.
- LN1: DD>20% ⇒ halt demo (device-side guard). LN2: expectancy<0 after 50 trades ⇒ retire. LN3: expectancy>0 after 100 trades ⇒ consider scale-up. LN4/5: learnings + failure atlas/playbook update. LN6: commit/push/audit.
- SC0..SC4: scale-up REQUIRES owner word `SCALE_UP_ACK` — NOT given ⇒ SC1 blocked-and-disclosed; no size increase (0.01 held).
- FN0: summary report (WA results, demo performance, learnings, recommendation CONTINUE_DEMO / HALT_DEMO / ACCEPT_HONEST_ZERO). FN1: commit+push+audit+TG. FN2: await owner decision. **STOP after cycle-1.**

## 8. OPERATIONAL DISCIPLINE (carried, unchanged)
- No scheduled tasks (R97). No credential commit/print/echo (scrub guard on ledger). No auto-promotion. Shadow rc=7 guard stays. Telegram via canonical path (scrubbed messages). Audit append at FINAL via `v36k_audit` chain (seq 82) + verify. Version precedent: delayed/stale-labeled instructions = redelivery, no state rollback, no research re-runs (R10/R13).
- Randomness: none used (t-test + BH deterministic). Seed field reserved 1234 (unused).

— End of prereg. Frozen choices above are binding for the whole cycle. —

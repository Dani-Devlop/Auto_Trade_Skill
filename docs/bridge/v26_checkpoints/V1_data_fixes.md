# v26.1 V1 — DATA FIXES P1-P3 (owner word: AUTHORIZE DATA FIXES P1-P3)

Scope discipline: DATA-ONLY operational fixes. No strategy, bar, pre-registration, engine-semantics or counting change (R10). Forward context stores are warmup-only and NEVER counted (AD-017).

## P1 — wire Yahoo 15m for SI=F (XAGUSD) and CHFJPY=X

- Universe (state copy) SI=F / CHFJPY=X tfs now ["15m","1h","1d"]; v26_p1_note embedded; universe sha recorded (a89f9580625c post-edit).
- Code: fetch_yahoo now chunks windows (15m<=45d, 1h<=600d, 1d<=7000d) so resume-safe backfills never silently truncate (Yahoo caps bars/request per interval).
- Result: 11 forward day-files accrued in first cycle (yah_XAGUSD_m15_20261213..16, yah_CHFJPY_m15_20261214..16 — CHFJPY 15m feed starts 2026-12-14 on Yahoo, verbatim), plus contexts 1200 bars each.
- Cell effect: V10-022206 (CHFJPY m15) n=2, V10-022208 (XAGUSD m15) n=5 within the first post-fix hour; V10-026179 loads (0 yet).

## P2 — extend h1 context to >= 2400 (+ m15/d1 depth)

Root cause (quantified): fetch_context sized the calendar window as n_bars*TF_sec; Yahoo FX/metals trade ~24/5 with a ~1h/day COMEX maintenance gap -> measured yield 1711-1986 h1 bars per 100 calendar days. With h1 context at 1575-1692, derived h4 series had <600 pre-forward buckets -> every h4 cell returned "insufficient forward/context bars yet" (exact engine note, 6 cells) — the slow-TF starvation mechanism, now documented verbatim in commit b37c915 + ledger lesson 17.

Fix: 1.75x calendar-inflated chunked windows (24/5 + maintenance gap; 1.45x measured still ~60 bars short), dedupe by ts, trim to target, atomic rewrite, sha256-12 manifest updated, backfill_log entries kind=context_depth_fix_p2 (never_counted=true). Result (9/9 stores at target, device run 18:11:56-18:12:01Z):
- yah_{XAUUSD,XAGUSD,CHFJPY}_h1_context: 2400/2400 bars each
- yah_{XAUUSD,XAGUSD,CHFJPY}_m15_context: 1200/1200 bars each
- yah_{XAUUSD,XAGUSD,CHFJPY}_d1_context: 700/700 bars each

data/historical side verified, no change needed: FX/metals historical h1 = 11,054/11,054/11,855/11,855 (XAUUSD/XAGUSD/CHFJPY/EURUSD) >= 2400; crypto h1 17,160 bars; 66 stores intact.

## P3 — other Z1 starvation

- refresh_cot sys.path bug (--root DATA redirect broke the intel import on device): fixed to CODE_ROOT; COT forward now refreshes on device (XAUUSD 206 records, XAGUSD 112; CHFJPY unsupported verbatim — historical side merged as before).
- Sandbox-era pause gaps: backfill_log.jsonl records pause_gap_backfill entries verbatim (e.g. NEARUSDT/APTUSDT/SUIUSDT/PEPEUSDT m1 4-row gaps, still_forward=true).
- Executor numpy 1.19.5 compat: sliding_window_view shim (math-identical, A/B validated) — without it the executor failed rc=1 on device ("cannot import name 'sliding_window_view'"), which would have been a total forward stall.

## Integrity

- prereg files byte-identical to repo HEAD (sha256 verified pre-run).
- Counting semantics untouched: executor context slice = last warmup bars pre-forward; forward filter ts>=forward_start; Track C never counts; historical never summed.

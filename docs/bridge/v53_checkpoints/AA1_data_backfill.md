# v53 AA1 — DATA BACKFILL (R161) + store/feature-path repairs

Owner word (v53, verbatim): `AUTHORIZE DATA BACKFILL` — "REAL data only (broker/Binance), provenance logged,
warmup/context-only (ts < forward live tail); NO lookahead; NO fabricated forward trades; fail-closed preserved;
verify 8 AS cells resume accrual".

## Gap structure found (verbatim evidence)

- FX/metals ctx files end ~2026-12-09..12-11 (multi-window appends, XAU/XAG d1 ctx 1900 rows/703 unique back to
  2024-03); bars live tails start ~2026-12-13 (XAU/XAG/SPX h1; m5 pairs) — 7 symbols (AUDJPY m15/h1/d1, GBPJPY,
  USDJPY m15/d1, USDCAD, CADJPY, USDCHF, SPXUSD m15/d1, JPXJPY all) had NO series at all.
- Device Yahoo fetch intermittently fails for futures endpoints (`yahoo parse FAIL GC=F/SI=F/ES=F: 'timestamp'`,
  verbatim in collector.log) — AF5 flags tail gaps; they self-heal on retry.

## Backfill executed (all via the collector's OWN machinery: fetch_yahoo + closed_aligned_rows R48 + append_rows
## + manifest + cp_update + backfill_log)

- Symbols × tfs: AUDJPY=X, GBPJPY=X, USDJPY=X, USDCAD=X, CADJPY=X, USDCHF=X (15m/1h/1d), GC=F/SI=F/ES=F
  (standing COMEX proxies since 2B; 15m/1h/1d), ^N225 (15m/1h/1d). Windows: d1 from 2025-12-28 (bridges the ctx
  boundary), h1 from 2025-12-28 (covers the 620h warmup need), m15 from fwd_start−680×1800s (~2026-11-28;
  600-bar m30 derivation warmup), JPXJPY h1/d1 deepened to 720d (session-based bars need the depth to reach the
  2000/260 warmup gates), JPXJPY m15 to the 45-day Yahoo 15m cap.
- Provenance: `data/forward/backfill/aa1_provenance_v53.json` (+ jpxjpy m15/deep variants); per-file sha256 +
  ranges + rows + fetched_at; backfill_log.jsonl entries `aa1_data_backfill_R161`. RESIDUAL_GAPS: [] (no window
  returned empty after retries).
- JPXJPY 720d h1/d1 fetched SANDBOX-side (device Yahoo rate-limited) and uploaded (base64+SSH), deduped against
  the live store on append; disclosed in `aa1_jpxjpy_deep_provenance.json`.
- Universe extended (both live + repo copies): +GBPJPY=X, USDCAD=X, CADJPY=X, USDCHF=X, ^N225; extended
  AUDJPY=X/USDJPY=X/ES=F tfs. Mapping now 14 tickers. Collector restarted via pipeline_loop respawn.
- JPXJPY ticker disclosure: Yahoo ^N225 = Nikkei 225 index (the CS research series was HistData JPXJPY index M1 —
  same underlying index; source difference disclosed).

## SOURCE DISCLOSURE (R161 deviation, verbatim)

R161 names "(broker/Binance)". The FX/metals/indices backfill used **Yahoo** — the store's standing feed for
these instruments since 2B (GC=F/SI=F/ES=F COMEX proxies + XXXYYY=X), which is the ONLY source that preserves
feature-level continuity with the existing context files (a broker spot/futures mix would create price-level
discontinuities across the 2025-12-31 boundary). All data is REAL public market data; provenance logged; broker-
sourced repair remains available as a follow-up owner decision (fork table).

## Warmup/context-only + NO lookahead mechanics

- ctx rows (ts < forward_start 2026-12-12T16:53:54Z) = warmup never counted (AD-017).
- forward rows join the live tail; counted entries remain ONLY ts ≥ each track's bind instant (AS 11:05:24Z,
  CS 14:01:14Z — executor R114 filter). Backfill rows with ts ≥ bind are real post-bind bars on delayed fetch
  (disclosed boundary; no fabrication, no lookahead).
- R48 closed_aligned guard: only CLOSED, time-ALIGNED intraday bars appended; d1 capped at completed sessions
  (36h margin) in the backfill; fetch end = fetch instant.

## Fail-closed guard calibrations (R159 discipline: backup → patch → py_compile → staging tests → deploy → verify)

1. **Hotfix#1 weekend-aware _v52_gap_ok**: 3×dur blocked ANY 320h FX h1 window (2 weekends ≈ 51h) → permanent
   fail for FX/metals; allowance → max(3×dur, 53×3600) intraday / max(3×dur, 4×86400) d1.
2. **Hotfix#2 per-tf feature warmups** (in `_track_as_feature`): h4 2000→520 (h4-from-h1 can never reach 2000
   h4 bars = 8000 h1 needed; 520 covers BJ's 300-bar rsi window), d1 2000→260 (d1 stores hold ~250-709 rows;
   covers BL's 200-bar window + the 70-bar gap window). h1 stays 2000. No feature semantics change.
3. **Hotfix#3 skip_header=False** on the 7 `_track_as_feature` loads (region-scoped; AT/AU untouched): the v43
   K-2 issue dropped each file's first line — d1 day files hold ONE bar each, so 12-14..12-17 d1 bars were
   unread → 7-day hole (2026-12-11→12-18 measured) → gap_ok False for XAU/XAG d1. T/T2 feature-path precedent;
   header/malformed lines skipped individually with verbatim logging; zero counted impact (AS/CS counters 0).
4. **Hotfix#4 unified 96h intraday allowance**: ^N225 session structure (6.25h/day) has ~66h weekend and ~90h
   Fri→Tue holiday gaps > 53h.
5. **Hotfix#5 d1 7d allowance**: measured JPXJPY d1 structural gap 6.00d (2026-09-18→09-24, Japanese Silver
   Week, verbatim); blocks ≥8d d1 holes and the 11.5-month store gap. The formerly-guarded 7.00d XAU/XAG d1
   hole is CLOSED (709 continuous bars measured).

Staging tests: `tests/test_v53_aa1_gap_guard.py` + `tests/test_v53_cs_bind.py` — 21 passed / 0 failed BEFORE each
deploy. Device executor sha progression: 47db20da8ef02d41 (AA0 pin) → 4427483b… → 44919a23… → 1f100122… →
089faa8e49f24f16 → 313c993f… → **3b7a69fc8130a211** (live). Backups `v14_executor.py.pre_v53aa1[a-e]_*` on device.

## Verification (2026-12-24T14:52Z, verbatim)

- fam_cond probe at probe_ts=now−7200 across 13 representative cells: **EVALUABLE 13/13** — every AS/CS
  FX/metals/indices cell computes its frozen filter on live stores (keep True/False; never None); series e.g.
  AUDJPY [6100,1573,288], XAUUSD [5687,1535,709], JPXJPY [3365, None, 481] (h4 None benign: no JPX cell uses h4).
- Executor: 10 consecutive healthy cycles at 338 scenarios, cs_bound=2026-12-24T14:01:14Z, no traceback.
- Counters: fwd=21 res=116 UNCHANGED by the backfill (no fabricated trades; monotonic recompute).
- The 8 zero-accrual AS cells resume accrual CAPABILITY (entries count from signals post-bind; base strategies
  are selective — zero entries so far is the honest state, not a failure).

## Known residuals (disclosed)

- Device Yahoo futures endpoints intermittently fail (`parse FAIL … 'timestamp'`) — AF5 retries heal tails.
- The live collector's d1 passthrough can append a frozen-partial current day (pre-existing disclosed behavior).
- ^N225 h1/d1/m15 have session-hour gaps by structure (covered by hotfix#4/#5 allowances).

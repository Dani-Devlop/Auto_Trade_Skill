# v79.2 WC0b — SECOND BUGGY INSTANCE FIXED + EA-TRUTH SYNC + COVERAGE AUDIT (honest gaps)

Date: 2027-01-01 06:52-06:56Z.

## Second instance (verbatim)

- Daemon passes 06:49:59Z / 06:50:59Z / 06:52:59Z / 06:53:59Z FATAL'd WHILE my reconcile-only
  fix was deployed: the SAME broken pattern existed INLINE in `process_signals` (line ~516,
  per-signal max-concurrent check) — reached only when a FRESH signal is processed, which is
  why clean-looking passes interleaved with FATALs. Captured via controlled single-signal
  reproduce (faulthandler): traceback verbatim ->
  `File "/root/ats/scripts/v70_dispatcher.py", line 516, in process_signals
   open_pos = pos_rep.get("positions", pos_rep.get("data", {}).get("positions", []))`
- G8 entry-quality verified WORKING en route: score 0.585 >= 0.45 DEMO threshold
  (components: ema50 162.82, adx 55.59, atr 0.043965, session_q 0.5, d1_bias 0).

## Fix (final form)

- New module helper `positions_from_reply(pos_rep)` — THREE-STATE contract:
  verified list / verified-empty list / **None = UNVERIFIABLE** (bridge error or unknown shape).
- process_signals: None => skip("positions_unverifiable(bridge_error)") — no order on
  unverifiable open-position state (EA G5 remains the hard cap regardless).
- reconcile_closes: None => defer (no PAPER_EXIT fabrication). DRY via helper.
- Unit tests: 4-shape sandbox test + repo pin test_v79_reconcile_shapes.py — ALL PASS
  (incl. the error-reply fail-closed case that caught my own first-fix flaw).

## EA-TRUTH SYNC (G3b)

- dispatcher EA_SYMBOLS was the STALE v1 3-symbol set {USDJPY,XAUUSD,XAGUSD} while the
  LIVE EA PONG declares the R259 v2 14-symbol allowlist — 11/14 symbols would have been
  pre-filtered with "ea_symbol_not_allowed". SYNCED to the PONG verbatim 14.
  (Correction to match the attached EA's actual G4 truth — NOT a bar lowering; the EA
  remains the enforcing guard.)

## Coverage audit (honest gap disclosure)

- 66 unique inbox FORWARD_SIGNAL keys; decision coverage: 3 (all G5-stale SKIPs, verbatim
  `stale(age=9959s>9000s)`-family); 63 keys CONSUMED-WITHOUT-EVALUATION by the pre-fix
  FATAL passes (reader advances cursor at read; crash during processing).
- Materiality (verified arithmetically): ALL 63 are stale backlog (bar epochs 2026-12-30/31
  pre-close; ages exceed every tf's G5 limit: m15 3600s / h1 9000s / d1 174600s) — the
  outcome would have been G5 SKIP for every one; market CLOSED since 2026-12-31T23:59Z;
  **no order opportunity lost**. Keys retained verbatim in the inbox file (evidence);
  no cursor rewind (idempotency discipline).
- Post-fix: live pass CLEAN {seen:0, placed:0, skips:{}, pending:1(drained-all marker),
  closes:0}; device sha16 56833ba60dae076f.
- Engine-side disclosure: `skips={"exc_ValueError": 1}` EVERY cycle (one cell computation
  error per cycle, bounded impact; cells 33 computing, emissions flowing) — diagnosis
  queued non-blocking.

# 03 — SHADOW START: DEVICE-SIDE PENDING, SANDBOX-ARM EXTENDED (mission item 4)

Tool: scripts/v52_phase3h_soak.py
Evidence: data/forward/reports/v52_phase3h_soak.json
Verdict: **SOAK_EXTENDED_VERIFIED**

## Device side — PENDING_DEVICE_RUN (honest)

Mission item 4 reads "Launch shadow child on REAL broker demo quotes (rc=7
locked)" (R4: real broker demo quotes + SYMBOLINFO median spreads + conservative
fills). The device is DARK (SSH banner never arrives; 99.24h) — no shadow child
can be launched there this cycle. This stays **PENDING_DEVICE_RUN** under R51
(never faked) and R52 (device contract). Nothing was fabricated in its place.

## Sandbox arm — extended per 3N_00 IA3 precedent (labeled, disclosed)

- +120 synthetic signals appended, label MOCK_SANDBOX, seed **20261222**
  (distinct from prior 20261221 / 42); quotes are REAL exchange M1 bars
  (SOURCE=EXCHANGE_M1; crypto bases carry real volume).
- Symbols BTCUSDT/ETHUSDT/XRPUSDT — DISCLOSED override: the engine default
  MOCK_SYMS (XAUUSD/EURUSD/XAGUSD) has no sandbox bars (FX/metals M1 exists
  only on-device via the bridge); same precedent as 3N_00 IA3.
- Processed by the canonical engine `--run`: risk manager (0.25%/trade,
  max 3 concurrent symbols, 7 entries/UTC-day cap, 3-loss one-shot cooldown)
  + kill-switch (15% DD halt) + conservative fill model + tamper-evident
  sha256-chained journal.
- Housekeeping: inbox dedup (first-occurrence-per-key, engine dedup semantics)
  after two append passes; disclosed in the evidence JSON.

## Cumulative sandbox-arm state (journal = single source of truth)

- SIGNAL_SEEN 403 = ENTRY 47 + SKIP 356
  (skips: DAILY_CAP 329 + LOSS_PAUSE 21 + MAX_CONCURRENT 1 + NO_FILL_DATA 5)
- Fills closed 47/47; equity 3000 -> 2954.0067; max DD 1.7399%
- Kill-switch armed, NOT triggered (halted=false; limit 15%)
- Journal 853 lines, chain verified (`--verify-journal` ok=true)
- rc=7 adversarial re-proof: ATS_ALLOW_REAL_ORDERS=1 -> engine exits rc=7
  ("FATAL rc=7: ATS_ALLOW_REAL_ORDERS set") — nothing executes.
- >=100 signals crossed remains **SANDBOX-ARM-ONLY**; device-side sustained
  proof stays PENDING_DEVICE_RUN (R72/R52). Forward counters untouched.

## Interpretation discipline

Sandbox-arm soak is production risk-manager behavior proof and engine-mechanics
proof ONLY. It is not performance evidence and earns NO rubric credit (R54);
the MOCK fills are negative-expectancy-by-design sizing inputs for the
correlation loader, never quoted as edge.

# WJ BROKER/VENUE REALISM + LIVE SAFEGUARDS — v49.1 cycle-1 (owner words: BROKER/VENUE REALISM, LIVE SAFEGUARDS, GOVERNANCE)

## WJ1 SYMBOL-MAP + CONTRACT SPECS + SESSION/CALENDAR + ROLLOVER
- 12 MT5-available symbols mapped from live SYMBOLINFO (digits/point/spread
  p50/RTT p50 per symbol committed); crypto (BTC/ETH/XRP) SYMBOLINFO
  UNAVAILABLE on MT5 demo (poller failures verbatim) -> EXCHANGE_M1 source
  with MODEL_DEFAULT spread labels (disclosed).
- Rollover: FX/metals spot CFD = none; ES=F provider-managed; holiday
  calendar = weekend closures via WI2 gap scan; no local holiday adjustments
  (disclosed).

## WJ2 DEMO-vs-LIVE DIVERGENCE MONITOR
- Design LOCKED: at CONNECT LIVE, rolling 1h (a) spread ratio demo/live,
  (b) fill-latency delta, (c) reject-rate delta; breach => alert + SLO burn.
- Current basis: 1,283-demo-snapshot distribution (WD1) + wire M1 spans; the
  demo-vs-exchange close comparison deferred (no overlapping FX m1 exchange
  store in repo — disclosed).

## WJ3 PRE-TRADE RISK CHECKS (locked; inventory pinned from code)
- risk_frac 1%/trade; MAX_CONCURRENT 3 symbols; DAILY_CAP; LOSS_PAUSE
  (consecutive-loss); DD-halt 15% from session peak (HALT blocks NEW entries;
  open positions walk to exits — flatten NOT silently simulated);
  kill_switch_state.json halt-before-compute + v45 evaluator 5-min loop.
- fat-finger/max-order-size: NOT present (no order path in paper mode) —
  REQUIRED AT RUNG2+ per the locked live checklist (WN4) — disclosed, not
  silently claimed.
- ALL LOCKED until CONNECT LIVE (R137).

## WJ4 KILL-SWITCH DRILL (halt-flatten) — re-proved
- State clean ("no trigger; state clean" 5-min loop); halt semantics pinned in
  code + WN2 MOCK rehearsal re-proved this cycle (halt->block->flatten
  invariants); WE7 chaos drill proved the restart path with counters intact.

## WJ5 VENUE-FAILOVER PLAN (LOCKED, design only)
- Degradation ladder: 1) bridge reconnect (EA restart) 2) collector-only 3)
  data-only (documented WAITING_FOR_EA); backup broker = undisclosed-until-
  needed (reconnect-same-broker first); mirrors DR-boot canary semantics.

# WA2 SUSTAIN-100 + WA3 RECONCILE + WA4 SHADOW AUDIT — v49.1 cycle-1

## WA2 SUSTAIN-100 (R123) — leg-24h MET (carried), leg-100 POLLING (progress+ETA)
- Live journal: /root/ats/data/forward/shadow/shadow_journal.jsonl (1369 lines
  at 2026-12-23T18:00Z — LIVE; engine-native chain verify ok=true).
- REAL-quote signals (SIGNAL_SEEN, quotes_label BROKER_DEMO_M1): 84/100 at
  2026-12-23T17:44Z last (v48 baseline 82/100 at 15:27Z; +2 in ~2.3h —
  holiday-thin liquidity DISCLOSED: 16:00Z hour=0, 17:00Z hour=2).
- Leg-24h window VERBATIM: first 2026-12-22T14:00:06Z -> last
  2026-12-23T17:44:10Z = 27.735h elapsed (>=24h MET, carried).
- Remaining to 100: 16. Honest ETA: recent 6h rate 2.4/h => ~6.7h (~00:40Z
  2026-12-24) IF the thin-liquidity regime persists; burst regimes have
  produced 33/h (15:00Z) — ETA range disclosed, not a promise. SUSTAINED-100
  record commits when >=100 observed (R123 else-branch = this progress+ETA).

## WA3 DAILY RECONCILE — MISMATCH=0 (fresh CLI run)
- Fresh run VERBATIM: "reconcile OK: shadow n=47 fwd=21 res=116
  broker_bal=3000.0" (2026-12-23T17:58Z) — mismatch_count=0.
- Broker demo account: balance 3000.0 (MetaQuotes-Demo); spread snapshots LIVE
  (XAUUSD bid/ask 3608.02/3608.17, median 15.0 points, 50 samples — verbatim
  last snapshot).
- No REAL orders exist to reconcile (pass-set=0, rc=7 LOCKED, demo 0).
- CARRIED HYGIENE DISCLOSURE (v48 VA3 verbatim): live shadow journal lives in
  the repo tree (engine loop runs without --root; module-default paths); the
  state-tree shadow copy is stale (n=47) — reconcile's counters-vs-cells
  block (load-bearing) is consistent; fix requires owner word (R16/R92).

## WA4 SHADOW AUDIT — curve+chain canonical, anomalies VERBATIM
- Chain: engine-native v45_shadow_engine.journal_verify => {"ok": true,
  "lines": 1369, "detail": "chain verified"} (canonical scheme
  sha256(prev+canon(core)) — GENESIS 0x64; every seq/prev/sha verified).
- Curve recomputed from EXIT records: closed=57, wins=21, WR 36.8421%,
  gross_w 199.4648, gross_l 270.6546, PF 0.736972, sum_R -9.489,
  sum_usd -71.1898, equity_last 2928.8102, equity_peak 3006.3124.
- Cross-check vs shadow_summary.json: n=57 MATCH, equity 2928.8102 MATCH,
  max_dd 2.578% MATCH (= (peak-last)/peak). ZERO anomalies.
- P&L honesty (R52/R94): NEGATIVE expectancy DISCLOSED — shadow executes
  machinery on real quotes, it does NOT demonstrate alpha.

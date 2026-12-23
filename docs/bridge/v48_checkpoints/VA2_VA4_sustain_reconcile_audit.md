# VA2 SUSTAIN-100 + VA3 RECONCILE + VA4 SHADOW AUDIT — v48 cycle-1

## VA2 SUSTAIN-100 (R123) — leg-24h MET (carried), leg-100 PENDING (progress+ETA)
- Live journal: /root/ats/data/forward/shadow/shadow_journal.jsonl (1364 lines,
  last write 2026-12-23T15:23:05Z — LIVE).
- REAL-quote signals (SIGNAL_SEEN, quotes_label BROKER_DEMO_M1, distinct keys):
  82/100 at 2026-12-23T15:27Z (v47.1 baseline 48 at 14:06Z; +34 in ~1.35h).
- Leg-24h window VERBATIM: first 2026-12-22T14:00:06Z -> last 2026-12-23T15:23:05Z
  = 25.383h elapsed (>=24h MET, carried from v47.1).
- Accrual rate (last 6h): 39 signals / 6h = 6.50/h. Remaining to 100: 18.
  ETA at measured rate: ~2.8h (~18:15-18:30Z 2026-12-23). SUSTAINED-100 record
  will be committed when >=100 observed (next cycle; R123 else-branch = this
  progress+ETA disclosure).
- Engine chain verify (canonical scheme sha256(prev+canon(core))): {"ok": true,
  "lines": 1364, "detail": "chain verified"} — VERBATIM.
- P&L honesty (R52/R94): 56 closed shadow exits, WR 35.71%, PF 0.7385,
  exp_R -0.1702, sum_R -9.53, equity 3006.31 -> 2928.49 (start 3000), max DD
  2.5885%. NEGATIVE expectancy DISCLOSED — shadow executes machinery on real
  quotes, it does NOT demonstrate alpha (R52).
- Halt state: halt_events=0, no pause storms; consec_losses pause mechanism
  visible in records (pause_until fields) — machinery working as designed.

## VA3 DAILY RECONCILE — MISMATCH=0 (fresh)
- Fresh run VERBATIM: "reconcile OK: shadow n=47 fwd=20 res=116 broker_bal=3000.0"
  (2026-12-23T15:26Z CLI) + loop report v45_reconcile.json (13:00:16Z):
  mismatch_count=0; counters_res=92 == cells_res_sum=92 (pre-VA1 numbers; post-VA1
  res=116 recomputed idempotently and cells rows consistent — VA1 disclosure).
- Broker demo account: balance 3000.0 equity 3000.0 (MetaQuotes-Demo). Account
  snapshot timestamp STALE (2026-12-16T11:53:06Z — the account-info feed updates
  rarely; spread snapshots ARE live through today). Disclosed as observed fact;
  no REAL orders exist to reconcile (pass-set=0, rc=7).
- HYGIENE DISCLOSURE: the LIVE shadow journal lives in the repo tree
  (/root/ats/data/forward/shadow/) because the shadow engine loop runs without
  --root (module-default paths); the STATE-tree shadow copy is stale since
  2026-12-22T18:07Z. The pusher commits the LIVE repo copy (whitelist path
  identical; _append_sync returns stale-src when repo copy is longer, so the
  live copy wins). No counter impact (reconcile compares state shadow n=47
  which is the stale copy — counters-vs-cells block is the load-bearing check
  and it is consistent). Fix deferred: relocating the engine's root mid-sustain
  would fork the live journal path — requires owner word (R16/R92).

## VA4 SHADOW AUDIT — anomalies verbatim
- Chain: VERIFIED by the engine's canonical verifier (1364 lines). Verifier note:
  a raw-line sha256 verifier (v53-era ad-hoc scheme) reports false breaks on this
  journal — the canonical scheme is sha256(prev + canon(core)); raw-line scheme
  is NOT the journal's scheme (disclosed to prevent future false alarms).
- Event mix: SIGNAL_SEEN 654 (82 real-quote BROKER_DEMO_M1 + 572 MOCK), ENTRY 56,
  EXIT 56, SKIP 598. Mock labels clearly namespaced (MOCK|...) — no MOCK/REAL
  contamination (checked keys verbatim).
- No HALT events; no fabricated fills (every EXIT carries real-quote entry/exit
  prices from BROKER_DEMO_M1 feed).

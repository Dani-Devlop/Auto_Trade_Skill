# v47.1 UB — ACCRUAL-MAX + GATE ACCELERATION + DOSSIERS (UB1..UB6)

## UB1 ACCRUAL-MAX (R114)
Counters fresh (device 2026-12-23): forward_paper_trades 19 (Track A+B pool-sim bookkeeping),
research_trades 92, historical 8,125,655 — never_summed TRUE intact; backfill only ts>=forward_start
real gaps; executor composition 241 scenarios; per-cycle recompute idempotent. No fabrication;
counters monotonic; gaps logged verbatim in backfill_log.

## UB2 COLLECTOR THROUGHPUT (measured, R116 bounds)
- quote_poller: `poll_once: ok=12 failed=3 snap_rows=12 wire_rows=60 elapsed=1.52-1.75s`
  => ~34-39 wire bars/sec per 12-symbol sweep, well under device load guard (warn>4 defer>8;
  host load 30+ triggered GUARD_DEFER for tg_daily/z8loop only — collector/executor/shadow
  unaffected, failing open per R5).
- COT collector: XAGUSD ok (114 records); unsupported symbols reported honestly (CHFJPY 0).
- Chunk/concurrency unchanged this cycle (device cgroup ~1GB / 2 vCPU; R116 no-OOM held —
  no oom_kill delta observed in logs).

## UB3 MULTI-SYMBOL EXPANSION — CONSTRAINT DISCLOSED (honest zero expansion)
Broker-available universe via MT5 demo bridge: 12 symbols OK (AUDJPY AUDUSD CHFJPY EURJPY EURUSD
GBPUSD NZDUSD USDCAD USDCHF USDJPY XAGUSD XAUUSD). BTCUSDT/ETHUSDT/XRPUSDT: `SYMBOLINFO error:
None` — the demo broker does not expose those symbols; they CANNOT be added to shadow/collector
from the bridge. Exchange-side crypto data collection continues (Binance bars in forward store).
Result: NO new broker symbols available => honest zero expansion + root-cause alert A4.2 (UA4).
Shadow real-quote signal flow is therefore concentrated on FX+metals (XAGUSD 28 / XAUUSD 17).

## UB4 GATE DISTANCES + ETA (from fresh cells_v14 last rows + counters, 2026-12-23T12:52Z pull)
Counted cells (n, dist to n>=30):
- Track A: A-017853 n=20 dist=10 (dd 28.25% — PRESTAGED-REJECT armed, see UB6); A-017900 n=2
  dist=28; A-017850 n=0 dist=30.
- Track H34: H34-001-REGDIV-XAGUSD n=8 dist=22.
- Track K: K-002-ML-XAUUSD n=8 dist=22 (K-001 RETIRED/frozen n=68).
- Track G: G-001-ML-XAUUSD n=6 dist=24; G-002-ML-XAGUSD n=3 dist=27.
- Track F: F-003 n=7 dist=23; F-001/002/005 n=2-3.
- Track E: n=1 (V10-024378).
- AC 25 cells n=0; AD 2 cells n=0; AG 3 cells n=0 (enqueued UNBOUND, awaiting first signals
  post-bind — AC/AD/AG bind windows per their spec forward_start constants).
- AJ 9 cells: UNBOUND staged this cycle (bind = separate later commit after deploy verification).
ETA: at observed real-quote accrual (~2.1 signals/h on FX+metals; ~3-6 trades/cell/day per v46
TH with cadence-slip disclosed): H34/K-002 ~7-14 days; A-017853 crosses n>=30 in ~2.5-5 days
(reject fires then, verbatim); AC/AD/AG/AJ depend on bind + signal routing — ETAs are LOWER
BOUNDS, day-for-day slip on any halt (R108).

## UB5 PREBUILT DOSSIERS (promotion-ready; NO promote — R25)
T-001 and H34-001 dossiers remain prebuilt (v45/v46). Refreshed verdicts this cycle:
- H34-001-REGDIV-XAGUSD: n=8/30; gates NOT evaluable yet; dossier auto-fills at n>=30.
- No counted cell is CONFIRM yet => no PROPOSE emitted (R50/R25). AJ/AC/AD/AG add dossier
  templates mechanically when their first n>=30 live cross occurs.

## UB6 A PRESTAGED-REJECT — ARMED, VERIFIED, NOT PRE-APPLIED (R50)
- A-017853 n=20, dd 28.25% (> 15% bar). Pre-staged A_REJECT armed STATE-SIDE fires ONLY at the
  live n>=30 checkpoint cross; retirement+freeze then applied verbatim; NEVER pre-applied
  (counters monotonic; no rewrite of history). Verified in gate monitor design + v44_gate_actions
  loop; distance 10.
- NOTE (honesty): dd 28.25% is already recorded in cells; the REJECT is a future EVENT at the
  gate cross, distinct from the R99/R107 freeze of the 3 DD-breach cells (those were executed on
  owner words with device-side retirement persistence).

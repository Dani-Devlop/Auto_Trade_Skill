# v58 PHASE 4F — MISSION FB CHECKPOINT: SSHD PERMANENT + RESEED + ACCRUAL RESUME + GATE MONITOR + FIRST-CONFIRM WATCH
Device: rep-86276940-2dc557295479-0-0 | 2026-12-29 09:38-11:15 UTC | owner words: SSHD PERMANENT / RESEED / ACCRUAL RESUME / KEEP BAR.

## FB0 — SSHD PERMANENT (R223) — VERIFIED + DRILL PASSED
Supervision (verbatim /etc/supervisord.conf): [program:sshd] command=/bin/sh -c "echo -1000 > /proc/self/oom_score_adj; exec /usr/sbin/sshd -D";
autostart=true; autorestart=true; startretries=20.
Restart drill: OLD_SSHD_PID=3 -> supervisorctl restart sshd -> "sshd: stopped / sshd: started" -> NEW_SSHD_PID=9767
(uptime 0:00:13), active session reconnected cleanly (root@notty x2). SSHD PERMANENT: supervised, crash-restartable,
oom-protected. DRILL PASSED.

## FB1 — RESEED (sha-verified; refuse-overwrite-newer held BOTH directions; counters reconciled; outage gap logged verbatim)
Device namespaces discovered (both on rep-86276940):
1. ACTIVE: /root/ats/data/forward/ (v14 track, written by pipeline/pusher cycles, PUSHED to origin every ~5min):
   counters.json gen 2026-12-29T11:08:51Z: forward_paper_trades=9, research_trades=39, forward_demo_trades=0,
   historical_replays_total_all_phases=8,125,655, forward_and_historical_never_summed=true.
   Device sha256 at 11:09:25Z = 505813f1fef3f2f0...; origin mirror commits 10:39 / 10:54 / 10:59 / 11:04 (+ later)
   capture each regeneration (origin lags device by <=5min by design — pusher cadence 300s).
2. FROZEN: /root/forward_state/ (older campaign namespace, counters.json 45,829B mtime 2026-12-28T17:37:45Z,
   generated_utc 2026-12-24T19:32:05Z inside): forward_paper_trades=23, research_trades=117,
   track_*_trades_forward SUM=136 (track_b_frozen 35, track_e 15, track_f 16, track_g 13, track_k 16, track_h34 9,
   track_a 26, track_p 1, track_aj 3, track_ao 2, others 0), demo=0, hist 8,125,655, never_summed=true.
3. OWNER-MESSAGE carried numbers: fwd23 / res132 / demo0 / hist8,125,655. RECONCILIATION (verbatim, no fabrication):
   fwd23 == frozen-namespace forward_paper_trades EXACT. res132 matches NEITHER device artifact (frozen field=117,
   frozen track-sum=136, active-ns=39 at 11:08:51Z) nor origin snapshot (37 at 11:03:48Z gen / 39 device).
   DISCREPANCY DOCUMENTED VERBATIM; no counter was edited, merged, or summed; never_summed held in ALL namespaces.
Refuse-overwrite-newer:
- Frozen device counters/cells (mtime 2026-12-28T17:37:45Z) NOT overwritten by any mirror (stale-by-design;
  owning forward service is the dead v58-era one).
- Origin cells_v14.jsonl (36,991,238B; last content commit 613abe2 2026-12-28T19:12Z, 143,885 rows) verified
  SUPERSET of device /root/forward_state/cells_v14.jsonl (31,500,577B, mtime 17:37:45Z): device last row scenario
  TRACKAC-008 has 469 origin rows; device wrote nothing after 17:37:45Z -> mirror is newer; NO destructive
  overwrite performed (device file remains the live executor's working file; mirror holds the accumulated history).
- /root/ats device repo at b8a2719 (pusher-managed) — pusher rebases origin/main per push; my checkpoint commits
  ride the same series (no force-push, no history rewrite).
pass_set reconciliation (SAFETY-CRITICAL):
- Device /root/forward_state/pass_set.json (generated 2026-12-29T07:20:00Z, basis "data/battery/v573_wa_run.json
  bh_survivors (R224 gates VERBATIM + BH-FDR alpha0.05 full grid)", run_sha256 ede5732cadd0b9f7..., prereg_sha16
  b7f1691b70023fe0, cells incl. TRACKAS-013 base V10-000582 USDJPY n_test 58 wr 0.7241 pf 7.5405 exp_R 1.8622
  dd 0.62 sharpe_pt 1.0334, TRACKAK-015 base V10-024378 XAUUSD ...) states "pass_set": 4.
- OWNER CURRENT WORD (v58 message): pass-set=0 CARRIED. OWNER WORD GOVERNS (KEEP BAR): the pass_set=4 file is
  treated as STALE PRIOR-CYCLE ARTIFACT, NOT honored; no promotion, no demo unlock, no order path enabled.
- Executor safety verified: counters forward_execution.mode = "PAPER (research, V8)" (rung_frac 0.001,
  n 23, wr 0.6957, pf 2.1599); v14_executor.py carries rc=7 LOCKED / halt-guard armed markers throughout
  (verbatim refs at lines 516/543/573/592/604/661/670/693). NO real/demo order path active.
Outage gap (verbatim log):
- Frozen-namespace last write: counters.json / cells_v14.jsonl / checkpoints.json / collector_heartbeat.json /
  forward_service_heartbeat.json all mtime 2026-12-28T17:37:45Z (heartbeats inside dated 2026-12-24T19:28-29Z).
- MT5-down incident window (owner message era): opened 2026-12-28 18:28.
- FB1 verification executed: 2026-12-29 ~11:10 UTC.
- Gap = ~17.5h of frozen-namespace silence (and the namespace was already stale-generated 12-24T19:32:05Z).
- The ACTIVE v14 namespace shows ZERO outage: 169 origin commits 2026-12-28T18:05:59Z -> 2026-12-29T11:04:19Z,
  max inter-commit gap < 30min (computed: no gaps above threshold) — accrual continuity PROVEN through the MT5 outage.

## FB2 — ACCRUAL RESUME — VERIFIED LIVE (FX + crypto)
- Evidence series (169 origin commits, 2026-12-28T18:05:59Z -> 2026-12-29T11:04:19Z): research_trades 27 -> 37
  with 6 observed increments (+1 @18:57->19:02, +1 @19:58->20:03, +3 @20:59->21:04, +2 @09:01->09:06, +1
  @09:53->09:58, +2 @10:03->10:18); forward_paper_trades FLAT at 9 (no new forward paper trades in window).
- Observed accrual pace: +10 research trades / 17.0h ~= 14.1/day (window-bounded; NO extrapolation beyond it).
- Live backfill verbatim (backfill_log.jsonl 11:08:15-16Z): {"kind": "pause_gap_backfill", "rows": 5,
  "still_forward": true, "symbol": "PEPEUSDT", "tf": "m1", ...} and same for UNIUSDT (to_ts 1798542420).
- FX + crypto coverage: 17 bnc_*_m1 crypto series (BTC/ETH/SOL/XRP/ADA/DOGE/BNB/LTC/BCH/AVAX/APT/DOT/LINK/NEAR/
  PEPE/SUI/TRX) + yah_* FX/metals series (CHFJPY d1/h1, XAGUSD d1, ...). bars stay VPS-local per V1 (not committed).
- Bars store note (honest): newest bar FILES in data/forward/bars/ carry mtimes 2026-12-27T22:50 (backfill batch,
  day-files 20261212-20261216 era); live backfill rows target gap repair (pause_gap_backfill still_forward=true).

## FB3 — GATE MONITOR (device gate_loop verbatim, cycle done rc=0 2026-12-29T10:28:09Z)
"3L IC4 GATE DISTANCES (device dark 0.1h; last data 2026-12-29T10:22:50Z)":
  V10-017850            n=0  dist=30 rate=0.00/d eta=n/a(rate0)
  V10-017853            n=12 dist=18 rate=0.72/d eta~2027-01-23 [PRESTAGED-REJECT armed]
  V10-017900            n=0  dist=30 rate=0.00/d eta=n/a(rate0)
  V10-002209            n=0  dist=30 rate=0.00/d eta=n/a(rate0)
  V10-005713            n=0  dist=30 rate=0.00/d eta=n/a(rate0)
  V10-016567            n=0  dist=30 rate=0.00/d eta=n/a(rate0)
  TRACKF-001-EWMAC-EURJPY n=0 dist=30 rate=0.00/d eta=n/a(rate0)
  TRACKK-002-ML-XAUUSD  n=5  dist=25 rate=0.43/d eta~2027-02-24
"R50: fire-on-live-cross only; no verdicts pre-applied; no orders"
Delta vs carried numbers (disclosed): carried K-002 n=17 dist13 and H34 n=11/n=9 era numbers predate the current
device registry; the running v543/v313l monitor lists the 8-cell subset above (no H34 row in its registry).
Verbatim device output is authoritative for this cycle.
Report artifact: /root/ats/data/forward/reports/v313l_gate_distances.json (written per cycle).

## FB4 — FIRST-CONFIRM WATCH
0 cells at n>=30 across both namespaces -> NO FIRE, NO PROPOSE (R50/R124/R168 held). First-confirm NOT reachable
this cycle. Await accrual; ETAs per FB3 (2027-01-23 earliest listed at current rates).

## CARRIED STATE (unchanged, verified on device)
pass-set=0 (OWNER WORD governs; device pass_set.json=4 stale, not honored); rc=7 LOCKED; demo=0 both namespaces;
hist 8,125,655 never_summed=true both namespaces; 0 active@30; no fabricated signals/orders; scrubbed.

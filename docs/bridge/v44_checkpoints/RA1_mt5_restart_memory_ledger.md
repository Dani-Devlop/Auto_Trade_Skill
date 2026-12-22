# 3R cycle-1 checkpoint RA1 — MT5 RESTART + MEMORY WATCH (R98) (2026-12-22)

Verdict: **RA1 PASS — MT5 STABLE >=60 MIN (R98), oom_kill DELTA 0, evidence ledger committed.**

## Root cause (found this cycle, closes the v43 INCIDENT A)

- Railway cgroup `memory.max=999997440` (~1GB); anon footprint was **720–736MB** while
  busybox `ps` showed only ~60MB of processes — **a /proc/[0-9]*/status VmRSS scan is
  authoritative**: **4 orphaned `metaeditor64.exe`** (ppid=1, 135–168MB RSS each, ~585MB
  total) survived the 3Q `supervisorctl stop metatrader` (which only kills terminal64).
  busybox `ps` does NOT list them (recon artifact: they were invisible in `ps` output).
- R19 exact-pid kill at 21:15:00–21:16:00Z (TERM then KILL, all 4 verified gone):
  **memory.current 844,726,272 -> 255,668,224 B; anon 736,915,456 -> 151,056,384 B
  (-585MB); oom_kill 85 unchanged.**
- pid 13734 python3 (135MB RSS) identified = supervised collector child (v14_collector,
  pid-file match) — left running.

## Timeline (all UTC, verbatim)

| Time | Event |
| --- | --- |
| 21:15:00 | PRE-START ledger: cur=844,726,272 anon=736,915,456 oom_kill=85 |
| 21:15–21:16 | 4 metaeditor64 orphans killed (R98 delta recorded); cur=255,668,224 |
| 21:17:00Z | `supervisorctl start metatrader` (R91 supervised start) — pid 16214 |
| 21:19:09 | **Wine-INTERNAL crash** (MT5 log: "DD 2 Terminal crashlog generated"; MT5 flags "unstable and unsupported Wine 4.0.3") — **NOT OOM** (oom_kill stayed 85; not cgroup-killed) |
| ~21:18:47 | supervisor auto-restart -> pid 16673 (autorestart=true; R91 chain intact) |
| 21:19:09→22:19:09 | **60-min stability window** measured from last flap |
| 21:22–22:18 | watcher: 62 samples × ~60s (`memory_watch_v44.log`, verbatim below) |

## Stability verdict (R98: no flapping >=60 min)

- supervisor state `mt5=RUNNING` in **ALL 62 samples**; `flap_count_in_log=0`
  (no RESTARTING/EXITED/FATAL/STOPPED sample); metatrader uptime at fetch = **1:01:07 continuous**.
- `oom_kill` = **85 at every sample** (delta 0 across the window).
- terminal64: exactly 1 process, RSS **constant 165,732 KB** across all samples.
- memory.current range in-window: **746MB–999MB** (max 999,477,248 at 21:42:07Z during
  the RA7 canary restore I/O — file-cache pressure, reclaimed, no OOM), settled ~760–800MB.
- anon in-window: 472–606MB. Headroom vs max: ~200–240MB at settle.

## Honest disclosures

- The 21:19:09 Wine-internal crash is a **Wine-fragility event, not OOM**; MT5 build 4885
  itself warns "unstable and unsupported Wine 4.0.3, please upgrade to Wine 10.0" (log
  verbatim). One crash in 62 min; supervisor recovered automatically. If crash frequency
  rises after broker login (RA2), this goes back to the owner with the RA1-ESCALATE costed
  options (2GB tier vs data-only). No bar movement anywhere.
- Port 15557 ABSENT all window — **owner-gated** (RA2: EA attach via VNC, R87); RA1's
  "verify 15557 LISTEN" is therefore recorded as OWNER-PENDING, not failed.
- Collector backfill already chunked (rows=5 per request observed in collector.log);
  no collector change needed this cycle.

## Device-side change ledger (R98 deltas, before/after recorded each op)

1. metaeditor64 orphan kill: cur 844,726,272 -> 255,668,224; oom_kill 85 -> 85.
2. R99 patch deploy (git ff): cur 816,873,472 -> 828,051,456; oom_kill 85 -> 85.
3. RA7 deploy + canaries: cur 836,767,744 -> 825,352,192; oom_kill 85 -> 85.

## Watcher log (verbatim, 62 samples)

Stored verbatim at `data/forward/reports/v44_memory_watch_v44.log` (this commit; fetched
from device `/root/forward_state/logs/memory_watch_v44.log` at 22:19:50Z). First lines:

```
2026-12-22T21:22:01Z cur=844468224 anon=508608512
37748736 oom_kill=85 mt5=RUNNING term64_n=1 term64_rss_kb=165732 p15557=0
...
2026-12-22T22:18:16Z cur=768286720 anon=493019136
37748736 oom_kill=85 mt5=RUNNING term64_n=1 term64_rss_kb=165732 p15557=0
```

## Gate distances (ledger-authoritative, counted tracks; live last rows)

| Track | Cell | n | DD@rung | dist to 30 |
| --- | --- | --- | --- | --- |
| A | V10-017853 | 11 | 28.25% (>15 bar, n<30 → pre-staged REJECT armed, NOT fired, R50) | 19 |
| A | V10-017850 / V10-017900 | 0 | — | 30 / 30 |
| E | V10-024378 | 5 | 3.49% | 25 |
| F | TRACKF-003 / 005 | 2 / 2 | 2.9% / 0.84% | 28 / 28 |
| K | TRACKK-001 | 1 | 0.0% | 29 |
| H34 | TRACKH34-001 | 2 | 5.01% | 28 |

NO FIRE (0 counted cells at n>=30). While the executor is kill-switch-halted the accrual
rate is 0 → printed ETAs are CONDITIONAL on RA3 resume (accrual-freeze honesty).

## Reconcile (first successful run ever — NameError defect fixed this cycle)

- shadow: journal 853 lines chain verified; record n=47 == journal exits 47; sum R matches. CLEAN.
- counters_vs_cells: `forward_paper_trades=8 != cells last-row sum=23` — the stale
  counters.json (generated_utc 2026-12-18T10:29:30Z, reseed mirror) vs reseeded ledger
  rows (A 11 + E 5 + F 4 + K 1 + H34 2 = 23). Expected to clear when the executor resumes
  and recomputes counters (verified at RA3). Research side consistent (129 == 129).
- broker_latest_account: balance 3000.0 equity 3000.0 (MetaQuotes-Demo snapshot 12-16).

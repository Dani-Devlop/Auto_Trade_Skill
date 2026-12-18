# v38 AD6 + AD7 — ACCRUAL/INTEGRITY/DASHBOARD + SEQUENTIAL MONITOR (checkpoint 05)

Owner words: accrual continues; integrity; gaps backfilled+logged; dashboard regen;
daily TG; sequential monitor daily. PASS SET=0. No orders.

## AD6 — corrections found and fixed this block (all verbatim, no history rewrite)

1. **B frozen ledger 34 -> 35 (CORRECTION)**: `research_trades` counts the C canary
   pool ONLY (executor: `research_trades = pool_metrics(pools["track_c"]).n` — the
   "C never counts" pool, 94->95 during this block, dashboard-disclosed). The B
   pool ledger lives in cells_v14 aggregates: sum over the 14 retired ids = **35**
   (v37 AC1 forensic snapshot was n=34; ONE final pre-bind trade included;
   per-cell: 022206=7, 022208=16, 022223=8, 026133=3, 026179=1, rest 0; per-trade
   R-series NOT stored for B — trades_file null, disclosed; executor pool
   aggregates totR -21.84R, NOT comparable to the battery-engine forensic
   PF 0.4441@n=34). Fixed: `TRACK_B_FROZEN_TRADES_FORWARD = 35` + counters note +
   registry retirement_record + checkpoint 01 correction section (commit c77f9c8,
   bounded refresh 09:00:42Z, state registry re-synced; counters now emit
   track_b_frozen_trades_forward=35 — verified 09:02:44Z with 39 scenarios, B 0).
   The AD1 Telegram quoted n=34 — corrected here and in the AD6 Telegram.
2. **P1 track_of latent mislabel (report-only)**: v32_p1_sequential.py's track_of
   predated Tracks K/H34 — those cells fell into the `else: "track_b"` fallback
   (P1 report showed "track_b cells=17" = B14-retired + K2 + H1). Counters
   unaffected (report-script only). Fixed: TK/TH sets + explicit
   `track_b_retired` label (B frozen ledger excluded from P1 monitoring — no
   accrual possible) + honest `unmapped` fallback + summary list now includes
   track_k/track_h34. Re-run on device: all 10 track lines correct, B cells=0.
3. **Dashboard output path (same bug class as the v37 p1 ROOT fix)**:
   v28_d9_dashboard.py had the hardcoded agent-checkout ROOT — a stray
   /home/z/my-project directory EXISTS on the device and silently captured the
   write. Fixed: resolve from script location + optional --root. Regenerated:
   /root/ats/docs/dashboard/index.html (20,201 bytes, per-track rows present).

## AD6 — integrity suite v38 (new; carries v37 classes + v38 baselines)

`scripts/v38_integrity.py` runs on the sha-verified fetch
(sha256 a5464c666f058d0ba0f56dc7df120c55bce3648f73bcff012a259ff9eb1da2c3, 55 files,
match=True; repo data/forward refreshed 55 files). Result:
**44/44 PASS** (`data/battery/v38_integrity_result.json`). Classes: historical
constant 8,125,655 + never-summed + demo 0 + forward_start carried; B RETIRED +
retired_utc + FROZEN=35 + B ledger sum 35 + freeze note; composition 39
(A3/E5/F5/G2/K2/H34 1/L2 1/M1/N1/C18); research==C-pool identity + monotonic;
per-track monotonicity (v38 base AND >= v37-last); all 7 binds verbatim;
selfcheck rc0/rc0/anomalies=[] /canonical python; COT merged artifact present;
repo-side markers (frozen=35, drift alarm, B selection removed, registry RETIRED
with n=35 record, candidates untouched, P1 binds); v38 artifacts present;
PASS-SET discipline (fwd 0 / demo 0).

Gaps/backfill: collector-managed (backfill_log.jsonl in fetch; selfcheck
anomalies=[]; m1_files_today healthy). Daily TG: pipeline digest already sent
today (tg_daily_last_date=2026-12-18) + per-AD reports on this cycle.

## AD7 — sequential monitor (daily, verbatim device run)

```
track_a cells=3 actions=[]          track_k cells=2 actions=[]
track_b cells=0 actions=[]          track_h34 cells=1 actions=[]
track_e cells=5 actions=[]          track_l2 cells=1 actions=[]
track_f cells=5 actions=[]          track_m cells=1 actions=[]
track_g cells=2 actions=[]          track_n cells=1 actions=[]
bounds ln_A=3.4657 ln_B=-1.5841; sigma battery: {}
closest to WR-confirm: [('TRACKK-001-ML-SHORT-XAUUSD', 1, 0.095, 3.37),
                        ('TRACKF-001-EWMAC-EURJPY', 0, 0.0, 3.466),
                        ('TRACKF-002-PEF-AUDJPY', 0, 0.0, 3.466)]
```
ALL HOLD — no CONFIRM, no REJECT on any counted track. Boundary distances per cell
in `data/forward/reports/v32_p1_sequential_status.json` + auto-fire ETA table
(checkpoint 04): closest n=30 crossings A-017853 n=11 (~9.8d), H34 n=2 (~7.4d).
Monitoring flag (honest): A-017853 forward PF 0.3298 DD 28.25% — DD-breach REJECT
fires if DD persists >15% at n>=30.

PASS SET=0. No orders. Next: AD9/AD10/AD11 + final.

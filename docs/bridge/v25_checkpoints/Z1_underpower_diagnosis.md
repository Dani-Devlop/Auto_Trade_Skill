# Z1 — UNDER-POWER DIAGNOSIS (Track A/B vs C, honest rates)

Generated: 2026-12-16T16:53Z (cycle-1, PHASE 2P v25). Artifact of record:
`data/forward/reports/v25_z1_underpower_diagnosis.json` (this doc mirrors it; JSON wins).
Tool: `scripts/v25_z1_diagnose.py` (pure stdlib, reads cells_v14.jsonl latest-row-per-scenario
+ counters.json forward_execution block). **NO strategy change, NO bar change, NO pre-reg edit.**

Forward window elapsed: **96.0 h (4.00 days)** since forward_start=2026-12-12T16:53:54Z.
Counters at diagnosis: forward_paper_trades=**0**, research_trades=**50**, forward_demo_trades=**0**
(counters.json 2026-12-16T16:5xZ run; historical 8,125,655 never summed).

## Verbatim per-cell forward signal counts (latest executor cycle)

### Track A (3 cells)
| scenario | symbol | TF | fwd bars | fwd trades | rate/day | t200 at rate |
|---|---|---|---|---|---|---|
| V10-017850 | XAGUSD | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-017900 | CHFJPY | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-017853 | XAUUSD | m15 | 254 | 11 | 2.75 | **~73 d** |

### Track B (14 cells, DEFAULTS registry ACTIVE)
| scenario | symbol | TF | fwd bars | fwd trades | rate/day | t200 at rate |
|---|---|---|---|---|---|---|
| V10-022206 | CHFJPY | m15 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-022208 | XAGUSD | m15 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-022211 | CHFJPY | h1 | 66 | 0 | 0.00 | NEVER at 0 |
| V10-022212 | CHFJPY | h1 | 66 | 0 | 0.00 | NEVER at 0 |
| V10-022223 | XAUUSD | m15 | 254 | 2 | 0.50 | ~400 d |
| V10-022226 | XAUUSD | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-022227 | XAUUSD | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-026129 | XAUUSD | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-026130 | XAUUSD | h4 | 0 | 0 | 0.00 | NEVER (no bars) |
| V10-026133 | XAUUSD | h1 | 66 | 1 | 0.25 | ~800 d |
| V10-026134 | XAUUSD | h1 | 66 | 0 | 0.00 | NEVER at 0 |
| V10-026168 | XAUUSD | h1 | 66 | 0 | 0.00 | NEVER at 0 |
| V10-026169 | XAUUSD | h1 | 66 | 0 | 0.00 | NEVER at 0 |
| V10-026179 | XAGUSD | m15 | 0 | 0 | 0.00 | NEVER (no bars) |

### Track C (18 research cells — NEVER counts toward promotion)
Signals: V10-022771 (XAUUSD m15) 6, V10-022775 (XAUUSD m15) 5, V10-022785 (XAUUSD h1) 1,
**V10-019296 (XAUUSD m15 round_number_fade) 50 → rate 12.5/day → t200 ≈ 16 d**; all other
cells 0 (same data-coverage gaps as Track B). research_trades=50 = that single ≥30-signal
cell's pool metrics (wr=0.36, pf=0.5842, exp_R=−0.7064 at 4.0 d — losing so far, honest).

## ROOT CAUSES (verbatim, artifact-traced)

1. **Slow-TF pre-registration (mission-diagnosed, CONFIRMED).** Track A/B candidates were
   pre-registered on H4/H1 (Track A: 2×h4 + 1×m15; Track B: 4×h4 + 6×h1 + 4×m15). Observed
   accrual: h4/h1 cells 0–1 signals in 4.0 days (0–0.25/day) → time-to-200 = **400–800+ days
   at current rates — or NEVER** for the zero-signal cells. This is the (a) root cause from
   the mission: under-powered for n≥200 on any practical horizon. CONFIRMED, not assumed.

2. **Data-coverage starvation — XAGUSD/CHFJPY have NO m15 stores at all.**
   `data/forward/v14_universe.json` yahoo mapping declares `GC=F (XAUUSD): [15m,1h,1d]` but
   `SI=F (XAGUSD): [1h,1d]` and `CHFJPY=X: [1h,1d]` — 15m was never wired for silver/CHFJPY.
   Result: 10 of 35 cells (all XAGUSD m15/m30 + CHFJPY m15/m30) show `forward_bars=0,
   "insufficient forward/context bars yet"` EVERY cycle. These cells are not slow — they are
   DATA-BLOCKED (m30 derives from m15).

3. **h4 derivation starvation — h1 context depth insufficient.** h4 series are derived from
   h1 stores with the 600-h4-bucket warmup rule (=2400 h1 context bars required, per
   v14_universe warmup_context h1_multiplier=4). Actual h1 context stores hold only
   CHFJPY 1692 / XAGUSD 1575 / XAUUSD 1579 rows → ~393 h4 context buckets + ~24 forward
   h4 buckets ≈ 417 ≤ 600 warmup gate → `load_forward_series` returns None → **all 6 h4
   cells permanently 0 bars** even though their symbols have live h1 feeds. The collector's
   Yahoo h1 context fetch yielded ~70 days of h1 rows (~1600), not the required 2400.

4. **Pool-counting mechanic (disclosed, NOT silently changed).** The executor's
   `metrics_and_save(save_trades=n>=30)` means a cell with <30 forward signals writes no
   trades_file and contributes 0 rows to the pooled Track A+B portfolio sim. With the best
   Track A cell at 11 signals, pooled forward_paper_trades=0 is arithmetically correct AND
   the per-cell raw signals are visible in cells_v14.jsonl. Counters stay UNCHANGED this
   cycle (no silent mid-campaign counter redefinition); a data-mechanics revision is
   listed as a PROPOSAL below.

## Honest expected time-to-200 FORWARD trades at current rates

- Track A as configured: best cell ~73 d (XAUUSD m15); the two h4 cells: never (blocked by
  cause 3). Track A pooled n=200: **months at best; structurally impossible as-is**.
- Track B as configured: best cell ~400–800 d; 12/14 cells at literal zero accrual.
- Track C (not promotable): only the m15 XAUUSD cells accrue meaningfully (1.25–12.5/day).
- CONCLUSION: mission root cause (a) confirmed verbatim — Track A/B cannot reach n≥200 on
  useful horizons; fast-TF Track D pre-regs (Z3) + historical backfill (Z2) are the
  bar-preserving unblock; plus the data-coverage proposals below.

## PROPOSALS (require owner approval — NOT executed this cycle)

- P-1: extend v14_universe yahoo mapping with 15m for SI=F / CHFJPY=X (subject to Yahoo
  ~60-day 15m depth limit — disclosed) OR add broker M1→m15 resample as the m15 feed for
  those symbols once parity is evidenced (now permitted in principle by ACTIVATE BROKER
  SOURCE, but NOT wired this cycle; would be a NEW pre-reg/data-mechanics revision).
- P-2: raise collector Yahoo h1 context depth to ≥2400 rows (h4 warmup requirement) or
  fetch h1 context with pagination; enables the 6 h4 cells to start accruing (still slow).
- P-3: persist trades_file for cells with <30 forward signals so pooled counters reflect
  real forward occurrences below the save threshold (counter-mechanics revision, applied
  prospectively only, never retroactively).

## Barrier integrity

- R10: NO bar lowered, NO active pre-reg edited, NO retroactive counters.
- pass-set=0; forward_demo_trades=0; V8 rc=7 guard active; NO order code.
- Historical 8,125,655 replays NEVER summed with forward counters; Track C never counts.

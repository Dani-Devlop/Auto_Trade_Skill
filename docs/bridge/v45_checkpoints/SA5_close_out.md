# SA5 — CLOSE-OUT (R103) — 2026-12-23T10:00–10:05Z

## Verdict

**SA5 COMPLETE with one disclosed correction: counters.json regen verified
monotonic with the 8,125,655 invariant EXACT and fwd_demo=0; reconcile ran
TWICE — pre-fix MISMATCH x1 (false positive, root-caused code-level, fix
committed 0dfca6c BEFORE the device re-run) → corrected reconcile
`mismatch_count: 0` on a STRICTER check. Cells parity: per-track counters ==
cells ledger sums ALL consistent; counted state is DEVICE-AUTHORITATIVE with
an origin observability gap disclosed below.**

## counters.json (state copy, fresh) — verbatim invariants

- historical_replays_total_all_phases = **8,125,655** (EXACT; never summed)
- forward_demo_trades = **0**; forward_and_historical_never_summed = true
- forward_start_utc = 2026-12-12T16:53:54Z; track_b RETIRED frozen 35
- generated_utc = **2026-12-23T07:42:02Z** — last COMPLETED compute cycle
  before the 09:43:38Z kill-switch halt (halted cycles skip regen; idempotent
  recompute would be byte-identical — disclosed; monotonic namespace intact).

## Reconcile — both runs disclosed verbatim (R51: history never rewritten)

1. **Pre-fix run (09:57Z, committed checker):** `RECONCILE MISMATCH x1`
   — `forward_paper_trades=19 != cells last-row sum=127`.
2. **Root cause (code-level, not data):** `forward_paper_trades` is the
   Track A+B POOLED PORTFOLIO-SIM accepted n (v14_executor.py L17 docstring
   + L3084-3091 `portfolio_sim(pools track_a+track_b)` under execution
   constraints) — NOT the raw per-cell trades sum. The pre-3S check summed
   ALL non-research meta-track ids (K 74 + V10 23 + F 13 + G 9 + H34 8 = 127
   over 226 fwd_ids) — apples-vs-oranges once post-GB2 tracks accrued trades.
   Per-track counters were verified consistent on device VERBATIM before any
   code change (track_k 74==K cells 68+6; track_h34 8==8; research_trades
   92==track_c 92).
3. **Fix (commit 0dfca6c, before device re-run):** check made STRICTER —
   (1) per-track consistency for EVERY meta track carrying a counter;
   (2) forward_paper_trades == forward_execution.n pool-sim bookkeeping;
   (3) research side unchanged. Tests 7/7. The pre-fix mismatch result is
   preserved verbatim here and in the commit message — never erased.
4. **Corrected run (10:00Z):** report at
   `/root/forward_state/data/forward/reports/v45_reconcile.json` →
   **`"mismatch_count": 0`** (copy committed:
   `SA5_reconcile_report_corrected.json`). Full pass detail:
   - shadow: record n=47 == journal EXITs 47; sum_r −6.081553 == −6.081553
   - cells_track_sums: track_a 22, track_c 92, track_e 1, track_f 13,
     track_g 9, track_h34 8, track_k 74, all staged tracks 0 — every counter
     field matched (any drift would have fired)
   - pool bookkeeping: forward_paper_trades 19 == forward_execution.n 19
   - broker_latest_account: balance 3000.0 / equity 3000.0 /
     server MetaQuotes-Demo (latest ACCOUNT echo in the snapshots file is the
     Y1-era row utc 2026-12-16; the LIVE account via the R106 round-trip
     09:35Z today shows the identical balance/equity — cross-consistent).

## Cells parity (device==origin) — honest architecture disclosure

- The counted state (cells_v14.jsonl 205,288 lines / 52,180,596 B sha
  `de796f49...`; counters.json; manifest.json) lives in the STATE tree
  `/root/forward_state/data/forward/` (executor `--root` since the 3P
  rebuild). The pusher commits from the CODE tree (`/root/ats`), where the
  counted-state copies are FROZEN at the 2026-12-18T10:42:25Z outage
  snapshot (last counted-state origin commit fd0c036) — only the shadow
  namespace (repo-tree) flows to origin every ≤10min.
- Therefore: per-track parity (the substantive check) is verified
  DEVICE-SIDE by the corrected reconcile (above); origin's counted-state
  mirror is stale-at-outage and DISCLOSED as an observability gap. Fix
  proposal (follow-up cycle, owner visibility): add a bounded state→repo
  mirror of counters.json + a ledger head/tail snapshot to the pusher path.
  NOT executed this cycle (new scope; R95/R97 discipline).
- The invariants themselves (8,125,655 / fwd_demo=0 / never_summed) are
  IDENTICAL in both copies — verified today on both (stale 12-18 copy at
  SA2 poll; fresh 07:42 copy in SA5).

## Kill-switch interaction (cross-ref)

The halt freezes counted accrual (composition stays 242); counters regen
continues idempotently on completed compute cycles. Close-out therefore
reflects the last completed post-clear cycle — exactly the R103 bounded-
polling semantics; nothing was forced, nothing fabricated.

## Invariants

8,125,655 EXACT / fwd_demo=0 / never_summed / pass-set=0 / rc=7 LOCKED /
no orders / no scheduled tasks (R97).

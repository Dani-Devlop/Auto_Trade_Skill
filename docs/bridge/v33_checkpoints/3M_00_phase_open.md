# 3M_00 — PHASE 3M (v33) PHASE OPEN + IN-CYCLE FINDING DISCLOSURE

Generated: 2026-12-19T17:21:00Z (UTC). Owner message: **PHASE 3M (v33) — 4-CYCLE DEEP
RESEARCH MARATHON + PRODUCTION PUSH + RUBRIC 80-85%** (supersedes v32). All work
sandbox-first (device STILL UNREACHABLE; SSH egress-blocked). GitHub-as-transport primary
(R51); owner noVNC :6080 for device. No REAL orders; no bar lowering; no fabrication; no
auto-promotion; shadow rc=7.

## OWNER WORDS CAPTURED VERBATIM (effective this message)
KEEP BAR ; AUTHORIZE 4-CYCLE DEEP RESEARCH ; AUTHORIZE MINING N=500+ ; AUTHORIZE REGIME
ATLAS V4 ; AUTHORIZE MICROSTRUCTURE V4 ; AUTHORIZE PORTFOLIO UNLOCK ; AUTHORIZE RISK
MODELING V4 ; AUTHORIZE PRODUCTION-READY ; TARGET 80-85% RUBRIC.
(CONNECT MT5/CONNECT LIVE/AUTONOMOUS remain gated by pass-set>0; REBUILD NOW when device
accessible.)

## DEVICE STATUS (R51 honest)
- Last device artifact: fd0c036 2026-12-18T10:42:25Z; zero cadence commits since.
- Device dark ~30.6h at phase open. ROTATE/REBUILD remain owner-pending (Railway
  dashboard action; KEEP /root volume). v313l_rotate_verify.py harness stays armed.

## CARRY-STATE RECONCILIATION (disclosed verbatim, no state invented)
The PHASE 3M message STATE section reflects a **pre-3L snapshot** (3J-era): "tests 437/0;
playbook v8; dashboard v2.2; rubric 76.0%; mining N=294 2 survivors (Track U2 staged);
risk modeling 260 pools". The ACTUAL committed ground truth at HEAD `179128d` (3L FINAL)
is strictly ahead of that snapshot and is what this phase builds on:
- tests **448/0** canonical (+ paths 7/7, merge 16/17 same disclosed skip);
- playbook **v10**, dashboard **v3.1**, rubric **77.0** (single blocker OWNER ROTATE
  +6.0 => 83.0 IN BAND);
- mining: 3J N=294 (2 BH survivors => Track U2 staged, per-bar gate — see audit below)
  **plus** 3L N=228 (47 BH survivors => Track W enqueued);
- regime atlas v3: 2 BH survivors => Track Z enqueued (2 cells);
- risk modeling v3: **530 frozen pools** + 15 forward ledgers (0/530 ruined at 1% sizing);
- portfolio: honest refuse STANDS (R58);
- composition: executor 106 scenarios (A3/B0/E5/F5/G2/K2/H34-1/L2-1/M1/N1/P1/R1/Z2/W47 +
  staging T5/T2-7/U2-4 + C18); B RETIRED frozen35; G research-only (R47);
- counters invariants EXACT: historical 8,125,655 (NEVER summed), fwd_demo=0, pass-set=0,
  rc=7 LOCKED. Forward start 2026-12-12T16:53:54Z; day-30 2027-01-11.
No numbers from the stale snapshot were used where a committed artifact supersedes them.

## IN-CYCLE FINDING (discovered during 3M cycle-1 recon; disclosed verbatim; remediation
## pre-registered BEFORE any re-run per R13)

**R15 entry-side row-filter off-by-one leak (two classes).** The 3M recon empirically
verified, on committed data:

1. **Bar-stamp conventions (proof):** h1/h4/d1 bars are stamped at bar OPEN time
   (XAUUSD h1 stamp 13:00 OHLC == m15 aggregate over [13:00,14:00), exact match;
   d1 stamp day-D 00:00 contains **day-D's** OHLC, exact match vs h1 same-day aggregate).
2. **Base replay engine CLEAN:** `replay_fast` computes signals on CLOSED bar i and
   enters at `o[i+1]` (next bar open) — no leak in base rows or any per-bar replay-side
   gate (Track U2 volgate, Track G meta-label, Track F/K/H34/M/N/P/R/T2/T5 staging are
   per-bar/replay-side => NOT affected).
3. **Class-A (intraday incomplete-bar):** the row-filter feature pattern
   `searchsorted(series.ts, entry_ts, side="right")-1` selects the bar **containing** the
   entry instant — whose close/high/low/ADX/EMA are FUTURE information at entry. Affects
   the 3L mining families evaluated at entry ts on h1/h4/lead series (O1/H4/R6/VP/AD/E5/
   E4/DC/VS/AT/LLX/LLA = 12 of 16 families; **42 of 47 Track W cells**; GP/SE/DW safe).
4. **Class-A1 (d1 entry-day close):** 3L family M2 (`d1 ret20`) reads
   `c[bisect_right(d1.ts, ts)-1]` = the **entry day's close** — verified 187/187 rows of
   base V10-017853 use the same-day (incomplete) bar. 3 Track W cells are M2-tagged
   (TRACKW-034/043/046).
5. **Class-A3 (Track Z ref-state):** `_track_z_ref_state_at` maps an entry (d1 bar open,
   day D+1 00:00) to the GMM state of the bar stamped day D+1 00:00 = the ENTRY DAY's
   state computed from the entry day's full OHLC — future info at entry. Affects both
   staged Track Z cells' historical gate evidence.
6. **Class-B (d1 bias current-day):** `d1_bias_map` maps a trading-TF bar of day D to the
   d1 bar stamped day D 00:00 and uses its ema20/close — in HISTORICAL replay that is the
   finished day-D close (future info); in FORWARD on device the live d1 series holds the
   partial day (honest current info) => train/forward semantics mismatch. Exposure:
   bias-d1 registry scenarios = 4,064/29,586. Counted/bound tracks: **ONLY Track E's
   V10-005713 scenario** (bias=d1) — all other counted bases verified bias=any (A
   017850/017900/017853, F EURJPY/AUDJPY/CHFJPY/GBPCHF/USDJPY families, K pullback_ma,
   H34 divergence, M 002209, N 024378, L2 017853, P/R leadlag, T2/T5/U2 registry copies
   of any-bias bases). Track W: 2 of 47 cells sit on bias-d1 base V10-005713
   (TRACKW-046 + 1) and inherit Class-B in their base rows.
7. **Track L2 gate audit (bound, disclosure-only):** `_track_l2_h1_slope_ok` indexes
   slope at the first h1 stamp >= entry ts — on historical data that bar's ema50 close is
   future (Class-A family); on device the forward store holds completed bars only, so the
   overlay is conservative/fail-closed in forward. L2 is BOUND (forward_start
   2026-12-17T21:35:08Z) => semantics NOT changed mid-track (R10/R50); disclosed here as
   historical-evidence contamination note only.

**Honest-zero impact: NONE.** All leaks are evidence-INFLATING classes; the historical
campaign produced pass-set=0 anyway (8,125,655 replays, nothing passed) — the honest zero
STANDS (F-3 precedent logic, verbatim). Forward counters untouched: fwd_demo=0, rc=7,
every staged cell UNBOUND (n=0) — **no counted trade ever existed under the leaky
conventions** (W/Z bound=UNBOUND, lesson-26), so correction happens strictly BEFORE any
device binding.

## REMEDIATION PLAN (pre-registered in the NEXT commit, run AFTER it — R13 order)
- **C1 (unified completed-bar index):** feature index at entry ts T on a series with
  open-stamps and duration D: `idx = searchsorted(stamps, T - D + 1, side="right") - 1`
  (includes exactly bars whose CLOSE time <= T). D: h1=3600, h4=14400, d1=86400.
- **C2 (bias):** per signal bar i use the last COMPLETED d1 day at the ENTRY instant
  (C1 evaluated at `s.ts[i+1]` on the d1 series) — matches forward reality for intraday
  trading TFs and d1-TF strategies alike.
- **C3 (Track Z gate):** reference GMM state = state of the last d1 day whose close time
  <= entry ts (C1 on the pinned-params ref series) — computable identically on device.
- **Scope:** re-run 3L mining N=228 under C1(+C2 for base 005713 rows) => Track W spec v2
  (mechanical survivors re-derivation, BH-FDR re-run over all 228, zero selection);
  re-run Z atlas 12 pooled variants under C3 => Z evidence v2 (cells kept ONLY if gates
  still pass, else mechanically removed); executor + parity tests + composition pins
  updated; U2/T2/T5/F/K/H34/M/N/P/R audit verdicts recorded (no changes needed);
  Track E-005713 Class-B disclosed (bound; forward honest; historical pool evidence
  annotation only).
- All 3M NEW mining (N=540) and atlas v4 run under C1/C2/C3 from the first line.

## 3M CYCLE PLAN (4 cycles; commit+push+TG each)
- CYCLE-1 (MISSION IA): 3M_IA0 remediation (above) + IA1 deep mining N=500+ (corrected)
  + IA2 regime atlas v4 (dwell+transition, corrected) + IA3 verification + IA4 integrity.
- CYCLE-2 (MISSION IB): IB1 microstructure v4 (computability-honest funding legs) + IB2
  risk modeling v4 (VaR/CVaR/stress/ratios) + IB3 integrity.
- CYCLE-3 (MISSION IC): IC1 portfolio unlock attempt (mechanical rule on full in-repo
  ledgers; honest verdict either way) + IC2 production-ready verification + IC3 integrity.
- CYCLE-4 (MISSION ID): ID1 rubric recompute (R54 no inflation; 80-85% or missing+plan) +
  ID2/ID3 gate distances/ETA/confirm-reject status + ID4 final integrity + FINAL TG +
  STOP. IE (day-30 ladder + decision forks) carried in the final checkpoint.

## INVARIANTS AT PHASE OPEN (EXACT)
historical_replays_total_all_phases = 8,125,655 (never summed with forward; untouched).
forward_demo_trades = 0. pass-set = 0. rc=7 LOCKED. No orders (R1). No auto-promotion
(R25). No bar movement (R10). Secret scan CLEAN at 3L close (re-run each cycle).

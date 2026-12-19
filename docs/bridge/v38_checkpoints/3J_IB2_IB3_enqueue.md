# 3J IB2/IB3 — SURVIVOR VALIDATION + TRACK U2 ENQUEUE (STAGED)

generated_utc: 2026-12-19T15:20:00Z.

## IB2 — Forward-feature computability validation (2 survivors, 4 cells)

| check | result |
|---|---|
| tsmom_daily primitive shared with executor | PASS — executor eval loop uses prim.PRIMITIVES.get(scen["primitive"]) (same registry object as mining) |
| D1 lookback 252 + skip 21 computable | PASS — yah_XAUUSD_d1_context.csv.gz / yah_XAGUSD_d1_context.csv.gz each carry 1,900 bars (>= 252+21 with margin) |
| Vol-gate window (trailing 500-bar pctile-40 ATR14/price) computable | PASS — 1,900 d1 context bars >= 500 window + 50 min-obs rule; warmup raised to 1200 D1 bars for U2 cells (disclosed; global 600 is m5-centric); warmup-entry trades never counted (AD-017, engine verbatim) |
| Gate implementation parity | PASS — EXACT parity smoke test vs mining vol_pctile_threshold on a 900-point synthetic ratio (max abs diff 0.0, seed 7) |
| Params verbatim / no re-fit | PASS — scen params = registry family + the single preregistered override {"horizon_cap": 126} for config B (R15); exits R4 UNCHANGED |
| Forward feed source | Yahoo D1 vs mining histdata D1 — SOURCE DIFFERENCE DISCLOSED (Track F m5 precedent, R9) |
| Scenario registry collisions | NONE — TRACKU2 ids unused before (grep verified); T2 builder regression-tested intact after patch (7 scenarios) |

## IB3 — Enqueue verification (R45/R25/R10)

- Enqueue rule: pre-registered in the mining prereg (enqueue_rule) — ONLY BH-FDR-rejected
  G1-G4 passers; satisfied by CRCFG-d1-long-{}-v40 and CRCFG-d1-long-{"horizon_cap": 126}-v40.
- Executor patch STAGED (committed this cycle): TRACK_U2_SPEC (4 cells), _track_u2_scenarios
  builder, entry-side vol-gate block (apply_masks → gate → replay order, mining-verbatim),
  own forward_start UNBOUND (lesson-26 two-deploy bind), per-track counters namespace
  (track_u2_trades_forward / cells_forward / bound_utc / note), scenario-count log line
  extended with "U2 2 ... u2_bound=UNBOUND".
- **Scenario count verbatim: 53 (device, last observed log line 2026-12-17T21:52:16Z:
  "53 scenarios (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / C 18)")
  -> 57 post-patch** (select_scenarios smoke test at HEAD: total 57, U2 = 4, T2 = 7 intact).
  B's 14 cells remain RETIRED-frozen (listed, not counted).
- Binds: TRACK_U2_FORWARD_START_UTC = None -> UNBOUND; NOTHING counts until the first
  post-patch executor cycle is observed verbatim in the device executor.log; then the constant
  is set to that cycle UTC and committed (two-deploy bind). Counters monotonic; fwd_demo=0;
  historical 8,125,655 never touched (EXACT throughout the patch diff).
- The device applies the patch on its next cycle/deploy (GitHub-at-boot, R51). Device pusher
  remains silent since 36fc278 — bind verification is OWNER-PENDING, disclosed honestly.
- NO promotion (R25): U2 cells enter forward accrual like every other track; verdict only at
  n>=30/cell + FULL B6 + SPRT live-cross (R50). NO REAL orders (R1); rc=7 shadow LOCKED (R52).

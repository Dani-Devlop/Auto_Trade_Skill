# PHASE 4C — SA0/SA1/SA2 BIND VERIFICATION + SA3 ACCRUAL-MAX

**Verified**: 2026-12-24T21:25-21:30Z (device probes + repo parity) | Disposition: **BINDS ALREADY ACTIVE — VERIFIED, NOT RE-BOUND**

## SA0 — BIND AS (seasonality) — VERIFIED ACTIVE

| Check | Result |
|---|---|
| Spec present + sha16 | `trackas_cells_v51.json` sha16 `c8939121535e2e80`, **18 cells** (TRACKAS-001..018) |
| Executor binding | `TRACK_AS_FORWARD_START_UTC = "2026-12-24T11:05:24Z"` (v52 ZB0, owner word BIND AS) |
| Forward-start pinned? | YES — first post-patch cycle observed verbatim in device executor.log at 11:05:24Z (composition-era line "… AS 18 / AT 2 / AU 1 … as_bound=UNBOUND" precedes pin; lesson-26 mechanical bind) |
| Counted-from | 2026-12-24T11:05:24Z only (R114); never retroactive |
| Mode | FORWARD-ACCRUAL-ONLY (R158): promotion still requires frozen forward gates R142/R145 on LIVE counters |
| Counters monotonic | cells_v14.jsonl recompute idempotent; n=0 rows present for AS cells (fresh ledger has all 378 ids) |
| Kill-switch armed for track | executor consumes active=true halt-before-compute (R53 build-only intact) |
| Parity | device repo HEAD 29ee245 == origin/main == sandbox clone |

## SA1 — BIND AT (regime) — VERIFIED ACTIVE

Spec `trackat_cells_v51.json` sha16 `e9ce7255136a4c21`, **2 cells** (TRACKAT-001..002); same pinned instant 2026-12-24T11:05:24Z (v52 ZB1, owner word BIND AT); accrual-ONLY; identical discipline as SA0.

## SA2 — BIND AU (microstructure, meta-label) — VERIFIED ACTIVE

Spec `trackau_cells_v51.json` sha16 `2ecb5b40d776eafe`, **1 cell** (TRACKAU-001); meta_label_lr_v51 **pinned weights** (no on-device fit — R119 reproducibility); same pinned instant (v52 ZB2, owner word BIND AU); accrual-ONLY.

**Stale-state disclosure (verbatim)**: the PHASE 4C message specifies "AS 12 cells / AT 12 cells / AU 12 cells" — the actual committed specs hold AS 18 / AT 2 / AU 1. The message snapshot is stale-hypothetical; the committed, owner-worded specs govern. No re-shaping of bound tracks without a new owner word (no gate re-shop R10).

## SA3 — ACCRUAL-MAX measurement (crypto 24/7 + T3 + multi-symbol)

Evidence (fresh heartbeats + collector probe 21:23-21:27Z):
- collector cycle 146s; **backfills_this_cycle 21**; **t3_admitted this cycle: AAVEUSDT, HBARUSDT, PEPEUSDT, UNIUSDT, XLMUSDT** (T3 admission continuing multi-symbol expansion)
- forward_service: collector_rc 0, executor_rc 0, cycles 30, degraded false (stable cadence)
- Aggregate forward accrual since binds: counters fwd paper 23; per-cell NPZ trailing-7d rates (lower bounds, write-on-close lag disclosed): C-022775 2.571/d, K-002 2.143/d, A-017853 1.429/d, 019311 1.714/d, 022785 2.000/d, 019282 1.571/d, 022791 1.286/d, H34 1.286/d, E-024378 1.143/d
- Sum of trailing-7d rates across the 9 sampled active cells ≈ **14.1 signals/day** — T3 crypto 24/7 admission is the dominant accrual driver; FX/metals cells accrue on session hours only.
- Honest note: signal allocation per cell is bounded by executor cycle logic; no bar lowering, no force-fire (R50 fire-on-live-cross only). "GATE ACCEL MAX" is already embodied by T3 multi-symbol admission (v54.1 ZB) — verified live this cycle.

## Verdict

SA0/SA1/SA2 **VERIFIED ACTIVE** (no patch applied — bind exists, pinned, monotonic, parity green). SA3 measured; uplift real and continuing. Counters untouched. rc=7 LOCKED. Next: SB monitor refresh (4C_/SB1_SB2_gate_monitor.md).

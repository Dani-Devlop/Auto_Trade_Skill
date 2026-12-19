# 3J IB1 — MASSIVE MINING RUN N=294 (prereg 4415f38 committed BEFORE run, R13)

generated_utc: 2026-12-19T14:55:00Z. Prereg: docs/preregistration/v383j_mining_prereg_ib1.json
(commit 4415f38 — grid count/compile/registry-base dry-checks ALL OK before commit).
Script: scripts/v383j_mine_ib1.py (harness lineage v36m_mine_ib1.py, structure verbatim).

## Run (deterministic, seed 20261219)

- Grid: **294 variants** (16 NEW families CN..DC) == prereg N exactly (in-run assert).
- 86 configs (pooled (family, params, tf, dir, filter) across symbols); 6 DC pair configs.
- **483,038 net trades** replayed, costs INCLUDED (v10 CostEngine verbatim), 0 error variants.
- Elapsed 31s. Engine UNCHANGED (R15): load_series/indicators/apply_masks/replay_fast/gate_filter.
- Gates G1-G5 verbatim v45 GB3 (G1 WR>=0.55/PF>=1.5/DD<=15/n>=50 per symbol; G2 pooled n>=200,
  >=2 symbols; G3 ADX trend>=25 AND range>=25 pooled trades; G4 70/30 OOS n>=60 PF>=1.3 WR>=0.52;
  G5 sign-flip permutation 1000 shuffles + BH-FDR q=0.10 over ALL 294).
- DA_session_momentum_idx: 0 trades (session-open momentum produced no qualifying entries on the
  m15 index window) — disclosed verbatim, not silently dropped.

## F-3 LATENT BUG (DISCOVERED + FIXED in-cycle, full disclosure)

- The v36m-lineage harness did `verdict["verdict"] = "CANDIDATE"` WITHOUT appending the verdict
  to the `verdicts` list — any config reaching the CANDIDATE branch was **silently dropped** and
  never BH-FDR tested.
- Historical audit (verdict completeness, distinct-cfg vs verdicts): v45_vwx 24/24, v36k HB1
  38/38, v36k HB3 20/20, **v36m 86/86 — 0 MISSING on every prior cycle**: the bug was LATENT
  (no prior config ever reached CANDIDATE) — **all prior honest-zero verdicts are UNAFFECTED**.
  v39_ae4_mine.json uses a different trial-level schema without the branch; v34_z2/v36_ac2/
  v38_ad3/v36k_parallel have no CANDIDATE branch.
- FIRST TRIGGERED by this run: the two CRCFG-d1-long configs passed G1-G4 and were silently
  dropped (first run reported 84 configs / 0 survivors). Fixed (append restored) in
  scripts/v383j_mine_ib1.py AND scripts/v36m_mine_ib1.py (latent), re-run, disclosed here.
  Deterministic parity: same seed, same permutation-call order (the dropped configs already
  consumed their rng draws in run #1), same p-values.
- Lesson recorded: verdict-completeness assert (len(verdicts)==len(cfg_syms)) added to the run
  output check below.

## Results (post-fix, committed)

- 86 verdicts — completeness assert PASSED (86 == 86 distinct non-error cfgs).
- fail stages: 84 configs FAIL at per_symbol_base_or_min_symbols (G1/G2-min-symbols).
- **2 BH-FDR SURVIVORS (verdict ENQUEUE)** — first mining survivors since Track F (v28/v31):

| cfg | pooled_n | pooled_WR | pooled_PF | regimes (flat/trend/range) | OOS_n | OOS_PF | OOS_WR | p | verdict |
|---|---|---|---|---|---|---|---|---|---|
| CRCFG-d1-long-{}-v40 (tsmom_daily p0 verbatim, D1 long, vol-gate 40) | 828 | 0.603865 | 4.618855 | 153/358/317 | 220 | 3.139851 | 0.540909 | 0.000999 | ENQUEUE |
| CRCFG-d1-long-{"horizon_cap": 126}-v40 | 828 | 0.615942 | 4.455419 | 153/358/317 | 220 | 3.139851 | 0.540909 | 0.000999 | ENQUEUE |

- BH-FDR math (n=86, q=0.10): rank1 0.000999 <= 0.001163 REJECT; rank2 0.000999 <= 0.002326
  REJECT; rank3 p=1.0 > 0.003488 stop -> kmax=2 -> exactly 2 rejects. Both survivors REJECT.
- G1 base-pass symbols for BOTH configs: **XAUUSD** (n=187 WR 0.7861 PF 14.559 DD 6.81%) and
  **XAGUSD** (n=75 WR 0.7733 PF 15.303 DD 7.77%); EURUSD/USDJPY/GBPUSD/SPXUSD fail G1
  (DD 29-37% / WR<0.55) — disclosed; the OOS gate was passed on the FULL 6-symbol pool (no
  cherry-pick), G3 regime coverage holds on the full pool.
- Running cycle mining total: 850 prior + 294 = **1,144 variants**; honest zeros #1-#3 stand;
  this cycle yields the first ENQUEUE verdicts.

## Honesty labels

- Pre-registered BEFORE run (R13): grid, gates, seed, filters, DC structural-FAIL disclosure —
  all committed 4415f38 before execution. Gates UNCHANGED (R10 — KEEP BAR owner word). The
  survivors passed the SAME bar as every prior cycle; the F-3 fix did not move any gate, it
  restored the pre-registered decision procedure.
- Regime-artifact caveat (disclosed, NOT hidden): 2024-2025 was a persistent metals bull regime;
  a long-only daily-momentum family naturally concentrates there. This is EXACTLY what forward
  accrual + SPRT (p0=0.5/p1=0.55, n>=30) judges — enqueue is NOT promotion (R25); no REAL orders
  (R1); rc=7 LOCKED (R52); counters EXACT 8,125,655 / fwd_demo=0 / never_summed untouched.
- DC single-symbol structural FAIL disclosure carried (CJ precedent): 6 pair configs, verdicts
  FAIL at G2-min-symbols, metrics verbatim in results JSON.

## Downstream

- IB2: forward computability validation (d1 context 1900 bars/symbol >= 252 lookback + 500
  percentile window; tsmom_daily shared via prim.PRIMITIVES; Yahoo d1 forward feed source
  difference disclosed, Track F precedent).
- IB3: Track U2 enqueue — 4 cells (2 configs x 2 base-pass symbols), executor patch STAGED
  (UNBOUND until first post-patch device cycle observed verbatim, lesson-26); scenario count
  53 -> 57 post-patch; no promotion; no REAL orders; device applies on next pull/deploy.

# v39.1 Checkpoint 04 — AE4 NEW-FEATURE MINING + ENQUEUE (owner word NEW-FEATURE MINING)

Generated: 2026-12-18 cycle-1. Pre-registration committed BEFORE eval (ea8dd9e, sha16
ab0661bac577e3e2 — commit-order proof). PASS SET=0. No orders. No bar lowering.

## Scale disclosed

- N declared 48, evaluated 47 (F3 family fully evaluated; UPX proxy built from 5 local majors;
  zero contingency drops), 8 families, 6 registry bases + 2 constructed crypto bases
  (BTCUSDT/ETHUSDT pullback m15, engine-exact constructs, no registry id — disclosed).
- BH-FDR within the 48: 47 valid tests, k=41 rejected ranks. Disclosure: metal-base p-values are
  heavily left-tailed (long metals bull 2024-25), so BH rejects most ranks — BH alone is NOT the
  filter; the full frozen gate is. Positive-dependence (Benjamini-Yechiam robustness) noted.

## Survivors (ALL frozen gate legs + BH; verbatim from data/battery/v39_ae4_mine.json)

| Trial | Base | Filter | filt n | filt PF | base PF | keep rate |
| --- | --- | --- | --- | --- | --- | --- |
| F1-V10-017850-k12 | 017850 XAG h4 | XAU 12h-ret aligned | 80 | 7.6971 | 4.999 | 0.661 |
| F1-V10-017850-k24 | 017850 XAG h4 | XAU 24h-ret aligned | 76 | 16.3527 | 4.999 | 0.628 |
| F2-V10-017853-k24 | 017853 XAU m15 | XAG 24h-ret aligned | 131 | 1.9357 | 1.454 | 0.701 |
| F2-V10-002209-k12 | 002209 XAU m30 | XAG 12h-ret aligned | 57 | 2.9101 | 2.355 | 0.249 |
| F3-V10-017853-k4 | 017853 XAU m15 | UPX 4h-ret inverse | 98 | 2.0732 | 1.454 | 0.524 |
| F3-V10-017853-k12 | 017853 XAU m15 | UPX 12h-ret inverse | 103 | 3.2711 | 1.454 | 0.551 |
| F3-V10-017853-k24 | 017853 XAU m15 | UPX 24h-ret inverse | 103 | 3.6768 | 1.454 | 0.551 |
| F6-V10-017853 | 017853 XAU m15 | DOW top-2 (train-frozen) | 83 | 2.7995 | 1.454 | 0.444 |

Near-misses (exactly one failing leg), 8 of them, enumerated in the results JSON — most fail
n<50 (small-cell bases 005713/016567/002209). Crypto bases honest: pullback long on BTC/ETH has
base PF 0.61/0.64 — every crypto family trial failed pf>=1.5 and dd<=15 (no survivors, disclosed).

## Honest interpretation (no laundering)

The 8 survivors concentrate on 4 base cells and are positively correlated variants of one
phenomenon: metal longs work when the metal (or the dollar, inversely) is trending in the trade's
favor over the prior day. They are NOT 8 independent edges. The dedup policy below exists for
this reason and was stated BEFORE the executor patch.

## Dedup policy (stated before patch; prompt names tracks P/Q/R)

One COUNTED cell per survivor family (highest filt PF in that family); remaining survivors
recorded research-only:

1. **Track P = F2-V10-017853-k24 → TRACKP-001-LL2-XAUUSD** (XAG h1 24h-ret filter on XAU m15
   pullback long). Enqueued. Pre-reg: docs/preregistration/trackP_leadlag_xau_v39.md.
2. **Track R = F1-V10-017850-k24 → TRACKR-001-LL2-XAGUSD** (XAU h1 24h-ret filter on XAG h4
   pullback long). Enqueued. Pre-reg: docs/preregistration/trackR_leadlag_xag_v39.md. LOW CADENCE
   flagged (h4 base, keep 0.628 → n>=30 floor is months; monitor carries the flag).
3. **Track Q = F3-V10-017853-k24 → RESEARCH-ONLY, NOT enqueued** (docs/preregistration/
   trackQ_upx_research_v39.md): forward feature UNAVAILABLE — UPX needs EURUSD/GBPUSD/USDCAD/
   USDCHF h1 forward stores that the collector does not fetch. Enqueuing would create a
   permanently-starved cell (honest refusal). Proposal for owner: collector universe expansion.
4. F1-k12, F3-k4, F3-k12, F6-DOW(017853), F2-002209-k12 → research-only (dedup + prompt naming).

## Verification (all surviving families pooled)

Counterfactual disclosure (device forward stores, verbatim, 11 points — NOT a verdict): the F2
filter would have dropped ALL SIX 12-14 crash-leg losses of cell V10-017853 and kept 3 of 5
12-15 winners (sum +9.33R vs realized -21.56R). Mechanism consistent with the regime-dependence
diagnosis in checkpoint 03.

## Executor deployment (bounded refresh, R2/R19 discipline)

- Patch: 15 anchored edits to scripts/v14_executor.py (own counters/bind/note namespaces,
  scenario builder registry-verbatim copies, deterministic feature helpers, composition log) +
  v26_tg_daily.py P/R lines. All checks OK pre-write; AST syntax gate.
- AF4 rider shipped with the same patch: `save_trades=True` for EVERY cell (R36 per-trade ledger
  persistence) — previously `len(trades) >= 30` (the per-trade gap root cause).
- Refresh (v39_refresh.py, v38 kill/swap/verify pattern): HEAD 3c7425c verified on device,
  41 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / C 18),
  p_bound=UNBOUND r_bound=UNBOUND, executor_rc=0 collector_rc=0, 2 cycles clean at 09:56:05Z.
- Binds: lesson-26 mechanical bind = first observed post-patch cycle **2026-12-18T09:55:01Z**;
  pinning constants commit + follow-up refresh scheduled within this phase (before STOP).
- UNTESTED labels: the P/R cells are UNTESTED-IN-FORWARD (freshly enqueued, zero accrual — the
  mining evidence is historical only, disclosed in the pre-regs).

## Honesty ledger

- No bar lowered; the frozen gate was applied verbatim; BH disclosed with dependence note.
- Track Q refusal is honest-zero discipline (data-gap refusal beats a dead cell).
- Crypto-family zero (0/16 crypto trials pass) recorded verbatim in the results JSON.

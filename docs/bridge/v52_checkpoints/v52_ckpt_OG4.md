# PHASE 5A (v52) OG4 — TRUST DOSSIER v8 (delivered; acceptance owner-gated)

Sections v1-v7 carried (v50 XC5 v2 -> v51 YB5 v3 -> v54 ZA5 v6 -> v48F dossier
lineage; each iteration's deltas disclosed in its checkpoint). v8 ADDS:

## 8.1 On-chain layer (NEW, this cycle)
- Data access: keyless free feeds only (paid APIs absent, disclosed); provenance
  logged per HTTP call (OA0).
- Whale investigation: watchlist 60 labeled entities (vault_like flags verbatim;
  rank-1 $13.73B leaderboard AV with 0 perp margin — verified), moves log with
  pre-declared thresholds (OA1).
- Feature registry: 15 features, hourly, no-backfill/no-interpolation; birth ts
  2026-12-26T10:13:57Z (OA2).
- Integrity: strict no-lookahead join (equal-ts never returned), stale
  quarantine, fail-closed ts parsing; 9 OA3 + 7 OB + 6 OF3 tests pin it (OA3).

## 8.2 On-chain family + confluence gate (NEW)
- OCH family prereg committed BEFORE run; 32 candidates declared; BLOCKED-FEATURE
  honest (0 evaluated today) with BH-FDR deferred to mining time (OB0).
- Confluence gate R201 stricter-only LIVE: journaler outside counters namespace;
  373 fail-closed verdicts (all MISSING_OR_STALE — honest: features born after
  the sandbox signals); promotion sample = confluence-TRUE subset (OB1).
- Walk-forward on-chain: SERIES-PENDING (insufficient history, no fabricated
  backfill) — machinery test-pinned (OB2).

## 8.3 SD4-confirmatory bind (verified verbatim)
- TRACKBE1-001 = EBLd1rng_ext-V10-V10-000153 JPXJPY (perm_p=0.0002, parity
  n=251): bound v54.1 ZC2 (owner word BIND ALL SURVIVORS); spec sha16
  a29a8c8393da89fa executor-asserted; forward pin 2026-12-24T17:50:21Z;
  n=0 honest; kill armed; parity by construction (OB3).

## 8.4 Historical walk-forward held-out (NEW)
- 57 bound-track base sids replayed engine-exact (sandbox R101/R143): 49
  evaluable, 9 held-out PASS (ALL staged bases — reconciled vs pass-set=0, no
  new enqueue), 40 FAIL, 8 crypto local-series-missing (disclosed) (OD0).
- 11 book strategies: SG1 OOS aggregation — 1 survivor (GC/BKE-div5-AVAXUSDT
  bound), 10/11 families honest zero (OD1).
- Rank + fail list feed this dossier + failure taxonomy (OD2).

## 8.5 Robustness/perf (partial DEVICE_DARK)
- Sandbox: held-out replay 21s/57 sids; OF2 MC 1.9s/10k paths (no OOM).
- Device-side perf/RSS + chaos re-drills: UNVERIFIABLE_DARK (carried v48F/v54
  proofs: 3-4 kill-drills PASS, counters byte-stable, binds survive).

## 8.6 Portfolio/risk (governing + supplementary, both verbatim)
- OF1: correlation/HRP/BL DEFER (max 4 overlap days < 20 bar; fabrication guard).
- OF2 supplementary BUILD-ONLY 10k t(3) MC on 339-row raw pool: p_ruin50 3.7%,
  p_ruin_full 0.04%, p_dd>=15% 86.0% (4x horizon, maxDD path convention), ES1%
  $1,011.61, CVaR5% DD 67.4%, stress-2x p_ruin50 100% → capital LOCKED.
- GOVERNING: REFUSE (R10 structural-empty universe; carried p_ruin 0.9084).
  Supplementary informs sizing ONLY after first-confirm + pass-set>0.

## 8.7 Quality
- Canonical suite 740/0 (sandbox, 261s) — carried 724 + 22 new v52 pins.
- Rubric 88.5 standalone recompute (R190 no inflation; campaign band 93.0 carried).
- Secret scan: carried CLEAN (2,590 files) + new files written key-free; device
  re-scan PENDING_DEVICE (OH4).

## VERDICT: DELIVERED — NOT ACCEPTED (acceptance = owner word)
DEMO gate remains BLOCKED by: first-confirm ABSENT + pass-set=0 + owner word
required + (FX closed until 2026-12-27T22:00Z). No gate was relaxed (KEEP BAR).

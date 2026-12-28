# PHASE 6A-FULL-TAKEOVER (v54.3) — MISSION TD + TE + TH CHECKPOINT (cycle-1, sandbox-side)

Generated: 2026-12-28T00:1xZ. Heavy compute sandbox-side per R101/R143; device
dark (TA incident, see v543_TA_TB_takeover.md). NO counters touched; rc=7
LOCKED; no orders.

## TD0 — walk-forward harness: RERUN COMPLETE (deterministic)
- `scripts/v52_od_heldout.py` rerun 2026-12-27T23:52:18Z (train ts<T, eval
  ts>=T, 70/30 split; purged+embargo=0 trade-level as declared in prereg).
- Fresh artifact `data/battery/v52_od_heldout.json`: 57 sids scanned, 49
  evaluable, 8 insufficient/missing-series (e.g. V10-001338 ADAUSDT m15 series
  missing — honest, disclosed).

## TD1 — all bound tracks held-out: 9 PASS (diagnostic-only)
- PASS-list (eval pf>=1.5 AND exp_R>0 AND dd<=15): V10-017850 (expR 2.8925,
  pf 4.424, dd 7.99, n_eval 163), V10-024378 (1.4826/5.579/2.81/235),
  V10-005713 (1.2265/3.754/2.99/143), V10-022785 (1.0578/2.027/5.26/232),
  V10-001192 (0.7052/2.215/2.91/311), V10-002209 (0.5558/1.594/2.86/76),
  V10-019311 (0.4868/1.678/8.98/578), V10-001200 (0.4473/1.692/1.95/148),
  V10-019305 (0.4270/1.536/5.57/206).
- NOTE (honest): the v52 prereg declared "expected HONEST ZERO"; the actual
  rerun shows 9 passers. This is DIAGNOSTIC ONLY (R199: no gate change, no
  promotion, no forward impact). Fail-list = 40 verbatim in artifact.

## TD2 — 11 book strategies held-out table: carried via SG1 OOS aggregation
- `data/battery/v52_od1_book_table.json` (source SG1 mine sha-pinned; NO
  re-replay): 11 families, survivor = BKE-div5-AVAXUSDT (Track GC, bound);
  10/11 honest zero on FULL gates incl BH-FDR + cost2x + shuffle.

## TD3 — RANK: fed to dossier v9 + taxonomy
- Rank = eval expR desc (see artifact `rank[]`); fail-list verbatim; the
  lookahead incident below is appended to the failure atlas (I-54.6).

## TE1 — MASSIVE MINING N=5120 (NEW Z-series) + I-54.6 LOOKAHEAD INCIDENT
- Bases: 80 NEW zero-overlap sids (mechanical registry-order scan; 470 used
  sids excluded; oos>=50 data test; 953 excluded — verbatim in
  `data/battery/v543_te1_base_scan.json`).
- Tags ZA..ZP: mechanically free (13 family modules / 195 prior tags scanned;
  grep corpus no-hit); 16 volume-free constructions (metals volume ABSENT, R45).
- Prereg v1 sha16 f7edb22761b0fe4e -> run v1: 100 gate-passers, 48 BH
  "survivors" -> **VOIDED**.
- **I-54.6 LOOKAHEAD (verbatim)**: v1 `_d1_j` = searchsorted-right-1 returned
  the FORMING daily bar (d1['ts'] are day-OPEN epochs) — its close is future
  info in replay. 100% of OOS rows (1247/1247 on V10-000116) referenced a
  forming bar. A/B proof: ZH ovl_tight pf 6.051->0.725 exp_R 1.679->-0.227;
  ZB pf 3.42->1.61; ZJ pf 3.58->0.78. v1 artifact quarantined
  (`v543_te1_mining_runs_v1_lookahead_contaminated.json`); prereg amended v2
  sha16 f2e6a11951cc48cb (frozen BEFORE v2 run).
- v2 (corrected `_d1_j`: last COMPLETED d1 bar, open+86400<=ts; verified
  parity vs prior-day ground truth): **N=5120, 75 gate-passers, 10 BH-FDR
  survivors** — staged FORWARD-ONLY shadow in
  `data/preregistration/trackz_cells_v543.json` (rc=7, no orders; binding
  resolution disclosed inside: v54.3 "bind immediately" = shadow-forward
  registration; demo/live remain owner-gated).
- p_t=0.0 rows = 6-decimal rounding floor of the frozen g1.pvalue_t convention
  (actual t=6.56 recomputed and disclosed in the staging spec).

## E-SERIES IMPACT (committed v54.1) — disclosed, quarantine pending
- 12/17 committed BH survivors (EC 5, EN 2, EJ 2, EF 3) read the forming d1
  bar -> selection-polluted; EB/EE/EI/EK/EO safe (5/17).
- Forward accrual UNAFFECTED (live runtime reads carry no future info).
- Action recorded: E-series re-qualification (re-mine with completed-bar
  semantics) REQUIRED before any first-confirm/dossier reliance on those
  12 cells; DA bind premise flagged in dossier v9. No bar lowering: the
  gates stay frozen; only the evidence changes.

## TE2-TE6 — reruns complete (fresh cycle evidence)
- TE2 regime (v54_zd3): survivors 8 / passers 10 / N=51.
- TE2 micro (v54_zd4): pairs 30, 3 BH survivors (artifact
  v54_zd4_micro_runs.json).
- TE2 seasonality (v54_zd5a): survivors 0 / passers 0 / N=960 (honest zero).
- TE3 ML meta-label (v54_zd6): 20 bound cells, BH survivors 0 (honest zero;
  per-cell AUC + perm_p verbatim in log/artifact).
- TE4 confirmatory (v54_zd8): NOT CONFIRMED (n=0 obs; honest).
- TE5 ensemble (v54_zd7 prereg): validated-only inputs; carried zero (R148).
- TE6 on-chain family: collector/confluence modules present; device-side
  loops staged (v543_onchain_loop.sh / v543_confluence_loop.sh, supervised at
  TB3); sandbox whale-refresh blocked by device-dark data plane (R202
  fail-closed stale -> confluence cannot fire; disclosed).

## TH — portfolio/risk/unlock
- TH2 ruin: fresh 10k fat-tail MC on the origin-published ledger mirror
  (33 npz, 339 pooled R rows — updated vs v54.1's 322; local cache was stale
  for TRACKAJ-001, repo mirror = device pusher truth 2026-12-26):
  p_ruin 0.0002, p(DD>=15%) 0.1935, 1% ES final $3,012.82, 5% CVaR-DD 27.27%,
  verdict PASS — **BUILD-ONLY supplementary**; GOVERNING verdict REFUSE
  carried verbatim (valid universe structurally empty; carried p_ruin 0.9084);
  CAPITAL LOCKED; the two universes reconciled verbatim (see v54_ZF doc).
- TH1 correlation/cluster: DEFER honest (matrix would be fabricated on thin
  overlap; computed ONLY at >=20 overlap days of FULL ledgers).
- TH3 unlock blockers unchanged: first-confirm ABSENT | pass-set=0 |
  FULL ledgers <20 overlap days. TH4 PBO/deflated/SPA: series-pending (R158).
- TH5 TCA/latency: carried (device-side refresh pending EA 15557).

## Verdict
Sandbox-side missions COMPLETE for TD/TE/TH with two honest zeros (seasonality,
metalabel), one NOT CONFIRMED (confirmatory), one DEFER (correlation), 10
corrected new survivors staged shadow-only, and one material incident (I-54.6)
caught, proven, fixed and disclosed with re-qualification obligations.

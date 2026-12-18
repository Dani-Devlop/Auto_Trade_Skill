# StrategyAfterPassedBackTest.md — EXECUTABLE PASSED-STRATEGY REGISTRY (v9 F6)

Contract (v9 F6): EVERY strategy that passed the backtest bar is registered
here with exact entry/exit/SL/TP/layer plan/sizing/session/gates, source cites,
evidence cells, metrics, version and run ids. **ONLY strategies present in this
file may vote (G9) or execute** — `tests/test_validated.py` enforces that the
promoted set in code matches this file, and `strategy-library/validated.py`
loads its pass-set at runtime. Learned4BookAfterBackTest.md remains the
research ledger; this file is the executable registry. Update on every
promotion / retirement / adaptation-repass.

## PASS SET: **0 STRATEGIES** (honest zero — 2B + 2B-EXT + 2E-GENERATIVE v10 + 2F-SIZING v11, 2026-12-11)

No strategy has ever passed the promotion bar:

> WR >= 55%, PF >= 1.5, DD <= 15%, costs included, >= 200 occurrences,
> >= 2 symbols AND >= 2 regimes.

An empty pass-set is an allowed, honest outcome. NOTHING votes or executes.
Paper/demo trading may still run for research via the standard pipeline, but
G9 consensus cannot include validated strategies while this table is empty.

## Evidence chain for the zero (traceable artifacts)

| run | date | real replays | survivors -> verdict |
| --- | --- | --- | --- |
| 2B stage-1 screen | 2026-12-10/11 | 4,272,580 | 2,321 cells -> **0 survivors** (expected-max factor 3.937 disclosed at N=2321 trials) |
| 2B-EXT stage-1 (intel-gated r2) | 2026-12-11 | 3,853,075 | 2,321 cells -> **20 CGATE survivors** |
| 2B-EXT stage-2 full matrix | 2026-12-11 | (incl. above) | 2,060 cells -> **0 CANDIDATES: all 20 RETIRED** (WR 0.255-0.381, PF 0.819-0.948, DD 57.8-99.8%) |
| 2E-GENERATIVE v10 niche funnel | 2026-12-11 | 5,506,988 | 29,586 scenarios -> stage-0 BH-FDR 471 -> stage-1 136 -> stage-2 OOS 99 -> **38 family candidates -> 0 PROMOTED** (binding legs: DD<=15 38/38 fail, >=2 symbols 28/38 fail; DSR 0.0 at N=19,324; PBO 0.1143) |
| 2F-SIZING v11 ladder | 2026-12-11 | 471 cells re-verified (determinism re-run of v10 trades — no new real trades counted) | 38 candidates re-evaluated at sizing rungs [1.0%, 0.75%, 0.5%, 0.25%] -> **0 promote-eligible rungs, 0 PROMOTED** (rung-invariant legs still eliminate: WR 30/38, syms 28/38, PF 16/38, DD>15% at every rung 13/38; OOS-DSR 0.0 at N_confirm=99 AND N=19,324 AND N=29,586; PSR no-deflation median 0.995; PBO 0.1143 == v10; 2x costs: 38/38 exp_R>0) |

- Cumulative REAL replay trades: **13,632,643** (2B 4,272,580 + EXT 3,853,075 +
  v10 5,506,988). Monte-Carlo equity paths: 10,000 (2B) + 0 (v10/v11: promoted
  set empty) — counted SEPARATELY, never summed. 2F-v11 re-ran 471 cells for
  the sizing ladder AFTER proving replay determinism (471/471 metrics exact vs
  v10 artifacts) on raw bars verified sha256-identical to the committed
  manifests — these are the SAME v10 trades, not new ones; the cumulative
  counter is unchanged and no double-counting occurs.
- v11 evidence: data/battery/v11_prereq.json (byte-identity + determinism
  PASS) + v11_sizing_ladder.json (51 families x 4 rungs exact DD, per-symbol
  and per-regime cells, 2x re-pricing, 471-cell ladder) + v11_dsr.json
  (OOS DSR/PSR at N_confirm=99 / 19,324 / 29,586 per family) +
  v11_leftovers.json (471-cell tier ladder with failed-leg attribution) +
  v11_determinism.json; report docs/reports/phase2f_sizing.md (owner menu
  verbatim + 38-candidate proposal table at each rung).
- 2H-v13 pre-registration: three-track pre-registration committed BEFORE any
  forward trade (docs/preregistration_2H_v13.md + data/preregistration/prereg_v13.json,
  sha 8b93a301425c -> amended a671abf74ae3, AD-017): Track A K=1
  pullback_ma__p1__be1r_t__long @0.10% rung (owner words; below v11 maxDDok 0.0016
  exact-walk headroom; DD at rung 9.45% on the evidence pool), Track B K=2 slots
  AWAITING-OWNER-NAMES (no self-selection), Track C top-5 PF research universe.
  MT5 self-install M7 BLOCKED (verbatim docs/reports/phase2h_mt5_install.md) ->
  A/B/C on REPLAY-PAPER; forward counters 0. Replay-paper semantics verification:
  evidence-faithful trade set reproduces the v11 artifact EXACTLY
  (data/battery/v13_replay_paper_report.json, semantics_match=true; rung-native
  selection discarded after mismatch — Amendment A). PASS SET remains 0.
- 2B-EXT r2 intel gates: `__FGATE` (measured Binance funding p90-contra, crypto)
  produced 0 stage-1 survivors; `__CGATE` (COT TFF leveraged-money z-align,
  FX/metals) produced 20 stage-1 survivors, every one of which FAILED the full
  matrix at stage-2 (sub-period instability + full-grid cost decay). Verdict
  evidence: `data/battery/cells_ext1.jsonl`, `cells_ext2.jsonl`,
  `battery_report_ext.json` (DSR/MinBTL/shock/AR1 per scenario),
  `survivors_ext.json` (prune bar verbatim).
- Cost basis: crypto = MEASURED Binance funding history (positive-funding-only,
  conservative) + documented taker/slippage; FX/metals/CFD = **v10 per-symbol
  documented typical RT** (cost_model_v10.json, ASSUMED-TYPICAL, 10 cited
  sources; e.g. EURUSD 0.9 pips RT, XAU $0.27/oz) — replaced the 2B class
  table which overstated RT ~2.1x (EURUSD) to ~4.4x (XAG); 0.5x/1x/2x sweep:
  456/471 stage-0 passers stay positive at 2x.
- v10 evidence: data/battery/v10_cells.jsonl + v10_perturb.jsonl +
  v10_funnel_report.json + v10_stage3.json (38 candidates with DSR/MinBTL/
  AR1 + PBO-CSCV 0.1143) + v10_cost_sensitivity.json; registry
  data/scenarios/registry_v10.json (29,586 scenarios, 428 parent-cited
  families, dedupe verified); report docs/reports/v10_funnel_report.md.
- G5 OWNER-PROPOSAL track (NOT in pass-set, never self-applied): 26 high-R
  low-WR families (WR 0.32-0.54, PF up to 2.45) + 8 high-WR families
  (WR>=0.55, meanrev be1r_t) — all fail DD<=15 and/or >=2-symbols legs;
  owner choice offered in v10_funnel_report.md §G6 (KEEP BAR default /
  RELAX WR40 / RELAX RR15 — no self-relaxation).

## Registry table (populate ONLY on promotion; one row per passed strategy)

| id | version | run_ids | symbols | TFs | session | direction | entry trigger | exit / SL / TP | layer plan | sizing rule | gates required | source cite | evidence cells | WR | PF | DD% | n | verdict date |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (none — pass set is honestly zero) | | | | | | | | | | | | | | | | | | |

### Per-strategy registration template (keep this structure verbatim on promotion)

```
### <id> v<version>
- run_ids: <battery run ids + trades sha12 list>
- symbols/TFs/session/direction: ...
- entry trigger (exact): ...
- invalidation / SL (exact): ...
- TP / exit rules (exact): ...
- layer plan: ...
- sizing rule: ...
- gates required (self >= 8/11, external >= 9/11 + G12): ...
- source cite: learned anchor page/figure ids OR agent_derived label
- evidence cells: cells_ext*.jsonl paths + sha256_12
- metrics (cost-incl): WR / PF / DD% / n / quarters / symbols / regimes
- DSR / MinBTL / PBO / shock / AR1: ...
- retirement conditions (pre-registered): ...
```

## Update protocol

1. Promotion requires the full B6 bar + DSR/MinBTL/PBO disclosure + ±20%
   perturbation stability + >=2 symbols AND >=2 regimes, all cost-inclusive.
2. On promotion: append the row + per-strategy block; bump version; update
   README validated tables; `tests/test_validated.py` must pass with the new
   set; then commit + push.
3. On retirement/adaptation: mark the row RETIRED with date + reason; the
   strategy stops voting immediately (validated loader reads this file).
4. Adaptations that touch user locks (SL/TP/TF/session/layer ratios) are NEVER
   self-applied — they are proposals to the owner (v9 F10).
5. NEVER lower the bar; NEVER fabricate metrics; honest zero is always allowed.

---

## PROPOSED DOSSIERS (v41.1 CA4, 2026-12-18) — **NOT PROMOTED, NOT EXECUTABLE, NO VOTE**

Owner word PROMOTION-READY PACKAGE (v41.1): the two highest power/ETA counted candidates
get promotion-ready dossiers NOW so that, if/when their forward verdicts CONFIRM at the
n>=30 gate, promotion review can start without re-derivation. **These dossiers do NOT
enter the registry table above, do NOT change the declared pass-set banner, do NOT vote
(G9), and CANNOT execute (validated loader reads ONLY the registry table — unchanged).**
R25: promotion requires owner words after the full B6 bar on FORWARD data.

### PROPOSED-1: TRACKT-001-LLXAU-V10-017853-k24 (Track T, enqueued v41.1 CA1, UNBOUND)

- run_ids: v40 BA1 prereg sha16 6f1a1100fe92c601 + queue sha16 069e7230cf32f34b (committed BEFORE eval); forward ledger: track_t per-trade files once bound (R36)
- symbols/TFs/session/direction: XAUUSD m15, session kill_ny, regime all, LONG (registry V10-017853 VERBATIM + entry-side filter)
- entry trigger (exact): base pullback_ma__p1__be1r_t__long entry AND side*ret(lead XAUUSD h1, k=24) > 0 at entry bar (bisect_right-1 semantics; feature None = dropped, structural)
- invalidation / SL (exact): base exit family be1r_t UNCHANGED (R15)
- layer plan / sizing rule: rung 0.001 equity walk (0.10%), RISK 0.01/trade basis (Amendment A); NO Kelly until n>=30 (BA6: estimation error dominates, Kelly refused all n<=11 books)
- gates required: per-cell verdict n>=30 + FULL B6 bar + C3 PBO-aware + R14 rider; promotion additionally needs >=200 occurrences AND >=2 symbols AND >=2 regimes => BOOK-level (T cells pooled after per-cell verdicts), never a single cell
- source cite: v40 BA1 (cross-asset lead-lag co-movement conditioning; NOT return predictability per matrix D2 BH k=0)
- evidence cells: data/battery/v40_ba1_crossasset.json (TRACKT-001: filt OOS n=142 PF 1.7597 expR +0.7577 DD@rung 5.77% vs base PF 1.454; cost-2x PASS; shuffle PASS; BH-reject rank 86/108)
- metrics (cost-incl, HISTORICAL ONLY — never summed with forward): WR — see artifact; PF 1.7597 (OOS, 2x-cost leg pass); DD 5.77% at rung; n=142 OOS
- stress: costs non-binding 1x->8x (v40 BA7); shuffle-attribution PASS; lookahead-correction #5 fixed pre-result (CA1)
- forward status: UNBOUND count 0 (lesson-26 two-deploy bind); measured-cadence ESTIMATE ~1.5/d => n=30 verdict ETA ~20-30d after bind (~2027-01-08..18, CA3)
- retirement conditions (pre-registered): n>=30 verdict gate; DD-breach auto-REJECT (v39.1 A precedent); SPRT P1 bounds +3.466/-1.585 min-n30; R14 rider PBO>0.5 => n>=300+deflated; owner word required for any retirement before n>=30

### PROPOSED-2: TRACKH34-001-REGDIV-XAGUSD (Track H34, bound 2026-12-17T20:15:24Z, n=2)

- run_ids: v34 Z2 preregs (committed BEFORE eval, 5571568); forward ledger: track_h34 per-trade files (R36)
- symbols/TFs/session/direction: XAGUSD m15 divergence__p0__be1r_t__long (meanrev klass), LONG
- entry trigger (exact): base divergence entry AND entry-bar ADX<25 (keep regs r0+r2; regime field r[12] engine-unchanged; trackH34_regimealloc_v34.md frozen)
- invalidation / SL (exact): base exit family be1r_t UNCHANGED (R15)
- layer plan / sizing rule: rung 0.001 walk, RISK 0.01 basis; NO Kelly until n>=30 (BA6)
- gates required: per-cell verdict n>=30 + FULL B6 bar + C3 PBO-aware + R14; promotion BOOK-level legs (>=200 occ, >=2 symbols, >=2 regimes) unchanged
- source cite: v34 Z2 mining (klass-regime allocation; N=8 declared, BH within family; H34-1 survivor)
- evidence cells: data/battery/v36_ac2_mine.json + v34 checkpoint 01 (H34 cond PF 2.2489-class evidence; gate legs ALL pass at enqueue); forward n=2 @ 2026-12-18T10:29:30Z
- metrics (cost-incl, HISTORICAL): see v34 checkpoint; forward metrics NOT computable at n=2 (disclosed)
- stress: cost-2x leg PASS at gate; BA7 costs non-binding
- forward status: n=2, cadence 0.36/d, UNDERPOWERED; n=30 ETA ~2027-03-11 (BA5/R39)
- retirement conditions (pre-registered): n>=30 verdict gate; DD-breach auto-REJECT; owner word required before n>=30

**Dossier disclaimer (verbatim)**: neither PROPOSED block is a promotion; the pass-set
stays 0; the validated loader, G9 voting and any execution path read ONLY the registry
table (which remains "(none — pass set is honestly zero)"). Any promotion requires the
FULL B6 bar on FORWARD data + owner words (R25). If a candidate's verdict is REJECT or
DD-breach fires first, its dossier is retired without ever entering the table.

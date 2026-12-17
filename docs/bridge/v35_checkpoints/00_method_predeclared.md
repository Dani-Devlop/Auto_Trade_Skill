# v35.1 (PHASE 2Z.1) — METHOD PRE-DECLARATION (committed BEFORE evaluation)

- generated_utc: 2026-12-17T20:58Z (device clock reference 2026-12-17T20:56:09Z)
- HEAD at method commit: b53302f (v34.1 Z11b FINAL)
- Owner words this phase: KEEP BAR ; KEEP F AS RESEARCH ; WALK-FORWARD ; MULTI-TF CONFIRMATION ;
  ADVANCED RISK ; SCENARIO ANALYSIS ; CAPITAL ALLOCATION OPTIMIZATION.
- Discipline: R10 (no bar lowering, no retroactive pre-reg edit), R12 (no fabrication),
  R13 (new hypothesis => NEW pre-reg + gate + BH-FDR), R24 (sequential never relaxes bar),
  R25 (no auto-promotion), R26 (build-only future-ready; never enables live).

## Frozen trial universe (both AB1 and AB2) — N=24 declared

| Track | Cells | Source |
| --- | --- | --- |
| A | V10-017850 (XAGUSD h4 pullback_ma p1 be1r_t long), V10-017900 (CHFJPY h4 same fam), V10-017853 (XAUUSD m15 same fam) | registry_v10 (forward Track A set) |
| B | V10-022206/022208/022211/022212/022223/022226/022227/026133/026134/026168 (battery n>=30 filter; 026129 n=28, 026130 n=4, 026169 n=6, 026179 n=24 excluded — disclosed) | registry_v10 (forward Track B set) |
| E | V10-004543/022785/017311/019306/022475 | tracke_v27_gate admitted set |
| G | TRACKG-001-ML-XAUUSD, TRACKG-002-ML-XAGUSD (pinned v32 theta 0.55 model) | v32_trackG_model_params.json |
| K | TRACKK-001-ML-SHORT-XAUUSD (theta 0.55), TRACKK-002-ML-XAUUSD (theta 0.50) | v34_z2_mining pinned |
| H34 | TRACKH34-001-REGDIV-XAGUSD (divergence p0 long, keep_regs {0,2}) | v34_z2_mining survivor |

## AB1 walk-forward (frozen before results)

- Window: W=400 trades if cell full-history rows>=800 else max(150, 0.6N); test = 40% of W;
  roll forward by test length; max 12 anchored windows.
- Rule cells: grid = registered sibling presets of same primitive+exit_family+dir (p0/p1 as
  present in registry_v10 families); train objective = mean net R (cost-incl) with train n>=20;
  tie -> lower preset id.
- Meta cells (G/K): fold-train logistic refit (v34_z2.meta_design feature arch), theta grid
  (0.45, 0.50, 0.55, 0.60), pick by train expR with train n>=15; test eval at chosen theta.
- H34: keep_regs grid {(1,), (0,2), (0,), (2,), (0,1,2)} picked by train expR (n>=15).
- Verdicts (frozen): robust = choice_mode_freq>=0.6 AND test_edge_pos_frac>=0.6;
  fragile = choice_mode_freq<=0.4 OR test_edge_pos_frac<=0.3; mixed otherwise;
  insufficient if <3 valid folds or N<150.
- Scope: DIAGNOSTIC ONLY — parameter-robustness evidence for the dossier pipeline (AB9);
  no gate change, no promotion, forward counters untouched.

## AB2 multi-TF overlay (frozen before results)

- HTF map: m15/m30 -> h1; h1 -> h4; h4 -> d1. Overlay: HTF EMA50 slope sign aligned to side.
- Gate (ALL of): filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2x base AND filt.dd<=15% AND
  cost2x.pf>=1.5 AND cost2x.expR>0 AND shuffle.pf<filt.pf AND p_t<=0.05 AND BH-FDR reject
  (alpha 0.05, one AB2 family = 24 trials, declared here).
- Track L2: ONLY if a survivor exists => NEW pre-reg docs/preregistration/trackL2_htfalign_v35.md
  with N=24 disclosed; executor enqueue remains a PROPOSAL for owner words (no auto-enqueue).
- Prior disclosed: v34.1 Track L (HTF-alignment+RSI, N=16): 0/14 valid passed full bar.

## Honest-negative clause

If no AB1 cell reaches "robust" or no AB2 trial passes, the result is recorded verbatim as an
honest negative. This does NOT lower any bar and does NOT stop accrual (AB6 continues).

## CORRECTION (appended 2026-12-17T21:16Z — no silent edits, R4)

The frozen trial-universe table above lists Track E as the v27_b1 gate audit candidates
(V10-004543/022785/017311/019306/022475). That set was WRONG: the AUTHORITATIVE forward
Track E set (counters.json scenarios_meta + executor registry, verified in the 21:14Z
integrity fetch) is V10-023912/024378/005713/016567/002209 (v25-era admission). Three of
the wrong-set cells are Track C research cells (never count). All E rows in AB1/AB2/AB3/AB4
were rebuilt with the corrected set at 21:16Z; A/B/G/K/H34 rows unchanged; git history
(5046e37, 6b73817, d6bef64, 9ec5e98) preserved — never overwrites history.
LESSON: track membership authority = counters.json scenarios_meta + executor registry,
NOT audit artifacts. Trial count N=24 unchanged (5 E cells either way).

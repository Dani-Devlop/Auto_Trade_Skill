# B-POOL FORENSIC AUTOPSY — v37 (3B, AC1)

- generated_utc: 2026-12-17T22:26Z (device clock)
- Artifact: `data/forward/reports/v37_ac1_b_pool_forensics.json` (machine-readable, this report is its verbatim reading)
- Gate-evaluated snapshot: `data/forward/reports/v36_trackb_pool_trades.json` (v36 engine-exact rebuild)
- Engine path: identical to `v14_executor.py` deployed service (same `load_forward_series`, `apply_masks`, `replay_fast`, `gate_filter`, cost engine); net_r values FROZEN from the gate-evaluated snapshot; entries verified 1:1 per cell (all 14 cells `verified`, zero mismatches).
- Verdict rules were pre-declared in the script header BEFORE evaluation (R10-style; printed in the artifact).

## 1. VERDICT: RETIRE (definitive, data-backed)

Per the pre-declared rules:

| Rule | Result |
|---|---|
| Pool PF < 1.0 | **YES — PF 0.4441** (n=34, WR 23.53%, expR −0.3948R, ΣR −13.42R) |
| Condition segment (n≥5, PF≥1.2) whose removal lifts pool PF ≥ 1.0 | **NO — best removal lifts pool PF only to 0.8418** (drop 12–16 UTC block) |
| ARCHIVE path (failure concentrated in data-quality artifacts) | **NO — failure is consistent across 3 symbols / 3 timeframes and tracks identifiable, mechanism-consistent conditions** (see §5) |
| Conservative tie-break | No tie — RETIRE stands on the numbers alone |

**What RETIRE means here (governance):** the Track B pool verdict unit (full B6 bar on FORWARD data, per `trackb_registry.json`) is FAILED: PF 0.4441 << 1.5, WR 23.53% << 55%, expR negative, max-DD-equivalent −18.19R cumulated at the pool level. The pool is removed from all promotion paths. Per R25/R26 nothing was unlocked by Track B; no owner word is required to NOT promote a failure. The executor scenario removal itself (state mutation) is left as an owner-decision menu item — this report does not mutate counters (no auto-action).

**Conditional pockets found (recorded verbatim, NOT actionable within Track B):**
- 16–20 UTC block: n=13, PF 2.2212, expR +0.3619R (vs 12–16 UTC: n=15, PF 0.1549)
- ADX<20 range class at entry: n=10, PF 1.5158, expR +0.2681R
- Cell V10-022223 (XAUUSD m15): n=8, PF 1.5729, expR +0.2960R
These pockets are sub-samples of the failed pool found by post-hoc segmentation (multiple comparisons; n≤13). They do NOT meet the pre-declared CONDITIONAL-HEDGE bar (removal-lift ≥ 1.0 failed). They are documented only as leads for a FUTURE, separately pre-registered variant if the owner ever orders one. No bar lowering (R10/R24).

## 2. Pool metrics (frozen, gate-evaluated)

- n=34 forward trades (entries ≥ 2026-12-12T16:53:54Z; warmup never counted, AD-017)
- WR 23.53% (8/34) | PF 0.4441 | expR −0.3948R | ΣR −13.4248R
- Worst consecutive-loss run: **10** (B-001..B-010) | pool equity trough −18.191R
- Side: 34/34 LONG (pool is structurally long-only)
- Funding-spike proximity: **NOT_AVAILABLE** — every B-pool symbol is FX/metals (CHFJPY, XAGUSD, XAUUSD) and the engine funding store carries crypto series only. Disclosed, not fabricated; COT proximity is analyzed instead (§4).

## 3. Cell decomposition (exact trade IDs in Appendix A)

| Cell | Symbol TF | n | WR | PF | expR | ΣR | Damage share |
|---|---|---|---|---|---|---|---|
| V10-022208 | XAGUSD m15 | 16 | 18.75% | 0.3413 | −0.4718 | −7.5481R | 56% of losses |
| V10-022206 | CHFJPY m15 | 6 | 0.00% | 0.0 | −1.0522 | −6.3131R | 47% of losses |
| V10-022223 | XAUUSD m15 | 8 | 50.00% | 1.5729 | +0.2960 | +2.3682R | only positive cell |
| V10-026133 | XAUUSD h1 | 3 | 33.33% | 0.2655 | −0.2872 | −0.8616R | minor |
| V10-026179 | XAGUSD m15 | 1 | 0.00% | 0.0 | −1.0703 | −1.0703R | minor |

(11 of 14 registered cells produced zero forward trades in the window; damage is concentrated, not diffuse.)

## 4. Segmentation (frozen net_r, n as shown)

**Time of day (UTC):**
| Block | n | WR | PF | expR | ΣR |
|---|---|---|---|---|---|
| 08–12 | 6 | 0.0% | 0.0 | −1.0522 | −6.31R |
| 12–16 | 15 | 13.3% | 0.1549 | −0.7878 | −11.82R |
| 16–20 | 13 | 46.2% | 2.2212 | +0.3619 | +4.71R |
(no 00–08 and no 20–24 entries)

**Session:** London n=6 PF 0.0 (all CHFJPY) | NY n=28 PF 0.6013.

**Volatility regime (ATR% quintiles, pool-level cuts 0.1306% / 0.1950% / 0.2366% / 0.2956%):**
| Quintile | n | WR | PF | ΣR |
|---|---|---|---|---|
| Q1 (lowest vol) | 7 | 0.0% | 0.0 | −7.35R |
| Q2 | 8 | 62.5% | 2.6507 | +5.20R |
| Q3 | 5 | 0.0% | 0.0 | −3.79R |
| Q4 | 7 | 28.6% | 0.1219 | −2.97R |
| Q5 (highest vol) | 7 | 14.3% | 0.3021 | −4.51R |

**ADX regime class at entry (engine semantics: 1 trend≥25 / 2 range<20 / 0 mixed):**
| Class | n | WR | PF | ΣR |
|---|---|---|---|---|
| trend≥25 | 12 | 8.3% | 0.0285 | −10.63R |
| range<20 | 10 | 50.0% | 1.5158 | +2.68R |
| mixed | 12 | 16.7% | 0.3165 | −5.48R |

**COT alignment (engine cot_z, leveraged-money net, trailing-52w, +4d release lag):**
- **Data-vintage disclosure:** the merged COT store (`cot_merged_v10.json`) carries XAU/XAG/JPY releases through **2025-12-30 only** — the collector's forward COT feed (`cot_forward.json`, XAGUSD rows through 2026-12-14) is NOT being folded in by the engine merge (+0 weeks added on every observed merge; anomaly logged verbatim for AC6 follow-up). All December-2026 B-pool entries therefore used the z of the 2026-01-03 release (data as of 2025-12-30), ~11.5 months stale. This is descriptive context for the autopsy only (the CGATE was never applied to Track B cells); it does not change any verdict. Track N's deployed CGATE inherits the same staleness until the merge anomaly is fixed — flagged as a system finding below.
- COT-disaligned (side·z ≤ 0): n=28, PF 0.6013 — includes ALL 16 XAGUSD trades of V10-022208 (z = −1.9458 on every entry while long: structurally contra-crowd).
- COT-aligned: n=6, PF 0.0 — exactly the CHFJPY trades (z = +0.2203, weak): alignment alone saved nothing.
- |z| half split: hi-|z| PF 0.3121 vs lo-|z| PF 0.5864.

**Consecutive-loss streaks:** after ≥1 loss: n=25, WR 16.0%, PF 0.3796, ΣR −12.30R; fresh (streak 0): n=9, WR 44.4%, PF 0.7391. The opening 10-loss run (B-001..B-010, Σ ≈ −10.63R) alone explains 79% of the pool's net damage; the executor's own `pause_after_consecutive_losses=3` LIMITS never engaged because the pool verdict unit is the raw engine replay (disclosed).

**Day of week:** Tue n=8 PF 0.0 (all CHFJPY) | Thu n=23 PF 0.6496 | Mon n=2 PF 0.0 | Wed n=1 PF inf.

## 5. Systemic vs conditional — mechanism reading

1. **The failure is CONDITIONAL in shape, SYSTEMIC in gate terms.** Long-only breakout/trend cells kept buying into (a) 12–16 UTC NY chop, (b) rising-ADX transitions (12 of 34 entries entered while ADX≥25 — the opposite of their range-class thesis), (c) deep COT contra-crowd (XAGUSD z=−1.95). Every identifiable pocket where these conditions invert (16–20 UTC, ADX<20, Q2 vol) is positive — but no single removal rescues the pool (best counterfactual PF 0.8418 < 1.0), and the positive pockets are small-n post-hoc segments.
2. **be1r_t exit family anatomy:** 24-bar time-stop (12h on m30) plus breakeven-at-+1R produces the cluster of −1.0x full stops (B-001..B-006, B-012..B-015, B-017, B-019, B-020, B-022..B-024, B-034: 18 full-R losses) and tiny residual R on the rest. Losses cluster at FULL −1R: the entries are simply wrong-side, not exit-starved.
3. **CHFJPY proxy risk:** all 6 CHFJPY trades are full stop-outs with entry ATR% ≈ 0.07% and ADX 26–36 — a rising-trend entry thesis in a low-volatility JPY-cross, filtered by no intel gate. Instrument-level consistency says broken premise, not bad data (quotes present, warmup satisfied, no rebuild mismatch).
4. **Exit-drift disclosure:** 17/34 trades had exits drift after the v36 snapshot (live bars keep growing; e.g. B-011 frozen +1.95R vs live +1.94R at this writing). The frozen snapshot remains the gate-evaluated truth for this autopsy; drift detail is in the JSON (`exit_drift_after_snapshot`).

## 6. Counterfactuals (drop-one-segment, top 6 by lifted PF)

| Segment dropped | n dropped | Pool PF if dropped |
|---|---|---|
| 12–16 UTC block | 15 | 0.8418 |
| ADX regime trend≥25 | 12 | 0.7884 |
| ATR quintile Q1 | 7 | 0.6385 |
| Cell V10-022206 (CHFJPY m15) | 6 | 0.6013 |
| CHFJPY m15 (symbol) | 6 | 0.6013 |
| London session | 6 | 0.6013 |

None reaches 1.0 → CONDITIONAL-HEDGE rule fails → RETIRE.

## 7. Owner decision menu (no auto-action taken)

1. **RETIRE (recommended, matches pre-declared verdict):** remove the 14 Track B scenarios from the executor registry (select_scenarios 53 → 39), keep the artifact trail; verdict recorded as honest failure.
2. **ARCHIVE-with-pockets (only with a NEW pre-registration):** retire the pool AND, if ever desired, open a fresh pre-registered track for "16–20 UTC ∧ ADX<20 ∧ long" — this is a NEW variant (new n≥30 forward accrual from its own bind, FULL bar unchanged); it is NOT a rescue of Track B.
3. **KEEP BAR:** no change; B pool simply never promotes (equivalent outcome for promotion purposes, but leaves dead scenarios accruing).

## Appendix A — exact trade table (frozen net_r; engine-exact IDs)

| tid | cell | entry(UTC) | sym TF | side | net_r | hour | session | ATR% | ATR-Q | ADX14 | regime | COT z | align | streak@entry |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B-001 | V10-022208 | 2026-12-14 12:45| XAG m15 | L | −1.08 | 12 | ny | 0.3969% | Q5 | 27.32 | trend≥25 | −1.9458 | no | 0 |
| B-002 | V10-022208 | 2026-12-14 13:00| XAG m15 | L | −1.07 | 13 | ny | 0.4248% | Q5 | 26.03 | trend≥25 | −1.9458 | no | 1 |
| B-003 | V10-022206 | 2026-12-15 08:30| CHF m15 | L | −1.07 | 8 | london | 0.0673% | Q1 | 36.09 | trend≥25 | +0.2203 | yes | 2 |
| B-004 | V10-022206 | 2026-12-15 08:45| CHF m15 | L | −1.06 | 8 | london | 0.0686% | Q1 | 36.07 | trend≥25 | +0.2203 | yes | 3 |
| B-005 | V10-022208 | 2026-12-15 12:45| XAG m15 | L | −1.11 | 12 | ny | 0.3318% | Q5 | 22.98 | mixed | −1.9458 | no | 4 |
| B-006 | V10-022208 | 2026-12-15 13:15| XAG m15 | L | −1.08 | 13 | ny | 0.3699% | Q5 | 24.69 | mixed | −1.9458 | no | 5 |
| B-007 | V10-022223 | 2026-12-15 13:15| XAU m15 | L | −1.04 | 13 | ny | 0.1677% | Q2 | 15.87 | range<20 | −0.2324 | no | 6 |
| B-008 | V10-022208 | 2026-12-15 13:30| XAG m15 | L | −1.12 | 13 | ny | 0.4281% | Q5 | 23.00 | mixed | −1.9458 | no | 7 |
| B-009 | V10-022223 | 2026-12-15 18:00| XAU m15 | L | −1.01 | 18 | ny | 0.2441% | Q4 | 20.36 | mixed | −0.2324 | no | 8 |
| B-010 | V10-026133 | 2026-12-15 18:00| XAU h1 | L | −1.00 | 18 | ny | 0.4648% | Q5 | 14.60 | range<20 | −0.2324 | no | 9 |
| B-011 | V10-022208 | 2026-12-16 19:15| XAG m15 | L | +1.95 | 19 | ny | 0.4917% | Q5 | 23.16 | mixed | −1.9458 | no | 10 |
| B-012 | V10-022206 | 2026-12-17 08:45| CHF m15 | L | −1.05 | 8 | london | 0.0742% | Q1 | 26.68 | trend≥25 | +0.2203 | yes | 0 |
| B-013 | V10-022206 | 2026-12-17 09:00| CHF m15 | L | −1.05 | 9 | london | 0.0769% | Q1 | 27.97 | trend≥25 | +0.2203 | yes | 1 |
| B-014 | V10-022206 | 2026-12-17 09:11| CHF m15 | L | −1.06 | 9 | london | 0.0717% | Q1 | 29.16 | trend≥25 | +0.2203 | yes | 2 |
| B-015 | V10-022206 | 2026-12-17 09:30| CHF m15 | L | −1.03 | 9 | london | 0.0790% | Q1 | 32.91 | trend≥25 | +0.2203 | yes | 3 |
| B-016 | V10-022208 | 2026-12-17 12:22| XAG m15 | L | +1.86 | 12 | ny | 0.1950% | Q2 | 18.58 | range<20 | −1.9458 | no | 0 |
| B-017 | V10-026179 | 2026-12-17 12:22| XAG m15 | L | −1.07 | 12 | ny | 0.1950% | Q2 | 18.58 | range<20 | −1.9458 | no | 1 |
| B-018 | V10-022223 | 2026-12-17 12:30| XAU m15 | L | −1.04 | 12 | ny | 0.1262% | Q1 | 19.67 | range<20 | −0.2324 | no | 0 |
| B-019 | V10-022208 | 2026-12-17 12:37| XAG m15 | L | −1.09 | 12 | ny | 0.1994% | Q3 | 21.39 | mixed | −1.9458 | no | 1 |
| B-020 | V10-022208 | 2026-12-17 12:45| XAG m15 | L | −1.10 | 12 | ny | 0.2137% | Q3 | 23.16 | mixed | −1.9458 | no | 2 |
| B-021 | V10-026133 | 2026-12-17 13:02| XAU h1 | L | +0.31 | 13 | ny | 0.2374% | Q4 | 28.63 | trend≥25 | −0.2324 | no | 0 |
| B-022 | V10-022208 | 2026-12-17 13:07| XAG m15 | L | −1.05 | 13 | ny | 0.2446% | Q4 | 30.10 | trend≥25 | −1.9458 | no | 1 |
| B-023 | V10-022208 | 2026-12-17 13:15| XAG m15 | L | −1.07 | 13 | ny | 0.2488% | Q4 | 30.99 | trend≥25 | −1.9458 | no | 2 |
| B-024 | V10-022223 | 2026-12-17 13:15| XAU m15 | L | −1.04 | 13 | ny | 0.1615% | Q2 | 17.43 | range<20 | −0.2324 | no | 0 |
| B-025 | V10-022223 | 2026-12-17 16:30| XAU m15 | L | +3.40 | 16 | ny | 0.1527% | Q2 | 15.08 | range<20 | −0.2324 | no | 1 |
| B-026 | V10-022223 | 2026-12-17 17:07| XAU m15 | L | +1.98 | 17 | ny | 0.1359% | Q2 | 17.90 | range<20 | −0.2324 | no | 2 |
| B-027 | V10-022223 | 2026-12-17 17:15| XAU m15 | L | +0.54 | 17 | ny | 0.1395% | Q2 | 19.72 | range<20 | −0.2324 | no | 3 |
| B-028 | V10-022223 | 2026-12-17 17:22| XAU m15 | L | +0.58 | 17 | ny | 0.1336% | Q2 | 21.41 | mixed | −0.2324 | no | 4 |
| B-029 | V10-022208 | 2026-12-17 17:38| XAG m15 | L | +0.10 | 17 | ny | 0.2542% | Q4 | 19.49 | range<20 | −1.9458 | no | 5 |
| B-030 | V10-022208 | 2026-12-17 17:45| XAG m15 | L | −0.08 | 17 | ny | 0.2496% | Q4 | 21.06 | mixed | −1.9458 | no | 6 |
| B-031 | V10-022208 | 2026-12-17 17:53| XAG m15 | L | −0.11 | 17 | ny | 0.2334% | Q3 | 22.51 | mixed | −1.9458 | no | 7 |
| B-032 | V10-026133 | 2026-12-17 18:02| XAU h1 | L | −0.17 | 18 | ny | 0.2714% | Q4 | 22.76 | mixed | −0.2324 | no | 0 |
| B-033 | V10-022208 | 2026-12-17 18:08| XAG m15 | L | −0.35 | 18 | ny | 0.2237% | Q3 | 26.19 | trend≥25 | −1.9458 | no | 1 |
| B-034 | V10-022208 | 2026-12-17 19:37| XAG m15 | L | −1.13 | 19 | ny | 0.2125% | Q3 | 21.91 | mixed | −1.9458 | no | 2 |

(entry timestamps shown to the hour; exact epoch-second entries are in the JSON artifact.)

— End of forensic report. Verdict: RETIRE. No auto-action taken; executor state unchanged; PASS SET unchanged.

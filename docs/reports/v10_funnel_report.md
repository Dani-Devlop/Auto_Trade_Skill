# PHASE 2E-GENERATIVE (v10) — FUNNEL & COST-CALIBRATION REPORT

Date: 2026-12-11 · Owner directive: v10 (supersedes v9 F5 funnel; bars/locks UNCHANGED)
Run artifacts: `data/battery/v10_cells.jsonl`, `v10_perturb.jsonl`, `v10_funnel_report.json`,
`v10_stage3.json`, `v10_cost_sensitivity.json`, `data/scenarios/registry_v10.json`,
`data/universe/cost_model_v10.json`, `data/universe/funding_history_v10.json`,
`data/universe/cot_history_v10.json`.

## G0 — AUDIT (assumed vs measured, pre-registered)

| item | status | provenance |
| --- | --- | --- |
| remote HEAD | 5c1e166d1671, 2D-INTEL F11 closeout | GitHub API: author.login==committer.login==Dani-Devlop |
| pass-set registry | PASS SET = 0 (honest zero carried into v10) | StrategyAfterPassedBackTest.md |
| intel live map | 14 ok / 0 stale / 13 wait | intel/probe_report_20261210.json |
| FX/CFD intraday | 22 symbols x 2024+2025 M1 ladder, 44 symbol-years re-downloaded (recycle #7 wiped gitignored raw) | data/universe/histdata/ (manifest + coverage committed; WTIUSD get.php->0B verbatim, same no-free-route class as US30/GER40) |
| crypto data | 10 T1 symbols, Binance Vision monthly 15m zips 2024-12..2026-11, sha256 CHECKSUM verified (sample manual match be166ebb...), derived m15/m30/h1/h4/d1 | data/universe/binance_vision/ |
| crypto funding | MEASURED 10 x 2400 records / 800d (BTC 5.22%/yr, ETH 4.80%, LINK 6.08%, DOT 0.21% ...) | data/universe/funding_history_v10.json |
| COT | TFF leveraged-money 2024+2025, 9 contracts x 105 weekly rows (+4d release lag) | data/universe/cot_history_v10.json |
| MT5 specs/spread/swap | UNTESTED-MT5-ONLY (owner Windows VPS; 2C-C4 overrides all ASSUMED-TYPICAL labels) | .env MT5 investor creds on file, trading creds only at F7 |

## G1 — COST CALIBRATION (the ~10x FX/CFD fix)

`cost_model_v10.json` replaces the 2B class-table with per-symbol documented
typical round-trip (RT) costs in native units, sources cited, all labeled
ASSUMED-TYPICAL until MT5 2C overrides:

| class | old 2B assumption | v10 documented RT | sources |
| --- | --- | --- | --- |
| EURUSD | 1.9 pips RT + asia/rollover extras | 0.9 pips RT (raw ~0.1-0.2 + $3.5/side comm equiv 0.7 + slip 0.1) | IC Markets raw pricing; Vantage 2026 guide (~0.6 pips effective) |
| GBPUSD | ~2.4 pips RT | 1.2 pips | Vantage (0.1-0.4 + $3/side) |
| USDJPY/AUDUSD/USDCHF/USDCAD/NZDUSD | 1.9-2.4 pips | 1.0-1.5 pips | Vantage bands |
| crosses | 2.4-2.9 pips | 1.2-2.0 pips | Vantage minors band (EURGBP 0.4-0.8 + comm) |
| XAUUSD | ~$1.05/oz RT (4.6bps) | $0.27/oz RT band [0.15,0.35] (~1bps) | Vantage raw $0.12-0.25 + comm; owner bar 0.20-0.35 |
| XAGUSD | ~4.6bps | $0.026/oz RT (~1.1bps) | Vantage raw 2.0-4.0c + comm |
| JPXJPY/NSXUSD/SPXUSD | n/a (CFD) | 9.0 / 1.5 / 0.7 points | ActivTrades 8.5 target; FBS/market-avg 8.5; IC from 0.4 pts |
| WTI/BCO | n/a | $0.04-0.05/bbl | NYMEX 1c tick basis |
| crypto T1 | 10-26bps tier spreads + assumed funding | 2 x taker 0.05% + 2 x slip 2-3bps (11-16bps) + MEASURED funding | Binance USDT-M VIP0 0.02%/0.04-0.05% |

Measured on this run's actual trades: median RT cost fraction 1.45bps (FX/metals/CFD)
and 16.0bps incl funding (crypto T1). Old-vs-new on the SAME stage-0 passer trades
(376 FX/metal passers): median old exp_R 0.3122 vs v10 0.3683 — the old class table
was ~1.18x more punitive at the median; per-table RT ratios: EURUSD 2.1x, XAU 3.9x,
XAG 4.4x (worst-hour asia/rollover stacking reached the ~10x the owner cited).

Sensitivity sweep (exact re-pricing from saved trades; measured funding NEVER swept):
471 stage-0 passers -> exp_R>0 at 0.5x: 470, at 1x: 470, at 2x: **456 (96.8%)**.
Cost doubling flips only 15 of 471 passers — the funnel verdicts are cost-robust.

## G2 — GENERATIVE HYPOTHESIS REGISTRY

- **29,586 executable entry scenarios** = 19,324 base + 10,262 intel-gate variants
  (FGATE crypto h1/h4 measured-funding p90-contra; CGATE FX/metals h1/h4 COT
  z-align). Dedupe verified unique over full dedupe_key (SITR/TY-04 rule).
- 428 families = 55 primitives (all parent-cited to B1 anchors; origin
  agent_derived_v10 for new combinations) x B1 param sets (deduped, cap 2) x
  exit families {R2/R3/R4, atr_trail, be1r_t (BE@1R + 24-bar time stop),
  partial (50%@1R+50%@3R), mm (measured-move 20-bar-range projection)} x
  direction {long, short} x D1-bias variant (trend class).
- Niches: 32 symbols (22 FX/CFD histdata + 10 crypto T1) x TF {m15,m30,h1,h4(+d1
  daily)} x session {all, london, ny, overlap, kill_london, kill_ny, asia} x
  regime {all, trend(ADX>=25), range(ADX<20)}; per-family stratified deterministic
  sampling: seeded crc32 shuffle, K=min(max(1.9%*eligible, 25), eligible); policy
  disclosed in registry header.
- Windows: FX/CFD 2024-01-01..2025-12-31 (bid-only M1 -> derived TFs); crypto
  2024-12-01..2026-11-30. IS = first 75%, OOS = last 25% per symbol; stage-0/1
  selection used IS only.
- **N disclosed for DSR/PBO/MinBTL/BH-FDR: N = 19,324** (base scenarios; gate
  variants are post-filters of the same replays — zero synthetic trades).
- Replays: **5,506,988 REAL replay trades** this run (0 error cells; 14,886
  trade files saved). Cumulative across phases: 8,125,655 + 5,506,988 =
  **13,632,643 real replays**. Monte-Carlo paths: 0 this run (promoted set
  empty; MC counter stays SEPARATE, never summed).

## G3 — NICHE FUNNEL (replaces pooled screen; methodological fix logged)

| stage | bar | in | out |
| --- | --- | --- | --- |
| registry | executable scenarios | — | 29,586 (19,324 base) |
| stage-0 | per-niche IS exp_R>0, n_is>=30, **BH-FDR q=0.05 across m=3,996 tested niches** | 3,996 candidates | **471** |
| stage-1 | >=5/6 IS quarters positive (n_q>=8) AND +/-20% key-param perturbation both positive (n_is>=15) | 471 | **136** |
| stage-2 | walk-forward OOS (held-out last 25%): exp_R_oos>0, n_oos>=10, PF_oos>1.0 | 136 | **99** |
| stage-3 | family pool (one niche per symbol-TF, best-IS rule): WR>=55, PF>=1.5, DD<=15%, >=200 occ, >=2 symbols AND >=2 regimes, DSR/MinBTL/PBO disclosed | 51 families -> 38 candidates | **0 PROMOTED** |

Stage-0 passers by track: high-WR (meanrev/session) 80, high-R (trend/breakout/daily) 391.
Gate variants passing stage-0: CGATE 110, FGATE 37, none 324.

## G5 — HIGH-WR vs HIGH-R TRACKS

- **High-WR track**: 8 stage-3 families reached WR>=0.55 (all meanrev be1r_t:
  sr_test_hold 0.60-0.63, pullback_ma 0.55-0.58, profile_extreme_fade 0.57,
  double_bb 0.57, round_number_fade 0.57) — every one still failed DD<=15
  (19.1-64.8%), >=2 symbols (7 of 8 single-symbol), and DSR at N=19,324 (0.0).
- **High-R OWNER-PROPOSAL track** (never self-applied; cannot enter pass-set
  without owner words): 26 families with WR 0.32-0.54 but PF up to 2.45 —
  closest to viability: squeeze_break mm long (PF 2.45, DD 15.3%, WR 0.544),
  vol_breakout_lowvol R3 long (PF 2.27, DD 28.5%), ewmac_set R3 short D1BIAS
  (PF 1.98, DD 17.3%), donchian_adapt R3 short D1BIAS (PF 1.80, DD 26.9%).
  Full table: `data/battery/v10_stage3.json` (candidates_all).

## Stage-3 binding-constraint analysis (why 0 promoted)

Leg failures across the 38 candidates: DD<=15 failed **38/38** (binding wall),
>=2 symbols failed 28/38, WR>=55 failed 30/38, PF>=1.5 failed 16/38;
n>=200 and >=2 regimes passed for all. DSR = 0.0 for every candidate at
N=19,324 trials (expected-max SR floor). PBO-CSCV across candidates =
**0.1143** (11.4%, low overfitting probability across the family set;
median OOS rank 0.882 — IS-best families mostly stayed top-half OOS).
Best near-miss: squeeze_break mm long — PF 2.45, WR 0.544, DD 15.3% (0.3pp
over), 1 symbol (fails >=2 symbols leg).

## G6 — BAR-MATH DISCLOSURE + OWNER CHOICE (no self-relaxation, ever)

Expectancy math at the current bar: WR 55% with 3R winners / 1R losers =
0.55*3 - 0.45*1 = **+1.20R gross per trade**; minus ~0.05-0.15R round-trip
cost at v10 prices (1.45bps RT FX vs typical 1.5-3% stop distance) =
**~+1.05..1.15R net per trade**. At 1% risk/trade that is ~+1.05-1.15% per
trade; a 200-trade sample at that edge compounds strongly — the bar is
achievable in arithmetic terms, but nothing in 29,586 generated scenarios
demonstrated it (the binding constraint is DD<=15% under 1% compounding,
plus the >=2-symbol breadth requirement).

Owner words are required for any bar change. Options on the table (verbatim
from v10): **KEEP BAR** (default; recommended — empty pass-set is an allowed
honest outcome), **RELAX WR40** (WR>=40 with R:R>=3 & PF>=1.5), **RELAX RR15**
(WR>=55 with R:R>=1.5). Analysis: either relaxation alone still promotes 0
today, because DD<=15 (38/38 fail) and >=2-symbols (28/38 fail) remain the
eliminating legs — the high-R track would need BOTH a relaxation and a DD or
breadth concession to promote anything. Owner may also simply keep the bar
and accept the honest zero, or direct more scenario budget toward multi-symbol
families in a future round.

## G4 — EXECUTABLE COVERAGE

Newly executable this round (were non-executable before):
- FX/CFD intraday families on REAL M1-derived bars (was Yahoo 1h/15m-60d probes):
  22 symbols x {m15,m30,h1,h4} x 7 session windows x 3 regime filters.
- Measured-move exits (mm) for breakout families (breakout_donchian, squeeze_break,
  inside_bar_break, nr_breakout, gap_go, profile_balance_break, vol_breakout_lowvol).
- BE@1R + time-stop and partial-TP-ladder exits (previously non-executable).
- Session/killzone niches (london/ny/overlap/kill_london/kill_ny/asia) on real
  intraday data; D1-bias alignment variants; measured-funding FGATE and
  historical-COT CGATE variants.
- 54 of 55 primitives produced >=1 trading cell (kalman_pairs zero-trade on the
  sampled niches; disclosed, not removed).
Remaining non-executable / uncovered, verbatim reasons:
- US30, GER40: "NO free histdata route -> UNTESTED-MT5-ONLY" (F3).
- WTIUSD: "get.php non-zip response (0B)" on 2024+2025 (this run) — no free route.
- MT5-only specs (real spread/commission/swap, L2 depth): "MT5 terminal bring-up
  BLOCKED-PENDING-OWNER-WINDOWS-VPS; Wine unavailable, no passwordless sudo".
- Microstructure L2-lite beyond M1 tick-volume: no order-book history source;
  M1 tick-count volume used as proxy only (histdata volume column = tick count).
- Grimes AASTA / ICT delta patterns: transcripts MISSING verbatim
  (docs/research/delta/DELTA_SOURCES_STATUS.md; anchors 43+ reserved).
- Signal-channel track-record scoring: registry AWAITING-OWNER-LIST (0 channels).
- News-calendar backtesting: ForexFactory feed is current-week only (no free
  archive) -> news gates are live-time (G6/G11), not backtest dimensions.

## Flaw loop v3 -> v4 (found and fixed this round)

1. **orb_session units bug**: range_min was silently treated as 30 HOURS of
   bars -> opening range exceeded its own 14h window -> ZERO trades in ALL 22
   2B cells (silent degenerate). Fixed to 30 MINUTES; now trades. (Verified 2B
   artifacts before fixing: 22/22 cells n=0.)
2. **Binance Vision epoch units**: 2025+ dumps use microseconds -> OutOfBounds
   crash; auto-detect (s/ms/us) added.
3. **CHECKSUM parser bug**: split()[-1] took the filename, not the hash —
   mismatches were false alarms; manual sha256 verification passed
   (be166ebb... == published .CHECKSUM); parser fixed.
4. **Crypto m15 missing data**: Vision derivation skipped the 15m full-span
   file (base is monthly) -> 1,529 cells missing_data; rebuilt from monthly
   bases, resume re-ran them (0 errors).
5. **parent_scenario join**: perturbation records lost their parent link in
   cell rows -> stage-1 matched 0; fixed in writer + resume-safe suffix parse.

## Honesty ledger

- Every number above traces to a committed artifact; real replay trades
  5,506,988 counted separately from MC paths (0 this run).
- No bar was lowered. PASS SET = 0. Nothing votes, nothing executes.
- Demo remains FORBIDDEN until pass-set > 0 AND owner words CONNECT MT5
  (v10 prereq, owner restated: "too early now" — agreed).

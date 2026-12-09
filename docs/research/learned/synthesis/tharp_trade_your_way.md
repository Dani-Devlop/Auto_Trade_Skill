# Synthesis: Trade Your Way to Financial Freedom (Van K. Tharp)

Source: committed distillation (chunks 1-3, pdf 1-181 ≈ book front matter-343; 100% accounting: 176 actionable + 5 skipped). Native frame: complete trading-system design — psychology and objectives first, expectancy per dollar risked, exits and position sizing as the money engines, entries as minor timing. Cites are BOOK pages (2-up-scan calibration).

## Book thesis (own words)
Performance is decided by the trader, not the market. Entries are rarely better than random, so money comes from three places: (1) a positive expectancy per dollar risked, measured in R-multiples of initial risk; (2) exits that cut losses short and let a few huge-R winners run; (3) anti-martingale position sizing that lets the long-term expectancy express itself without ruin. Opportunity multiplies expectancy into daily dollar volume; costs and psychology tax it; and the "how much?" decision — not entry skill — explains most of the spread between identical systems run on identical signals.

## Doctrine mapping (S5)

### Entry (126 tagged entries)
- [70-71] Reliability gate: concept must beat the 45-55% random baseline with 55%+ profitability at 1-5 day horizons, exits-only; adding stops/costs drops a 60% signal to ~50-55% (rule)
- [182-183] NR setup: trend context + 5-day range ≤ ~60% of the 50-day range before any breakout entry; inside-day variant (setup)
- [210-211, 124-125] Volatility breakout 0.8-1.5×ATR off the prior close = the recommended entry for every prediction/time-window setup (parameter)
- [200-201] Random-entry baseline: coin flips + 3×ATR trail + 1% risk were profitable in 80-100% of runs at 38% reliability — entries do not carry a system (analysis)
- [230-231] Six best entries: 40-day channel breakout, single-day VB ≈0.8×ATR, large ADX move + trend, rising velocity, adaptive-MA turn through a filter, oscillator extreme + trend resumption (checklist)
- [184-187] CANSLIM et al. are setups only — they omit entry mechanics, stops, exits, sizing (warning)

### Exit (87)
- [163, 234-235] Disaster stop sets 1R and benchmarks large-R gains; without a pre-committed exit you have no system (definition)
- [236-237, 257-258] Noise-estimate stop 2.7-3.4 × 10-day ATR (weekly: 0.7-2× weekly range); "among the best stops" (parameter)
- [240] Table 9-1: no winner's MAE > 1.5×ATR, mean losing MAE 1.44×ATR → stops can be far tighter than intuition (table)
- [264-265] Three-exit stack: 3×ATR trail (daily from close) + 2× one-day adverse-volatility exit + tighten to 1.6×ATR after 4-R; scaling out = "reverse position sizing" (rule)
- [258-261] Profit-retracement ladder: surrender 30% of open profit at 2-R, stepping 25%/20%/5% at 3/4/7-R (parameter)
- [247-248] Psychological exits: six life periods + travel → close all positions (rule)

### Sizing (78)
- [292-293] Model 3 percent risk: units = equity×risk% ÷ per-unit initial risk; first model making 1R identical across markets (definition)
- [296-297] Model 4 percent volatility: units = equity×vol% ÷ 10-day-ATR dollar exposure; best with tight stops (definition)
- [294-295] Guidelines: <1% OPM, <3% own money, halve for sub-daily-range stops; $1M @ 1% ≈ $100k @ 10% → don't run this system under ~$100k (parameter)
- [288, 293-294, 297-298] Impact: Model 1 ruins at $20k/contract (112% DD); 0.1% risk → 0.00% gain; 2.5% vol → 85.5% DD; 7.5% vol → ruin (table)
- [300-303] Same Dow-30 signals: 0.58% CAGR (fixed 100 sh) → 22.93% CAGR (0.5% vol) purely from sizing (analysis)
- [284-285] Anti-martingale is the only direction that works: size up on wins, never on losses (principle)

### Risk (50)
- [36-37] Low-risk idea = positive expectancy traded at equity-% risk that survives the worst short-run case (definition)
- [283] Recovery table: 50% DD needs +100%, 75% needs +300%, 90% needs +900% (table)
- [32-33] Fat tails (Oct 1987) ⇒ derived risk estimates are significantly underestimated; 3%/position = "gunslinger" (warning)
- [34-35] Hard cap 4-5 degrees of freedom; postdictive errors manufacture too-good backtests (rule)
- [38-39, 282-283] Vince: 95% of positive-expectancy players lost by risking too much — ruin is a sizing failure, not an odds failure (example)

### Psychology (80)
- [8-9, 14-15] Internal control: the Grail is a neutral place between profits and losses; experts' 60/30/10 split collapses into "100% psychology" (principle)
- [18-31] Bias taxonomy: representation, reliability, lotto, law of small numbers, conservatism, randomness, need-to-understand, degrees-of-freedom, postdictive error, gambler's fallacy, must-be-winner (analysis)
- [40-41] Structural loss asymmetry: ~80% take sure gains and gamble on losses — the exact inverse of cut-losses-short (analysis)
- [320-321] Seven discipline steps ending in the nightly "Did I follow my rules?" debrief (process)
- [322-323] You trade your beliefs about markets, not markets; self-beliefs decide success (principle)

### System design (80)
- [60-79] 12-step development model; objectives deserve 20-50% of design time and are almost universally skipped (process)
- [130-131, 314-315] Six keys (reliability, relative size, cost, opportunity, capital, sizing); a complete system = setups + entry + disaster stop + profit exit + sizing algorithm (definition)
- [137, 255] Time allocation rule: exits ≥ entry time; position sizing ≥ everything else combined (principle)
- [286-287] One test bed isolating sizing: 55-day breakout + 21-day trailing stop, $1M, 10 commodities — only the model varies (setup)

### Backtest/validation (56 + validation 6)
- [66-69] Neural nets: hidden layer required, garbage-in/garbage-out, overtraining = curve fitting; stop training when test-set performance degrades (warning)
- [96-97, 98-99] Published setups arrive as cherry-picked charts; high-hit-rate correlations (Super Bowl indicator) decay (warning)
- [148-149, 150-151] Outlier audit: one $14,256 win = the whole $10,843 system profit; one $3,221 loss ≈ 40% of profit (warning)
- [316-317] Vendors and platforms disagree with live results; nothing is exact — test to build confidence, not certainty (principle)

### Analysis (66)
- [138-139, 158-159] Formula 6-1/6-2 + seven-step bin-matrix expectancy audit with the ≥100-trade / >50¢ gate (formula)
- [271-274] Four trader profiles; profits = expectancy × opportunity = daily dollar volume (analysis)
- [142-143] Win-rate worship is the prediction trap: 90% accuracy can be negative expectancy (warning)

### Portfolio (25)
- [290-291] Equal value units make leverage visible; cap total product value controlled (definition)
- [318-319] Noncorrelated systems multiply opportunity, shrink drawdowns, amplify the next giant winner (principle)
- [78-79] Add independent markets; each system keeps its own sizing model (rule)

## Playbook candidates (parametrized gates)
- **TY-01 EXPECTANCY-AUDIT** [p.158-159]: gate = ≥100 trades AND >50¢/$ risked expectancy from the bin matrix (bin size = smallest typical loss = 1R); otherwise require measured opportunity to justify.
- **TY-02 ENTRY-RELIABILITY-GATE** [p.70-71]: gate = ≥55% profitable at 1-5 day horizons vs 45-55% random, exits-only, plus recorded false-positive rate; reject signals that only pass after curve-fitting.
- **TY-03 DOF-CAP** [p.34-35]: gate = ≤4-5 degrees of freedom (e.g., 2 indicators + 2 filters); concept must survive war/currency/shock mental scenarios.
- **TY-04 VB-PREDICTION-ENTRY** [p.210-211, 124-125]: trigger = 0.8-1.5×ATR break off prior close inside a pre-specified window; never fade a strong VB.
- **TY-05 NR-COIL-SETUP** [p.182-183]: precondition = trend (MA side or high ADX) + 5-day range ≤ ~60% of 50-day range; inside-day narrowest-of-X variant for short trades.
- **TY-06 NOISE-STOP** [p.236-237, 240]: initial stop = 2.7-3.4 × 10-day ATR; tighten only after per-market MAE validation (no winner exceeded 1.5×ATR in the GBP study).
- **TY-07 EXIT-STACK** [p.264-265]: default = 3×ATR trail (daily, favorable-only) + 2× one-day adverse-volatility exit + tighten to 1.6×ATR at 4-R; nearest-active only; each exit tested alone.
- **TY-08 NO-SCALING-OUT** [p.264-265]: ban partial profit-taking unless re-derived; measure cost by recomputing history at full loss/full profit.
- **TY-09 SIZE-PCT-RISK** [p.292-295]: units = equity×risk% ÷ per-unit risk; risk% <1 OPM / <3 own (halve for sub-daily stops); reject positions whose 1-unit risk breaches the cap.
- **TY-10 SIZE-PCT-VOL** [p.296-298]: units = equity×vol% ÷ 10-day-ATR$; default 0.5-1.0% per position; 2.5% only for accounts that tolerate 85% drawdowns.
- **TY-11 DD-CEILING** [p.283-284]: pre-committed ceiling ≤20-25% (heal cost +25%/+33%); sizing chosen so worst realistic losing string stays inside it.
- **TY-12 OPPORTUNITY-LEDGER** [p.274-275, 142-143]: report every system as expectancy × opportunity = daily dollar volume, net of commissions, execution, taxes, psychological cost.
- **TY-13 R-DISTRIBUTION-LOG** [p.142-143, 234-235]: log all trades as R-multiples; sizing and exit design read off the empirical R distribution, not win rate.
- **TY-14 LIFE-EVENT-FLAT** [p.247-248]: force-flat on the six flagged life periods and any vacation/business trip; only disciplined + automated traders may stay.

## Open questions
- Volatility-breakout anchor: prior close (body text, p.2-3/124-125/210-211) vs today's open (glossary, p.334-335) — pick one convention for TY-04 and document it.
- 10 needs_ocr pages carry table/figure cells (pdf 56-58, 60, 79, 84, 121, 130, 157-158) — verify Table 6-1 payoffs, Table 6-2 counts, Table 12-4 tail, Table 12-5 total before hard-coding.
- Table 12-4 25% row: prose 84% DD vs audit-recorded 63.36% table cell — unresolved against print.
- Which sizing model becomes our default (evidence favors Model 3 or 4; Model 4 pairs with tight stops) and at what risk%/vol% starting values.
- Whether Tharp's rejection rule (skip too-risky single positions) overrides our current sizing when per-unit risk breaches the cap.

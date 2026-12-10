# chunk_2 pages 164-326

## Coverage
- actionable: 129 pages (164-168, 170-180, 182-223, 226-274, 276-277, 295-296, 298-312, 314-316)
- skipped: 34 pages (169, 181, 225, 275, 289, 291, 297, 313, 317, 319 = [no text layer]; 224 = part-four divider; 278-288 = glossary reference definitions duplicating main text; 290 = appendices divider; 292-294 = appendix A further-reading lists and data-source links; 318 = acknowledgements; 320-326 = index plus publisher promo page)

## Distilled notes

### p.164 (actionable)
- [table/sizing] Table 25 maps achievable back-tested SR to percentage vol target at Half-Kelly: SR 0.25→12%, 0.40→20%, 0.50→25%, 0.75→37%, ≥1.0→50% for positive-skew systems; halve again (6/10/12/19/25%) for negative skew.
- [rule/risk] Assume max achievable SR 1.0; never run a vol target above the table value regardless of back-test brilliance.

### p.165 (actionable)
- [table/sizing] Table 26: asset allocators (SR≤0.40, zero skew) get 10-20% targets; semi-automatic traders (SR≤0.50) 10-25%, halved to 5-12% when negative skew (option selling style).
- [rule/risk] Nobody should exceed a 50% vol target; optimality doesn't override pain tolerance, leverage access, or broker limits.
- [rule/psychology] Never change the percentage vol target (meddling risk); one exception—grossly miscalculated risk tolerance—must be a one-off, downward-only change; better to start with less capital and scale up.

### p.166 (actionable)
- [rule/money] Roll P&L into capital: cash vol target = percentage target × current capital each day, so losses cut risk and profits compound; withdrawals/injections adjust capital too (margin top-ups that add no risk capital are the exception).
- [parameter/operations] Account-value checking frequency: hourly if automated, daily above 15% target, at least weekly whenever leverage is used.

### p.167 (actionable)
- [table/sizing] Table 27 converts holding period × max capital risked per trade into implied annual vol target (2 positions average; average bet assumed half the max, mirroring forecast 10 of 20); e.g. 1-week holds at 10% risk → 160%.
- [checklist/risk] Implied target far above 50% exposes overconfidence: a 160% target demands SR 1.6 (~256%/yr) to be Kelly-optimal.

### p.168 (actionable)
- [definition/sizing] Vol-targeting summary: percentage target stays fixed; trading capital = current at-risk capital updated daily; annualised cash vol target = capital × % target; daily cash target = annual ÷ 16 (256 business days).

### p.169 (skipped: [no text layer])

### p.170 (actionable)
- [definition/sizing] Instrument block = "one" unit of the instrument; block value = cash gain/loss per 1% price move (one share, one futures contract, minimum spread-bet size).
- [process/entry] Sizing chain restated: rule forecasts → combined forecast → subsystem position via vol targeting → instrument weights → portfolio weighted position; chapter answers "how risky is your trade?".

### p.171 (actionable)
- [definition/microstructure] Block value examples: equity = 1% of price; WTI 1000-barrel contract at $75 → $750 per 1%; Eurodollar ($1M, 3-month) → $2,450 per 1%; FTSE bet at £10/point → £650 per 1%.
- [definition/sizing] Price volatility = expected daily std dev of instrument percentage returns—the predictable-risk input for sizing.

### p.172 (actionable)
- [definition/sizing] Price volatilities differ hugely (equities ~1%/day vs Schatz ~0.02%/day), so identical positions carry wildly different risk without standardisation.
- [process/sizing] Three ways to estimate recent std dev: eyeball the chart (semi-auto only), moving-average std dev over a look-back, or EWMA of std dev; volatility persists so recent measures forecast well.

### p.173 (actionable)
- [parameter/sizing] Default vol look-back: 25 business days simple MA (industry standard, RiskMetrics half-life) or 36-day EWMA (same half-life); performance is flat pre-cost for look-backs from days to six months, worse beyond.
- [condition/risk] Low-vol regimes are traps: CDS 2007, front Eurodollars, CHF Jan-2015 produced huge block counts, then overnight chaos—another reason to shun very low volatility instruments.

### p.174 (actionable)
- [figure/analysis] Fig 22 (p.174): crude oil futures price with daily changes — eyeball source for typical daily move (~$1/day ≈ 1.33% of $75).
- [figure/analysis] Fig 23 (p.174): simple-MA vs EWMA volatility estimates at 10/25/50/100-day look-backs — short windows noisy but responsive, long windows smooth but sluggish; lower panel shows the 25-day default.

### p.175 (actionable)
- [definition/sizing] Instrument currency volatility (ICV) = block value × price volatility (oil: $750 × 1.33 ≈ $997.50/day); never round intermediate values.
- [definition/sizing] Instrument value volatility = ICV × exchange rate, instrument currency as numerator, account currency as denominator (USD/GBP 0.67 → £668.325); watch quote direction.

### p.176 (actionable)
- [definition/sizing] Volatility scalar = daily cash vol target ÷ instrument value volatility, both in account currency (£62,500 ÷ £668.325 = 93.52 contracts); do not round to whole blocks.

### p.177 (actionable)
- [definition/sizing] Subsystem position = forecast × volatility scalar ÷ 10; scalar equals the position for a constant +10 forecast (asset allocators always hold the scalar); -6 forecast → short 56.11 oil contracts.

### p.178 (actionable)
- [table/sizing] Sizing ingredients summarised: one forecast per instrument (combined, discretionary, or constant +10; average |10|, capped ±20), annual/daily cash targets, price vol in %, block & block value, ICV, FX rate, instrument value vol.

### p.179 (actionable)
- [definition/sizing] Volatility scalar (blocks for whole capital at forecast 10) and subsystem position (= forecast × scalar ÷ 10) formally defined; worked example starts: £1M annual target → £62,500 daily.
- [table/sizing] Example values: oil block $750, price vol 1.33%, ICV $997.50, FX 0.67 → instrument value vol £668.325.

### p.180 (actionable)
- [process/sizing] Worked example closes the loop: scalar 93.52; subsystem position (-6 × 93.52) ÷ 10 = short 56.11 contracts; larger forecasts/bigger accounts/lower instrument vol → bigger positions.

### p.181 (skipped: [no text layer])

### p.182 (actionable)
- [principle/risk] Diversification is the only free lunch—multi-asset allocation can double SR; run as many subsystems and instruments as possible instead of one or two favourites.

### p.183 (actionable)
- [process/sizing] Portfolio construction: each subsystem pretends to get 100% of capital, then instrument weights (summing to 100%) scale subsystem positions into portfolio weighted positions.

### p.184 (actionable)
- [parameter/validation] Vol-standardised subsystems all carry equal risk, so handcrafting (or bootstrapping) works for instrument weights; for dynamic systems approximate subsystem correlation as 0.7 × instrument correlation; static allocators use correlations unadjusted.

### p.185 (actionable)
- [rule/sizing] Do not tilt instrument weights for Sharpe differences—evidence is too weak; handcraft demo: bond 50%, S&P 25%, NASDAQ 25% from two-level grouping (table 8 rows).

### p.186 (actionable)
- [rule/sizing] Semi-automatic traders: equal instrument weights = 100% ÷ notional maximum concurrent bets; keep the maximum ≤ 2.5 × average number of bets.

### p.187 (actionable)
- [parameter/risk] Instrument diversification multiplier (IDM) lifts portfolio risk back to target; compute from subsystem correlations via appendix formula or table-18 approximation; example avg corr 0.25 with 3 assets → 1.41.
- [rule/risk] Cap IDM at 2.5 (crisis correlations spike); floor any negative estimated correlations at zero first; exclude self-correlations when averaging.

### p.188 (actionable)
- [table/risk] Table 29 example correlation matrix (bond-S&P 0.07, S&P-NASDAQ 0.53 after 0.7 adjustment); semi-auto IDM = max bets ÷ average bets, conservative because it assumes perfectly correlated bets.

### p.189 (actionable)
- [table/sizing] Worked three-asset example: instrument value vols €686/€841/€674 against €6,250 daily target give scalars 9.11/7.43/9.28; forecasts 10/-10/-15 → subsystem positions 9.11/-7.43/-13.9.

### p.190 (actionable)
- [table/sizing] Portfolio instrument position = subsystem position × instrument weight × IDM: 6.42 / -2.62 / -4.91 contracts at weights 50/25/25% and IDM 1.41.

### p.191 (actionable)
- [rule/operations] Round the portfolio position once, then trade the gap vs current holding; position inertia—no trade when current position is within 10% of rounded target—negligibly hurts pre-cost returns while slashing costs.
- [table/operations] Table 33: targets 6/-3/-5 vs current 4/-2/-5 → buy 2, sell 1, no trade; inertia only suits holding periods of a few days or longer.

### p.192 (actionable)
- [checklist/sizing] Portfolio summary: weights sum to 100% (handcraft/bootstrap; correlations ×0.7 dynamic, ×1.0 static; semi-auto equal weights); IDM ≤2.5; portfolio position = subsystem × weight × IDM; round once; 10% inertia band.

### p.193 (actionable)
- [process/analysis] Framework is now complete—a full trading system is a portfolio of single-instrument subsystems; remaining work is tailoring speed and account size.

### p.194 (actionable)
- [process/analysis] Speed and size chapter: the same framework serves a part-timer holding 100 shares for hours and a fund running month-long trends; costs and capital drive the differences.

### p.195 (actionable)
- [principle/analysis] Feasible speed = expected price move vs cost per trade; a rule with pre-cost SR 1.5 paying two-thirds of profits in costs nets only SR 0.5—design question, not luck.

### p.196 (actionable)
- [rule/psychology] Overtrading is overconfidence made concrete; build systems that survive if realised pre-cost SR lands below 1.0 rather than hoping.

### p.197 (actionable)
- [figure/microstructure] Fig 24 (p.197): Euro Stoxx Mar-2015 order book (437 bid @3369, 7 offered @3370) — small traders pay at most half the spread; bigger orders walk multiple levels.

### p.198 (actionable)
- [table/money] Cost taxonomy: expected execution cost (half spread × block value), per-ticket fees (£5-15), per-contract fees (€3), percentage taxes/fees (UK stamp 0.5%); holding costs are small and don't affect speed choices.

### p.199 (actionable)
- [definition/money] Standardised cost = (2 × cost per block) ÷ (16 × ICV) — annualised SR units burned per round trip; cheaper-looking instruments can cost more per unit risk (Schatz vs Euro Stoxx); 2014 futures ranged 0.001-0.03 SR.
- [condition/risk] Effective trading cost rises as price volatility falls—one more strike against very low-vol instruments.

### p.200 (actionable)
- [table/money] Spread-bet cost walkthrough (FTSE £1/point): ICV £49.50, £4 execution → 0.01 SR per round trip; adopt 0.01 SR as the spread-bet benchmark (~10× the FTSE future).

### p.201 (actionable)
- [table/money] ETF cost walkthrough (low-vol IGIL): half-spread $35 + $5 ticket on $62 ICV → 0.08 SR; use 0.08 SR as the conservative ETF benchmark; compute your own numbers.

### p.202 (actionable)
- [definition/money] Turnover = round trips per year of a volatility-standardised average position (the vol scalar); cost/yr = turnover × standardised cost (10 × 0.01 = 0.10 SR off a 0.5 SR rule).

### p.203 (actionable)
- [checklist/analysis] Turnover sources ranked: forecast changes, instrument-currency-vol moves, trading-capital P&L (±3%/day at a 50% target), FX drift, system parameters—kill the last by not meddling; focus cost control on the first two.

### p.204 (actionable)
- [process/validation] Three turnover estimates: direct back-test, blocks-traded formula (blocks traded ÷ (2 × average absolute blocks held)), or rules of thumb (semi-auto stops, no-rule allocators, carry/EWMAC).
- [rule/money] Set a speed limit—maximum acceptable turnover per instrument—before comparing rules; relative pre-cost SR is uncertain, costs are predictable.

### p.205 (actionable)
- [parameter/money] Speed limit = pay at most one-third of a conservative pre-cost SR per subsystem: 0.13 SR/yr for systems traders (SR 0.40 assumed), 0.08 SR for semi-auto and asset allocators (SR 0.25 assumed).
- [rule/money] Euro Stoxx at 0.002 SR caps at ~65 round trips (~1 week holds); day trading needs SR ≥1.6 or consistently beating the spread—hence most amateurs lose.
- [rule/money] At a 50% target, 0.13 SR of costs = 6.5%/yr drag, the personal ceiling.

### p.206 (actionable)
- [checklist/money] Cost-aware design levers: instrument selection, stop width (semi-auto), rule selection/calibration (drop costly variations, ignore pre-cost SR when fitting), forecast weights (downweight expensive rules), after-cost SR for risk %, slower vol look-back, cheaper-instrument tilts in weights.

### p.207 (actionable)
- [table/money] Table 34 (0.08 SR/yr budget): holding period → max instrument cost: 1 day none, 3 days 0.001 (cheapest futures), 1 month 0.0067, 6.5 weeks 0.01 (index spread bets), 3 months 0.02 (single-equity bets), 6 months 0.04 (cheap ETFs), 1 year 0.08, 2.5 years 0.20.

### p.208 (actionable)
- [table/money] Table 35 (0.13 SR/yr, systems traders): turnover 128 → 0.001 (NASDAQ), 54 → 0.0024 (WTI; fastest used rule EWMAC 2,8), 28 → 0.0046 (EWMAC 4,16), 12.5 → 0.01 (recommended rule set), 7.5 → 0.017 (EWMAC 64,256).

### p.209 (actionable)
- [rule/exit] Semi-auto holding period is set by stop tightness, not temperament; with spread bets (0.01 SR) the intro-chapter weekly system burned 0.52 SR/yr—needs 83% pre-cost just to break even; never hold spread bets under ~6 weeks.

### p.210 (actionable)
- [rule/entry] Reject trading rules whose turnover × instrument standardised cost exceeds 0.13 SR; simplest fix is one rule set for all instruments sized to the most expensive instrument; alternative—fast variations only on cheap instruments (my costs span ×40).

### p.211 (actionable)
- [rule/sizing] For forecast weights assume identical pre-cost SR across rules, then adjust handcrafted weights by each rule's SR cost vs the rule average using the "with certainty" table-12 column; under the 0.13 cap adjustments stay within ±0.95-1.05; bootstrapping with cost-adjusted returns does it automatically.

### p.212 (actionable)
- [rule/validation] Sharpe expectations for the risk-percentage decision must be after-cost; part-four default SR assumptions are already post-cost.

### p.213 (actionable)
- [table/money] Vol-estimate look-back interacts with rule turnover: for near-zero forecast turnover on 0.08-SR ETFs the 5-week look-back costs 1.6 × 0.08 = 0.13 SR (violates the limit) while 20 weeks costs 0.032 SR; fast rules (≥5 round trips) barely notice the look-back.

### p.214 (actionable)
- [table/money] Table 36: final turnover by starting turnover × look-back (20/10/5 weeks): 0→0.4/0.8/1.6; 1→1.2/1.5/2.5; 5→4.7/5.0/5.7; 12.5→11.7/12.2/12.6; 60→60 flat; EWMA equivalents 144/72/36 days; beyond 20 weeks performance degrades.

### p.215 (actionable)
- [rule/operations] Semi-auto vol estimation: eyeball a one-month chart; for existing positions keep yesterday's ICV unless it moved >25%; new positions always size off the freshest estimate.

### p.216 (actionable)
- [rule/sizing] Don't adjust instrument weights for costs when turnover is below ~15 round trips/yr—expensive-but-illiquid instruments often pay premia; assume identical post-cost SR across subsystems unless bootstrapping proves otherwise.

### p.217 (actionable)
- [condition/money] Large capital: orders exceeding inside-spread depth either walk the book (5,000 lots averaged 4.3 pts vs 0.5 mid-cost), get run over when quoted, or suffer impact when sliced—needs bespoke execution research, not half-spread assumptions.

### p.218 (actionable)
- [checklist/sizing] Minimum-size audit: max possible position = 2 × vol scalar × instrument weight × IDM (forecast 20; asset allocators ×1 at forecast 10); act when below four blocks—raise the weight moderately, shrink the portfolio, or drop the instrument.

### p.219 (actionable)
- [rule/sizing] Living with sub-4-block maxima is acceptable inside a big diversified portfolio (six of my 40 futures); hard floor is at least one block or the instrument must go.

### p.220 (actionable)
- [rule/sizing] Portfolio size principle: maximise diversification subject to no small-maximum-position problems; ≥1 instrument per major asset class, add extras only when min-size, cost, and chapter-6 criteria all pass.

### p.221 (actionable)
- [checklist/money] Cost recap: cost per block = half spread + ticket fees + per-unit fees + taxes, in instrument currency; standardised cost = 2C ÷ (16 × ICV); approximate turnover = blocks traded per year ÷ (2 × average absolute blocks held).

### p.222 (actionable)
- [checklist/money] Cost recap 2: rule cost = rule turnover × instrument standardised cost; subsystem turnover corrects forecast turnover (×FDM) for vol look-back and inertia via table 36; minimum feasible turnovers (0.4 allocator, ~1.8 semi-auto, 12.5 systems) imply max instrument costs 0.20/0.044/0.01 SR.

### p.223 (actionable)
- [checklist/operations] Closing summary: too much capital → model market impact; too little → enforce the 4-block max-position check and portfolio-size rules per trader type; part three ends here.

### p.224 (skipped: part-four divider page "PART FOUR. Practice")

### p.225 (skipped: [no text layer])

### p.226 (actionable)
- [process/psychology] Semi-automatic trader = discretionary forecasts inside the systematic sizing/stop machinery; expect the system to force trades you dislike—commit and don't deviate; example runs £100k of index/FX spread bets.

### p.227 (actionable)
- [checklist/operations] Daily rhythm: close stopped positions, refresh capital and vol estimates, adjust existing trades, then hunt new entries part-time or all day; candidate instruments must clear the 4-block max-position check, ≤0.01 SR standardised cost, and minimum-volatility floors.

### p.228 (actionable)
- [table/entry] Table 37 quantifies opinions on a ±20 scale (-20 very strong sell ... +20 very strong buy); freeze the forecast once the bet is open—no profit taking, no averaging down.
- [rule/exit] Sole exit is a systematic trailing stop set at X × daily price std dev (in price points); X≈B of the appendix 'A and B' system.

### p.229 (actionable)
- [parameter/exit] Trailing stop: long exits at high-since-entry − X vol units (crude: $70 − 4×$1.5 = $64); short exits at low + X; X=4 recommended.
- [table/exit] Table 38: X=1→4-day holds/64 round trips/0.0013 SR max cost; X=2→9 days; X=3→17 days; X=4→6.5 weeks/8 trips/0.01 SR; X=8→13 weeks; X=10→26 weeks/2 trips/0.04 SR; match X to horizon and instrument cost, set it from the priciest instrument.

### p.230 (actionable)
- [rule/exit] No profit targets—no consistent evidence they work and they exit trends early; close only at the stop; this asymmetry produces trend-following positive skew.

### p.231 (actionable)
- [parameter/risk] Example vol target: assume SR 0.30 after costs → 15% target (table 26 column D) = £15,000 annual / £937.50 daily on £100k; costs 8 × 0.01 = 0.08 SR ≈ 1.2%/yr drag plus ~0.6% roll.
- [process/operations] Re-measure account value daily; new cash target resizes existing positions and new bets; spread bets make block values GBP so FX=1.

### p.232 (actionable)
- [rule/sizing] Semi-auto portfolio params: instrument weight = 100% ÷ max bets (25% at 4 bets), IDM = max ÷ average (4 ÷ 3 = 1.33); at the cap you must wait for a stop-out—no new bets.
- [rule/entry] Pyramiding allowed as separate bets with their own stops and forecasts; each pyramiding bet counts against the max.

### p.233 (actionable)
- [rule/sizing] Total forecast per instrument capped at 40 units across all open bets (+10 then +25 is fine; a third bet ≤+5).
- [parameter/risk] Capital at risk per bet = (X × forecast × % vol target) ÷ (10 × 16 × average bets): 1.25% of capital at X=4, forecast 10, 15% target, 3 bets (2.5% at forecast 20).

### p.234 (actionable)
- [checklist/operations] Daily housekeeping sequence: check stops → account value → daily cash target (annual ÷16) → charts → eyeball vols (25% update buffer) → trail stops on new highs/lows → vol scalar → desired subsystem then portfolio positions → round → trade if >10% off → scan setups.

### p.235 (actionable)
- [checklist/entry] New-bet checklist: forecast from table 37 → permission check (under max bets; no reduce/reverse; ≤40 combined forecast) → instrument value vol → stop offset X × vol in points → scalar → ×25% weight ×1.33 IDM → round → execute then place the stop.

### p.236 (actionable)
- [table/entry] Diary 15 Oct 2014: crude £10/pt (scalar 93.75), S&P £5/pt (9.375), Euro Stoxx £1/pt (18.75) from £937.50 daily target; spread-bet block values inherit GBP so FX=1 throughout.

### p.237 (actionable)
- [table/entry] Diary positions: forecasts 10/15/-10 → 31 long crude, 5 long S&P, 6 short Estx blocks; stops = entry ± 4 × vol-in-points ($79, 1800, 3100).

### p.238 (actionable)
- [table/psychology] Diary 29 Oct: capital rolled to £101,160 (daily target £948); added a second S&P bet at +25 (total +40, the cap); crude sat 31 vs target 32—inside the 10% inertia band, no trade.

### p.239 (actionable)
- [table/exit] Diary 4 Nov: crude stopped at 79 for £1,333 loss; S&P stops trailed to 1938; capital £102,833; profit-taking temptation on S&P explicitly refused—it's not in the system.

### p.240 (actionable)
- [table/exit] Diary 21 Nov: Euro Stoxx stopped at 3100 (£1,380 loss); fresh crude short (-10 forecast, 32 blocks, $79 stop) placed 13 Nov; accumulated profit £4,862; again resisted discretionary exit.

### p.241 (actionable)
- [table/sizing] Diary 28 Nov: crude vol estimate doubled $1→$2, so the stop gap widened to $8 and the position halved (buy 15 blocks)—vol targeting keeps capital-at-risk constant; looks like profit taking but isn't.

### p.242 (actionable)
- [process/risk] Asset allocating investor: 'no-rule' constant +10 forecast across ETFs; €10M pension-fund example; no leverage, no shorting; framework enforces risk-parity-like allocation.

### p.243 (actionable)
- [condition/risk] Mandate constraints (risk-adjusted): ≤40% bonds, ≤30% EM equities, ≤25% EM bonds, ≤25% inflation-linked; optional tilts for house/consultant SR views are institutional-normal.

### p.244 (actionable)
- [table/operations] Table 39 instrument menu: 10 ETFs grouped into bonds (developed US/EU/UK, EM, inflation-linked) and equities (developed US/EU/UK/JP, EM); select lowest TER, avoid bond ETFs under ~5% annual vol; 100-share blocks work even at €100k.

### p.245 (actionable)
- [parameter/operations] Use a 20-week (100 business day) vol look-back for costly ETFs (0.032 vs 0.13 SR annual cost; EWMA equivalent 144 days); turnover 0.4 round trips/yr → instruments must cost ≤0.08/0.4 = 0.20 SR.

### p.246 (actionable)
- [process/sizing] Leverage-constrained vol targeting: desired leverage factor = gross positions ÷ capital (target 90% with cash reserve); initial target guess = lowest annualised instrument vol (6.88% IGIL); compute starting positions and realised leverage (82.6%).

### p.247 (actionable)
- [parameter/risk] Scale the guess by desired/realised leverage: 6.88% × (90/82.6) = 7.5% target (€750k cash vol); expected return just 0.4 SR × 7.5% ≈ 3% + risk-free; costs 0.032 SR = 0.24%/yr; fund TERs 0.05-0.55%.

### p.248 (actionable)
- [table/sizing] Table 40 ETF correlations: developed bonds 0.75 pairwise, EM bonds 0.35 vs developed, inflation 0.3; equities 0.75 within developed region, 0.5 vs EM; cross-asset ~0.1; static strategy → use unadjusted instrument correlations.

### p.249 (actionable)
- [table/sizing] Constrained handcrafted weights: bonds 40% total (6.67% each developed, 10% EM, 10% inflation), equities 60% (10.5% each developed, 18% EM); IDM 1.61 from correlations + formula.

### p.250 (actionable)
- [rule/sizing] SR views adjust instrument weights via table 12 column B "without certainty" (e.g. Estx 0.5 vs portfolio 0.2 avg → +0.3 → weight ×1.17), then renormalise to 100%; IDM unchanged; keep tilts small and infrequent.

### p.251 (actionable)
- [checklist/operations] Weekly allocator process: account value → 7.5% × capital cash target (÷16 daily) → prices and FX → 20-week vols → scalars (= subsystem positions at forecast 10) → optional SR tilts → × weights × IDM 1.61 → round → 10% inertia.

### p.252 (actionable)
- [table/sizing] Diary 1 Jul 2008: €46,875 daily target; bond vol scalars 11,574/521/3,228/992/835 → block positions (e.g. 1,242 US bond ETF blocks of 100 shares).

### p.253 (actionable)
- [table/sizing] Equity diary scalars 1,152/1,184/4,650/3,125/689 at 18% EM weight → 195-786 block positions.

### p.254 (actionable)
- [analysis/sizing] 57% of portfolio cash sits in bonds vs 40% weight—vol standardisation produces risk-parity exposure automatically; 1 Oct 2008: strategist SR views (0.6 equities, 0.0 bonds) applied as 1.17/0.83 factors, renormalised ÷1.034.

### p.255 (actionable)
- [table/sizing] Tilted weights: bonds 5.35%/8.03%, equities 11.88%/20.37% (EM 20.37%); higher equity vols offset by higher weights → no equity trades.

### p.256 (actionable)
- [table/sizing] Bond positions trimmed as capital fell to €9.705M and bond vols rose: sells of 388/18/79/69/33 blocks.

### p.257 (actionable)
- [table/sizing] Equity check 1 Oct: all five equity positions within 10% inertia band—vol-vs-weight effects cancelled.

### p.258 (actionable)
- [table/sizing] 10 Oct 2008 crash week: capital €9.1265M; views inverted (bonds ×1.17 → 8.07/12.11%, equities ×0.83 → 9.02/15.47%); renormalise upward ÷0.966 when adjusted weights total under 100%.

### p.259 (actionable)
- [table/sizing] Bond recalcs at raised vols cut scalars (e.g. US 8,195) yet weight tilts add: buy 211/12/57/29/13 blocks.

### p.260 (actionable)
- [table/sizing] Equity recalcs: vol explosion (1.9-2.5%/day) crushes scalars (e.g. UK 3,565); sells of 74/85/268/247/75 blocks.

### p.261 (actionable)
- [analysis/sizing] Diary takeaway: in the crash most equity selling came from price-vol expansion, not the weight tilts—vol targeting did the de-risking.

### p.262 (actionable)
- [process/entry] Staunch systems trader example: $250k futures account, part-time daily data, framework plus multiple systematic rules (EWMAC trend, carry).

### p.263 (actionable)
- [table/operations] Table 42 instrument set: Eurodollar 0.008 SR, US 5-year note 0.004, Euro Stoxx 0.002, V2TX 0.009, MXP/USD 0.007, Corn 0.005; max positions 4-15 contracts; one future per asset class; trade Eurodollars ~3 years out to dodge zero-rate vol.

### p.264 (actionable)
- [process/operations] Rules run on Panama-stitched back-adjusted price series; carry must use a non-nearest contract (achievable for V2TX second contract, ED 3-years-out, corn December); bonds/equities/FX trade nearest contract only.

### p.265 (actionable)
- [table/entry] Table 43 rule viability: EWMAC 2,8 turnover 54 (needs ≤0.0024 SR), 4,16 28 (0.0046), 8,32 16 (too fast for V2TX), 16,64 11, 32,128 8.5, 64,256 7.5, carry 10 (0.013); example adopts the three slowest EWMACs + carry for uniformity.

### p.266 (actionable)
- [table/entry] Forecast weights handcrafted with rules-grouped-then-across-rules grouping and rule-of-thumb correlations; equal pre-cost SR assumed; weights computed at the most expensive instrument (V2TX 0.009 SR).

### p.267 (actionable)
- [table/entry] Table 45 forecast weights: carry 50%, EWMAC 16,64 21%, EWMAC 32,128 8% (sandwiched—most correlated), EWMAC 64,256 21%; FDM 1.31; back-tested SR 0.53 shrunk ×0.75 → 0.40 → 20% vol target (table 25), $50k annual cash target.
- [rule/risk] Mixed-skew book judged ~zero skew since only 10% sits in negative-skew V2TX.

### p.268 (actionable)
- [parameter/money] Turnover audit: weighted rule turnover 9.57 × FDM 1.31 = 12.5; table 36 gives 12.6 (5-week) vs 11.7 (20-week) look-backs; 0.008 SR saving not worth slower vol estimates—keep 25-day (EWMA 36); cost 0.113 SR < 0.13 limit, ~2.3%/yr drag on V2TX.

### p.269 (actionable)
- [table/sizing] Subsystem correlations (instrument ×0.7): ED-Tnote 0.35, Estx-V2X 0.42, rest ~0.07; Euro Stoxx must carry ≥20% weight to keep a 4-block max position.

### p.270 (actionable)
- [table/sizing] Final instrument weights: ED 11.7%, T-note 11.7%, Estx 20% (constraint: 30% equity group, two-thirds to Estx), V2X 9.8%, MXP 23.3%, Corn 23.3%; IDM 1.89.

### p.271 (actionable)
- [checklist/operations] Daily process: account value → 20% target → prices/FX → 35-day EWMA vols → rule forecasts (cap 20) → combined forecast with weights × FDM 1.31 (cap 20) → scalar → ×forecast ÷10 → ×weight ×1.89 → round → trade beyond 10%.

### p.272 (actionable)
- [table/entry] Diary 15 Oct 2014: scalars 18.3/11.0/5.7/29.3/16.9/10.6; combined forecasts e.g. T-note 20 (momentum plus carry >19), V2TX -11.7 (carry -20, slow trend still short).

### p.273 (actionable)
- [table/entry] After ×weights ×IDM: rounded targets 6/5/0/-6/1/-5 contracts (long T-notes, short V2X and corn); zero Euro Stoxx position despite 20% weight (forecast -2.1).

### p.274 (actionable)
- [table/analysis] Diary 1 Dec: capital $260k ($52k target); markets rallied—Estx modest long, V2X short persisted but carry weakened; trading occurred nearly daily between snapshots.

### p.275 (skipped: [no text layer])

### p.276 (actionable)
- [quote/psychology] Epilogue virtues: humble (underestimate skill and luck), simple unfitted rules, sceptical ("do not trust anybody" — brokers, gurus, authors), thoughtful about why P&L happens.
- [rule/risk] Pessimistic SR ceilings: diversified systematic ~1.0, semi-auto 0.5, static asset allocator 0.4; steady-gains-few-losses styles are unrecognised negative skew—cut the vol target.

### p.277 (actionable)
- [checklist/psychology] Remaining virtues: thrifty (never pay >1/3 of pessimistic SR in costs), nervous (Half-Kelly: max vol target = half your pessimistic SR; diversify; avoid low-vol instruments), diligent at design then lazy in operation—no meddling, no "improvements"; luck still decides.

### p.278-288 (skipped: glossary — alphabetical reference definitions restating concepts already distilled from main text)

### p.289 (skipped: [no text layer])

### p.290 (skipped: appendices divider page)

### p.291 (skipped: [no text layer])

### p.292-294 (skipped: appendix A further-reading lists and free-data-source links — reference material, no trading mechanics)

### p.295 (actionable)
- [process/operations] Free data sources listed (Quandl, Yahoo Finance, Bloomberg free historic, eoddata, ivolatility, Oanda FX history, OECD stats, Ken French library); broker selection by estimated annual fee at your trade size, product/leverage access, and service—not platform gloss.

### p.296 (actionable)
- [process/operations] Automation routes: Excel+Interactive Brokers via VBA, commercial platforms (NinjaTrader/TradeStation/MetaTrader)—demand expanding out-of-sample/walk-forward backtests, multi-instrument fitting, conservative costs—or self-coded (author runs Python over IB's API); avoid social-trading platforms with other people's money.

### p.297 (skipped: [no text layer])

### p.298 (actionable)
- [definition/exit] Appendix B 'A and B' system (reference only, not for trading): A = profit-target deviations, B = stop deviations; profit taker A=5/B=20, loss taker reversed 20/5; standard position = $100k ÷ instrument value volatility; always in the market, reversing at triggers.

### p.299 (actionable)
- [parameter/exit] A>B (loss taker) stops often and rides trends (positive skew); B>A (profit taker) suits ranges but suffers big adverse moves; larger B favours slower trends, smaller B faster ones.

### p.300 (actionable)
- [definition/entry] EWMAC spec: forecast = scalar × (fast EWMA − slow EWMA) ÷ std dev of price changes in points; look-back pairs 2:8 up to 64:256; EWMA decay A = 2 ÷ (L+1); recursion E(t) = A×P(t) + (1−A)×E(t−1).

### p.301 (actionable)
- [parameter/entry] Fix the fast:slow ratio at 4 (tested on artificial trend data, flat across ratios 2-6); adjacent pairs correlate 0.90 so intervening pairs would exceed the 0.95 prune cutoff; nothing beyond 64:256—slow tail turnover is too poor.

### p.302 (actionable)
- [table/entry] Table 49 EWMAC forecast scalars: 2,8→10.6; 4,16→7.5; 8,32→5.3; 16,64→3.75; 32,128→2.65; 64,256→1.87; carry rule converts annualised net expected return (dividends, interest, roll) into a forecast.

### p.303 (actionable)
- [definition/entry] Carry by instrument: cash/margin equities (dividend yield − funding), CFDs (dividend − average long/short funding), FX cash (foreign interest − domestic borrow cost), spread bets ((spot − bet level) ÷ years to expiry).

### p.304 (actionable)
- [definition/entry] Futures carry: preferred (trading a further contract) = (current − nearer contract price) ÷ years between contracts; nearest-contract approximation = (next − current) ÷ years, assuming equal expected return on the two closest contracts.

### p.305 (actionable)
- [parameter/entry] Carry forecast = 30 × net expected return in price units ÷ annualised std dev (daily σ × 16); scalar 30 derived cross-market without performance fitting; refresh weekly; turnover ≈ 10 round trips/yr.

### p.306 (actionable)
- [process/validation] Bootstrap loop (returns pre-vol-normalised): sample random past periods → compute correlations and means → optimise → record weights → repeat → average weights per asset.

### p.307 (actionable)
- [parameter/validation] Use block bootstrap when returns are time-dependent (random block start dates, block long enough to capture dependence); sample length ≈ 10% of history (30 years → 3-year blocks); ~100 iterations—more adds little.

### p.308 (actionable)
- [rule/validation] Bootstrapping is the most consistent optimiser across data regimes—beats single-period optimisation and equal weights (equal weights only win when inputs are truly similar, unknowable in advance); shrinkage needs a skill-free prior that's hard to source.
- [table/analysis] Table 50 super-asset correlations: rates/equities/FX/commodities mutually 0.1; FX-commodities 0.25; volatility shown short-vol: vol-equities 0.6, vol-FX 0.2.

### p.309 (actionable)
- [table/analysis] Table 51: bonds-STIR 0.5; commodities—agri-metal 0.2, agri-energy 0.25, metal-energy 0.35. Table 52 sub-classes: grains-softs 0.4, grains-livestock 0.25, softs-livestock 0.15, oil-gas 0.25, precious-base metals 0.5.

### p.310 (actionable)
- [table/analysis] Table 53 EM-vs-developed: bonds/STIR 0.35, equities/vol 0.50, FX 0.15. Table 54: same-region bonds/equities/FX/vol 0.75; same sub-class commodities 0.70; same-country different industries 0.70; same-industry different firms 0.80.

### p.311 (actionable)
- [table/analysis] Table 55 bond durations (2y vs 30y 0.50, adjacent ~0.80-0.90); restate: static allocators use raw instrument correlations, dynamic traders ×0.7. Table 56 rule correlations: different styles 0.25, same style different rules 0.5.

### p.312 (actionable)
- [table/entry] Table 57 EWMAC variation correlations: adjacent 0.90, two steps 0.60-0.65, extremes (2,8 vs 64,256) 0.15—the grouping basis for forecast weights and FDM.

### p.313 (skipped: [no text layer])

### p.314 (actionable)
- [process/entry] Rescale any new rule: back-test forecasts only (no performance), average absolute forecast across many instruments, scalar = 10 ÷ that average (e.g. 0.3 → 33.33); scalars differing wildly across instruments flag a badly specified, non-vol-normalised rule.
- [definition/sizing] Diversification multiplier formula (forecast or instrument): 1 ÷ √(W·H·Wᵀ) with the correlation matrix H and weights W summing to 1; floor negative correlations at zero.

### p.315 (actionable)
- [process/sizing] Spreadsheet versions: IDM = 1/SQRT(MMULT(TRANSPOSE(weights), MMULT(corr, weights))); price vol via 25-day rolling STDEV of % returns or EWMA with A = 2 ÷ (1 + L) — 36-day look-back gives A = 0.054.

### p.316 (actionable)
- [process/analysis] EWMA variance recursion: seed D with first squared return, then D(t) = A×r²(t) + (1−A)×D(t−1); volatility = square root of D.

### p.317 (skipped: [no text layer])

### p.318 (skipped: acknowledgements — no technical content)

### p.319 (skipped: [no text layer])

### p.320-326 (skipped: back-of-book index pages 320-325 plus Harriman House promotional page 326)

## Recall audit
Closed-book summaries written from memory first (no notes open), then diffed against the digest text and fixed.

1. Vol targeting tables (p.164-165): Table 25 gives percentage vol targets from achievable back-tested SR at Half-Kelly — SR 0.5 → 25%, SR 1.0 → 50% for positive skew; halve again for negative skew (option-selling style). Table 26 covers asset allocators (SR 0.4 → 20% cap) and semi-automatic traders (SR 0.5 → 25%, halved for negative skew). Nobody should exceed a 50% target.
2. Capital roll-up (p.166): cash vol target = % target × current capital, refreshed with P&L; percentage target never changes except a one-off downward move after a gross risk-tolerance miscalculation; hourly checks if automated, daily above 15%, weekly minimum with leverage.
3. Position sizing chain (p.170-180): block value = cash per 1% price move; price vol = daily % std dev (default 25-business-day MA or 36-day EWMA, same half-life); ICV = block value × price vol; instrument value vol = ICV × FX (instrument currency numerator); vol scalar = daily cash target ÷ instrument value vol; subsystem position = forecast × scalar ÷ 10; round only once, at the final portfolio step.
4. Portfolios (p.182-192): instrument weights sum to 100% (handcraft or bootstrap); dynamic subsystem correlations ≈ 0.7 × instrument correlations, static allocators unadjusted; semi-auto equal weights = 100%/max bets with max ≤ 2.5 × average; IDM from subsystem correlations, capped 2.5, negative correlations floored at 0, semi-auto IDM = max/average; portfolio position = subsystem × weight × IDM; 10% position inertia band on trades.
5. Costs (p.195-205): standardised cost = 2 × cost per block ÷ (16 × ICV), SR units per round trip; 2014 benchmarks — cheapest futures ~0.001, Euro Stoxx 0.002, index spread bets 0.01, ETFs 0.08; speed limit = pay ≤ one-third of conservative pre-cost SR → 0.13 SR/yr (systems traders), 0.08 SR/yr (semi-auto and allocators); cost/yr = turnover × standardised cost; day trading demands SR ≥1.6 or spread capture.
6. Speed levers (p.206-216): drop rules too expensive per instrument; slow the vol look-back for slow systems (no-rule ETF book: 5-week look-back turnover 1.6 → 0.13 SR violating the 0.08 cap; 20-week → 0.4 → 0.032 SR); semi-auto updates existing-position vol estimates only when changed >25%; table 36 maps starting rule turnover × look-back to final turnover; forecast weights adjusted for cost differentials by at most ±0.95-1.05 factors under the cap.
7. Size limits (p.217-220): max possible position = 2 × vol scalar × weight × IDM at forecast 20 (allocators ×1); act below 4 blocks — raise weight moderately, shrink the portfolio, or drop the instrument; absolute floor is 1 block; oversized capital needs impact-aware execution models.
8. Semi-automatic system (p.226-241): forecasts on ±20 scale, frozen once the bet is open; trailing stop = X × daily vol in price points from the high (long) or low (short), X=4 → 6.5-week holds, 8 round trips, 0.01 SR max instrument cost; no profit targets, stop-only exits; 15% vol target at assumed SR 0.30; four bets max (25% weight), IDM 1.33, total forecast per instrument ≤40, pyramiding via separate bets; diary shows a doubled vol estimate halving the position.
9. Asset allocator (p.242-261): 'no-rule' constant +10; 20-week look-back (EWMA 144-day); leverage-constrained target found iteratively — initial guess = lowest annualised instrument vol, then scaled by desired leverage (90%) ÷ realised leverage → 7.5% on €10M; handcrafted weights under mandate caps (≤40% bonds, ≤30% EM equities, ≤25% EM/inflation bonds), IDM 1.61; SR views tilt weights via 'without certainty' factors (~1.17/0.83) with renormalisation; weekly rebalance; 2008 diary shows vol expansion, not weight tilts, drove the selling.
10. Staunch systems trader + appendices (p.262-316): six futures, EWMAC 16,64/32,128/64,256 + carry with forecast weights 21/8/21/50%, FDM 1.31; SR 0.53 back-test shrunk to 0.4 → 20% target; subsystem turnover 12.5; instrument weights Estx 20% (min-size constraint), IDM 1.89. Appendix B: EWMAC forecast scalars 10.6/7.5/5.3/3.75/2.65/1.87, ratio 4 fixed a priori, adjacent variation correlation 0.90; carry scalar 30, weekly refresh, turnover ~10. Appendix C: block bootstrap with samples ≈ 10% of history, ~100 iterations; rule-of-thumb correlation tables; different-style rules 0.25, same-style 0.5. Appendix D: diversification multiplier = 1 ÷ √(W·H·Wᵀ); EWMA smoothing A = 2 ÷ (1+L).

Diff pass: re-opened digest and checked every number, table value, and cap against the notes above. Corrections made during the diff: (a) summary 9 — desired leverage factor is 90%, first written from memory as 80%; (b) summary 6 — table 36 row for starting turnover 12.5 is 11.7/12.2/12.6 (first recalled 11.5/12.2/12.6). All other figures verified against the digest unchanged.

drift=0 after 2 corrections over 10 summaries.

# chunk_2 pages 134-267

## Coverage
- actionable: 103 pages (135-173, 175-215, 217-228, 231-241)
- skipped: 31 pages (134, 174, 230, 252 = no text layer; 216, 229, 242 = endnotes/references; 243-249 = bibliography; 251 = about-the-author bio; 253-266 = index; 267 = publisher EULA)

## Distilled notes

### p.134 (skipped: no text layer)

### p.135 (actionable)
- [principle/analysis] Algo options trading is hard mainly because of backtest complexity (each underlying offers many strikes and tenors to select into a portfolio), not the math; the chapter focuses on delta-neutral strategies backtested intraday and across many underlyings at once.
- [definition/analysis] Delta = rate of change of option value per change in the underlying; a delta-neutral portfolio (delta ~ 0) isolates the other price drivers (volatility, time to maturity) — if you want delta exposure, trade stocks for lower transaction costs.

### p.136 (actionable)
- [principle/risk] Shorting options is the insurance business: premium decays with time when nothing bad happens; you can never bet purely on volatility — net short options means long theta, and vice versa.
- [principle/analysis] A mean-reversion strategy on the underlying is itself short volatility (Ang); ways to express vol/correlation views without naked single options: gamma scalping, cross-sectional IV mean reversion, dispersion (correlation) trading — all built from straddle/strangle packages.

### p.137 (actionable)
- [setup/analysis] Simplest short-vol vehicle: buy-and-hold SPY vs short-and-hold the front VX future (rolled 7 trading days before expiry); fair comparison requires leveraging each leg to its Kelly-optimal leverage (mean/var of daily returns) with daily rebalancing.
- [figure/analysis] Fig 5.1 (p.137): Long SPY vs Short VX — levered compounded returns 2004-2015; the short-VX line (x-0.88) compounds well above SPY (x2.15) despite the crisis.

### p.138 (actionable)
- [table/analysis] Table 5.1: 2.15x SPY CAGR 7.2%, MDD -86.3%, Calmar 0.084 vs -0.88x VX CAGR 17.8%, MDD -91.8%, Calmar 0.19 — shorting volatility out-earns long equity at Kelly leverage, with comparably brutal drawdowns.
- [process/operations] Example 5.1 mechanics: stitch front-contract daily returns from a T x M contract array (roll 7 days pre-expiry, negate for the short); kelly = mean(ret)/var(ret); compounded return = cumprod(1+kelly*ret)-1.

### p.139 (actionable)
- [rule/entry] VX-ES roll-return strategy: when VX is in backwardation with roll return <= -10%, buy VX and ES at fixed ratio 0.3906:1; reverse the trade when VX is in contango with roll return >= +10%; Calmar improves to 0.55 from 0.19.
- [checklist/operations] VX settles at 16:15 ET but ES at 16:00 ET, so same-day VX roll return cannot be the trading signal — always use the lagged value (VX_ES_rollreturn_lagged.m).

### p.140 (actionable)
- [figure/analysis] Fig 5.2 (p.140): Cumulative returns of VX-ES roll returns strategy — slow-climbing equity to ~0.8; the regime filter helps but the Calmar stays modest.
- [exception/operations] CME moved Globex equity-index futures settlement from 16:15 to 16:00 ET on Nov 18, 2012; the lagged-signal design dodges this mismatch, but arbitrage backtests mixing CME futures with other exchanges must handle such settlement-time shifts.

### p.141 (actionable)
- [rule/entry] A fixed hedge ratio overestimates VX contracts per ES when vol is high and rising (backwardation) and underestimates when low and falling (contango) — replace with a Kalman-filter dynamic hedge ratio; implemented as XIV vs SPY (buy XIV/short SPY when VX roll return is negative, and vice versa).
- [parameter/analysis] Kalman-filtered XIV-SPY strategy Calmar 0.97 (Nov 30, 2010 - Aug 19, 2015) vs 0.41 for the fixed-ratio VX-ES variant over the same period.
- [figure/analysis] Fig 5.3 (p.141): Hedge ratio between XIV and SPY determined by Kalman filter — XIV shares per SPY share drift from ~15 down to ~5 as vol declines after 2011.

### p.142 (actionable)
- [figure/analysis] Fig 5.4 (p.142): Cumulative returns of XIV-SPY roll returns strategy — Kalman-hedged curve reaching ~0.8 with a deep 2015 drawdown.
- [definition/analysis] GARCH(p,q), eq 5.1: r_t = sigma_t*eps_t with sigma_t^2 = omega + sum_{i=1..p} alpha_i*sigma_{t-i}^2 + sum_{i=1..q} beta_i*r_{t-i}^2; predicted variance is a linear function of past predicted variances and past squared returns; eps is zero-mean, unit-variance, serially uncorrelated white noise; parameters fit by maximum likelihood.

### p.143 (actionable)
- [parameter/validation] GARCH predicts the sign of the change in one-day return magnitude out-of-sample (Nov 30, 2010 - Mar 11, 2016): SPY 66%, USO 67%, GLD 59%, AAPL 60%, EURUSD 62%.
- [principle/analysis] Vol sign is predictable precisely because it is hard to trade on (price predictions get arbitraged away fast); naive "buy VXX when realized vol predicted up" loses because VXX mixes implied vol with negative theta/roll yield — daily changes in realized vol and VXX actually anticorrelate.

### p.144 (actionable)
- [definition/analysis] VIX itself has no theta: it is a weighted average of OTM SPX options with 23-37 day tenor, re-weighted (sometimes minute to minute) so aging options are replaced with younger ones — no time decay in the collective premium.
- [process/validation] Example 5.2 workflow: estimate GARCH over a p x q grid on the trainset (Dec 21, 2005 - Dec 5, 2011), record each model's log-likelihood, then select (p,q) by BIC (likelihood vs parameter-count compromise).

### p.145 (actionable)
- [parameter/validation] Best fit is GARCH(1,2); magnitude-sign agreement is 72% on train and 69% on test (Dec 2011 - Nov 2015), yet trading VXX in the direction of the predicted realized-vol change fails badly.
- [checklist/entry] RV(t+1)-RV(t) strategy: SHORT VXX at the close when GARCH predicts higher next-day realized vol (buy when lower), hold one day — motivated by the observed anticorrelation (|SPY return| and VXX move in the same direction only ~35% of days, 43% on down days).

### p.146 (actionable)
- [parameter/entry] RV(t+1)-RV(t) result: CAGR 81%, Calmar 1.9 on the GARCH test set (code in SPY_garch.m).
- [figure/analysis] Fig 5.5 (p.146): Cumulative returns of RV(t+1)-RV(t) strategy — multi-fold equity growth 2012-2016.
- [setup/entry] Alternative RV(t+1)-VIX(t): buy the front VX future when predicted next-day vol exceeds the current VIX, short when below (extension of Ahmad 2005's buy-option-and-delta-hedge idea); GARCH forecasts sit far below VIX during the two crises in the sample.

### p.147 (actionable)
- [figure/analysis] Fig 5.6 (p.147): RV(t+1) - VIX(t) — predicted vol vs VIX over 2010-2016; GARCH is much lower than VIX around the US Treasury downgrade and the oil/China crash episodes.

### p.148 (actionable)
- [figure/analysis] Fig 5.7 (p.148): RV(t+1) - VIX(t) Strategy equity — CAGR 41.7% (Nov 30, 2010 - Mar 11, 2016) but Calmar only 0.5, deteriorating sharply after March 2014 (code VX_GARCH_VIX.m).

### p.149 (actionable)
- [setup/entry] Event-driven vol trades around scheduled releases (EIA Weekly Petroleum Status Report, Wednesdays 10:30am ET, shifted to Thursday 11am on holiday weeks): buying a straddle at 9:00am and selling one minute after release loses ~$27,110 per straddle per year; shorting that window loses even more ($36,060).
- [rule/microstructure] Both sides lose because of wide options bid-ask spreads (up to 1.2% even on ATM 2-week CL options): backtest assumes limit-at-midprice entry but market-order exit — execution method dominates options profitability; CME lets you submit a straddle as a single unit with any order type.

### p.150 (actionable)
- [parameter/entry] Off-event short straddle: enter 9:00am the day after release, cover at 10:29am the next Wednesday just before the next release -> +$13,270 per straddle per year (ex-commissions), MDD ~$4,050; a 5%-OTM strangle earns +$10,640 with MDD $3,410; exiting one minute before the API Weekly Statistical Bulletin (Tue 4:30pm ET) gives +$9,750 with MDD $2,950.
- [checklist/entry] Other schedulable events worth trading options around: NOPA crush report (15th of month, 12:00 noon ET; OZS options on ZS soybeans), BLS employment report (every Thursday 8:30am ET; ES options), and earnings announcements for stock options; only one year of data backs these numbers.

### p.151 (actionable)
- [checklist/validation] Refinement levers left as exercises: short the straddle/strangle only when the IV/historical-vol ratio exceeds a threshold, or when theta is low enough that premium decays fast, plus stop-loss/profit-cap overlays; entry/exit dates and times are free parameters to optimize.

### p.152 (actionable)
- [checklist/operations] Contract mechanics (Example 5.3): CL futures expire ~the 22nd of the month before delivery; LO options expire 3 business days ahead; trade only options on the front future with ~2-week tenor (a parameter to optimize), using Nanex tick data time-stamped to 25 ms.
- [process/operations] Quote handling: read CL midprice at 9:00am Thursday to pick the ATM strike, then that strike's call/put BBO; quotes with identical stamps are assumed chronological (take the last), and the most recent quote at/before the decision time is the execution price; holiday-week releases treated like regular weeks (conservative).

### p.153 (actionable)
- [parameter/operations] Execution modeling choices to backtest: enter short at bid (market), ask (limit), or midprice (limit); exit cover with a market order at the ask; for CL options, P&L in dollars = 1,000 x points difference (shortStraddle_LO.m).
- [definition/analysis] Why long options rarely pay: (1) black swans are rare so you mostly pay insurance premium for nothing, (2) theta decay is usually negative — motivating gamma scalping to keep short-vol profits while hedging catastrophe.

### p.154 (actionable)
- [definition/analysis] Gamma scalping structure: run mean reversion on the underlying (short vol) while long a straddle/strangle (long vol) as hedge; after a big move the straddle's delta has shifted (gamma), so adding a short/long underlying position re-neutralizes delta — profit comes from scalping the changing delta; the MR leg earns, the straddle is typically a drag (static portfolio: positive vega, negative theta).
- [principle/risk] Gamma-scalp P&L is path-dependent (depends on how often price oscillates around the mean, not just endpoints) and, unlike a naked mean-reversion position, losses are bounded: underlying losses are offset almost exactly by the option legs.

### p.155 (actionable)
- [setup/entry] Implementation: long straddle/strangle entered 9:00am ET Thursday, everything liquidated 2:30pm ET Friday — window chosen to be announcement-free and weekend-theta-free; the CL price at inception is both the options' strike and the mean-reversion level; scale in 1 contract per 1% deviation up to N contracts at N% deviation (N and level width are parameters).
- [parameter/analysis] With N=1 the straddle version loses (straddle cost > MR profit); the 5%-OTM strangle version earns $6,370/yr with $9,400 MDD — the 5% OTM wings cap max CL loss at 4% (~$4,000 at $100 oil) and strangle loss at the premium; level-spacing alternatives: historical vol (Bollinger-style) or option-delta strikes (levels at deltas ±0.25 to ±0.45).

### p.156 (actionable)
- [rule/validation] Optional entry filter: require IV/HV ratio below a threshold before gamma-scalping (mirror image of the short-straddle IV/HV filter); futures + options trade throughout the evening in ET, an advantage over stocks for scalping.

### p.157 (actionable)
- [process/operations] Code skeleton: track long/short futures positions per level (enter long when return < -entryThreshold%, exit when it reverts to >= -exitThreshold%; shorts mirrored), fill missing data, sum the two books, force flat at the end; entries at midquote, exits at bid (sell) / ask (cover).

### p.158 (actionable)
- [definition/entry] Dispersion trading = correlation trading: buy component-stock option straddles/strangles and short index-option straddles (index options are overpriced by portfolio-manager hedging demand and structured-product supply) — effectively shorting implied correlation, expecting convergence to lower realized correlation (one-way: never long index options).
- [principle/risk] In crises all stocks crash together (tail dependence), implied correlation spikes, and the short-correlation book loses like a short-VXX book; shorting correlation AFTER extreme events can harvest the post-crisis decay.

### p.159 (actionable)
- [parameter/entry] Example design: vega-neutral weighting (short index straddle sized so its vega equals the total vega of the long stock straddles) and pick the 50 stocks whose straddles have the highest (least negative) theta; assumes midprice fills, ignores commissions.
- [parameter/analysis] Dispersion backtest 2007-2013: CAGR 19% (daily P&L / gross option market value), Calmar 0.4, MDD 51% (annualized profit ~86% of max NAV drawdown); 2008 and Aug 2011 caused surprisingly little drawdown despite rising realized correlations.
- [figure/analysis] Fig 5.8 (p.159): Dispersion trading of SPX — equity curve grinding up through 2007-2013 with shallow crisis dips.

### p.160 (actionable)
- [rule/operations] Rebalance daily at close to keep delta-neutral, vega-neutral, and max-theta; the dominant cost is trading options on rebalance — cheaper to delta-hedge with stocks/SPY (as in gamma scalping) than liquidate non-ATM options, though the max-theta set and index vega weight still need regular updates.
- [checklist/operations] Example 5.5 eligibility: nearest expiry with tenor >= 28 calendar days, smallest |net delta| straddle (cap 0.25), as few as 1 stock straddle if <50 qualify, and no position unless the index straddle also qualifies; yesterday's positions are not carried over; data: survivorship-bias-free CRSP + OptionMetrics IvyDB (includes Greeks).

### p.161 (actionable)
- [process/operations] Memory compression for a portfolio-of-options backtest: per-stock T x M arrays (days x strikes) for the chosen tenor only; index options read one day at a time as 1 x M; eligible straddle locations collapse into T x N arrays (ATMidx, totTheta, totVega) indexed by day and CUSIP.

### p.162 (actionable)
- [checklist/operations] Selection code details: require bid/ask > 0 on entry day AND the next day (ensure exitability), skip duplicate strikes with missing prior-day data, require finite deltas; take the nearest expiration whose time-to-expiry >= minimum.

### p.163 (actionable)
- [process/operations] Put leg located with identical filters (cpflag 'P'); only when exactly one call and one put survive does the straddle candidate proceed to the delta test.

### p.164 (actionable)
- [rule/entry] The straddle chosen is the call+put pair with smallest total |delta| (|call delta + put delta|), accepted only if <= maxNetDelta; store indices (ATMidx) and accumulate per-symbol theta and vega for the day.

### p.165 (actionable)
- [rule/sizing] Position sizing: number of stock straddles = $1 of underlying market value (underlying price / 100 shares per option); index straddle position = -(total stock vega)/(index vega) to zero portfolio vega; positions allowed only when >= 2 stock candidates and index options are tradable at t and t+1.
- [rule/sizing] Alternative weighting: scale each stock to its index weight (e.g., AAPL at 3.8% of SPX in a $500 stock portfolio -> buy straddles on $3.80 of AAPL underlying / 100).

### p.166 (actionable)
- [process/operations] P&L loop: pnl(t) += 100 * pos(t-1) * (mid(t) - mid(t-1)) on the stored strike/expiry, gross market value = sum of 100*|pos * mid|; daily returns = pnl / backshifted market value, cumulative return = cumprod(1+dailyret)-1.

### p.167 (actionable)
- [process/operations] SPX leg needs cross-day matching: find the same strike/expiry/cp_flag in day t's file that was held from t-1 (index option files are per-day); P&L added with smartsum over the call/put pair, then cumsum for cumulative P&L.

### p.168 (actionable)
- [rule/operations] No dividend/split historical adjustment is needed for option P&L: a call's price drops on the ex-date with no compensating payout (a real loss — holders typically sell before ex-date; strategy ignores this), and on splits the option price is unchanged but each contract controls shares x split factor.

### p.169 (actionable)
- [definition/entry] "Cheapest" option = lowest implied volatility among the same underlying's options (not lowest price); time-series mean reversion of a cheap option's price is rare (theta decay dominates), so trade cross-sectional mean reversion: the low-IV option only needs to get relatively more expensive vs peers of the same underlying/tenor.
- [setup/entry] Cross-sectional IV strategy: daily per SPX stock, take nearest expiry with tenor >= 28 calendar days; candidate lists = lowest-IV call and highest-IV put per stock; long the 50 lowest-IV calls, short the 50 highest-IV puts, hold one day; put-call parity (nearly true at low rates even for American options) lets you flip long/short sides.

### p.170 (actionable)
- [exception/analysis] Reported 1.1% daily return (2007-2013, midprice fills, no commissions) is inflated: OTM options carry embedded leverage = delta x underlying price / option price (absolute leverage grows with out-of-moneyness; puts negative), so return-on-market-value is a levered number; OTM options also have wider spreads, making midprice fills unrealistic.
- [figure/analysis] Fig 5.9 (p.170): Leverage of AAPL options — call leverage rises and put leverage falls monotonically with strike; |leverage| grows with out-of-moneyness (computeLeverage.m).

### p.171 (actionable)
- [rule/risk] Risk profile of the cross-sectional IV book: long calls/short puts is not delta-neutral (delta-hedge with short SPY as an exercise) and remains short vega (short high-IV options, long low-IV ones); variant exercises: long-side-only or vega-neutral weighting.
- [principle/analysis] Summary begins: nearly every strategy in the chapter nets out short implied vol or correlation — acting as an insurance company; even Taleb's celebrated 20% crash day equals his YTD return since long vol earns ~nothing otherwise; short-vol strategies can earn 20%+/yr with steep risk-off drawdowns.

### p.172 (actionable)
- [rule/validation] Backtests here are tenuous because options spreads dwarf stock spreads (CL ATM 2-week option > 1.2% wide): midprice-entry (sometimes midprice-exit) assumptions require a sophisticated automated market-making / limit-adjustment program to realize — balancing opportunity cost vs bid-ask cost is "art more than science"; pseudo-option vehicles (VXX/VX) are far easier to backtest and execute.
- [checklist/validation] Exercises 5.1-5.3: reconcile SPX vega sign with the daily IV/realized-vol anticorrelation; refine the event-driven short-straddle rules; prove the CL mean-reversion leg's max loss is $4,000 from a $100 quote.

### p.173 (actionable)
- [checklist/validation] Exercises 5.4-5.9: add SPY delta-hedging to the IV cross-sectional strategy; backtest the long side only; backtest vega-neutral weighting; check the VXX/realized-vol anticorrelation on hourly bars (Quantopian minute data); implement RV(t+1)-VIX(t) with VXX instead of VX; ATM call delta drops by ~Gamma x delta_S for an underlying move delta_S.

### p.174 (skipped: no text layer)

### p.175 (actionable)
- [principle/analysis] Prefer intraday over monthly holding at equal unlevered net returns: more independent bets per day (law of large numbers) -> higher Sharpe -> higher Kelly-optimal leverage -> higher compounded growth; shorter holding also cuts black-swan exposure.

### p.176 (actionable)
- [parameter/microstructure] Capacity math: AAPL's ADV ~ $4B but average Nasdaq top-of-book quote size only 189 shares; ES at-the-touch ~ $30M — orders much bigger than touch size walk the book and destroy the theoretical profit (dark pools partially mitigate).
- [checklist/microstructure] Intraday cost stack to manage: bid-offer spread, slippage, market impact, adverse selection, opportunity cost — requires studying market microstructure (latency reduction, smart routing, fragmentation, order types, dark pools); chapter focuses on US stocks (most complex), with futures and FX commentary.

### p.177 (actionable)
- [definition/microstructure] Three latency types: order submission (send -> arrival at venue), order status (execution/cancel -> notification receipt), market data (tick occurrence -> receipt); latency is never beneficial.
- [parameter/microstructure] Cheap latency fixes: rent a VPS at Equinix NY4 (Secaucus) or DuPont Fabros NJ1 (Piscataway) with cross-connect to IB's POP for < 5 ms order delivery; beating that requires microwave/laser links, large capital, and prime-broker sponsored direct access (colocation at the venue).

### p.178 (actionable)
- [parameter/microstructure] Market-data latency is a separate problem: IB snapshots stocks/futures every 250 ms (options 10 ms, FX 5 ms); sub-10 ms direct feeds (S&P Capital IQ/QuantHouse, SR Labs, Thomson Reuters) cost thousands/month; venue-native feeds (Nasdaq ITCH) are richer but pricier than SIP consolidated data.
- [parameter/operations] Computational latency: compiled C++/C#/Java run ~10x faster than MATLAB/R/Python; Mex files, Numba, or Cython bring scripting within ~2x of C++ (R cannot catch up); special platforms (Deltix, Progress Apama, QuantHouse) sit in between.

### p.179 (actionable)
- [principle/microstructure] Mean-reversion (liquidity-providing) traders pay latency as opportunity cost: order books are time-priority, so a later limit order loses the queue; latency also causes adverse selection — your limit orders get filled exactly when informed aggressors hit you and price moves against you.
- [principle/microstructure] Momentum (liquidity-taking) traders pay latency as slippage: informed market orders race other informed traders for the best quotes; "information" includes any short-term predictive signal (news, fundamentals, quant signals), not just news.

### p.180 (actionable)
- [definition/microstructure] US equity structure: 50+ venues (11 exchanges + dark pools) under Reg NMS; the Order Protection Rule (Rule 611) forces marketable orders to the exchange with the best displayed quote; NBBO = best displayed quotes across exchanges ("protected"); DMA allows direct routing.
- [definition/microstructure] Hide-and-light orders (Hide Not Slide on BATS, Post-No-Preference Blind on ARCA): the exchange displays the order at a worse price until it would be the national best bid, keeping the ORIGINAL timestamp — near-zero-latency reprice with head-of-queue priority.

### p.181 (actionable)
- [table/microstructure] Table 6.1 order-book example: a plain $10.01 limit buy sent to exchange L is rerouted and filled as a taker at N's $10.01 offer, whereas the hide-and-light version hides at L (display $10.00) until N lifts to $10.02, then surfaces at $10.01 as NBB — earning the maker rebate.

### p.182 (actionable)
- [rule/microstructure] Play hide-and-light only when your direct feed shows the NBO lift before the ~0.5-ms-lagged SIP reveals it; exchanges profit from offering exotic order types (keeps flow local, sells data) in a self-reinforcing cycle.
- [exception/microstructure] Retail brokers don't offer hide-and-light (no sponsored access) and may pocket the rebates; only Interactive Brokers and institutional brokers like Lime pass them on — practical only with a prime broker or prop-firm membership.

### p.183 (actionable)
- [definition/microstructure] Intermarket Sweep Order (ISO): a limit order exempt from OPR auto-routing — the sender separately sends ISO(s) to sweep any superior protected quotes; combined with direct-feed foresight, your bid lands at head-of-queue with no repricing, giving even higher priority than hide-and-light.
- [principle/microstructure] Beyond rebates, special order types reduce adverse selection by increasing fill frequency (otherwise you're filled only in trending markets); note some exchanges invert the maker-taker fee (Box 6.1).
- [table/microstructure] Table 6.2: buy 100 @ $10.01 ISOs sent to both L and N — N's offer is removed, the L bid rests at top-of-book, ready to become NBB when the SIP catches up.

### p.184 (actionable)
- [parameter/microstructure] Fee schedules: BATS BYX pays 1.8 mils to add / charges 1.5 mils to take; BZX inverts — charges 2.0 mils to add, pays 3.0 mils to take — deterring rebate-seeking HFT so stat-arb providers keep queue priority without exotic orders (1 mil = 0.1 cent).
- [rule/microstructure] Taking liquidity: plain market orders get routed to a possibly stale NBBO; instead send an ISO priced above the local best offer for immediate execution — ISOs execute faster because no protected-quote check is needed.

### p.185 (actionable)
- [rule/microstructure] Use ISO whenever order size exceeds NBBO size: the ISO walks the local book across multiple levels without reroute latency; send parallel ISOs to several exchanges to sweep liquidity simultaneously (parallel instead of sequential processing), reducing the chance HFT sniffs out and front-runs your order trail.

### p.186 (actionable)
- [process/microstructure] Example 6.1 walk-through: "sell 300 limit $10.00 ISO" to L plus a companion "sell 100 limit $10.00 ISO" to N1 (the NBB); non-top-of-book quotes are NOT protected, so the L ISO may fill 200 shares at $10.00 though $10.01 was available on N1; SEC Rule 300(30)(ii): companion ISOs are required only for protected prices SUPERIOR to the ISO's limit; ISO execution is judged on market state at submission (later NBB changes don't matter).

### p.187 (actionable)
- [rule/microstructure] Add immediate-or-cancel (IOC) to limit ISOs so leftover size doesn't rest on the book (IOC is the standard anti-adverse-selection tool); ISO-generated order flow carries more information because only professionals use ISOs.
- [definition/risk] Mini flash crash definition: >= 10 consecutive downticks within 1.5 s and price change beyond -0.8% (symmetric for up-crashes); 71.49% of mini flash crashes are caused by ISOs walking the book (Golub, Keane, Poon 2012).

### p.188 (actionable)
- [definition/microstructure] Dark pools (40+ in the US; e.g., Goldman Sigma X, ITG POSIT, formerly IEX) display no quotes, usually execute at the NBBO midprice (side+size only, optional price protection), allocate fills pro-rata rather than time priority, and report trades to FINRA's ADF.
- [principle/microstructure] Informed traders like dark pools: save half the NBBO spread vs market orders, avoid walking the book, and — critically — generate no order-flow information for others to front-run.
- [rule/risk] Dark-pool dangers: NBBO-mid front-running (latency arbitrage on the slow SIP feed) and midprice manipulation via spoofing (small exchange orders shift the mid before a large dark print).

### p.189 (actionable)
- [exception/microstructure] IEX counters mid-front-running with a 350-microsecond delay so matching uses the refreshed NBBO; some pools leak resting-order info to affiliates (Pipeline, ITG) or HFT partners (Barclays) or allow subpenny price improvement (UBS) — "dark only to the public, brightly lit for insiders."

### p.190 (actionable)
- [definition/microstructure] Adverse selection = prices fall after you buy and rise after you sell, because aggressors are informed (short-term predictive models); uninformed traders are rebate-earning market makers ("buy because cheap, whatever the reason") and liquidity-driven sellers like mutual funds facing redemptions.
- [checklist/microstructure] Routing policy: prefer clean pools (formerly IEX), rank candidate pools by measured adverse selection and route to the least toxic first (Saraiya & Mittal), add IOC so unfilled size cancels; for modest sizes, any dark pool usually beats a broker-routed market order.

### p.191 (actionable)
- [parameter/risk] Adverse selection measurement: difference between P&L of unfilled orders and P&L of filled orders over 1 s - 30 min horizons; market orders from highly informed traders generate "toxic" flow (Easley, Lopez de Prado, O'Hara 2012).
- [rule/microstructure] Only resting (passive, liquidity-providing) orders can be adversely selected; limit-IOC on lit markets and market-IOC in dark pools take liquidity and are immune; if you must provide liquidity, secure head-of-queue priority (latency + hide-and-light/ISO) so rebates offset toxic-flow losses.

### p.192 (actionable)
- [definition/microstructure] Spot FX is OTC: no consolidated order book, no routing, no Reg NMS; anyone can run a venue; liquidity comes from bank/hedge-fund LPs with arbitrary markups, yet spreads are often tighter than exchange-traded currency futures.
- [definition/microstructure] Last look: LPs may decline to honor displayed quotes within a check window — they watch whether their quotes across venues are hit simultaneously (large unbalanced position risk) and whether the BBO moved (informed counterparty), and reject accordingly.
- [analysis/validation] Chan's HotspotFX cautionary tale: an order-flow FX strategy profitable in backtest AND live walk-forward (UAT) was devastated in production — filled orders lost money, last-look-rejected orders would have won; turning last look off widened spreads enough to stay unprofitable.

### p.193 (actionable)
- [exception/microstructure] Last look induces adverse selection on market/marketable-IOC orders only — resting limit orders are untouched — the mirror image of equities/futures where adverse selection hits passive orders; hence last look harms FX momentum strategies specifically, not FX mean-reversion/market-making.
- [checklist/operations] Mitigations: LMAX has no last look; HotspotFX/FXall face pressure to shorten the window and impose minimum acceptance rates on LPs; FX momentum backtests remain inherently uncertain because fill outcomes can't be known ex ante.

### p.194 (actionable)
- [checklist/validation] Backtesting market-order intraday strategies needs NBBO/BBO sampled at strategy frequency (liquidity varies intraday; AAPL's spread swings ~6x during a day); thin NBBO (189-share "sniffer" orders) means real orders walk the book — level 2 is the minimum, and even that can't reproduce routing across 60+ venues.
- [checklist/operations] Backtesting limit-order strategies requires replaying full order-book message streams (Nasdaq ITCH; HotspotFX offers ITCH for FX) to know queue position — but modifiers (hide-and-light, ISO) are absent from feeds; Lime's Strategy Studio and internal HFT simulators provide fill simulation.

### p.195 (actionable)
- [process/operations] Example 6.2 rebuilds an order book from Coinsetter-style messages (fields: ExchangeTime in ns, Side, Level, EventAmount, InformationType in {WORKING_CONFIRMED, CANCELED_CONFIRMED, FILL_CONFIRMED, PARTIAL_FILL_CONFIRMED}) using two binary search trees (bid book, ask book); bid/ask arrays are indexed by event, not time — true tick data.

### p.196 (actionable)
- [process/operations] Add-event logic: better price resets the best (insert); equal price aggregates size (delete + insert); inferior price just inserts and copies the best forward; the opposite side is untouched.

### p.197 (actionable)
- [process/operations] Cancel/fill logic: if the event is at the best price, decrement or pop and pull the tree's next maximum as the new best; sizes exceeding resting size are treated as data errors; mirror for asks (buildOrderBook.m).

### p.198 (actionable)
- [checklist/operations] Bar vs tick backtesting: bars have a price every bar; tick files have irregular, sometimes duplicated timestamps and need algorithms built for irregular spacing; vendor QC: CQG stamps at 1 minute and misses ES trade ticks; Algoseek 1 ms misses auction prints and some CL front-month days.
- [checklist/validation] Box 6.2: even open/close-only interday strategies are mis-backtested on consolidated daily data — the noise dangerously inflates mean-reverting backtests.

### p.199 (actionable)
- [rule/validation] Consolidated opens/closes are random SIP prints (possibly 100 shares at any of 60+ venues), not the primary-exchange auction prices where MOO/LOO/MOC/LOC orders execute; AAPL 2010-04-27: primary-exchange close $262.26 vs consolidated $262.04 — 8 bps of day-to-day random noise that a "buy when consolidated < primary close" mean-reversion backtest converts into fictitious alpha.

### p.200 (actionable)
- [checklist/operations] Getting auction-true prices: Bloomberg (expensive) or TAQ with the "Cross" flag filtered to the primary exchange (Algoseek via QuantGo — but verify completeness, e.g., all AAPL Nasdaq close trades missing on 2014-10-28); Nanex: top 10 book levels, 25 ms tape format (chronological, hard to parse); Tickdata.com: BBO-only; Kibot: no quote sizes or aggressor tags for futures.

### p.201 (actionable)
- [definition/microstructure] Implied quotes: a resting calendar-spread limit order implies-out quotes on both outrights (H2M2 bid = H2 bid - M2 ask = 0.22, etc.; a spread limit at 0.23 bumps implied sizes); spread orders get filled by a market order on either single leg with queue priority — futures backtests need vendors that include implied-out quotes (Aikin; CME docs).

### p.202 (actionable)
- [definition/microstructure] Order flow = signed transaction volume (+s for buy-aggressor fills, -s for sell), aggregated per period; it positively correlates with future price change because aggressors pay the spread only on superior information.
- [checklist/operations] Getting true flow: ITCH feeds let you distinguish executions from cancellations of limit orders (inferring aggressor side); CME MDP aggressor tag (Tag 5797: 1=buy, 2=sell); some bitcoin exchanges provide tags too.

### p.203 (actionable)
- [definition/microstructure] Flow estimators from price/volume only: tick rule (uptick=buy, carry sign on zero ticks), quote rule (above mid=buy, zero at mid), Lee-Ready (quote rule off-mid, tick rule at mid), and bulk volume classification on bars; hidden/dark executions (>1/3 of US volume) make estimates inaccurate; CME icebergs must display part of total size.

### p.204 (actionable)
- [parameter/microstructure] BVC on volume bars: buy flow = V*Z(dP/sigma_dP), sell flow = -V*(1-Z(dP/sigma_dP)), net = V*(2*Z(dP/sigma_dP)-1), Z = standard-normal CDF; use fixed-volume bars (same volume per bar) because their log returns are closer to Gaussian, which the formula assumes.
- [figure/analysis] Fig 6.1 (p.204): Z, the CDF of a Gaussian with zero mean and unit variance — the sigmoid that buckets each bar's price change into buy/sell volume fractions.

### p.205 (actionable)
- [setup/entry] Order-flow strategy skeleton: compute trailing 1-minute order flow (exactly from trade ticks via aggressor tags, or from a fixed number of past volume bars via BVC); send buy/sell market orders when flow exceeds +/- entry threshold; exit when flow reaches zero or flips sign; thresholds and the 1-min lookback are in-sample-optimizable, OOS-testable.

### p.206 (actionable)
- [process/operations] Example 6.3 setup: ES front contract (Oct 1, 2012; $50/point, 0.25 tick = $12.50; ~23h trading), Algoseek 1 ms BBO+trades aligned row-by-row (Table 6.5); ordflow = +quantity on trade events with 'B' aggressor, -quantity with 'S'; trailing flow via cumsum difference over a 60 s lookback.

### p.207 (actionable)
- [parameter/analysis] Aggressor-tag result: entryThreshold 66 (about the 95th percentile of 1-min flow) -> +$300/day ($4/trade) with spread-crossing market fills; positions flipped on signal, P&L marked at bid/ask.

### p.208 (actionable)
- [parameter/operations] The $762.50/day midprice variant is unrealistic; exchange+clearing fee >= $0.095/contract for HFT volumes (typical $0.16; IB charges $2.47); known defect — order flow must be re-evaluated every 1 ms as trades roll out of the window, not only on new ticks; BVC data: 500-contract volume bars built from 25 ms Nanex ticks, aligned chronologically with BBO (Table 6.6).

### p.209 (actionable)
- [parameter/entry] BVC version: 100-volume-bar lookback for sigma_dP (itself optimizable); buy when buyVol > 0.95, exit the long when buyVol < 0.5; symmetric thresholds for shorts (sell when 1-buyVol > 0.95).

### p.210 (actionable)
- [analysis/validation] BVC results: -$3,975/day (-$5.8/trade) crossing the spread, only +$400/day even at (unrealistic) midprice — clearly inferior to aggressor-tag flow, consistent with research questioning BVC accuracy (Andersen 2013).

### p.211 (actionable)
- [analysis/entry] Diagnosis: the premise is sound (profitable-at-midprice shows midprice follows past order flow), but trend-following execution must cross the spread, and both versions react too slowly (decisions only on ticks/bar completions — should re-evaluate every 1 ms).
- [rule/entry] Improvement: the sensitivity of price change to order flow (regression coefficient) is state-dependent — thinner book means bigger impact, and HFTs probe it with small exploratory orders (Clark-Joseph); estimate it continuously via rolling regression or Kalman filter and trade only when flow x sensitivity is large.

### p.212 (actionable)
- [definition/microstructure] Order book imbalance rho = (V_B - V_S)/(V_B + V_S) (total bid minus offer size normalized); BBO sizes alone suffice; ORCL evidence (Cartea, Jaimungal, Penalva): correlation with future price change persists up to 200 s and reaches ~0.5 over 1 s — adapt a linear predictor continuously.
- [rule/microstructure] Second-order effect: buy imbalance ATTRACTS buy market orders (self-fulfilling), so market makers should lift quote prices when rho is large and positive.

### p.213 (actionable)
- [principle/analysis] Chapter synthesis: intraday alpha is ethereal — microstructure edges die quickly with regulatory change, HFT growth, and new venues/technologies, unlike multi-year interday factor premia; but the shorter drawdown cycle makes validation/rejection faster; transaction-cost engineering (latency, order types, dark pools, adverse-selection avoidance) IS the alpha.

### p.214 (actionable)
- [checklist/microstructure] Exercises 6.4-6.5: fix the lookback-update defect (update aggregate flow the instant a trade exits the 1-min window; refresh volume bars every 25 ms); then self-test the chapter glossary (adverse selection, aggressor, at-the-touch, BBO, DMA, hide-and-light, ... NBBO).

### p.215 (actionable)
- [checklist/microstructure] Glossary concludes (NBO, Order Protection Rule, primary exchange, pro-rata priority, protected quotes, Reg NMS, SIP, TAQ, toxic flow, walk the book) — a self-audit vocabulary for microstructure work.
- [parameter/analysis] Endnote facts: Kelly-optimal leverage yields compounded growth S^2/2 (rf=0); IB's Sweep-to-Fill order is an ISO and IB routes all orders as ISO by default; dark pools report via FINRA ADF; IEX became an exchange June 17, 2016 (displayed quotes); time-priority exceptions: dark pools and CME's Eurodollar book (pro-rata); HotspotFX live ITCH executions may lag ~1 s; nanosecond stamps now exist; marketable limit orders count as market orders.

### p.216 (skipped: endnotes/references)

### p.217 (actionable)
- [principle/analysis] Bitcoin (and FX) are the quant's ideal playground: fundamentals cannot predict short-horizon moves (macro events are contemporaneous, only explanatory), so price/volume-based "technical" prediction, order flow, and cross-exchange arbitrage are the toolset; bitcoin also spotlights techniques from Chapters 3-4 without methodological baggage.

### p.218 (actionable)
- [definition/operations] Quote convention B.Q (base currency first, alphabetical mnemonic), here always BTC.Q; BTC.CNY is the second-most-traded pair after BTC.USD (but impractical offshore — no BTC.CNH venue); 40+ exchanges, top five by volume: BTC China, BitStamp, Bitfinex, itBit, btc-e; bitcoin trades 24/7.
- [table/risk] Table 7.1 risk comparison: BTC.USD annualized vol 67%, best day +20% (2014-03-03), worst -24% (2015-01-14), MDD -79%, kurtosis 7 — riskier on every axis than MXN.USD (16% vol), SPY (20%), HYG (13%).

### p.219 (actionable)
- [parameter/analysis] Time-series scan of 1-min BTC.USD midprices (Jan 20 - Sep 3, 2014): AR(p) selects p=16 with phi_1 = 0.685 (SE 0.0001) — strongly mean-reverting; ADF statistic -3 vs -2.9 critical value (95%) confirms stationarity; an AR(16) one-step-ahead strategy shows test-set CAGR ~40,000 — a fantasy number (assumes instant fills at midprice) that still proves real predictive power.
- [parameter/risk] Credit risk is first-order in bitcoin: 45% of bitcoin exchanges have failed via thefts/hacks, taking depositors' coins with them.

### p.220 (actionable)
- [parameter/analysis] ARMA(3,7) one-step predictor on the same test set: CAGR 3.9 — far below AR(16) (both unrealistic), showing the pure autoregressive model dominates for this series.
- [figure/analysis] Fig 7.1 (p.220): AR(16) trading strategy applied to BTC.USD — equity curve ramping toward ~1000 on the test set.

### p.221 (actionable)
- [setup/entry] Bollinger mean reversion on BTC.USD: buy when midprice <= MA - k*movingStd, short when >= MA + k*MSTD, liquidate when price mean-reverts to the moving average; moving average and std computed on PRICES, not returns.
- [figure/analysis] Fig 7.2 (p.221): ARMA(3,7) trading strategy applied to BTC.USD — choppier equity topping near 3.
- [figure/analysis] Fig 7.3 (p.221): Bollinger band trading strategy schematic — upper/lower bands MA +/- k*MSTD around the moving average with buy/short/liquidate zones.

### p.222 (actionable)
- [parameter/entry] Un-optimized defaults (60 one-minute-bar lookback = 1 h; entryZscore 2) already yield CAGR 42% on the same test set — lookback and z-score still need proper optimization.
- [figure/analysis] Fig 7.4 (p.222): Bollinger band strategy on BTC.USD equity curve — rising to ~0.5 with a sharp late dip.

### p.223 (actionable)
- [setup/entry] ML on BTC.USD 1-min midprices (mid avoids bid-ask-bounce artifacts): regression-tree bagging (TreeBagger) on 1/5/10/30/60-min returns gives implausibly huge OOS returns (needs a bid-ask-quote backtest); SVM gives NEGATIVE returns on train and test; a feedforward NN with one hidden layer and one neuron, trained 100 times with different initial guesses and predictions averaged, matches the tree's inflated OOS numbers.

### p.224 (actionable)
- [setup/entry] Bitcoin order-flow strategy: BitStamp (and BTC China) feeds carry aggressor tags at microsecond stamps; when trailing 1-min flow > threshold, buy a unit of BTC.USD; < -threshold, sell; exit when flow hits zero or flips sign; simplified backtest decides only on trade ticks and assumes fills at the triggering trade price.
- [parameter/analysis] December 2014 result: $0.097 gross per one-sided trade, 336 trades, $32.54 per coin, ~100% annualized; with ~$0.12 bid-ask spread ($0.06/trade cost) net profitability is plausible but commission-dependent — order flow is a genuine short-horizon predictor for bitcoin.

### p.225 (actionable)
- [process/operations] Implementation: ordflow = +tradeSize on buy-aggressor ticks, -tradeSize on sell; cumOrdflow = smartcumsum; per trade tick, find ticks within the lookback (dn <= dn(t) - lookback/86400) and difference cumulative sums; known simplification — flow is not updated during tickless gaps (a TAQ + fast-forward backtest is the exercise).

### p.226 (actionable)
- [parameter/entry] Signal rule: entryThreshold = 90, exitThreshold = 0; long when 1-min flow > 90, short when < -90, flatten a long when flow <= 0 and a short when >= 0; P&L and trade counts recorded against the triggering trade price (orderFlow2.m).

### p.227 (actionable)
- [definition/entry] Cross-exchange arbitrage needs a crossed market (best bid on venue A > best ask on venue B); Reg NMS Rule 610 (2005) forbids exchanges displaying crossed quotes, killing the trade within US stocks; cross-border listings (IBM on NYSE and LSE) can cross after FX conversion but the GBP.USD exposure must be hedged, adding costs.

### p.228 (actionable)
- [analysis/risk] Bitcoin arb example (Feb 2, 2015, 7pm EST): Bitfinex bid 239.19 vs btc-e ask 233.546 -> $5.64 gross per coin; minus ~20 bps commission (~$1) and ~1% coin-withdrawal/transfer fee (~$2) leaves ~$2.6 net — but btc-e's persistently cheaper quotes price its inferior credit quality, and that risk can't be sized against $2.6/coin.
- [principle/analysis] Chapter takeaway: bitcoin's immaturity leaves real inefficiencies, but realized profit depends on execution software sophistication, API efficiency, commissions/fees, and exchange creditworthiness; order flow and cross-border arb mechanics generalize to mature markets.

### p.229 (skipped: endnotes/references)

### p.230 (skipped: no text layer)

### p.231 (actionable)
- [principle/psychology] Before (and after years of) algorithmic trading, ask why — sunk cost is not a rational justification; most traders are unprofitable and elite quant/ML talent earns $1M+ elsewhere, so money alone cannot justify the bankruptcy risk.

### p.232 (actionable)
- [principle/psychology] The real motivations: intellectual challenge at the math/CS/economics intersection with permissionless, bureaucracy-free lifelong research; plus health — bad bosses harm health and longevity, boss-time is the top source of unhappiness (Kahneman), and home trading eliminates the commute, permits movement, pets, and music.

### p.233 (actionable)
- [principle/psychology] Institutional "steady" jobs aren't: P&L roles last only while cumulative profit sits at its high-water mark (banks cut prop trading post-Dodd-Frank); an independent shop diversifies career risk across trading + teaching + consulting + writing — Taleb's antifragile trade (more Gaussian income swings, fewer tail risks) — and the diversification stabilizes emotions in drawdowns; teaching and trading are synergistic.

### p.234 (actionable)
- [principle/psychology] Trading as a service: liquidity provision behind retail FX counters and long-horizon investors is real social value even if trading is zero-sum; a trading business pays wages and mentors STEM interns; a competent, ethical manager displaces incompetent/unethical competitors and serves pensions/endowments, not just the wealthy.

### p.235 (actionable)
- [rule/analysis] "Do these strategies still work?": some do, some don't — strategies have finite shelf lives (macro/market-structure change and competition), and backtest-only strategies may not work out-of-sample at all; starting a backtest-only strategy or stopping a drawdown one blends statistics (prefer higher Sharpe) with economics (postpone short-vol until markets calm) — the one place discretion meets algorithmic trading.
- [rule/risk] The key defense is diversification: keep at least ~10 independent strategies trading live with continuous births and deaths, allocating capital across them with the Chapter 2 methods.

### p.236 (actionable)
- [analysis/entry] GLD-GDX pair cautionary example: the fixed-threshold spread strategy (trainset to May 1, 2013) loses out-of-sample because the GLD-2.21*GDX spread trended up 2011-2013 before stabilizing — a regime break; 2013 would have been the right restart point; the analogous GLD-USO Bollinger pair (rolling 20-day mean/std) kept earning.
- [figure/analysis] Fig 8.1 (p.236): Spread of GLD and GDX, out-of-sample — the spread climbs from ~10 to ~80 then flattens, explaining the old strategy's failure and the 2013 restart opportunity.

### p.237 (actionable)
- [rule/risk] Survival mechanism: CPPI-style deleveraging — continuously cut a losing strategy's leverage toward zero while keeping winners' leverage constant, plus a pipeline of newly created strategies, keeps the portfolio net positive through strategy deaths ("traders find their ultimate edge in perpetual creativity").

### p.238 (actionable)
- [checklist/operations] Frontier trends to track: alternative data (satellite/drone imagery of oil tankers, retail parking lots, infrared factory heat maps, even voice-stress analysis of executives on conference calls) that demand ML at scale; stay current via Twitter consolidators (@quantocracy, @quantivity, @carlcarrie) and quant blogs (jonathankinlay, tr8dr, eranraviv, godotfinance, quanstart, quantnews, factorwave, epchan) plus trader forums/podcasts (BetterSystemTrader, Futures.io, ChatWithTraders, TradersLog, MTA, Quantlabs).

### p.239 (actionable)
- [process/money] Raising OPM as an independent: capital-introduction competitions and events (BattleFin, BattleoftheQuants, Fundseeders, Quantiacs, Quantmasscapital, Quantopian — backed by $250M from Steve Cohen) and CTA/CPO track-record aggregators (iasg, managedfuturesinvesting, rcmalternatives); expect to share fees with intermediaries.
- [process/money] Chan's organic path: blog -> book deals -> consulting -> partners and capital; most investors never met him — published work builds trust better than one-hour pitch meetings, which favor charisma over substance.

### p.240 (actionable)
- [rule/money] Face-to-face matters for research serendipity, not sales: in-person brainstorming (workshops, conferences, Slack for a remote team) surfaces unknown unknowns; managed (separate) accounts are the low-friction vehicle — the client keeps custody, the manager gets trading authority only.
- [rule/money] Managed-account regulatory ease: below certain account counts (and other criteria) you may avoid SEC Investment Advisor / NFA-CFTC CTA registration, and even registered there is no required audit or third-party administrator; brokers allocate one master order across accounts pro-rata to NAV and automate fee collection (IB, for RIAs/CTAs).
- [rule/sizing] Clients may request above-Kelly leverage in managed accounts — refuse: constant-rebalance compounding peaks at Kelly-optimal leverage, so higher leverage lowers long-term growth; retune each account's order size continuously to equity x desired leverage.

### p.241 (actionable)
- [rule/money] Managed-account drawbacks: full trade-timing transparency leaks strategy secrets; futures contracts can't be allocated cleanly across small accounts (random zero or oversized allocations); small strategies get zero allocation, so true diversification is impossible — the structure suits investors who diversify across managers themselves, while funds/pools centralize capital allocation across the strategy lifecycle.
- [rule/risk] Principal-agent problem: separate-account managers have no skin in the game (all upside, no downside), encouraging excess risk — prefer funds/pools where the manager co-invests and shares losses proportionally.
- [principle/psychology] Conclusion: like Hans Bethe researching into his late eighties, algorithmic trading offers a lifetime of intellectual challenge and financial reward — the book is only a snapshot in an endless cycle of strategy creation and destruction.

### p.242 (skipped: endnotes/references)

### p.243-249 (skipped: bibliography/references)

### p.250 (skipped: no text layer)

### p.251 (skipped: about-the-author bio)

### p.252 (skipped: no text layer)

### p.253-266 (skipped: index)

### p.267 (skipped: publisher EULA)

## Recall audit
Closed-book summaries written FROM MEMORY with recalled cites, then diffed against the digest:
1. GARCH(1,2) picked by BIC predicts next-day |SPY return| sign with 69% test accuracy (72% train); realized-vol changes anticorrelate with VXX changes (same direction ~35% of days), so the tradeable RV(t+1)-RV(t) strategy SHORTS VXX when vol is predicted up: CAGR 81%, Calmar 1.9. Cited pp. 143-146. VERIFIED.
2. Shorting the front VX future (rolled 7 days pre-expiry) at Kelly leverage -0.88 beats 2.15x long SPY: CAGR 17.8% vs 7.2%, Calmar 0.19 vs 0.084; adding ES at 0.3906:1 on backwardation/contango roll returns lifts Calmar to 0.55; a Kalman-filtered XIV-SPY hedge ratio lifts it to 0.97. Cited pp. 137-141. VERIFIED.
3. VX settles 16:15 ET vs ES 16:00 ET (CME moved equity-index settlement to 16:00 on Nov 18, 2012), so the VX roll-return signal must be lagged one day. Cited pp. 139-140. VERIFIED.
4. Scheduled-release straddle trades lose money long AND short because of wide options spreads (CL ATM 2-week up to 1.2%); the profitable variants short volatility BETWEEN releases: straddle +$13,270/yr (MDD $4,050), 5%-OTM strangle +$10,640 (MDD $3,410), API-exit variant +$9,750 (MDD $2,950). Cited pp. 149-151. VERIFIED.
5. Gamma scalping = mean reversion on the underlying (short vol) plus a long straddle/strangle hedge (long vol); profit is path-dependent and comes from the MR leg; on CL, Thursday 9am-Friday 2:30pm window, the 5%-OTM strangle version earns $6,370/yr (MDD $9,400) with max CL loss capped ~4% (~$4,000). Cited pp. 153-155. VERIFIED.
6. Dispersion: long the 50 highest-theta component straddles (tenor >= 28 days, |delta| <= 0.25) against a vega-neutral short index straddle: CAGR 19%, Calmar 0.4, MDD 51% (2007-2013); index options are overpriced by hedging demand; tail dependence makes it a short-correlation trade with short-VXX-like risk. Cited pp. 158-160. VERIFIED.
7. Cross-sectional IV MR: long the 50 lowest-IV calls, short the 50 highest-IV puts, 1-day hold -> reported 1.1% daily return is inflated by OTM embedded leverage (delta x underlying / option price) and midprice-fill optimism; the book stays short vega even after delta-hedging. Cited pp. 169-171. VERIFIED.
8. Microstructure: hide-and-light and ISO orders exploit the ~0.5 ms SIP lag for queue priority; ISOs cause 71.49% of mini flash crashes (>= 10 downticks in 1.5 s, -0.8%); dark pools fill at NBBO mid pro-rata and generate no order flow; IEX added a 350-microsecond delay; IOC modifiers immunize against adverse selection. Cited pp. 180-190. VERIFIED.
9. FX last look harms momentum strategies (market/marketable-IOC orders) but not resting limit orders — the mirror of equities where adverse selection hits passive orders; measurable as P&L(unfilled) - P&L(filled) over 1 s-30 min. Cited pp. 190-193. VERIFIED.
10. Order flow (signed volume) predicts midprice: aggressor-tag ES strategy +$300/day crossing the spread (BVC version -$3,975/day); book imbalance rho = (V_B-V_S)/(V_B+V_S) correlates with price up to 200 s; bitcoin's 1-min prices are strongly mean-reverting (AR(16), phi_1=0.685, ADF -3 vs -2.9) but the AR(16) CAGR ~40,000 is a midprice-fill fantasy; BitStamp order-flow strategy grossed $0.097/trade. Cited pp. 202-212, 219-226. VERIFIED.

Diff fixes applied during the audit: (a) summary 1 initially recalled the realized-vol/VXX same-direction rate as ~43% — the digest gives 35% for all days, with 43% only on down-index days (p.145); corrected. (b) summary 8 initially recalled IEX's delay as 300 microseconds — digest says 350 microseconds (p.189); corrected. All other numbers, dates, and cites matched the digest on first diff.
drift=0 after 2 corrections over 10 summaries.

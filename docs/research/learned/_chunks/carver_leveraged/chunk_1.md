# chunk_1 epub lines 1-1490 (§Preface..§Chapter Four start)

## Coverage
- actionable: 6 section blocks (§Preface 238-377; §Introduction 378-538; §Chapter One 539-548; §Introduction to leveraged trading 549-1153; §Chapter Two 1154-1313; §Introduction to Trading Systems 1314-1490). NOTE: prescribed header says "Chapter Four start", but lines 1314-1490 actually contain the start of Chapter Three "Introduction to Trading Systems"; the "Part Two: Starting to Trade" divider falls at 1484 and Chapter Four "Concepts" begins after line 1490 (covered by chunk 2).
- skipped: 1 block (lines 1-237: cover art, "About this eBook" notice, table of contents, publisher review blurbs, author bio — front matter/TOC)

## Distilled notes

### §Preface (actionable)
- [definition/analysis] Leverage = using borrowed capital for an investment, expecting profits to exceed the interest payable; retail access to it is recent and dangerous.
- [principle/risk] Leverage magnifies losses and scales costs: doubling leverage doubles trading costs; unlucky traders die fast (blow-up), the rest die slowly as costs drain the account.
- [principle/sizing] Choosing how much leverage to use is the single most important decision any trader makes; it must be calculated, not felt.
- [principle/psychology] Beginners should trade with a system: a simple, well-designed system loses less often than an inexperienced discretionary trader because it fixes leverage, frequency and expectations.
- [rule/validation] Badly designed systems lean on stop losses (unnecessary in a proper system) and chase perfect rules; controlling risk, costs and cross-market diversification matters far more than single-market prediction.
- [definition/operations] Semi-Automatic Trading = discretionary human forecasts layered on a system that still controls position size and risk.
- [parameter/money] Starter System needs £1,100 / $1,500 minimum vs £100k+ for the systems in Systematic Trading.
- [process/operations] Book roadmap: Part 1 products+setup; Part 2 Starter System; Part 3 diversify markets/rules; Part 4 advanced tweaks and Semi-Automatic; appendices cover costs and calculations; spreadsheets at systematicmoney.org/leveraged-trading.
- [exception/operations] Options and binary options are excluded: beginners should avoid options and absolutely avoid binary options (expensive, dangerous).
- [analysis/operations] LT vs ST: ST = advanced, self-back-tested, large-capital, pure systems; LT = novice-friendly, pre-tested Starter System, specific leveraged products, small capital, later intuition.

### §Introduction (actionable)
- [analysis/risk] Most traders lose: France 89% of FX/CFD customers lose, Poland ~80%, Taiwan only 13% profitable in a year (2% consistently), US ~25%, UK brokers warn ~81% of retail accounts lose.
- [rule/psychology] Avoid the three amateur errors professionals don't make: overconfidence (overrating prediction skill), over-betting (too much risk), overtrading (too many trades).
- [analysis/psychology] Set realistic expectations: even elite hedge funds average ~15%/year over long horizons; gurus selling 50-200%+ returns are monetizing your overconfidence.
- [analysis/risk] Losses compound asymmetrically: −20% needs +25% to break even, −90% needs +900% — the arithmetic reason over-betting destroys accounts.
- [analysis/money] Broker economics expose overtrading: one UK provider earned $1,379 average revenue per customer against $500 average deposits — every trade transfers money from you to them.
- [rule/money] Limit trading to the absolute minimum; never assume profits will cover costs inflated by overtrading.
- [analysis/risk] Leverage magnifies all three errors including costs: 50x leverage on a $1,000 gold trade turns a 1% cost drag into 50% of the account burned in fees.
- [principle/psychology] Trade pessimistically: assume no special skill and possible bad luck; size small, trade rarely, bank unexpected gains coolly without regret over missed upside.
- [quote/psychology] "Where are the customers' yachts?" — brokers/gurus profit from churn and kickbacks, not from your trading success.

### §Chapter One (actionable)
- [definition/analysis] Five leveraged product families covered: FX, margin trading of stocks, CFDs, spread bets, futures; product choice drives safety, costs and capital requirements.

### §Introduction to leveraged trading (actionable)
- [definition/analysis] Leverage (gearing) = borrowed money used to bet on an asset price; going long = betting on rises; the trader's cash deposit in a leveraged trade is margin.
- [definition/analysis] Carry = income from owning an asset (rent, dividends, coupons) minus funding cost; $20k rent vs $16k mortgage interest = +$4k positive carry; reverse sign = negative carry.
- [definition/sizing] Three interchangeable leverage measures: ratio = borrowed/cash (X:1); factor = total position/cash = ratio+1; margin% = 1/factor. House example: ratio 4:1, factor 5, margin 20%; returns scale by the factor.
- [rule/sizing] Broker, regulator or market rules set maximum leverage; you may always use less than allowed, never more.
- [process/risk] Mark to market: broker revalues the account daily against equity; a shortfall triggers a margin call; refusing it triggers auto-liquidation — the broker dumps your assets fast at whatever price, worsening losses.
- [risk/risk] Fast gap moves can exceed margin before top-up: US traders may owe beyond the account (optionsellers.com, Nov 2018); EU retail (post-July 2018) is protected from negative balances; guaranteed stop losses cost extra fees.
- [definition/entry] Short selling = borrow the asset, sell it, buy back cheaper; shorting a positive-carry asset pays negative carry; long borrow rates exceed short deposit rates by a financing spread (broker revenue).
- [definition/analysis] Classify any leveraged product on three axes: physical vs derivative; dated vs undated; exchange vs OTC.
- [definition/analysis] A derivative pays what a margin-long or short would earn without owning the asset; its returns must mirror the physical or an arbitrage opens; 'cash/spot/physical' = non-derivative terms.
- [definition/analysis] Dated derivatives embed carry in the price ($500k house with $4k carry prices at $496k), so long and short earn/pay identical carry — no financing spread; undated products pay carry over the trade's life.
- [process/operations] Dated positions can close anytime; to keep exposure past expiry you roll: close the current expiry, open the next; every roll costs spread, commission and possibly tax.
- [definition/microstructure] Exchange = formal members-only venue (shares, futures; now electronic); OTC = the broker is your counterparty (spot FX, CFDs, spread bets) and usually hedges your flow elsewhere.
- [definition/entry] Buying stocks on margin: physical, exchange-traded, undated; borrow cash at reference rate (LIBOR) + funding spread; pay commission and/or traded spread; US Regulation T caps ratio at 1:1 (factor 2), portfolio margin allows more.
- [definition/microstructure] Bid = price you sell at, offer = price you buy at; spread = offer − bid (Citigroup $71.25/$71.30 = $0.05/share).
- [analysis/money] Per-trade costs look trivial (~0.5% incl. spread on the Citigroup example vs a 10% profit) but are guaranteed on every trade while profits aren't — know your costs precisely to cap affordable trade count.
- [definition/entry] Shorting stock: borrow shares at a fee (4.8%/yr example) and reimburse any dividends to the lender; same axes as margin buying (physical/exchange/undated); 'margin trading' covers both sides.
- [definition/entry] ETFs: exchange-traded shares tracking indices, bonds, commodities; margin-long or short them to reach assets a margin account can't touch (a boon for US traders); avoid leveraged ETFs — uncontrolled leverage, high fees.
- [definition/entry] Spot FX: leveraged bets on exchange rates quoted in pairs; the first-listed currency appreciates when the rate rises (short GBPUSD = want the rate to fall); brokers offer 30:1+ but sensible leverage is far lower.
- [definition/money] FX funding: pay LIBOR + spread on the borrowed leg, earn LIBOR − spread on the deposited leg (GBP 1.8% paid vs USD 0.2% earned); a pip = 0.0001 and spreads are quoted in pips (2-pip example).
- [definition/entry] CFDs: broker pays you the price difference — derivative, OTC, undated; standard contracts (GBPUSD = £10,000/contract) with a 3.33% margin floor (factor 30, which Carver calls too high — use ~10).
- [analysis/entry] CFD dividend handling: long share CFDs receive ~80-90% of dividends; short CFDs pay 100%; credits/debits post on the ex-dividend date to smooth the price drop.
- [process/operations] Three dividend dates: announcement; ex-dividend (buyers on/after excluded, price drops ~dividend amount); payment date — derivatives settle on the ex-date.
- [definition/entry] Spread bets: derivative bets 'per point' (1 point = 1 pip on GBPUSD, quoted as 13,333); £1/point minimum = £13,333 notional; daily financing charge makes them 'daily funded bets'; UK tax-free, illegal in the US.
- [analysis/money] Tax basics: capital gains tax is the main levy (UK spread bets exempt); income tax rarely applies to individuals; dividends taxed; UK stamp duty 0.5% on share buys, avoidable via CFDs/spread bets/ETFs; wrappers (401k/Roth IRA/ISA/SIPP) shelter trading.
- [exception/money] Spread-bet losses are gambling losses — you cannot offset them against gains like trading losses; the tax-free profits have a catch.
- [definition/entry] Futures: dated, exchange-traded, standardized derivative contracts; expiries monthly (IMM FX), quarterly (S&P 500), 2-monthly (CME gold); holding past expiry costs a roll (spread + commission, maybe CGT).
- [definition/analysis] Futures embed all carry in the price — no explicit financing or dividends: GBPUSD 1-year future = spot × (1 − 1.4% carry) = 1.3522; any other price implies arbitrage; the futures price is NOT a market forecast.
- [definition/sizing] Futures contract sizes are big (GBPUSD CME = £62,500) so minimum capital is high; exchange margin of $1,800/contract (~£1,350) permits factor 46.3 — still use far less.
- [definition/risk] Futures margin vocabulary: initial margin before the trade; maintenance/variation margin = cash demanded after losses (£6,250 deposit vs £1,350/contract → trouble after ~£4,900 losses).
- [definition/entry] Dated CFDs/spread bets: usually priced off an exchange future when one exists, otherwise broker-built quarterly expiries; carry is baked into the price, so no holding costs except roll costs.
- [analysis/money] Dated vs undated cost trade-off: dated products have wider trading spreads but no financing spread — cheaper for infrequent traders; some brokers cheekily charge funding anyway.
- [table/analysis] Table 1 (§Introduction to leveraged trading): maps leveraged products to underlying asset classes (FX, shares, indices, commodities, crypto); availability varies by broker and country legality.
- [definition/analysis] Product ≠ instrument: CFD/future/spread bet/FX are products; the thing traded (FX rate, share, crypto) is the underlying instrument; groups of underlyings are asset classes.
- [figure/analysis] Fig (§Introduction to leveraged trading): house-mortgage figures table (referenced, image not rendered) — two profit sources: carry ($20k rent − $16k interest) plus factor-5 leveraged price gain ($50k on $100k deposit).
- [figure/entry] Fig (§Introduction to leveraged trading): stock margin purchase example (image) — $6,000 Citigroup on $3,000 cash at factor 2; ~5% price move → ~10% profit; $2 commission + $8.10 carry ≈ 0.34% of capital.
- [figure/entry] Fig (§Introduction to leveraged trading): short stock sale example (image) — short $6,000 Citigroup on $3,000 account; 4.8%/yr borrowing fee; dividends reimbursed to lender.
- [figure/entry] Fig (§Introduction to leveraged trading): winning FX trade example (image) — short GBPUSD 1.3332→1.2501, ~6% currency move → ~65.3% profit on factor-10 margin.
- [figure/entry] Fig (§Introduction to leveraged trading): CFD trade examples (images) — undated short GBPUSD CFD: £10,000 contract, £1,000 margin at factor 10, daily funding applied.
- [figure/entry] Fig (§Introduction to leveraged trading): spread bet trade examples (images) — GBPUSD quoted in points (13,333), £1/point stake, £1,333.30 margin at factor 10.

### §Chapter Two (actionable)
- [process/operations] Three choices before trading: (1) software/hardware/data feed, (2) which product, (3) which broker; then decide how much money to start with.
- [rule/operations] Skip fancy gear: Carver runs a large portfolio on a $300 second-hand laptop plus a $500 headless futures box; data costs <0.003% of balance; free website data + a spreadsheet runs every system in the book.
- [analysis/operations] Don't compete on speed: institutions will always beat you to the exchange queue — a race with no second prize, so don't buy fast pipes or monitors.
- [analysis/sizing] Product granularity differs hugely at factor 10 on GBPUSD: FX margin <£100, CFD £1,000, spread bet £1,333, futures £6,250 — futures need large accounts; prudent traders never use maximum allowed leverage.
- [analysis/money] CFDs/spread bets cost more than futures: brokers hedge client flow with futures and mark them up (richest-kid-sells-sweets analogy), quoting wider spreads.
- [analysis/risk] Exchange trading is safer than OTC: clearing houses guarantee settlement and none has failed in 30+ years (HKFE 1987 was rescued); OTC brokers fail often (Lehman, Bear Stearns, MF Global) and even segregated cash can take years to recover.
- [rule/operations] Ask the broker for its written execution policy — silence means avoid; never trade after hours through an OTC broker (they can't hedge, spreads widen, costs jump).
- [checklist/operations] Broker must offer your product, instruments and tax wrapper (ISA/SIPP/IRA/401k); multiple brokers are fine (Carver uses five); splitting capital across brokers cushions a bankruptcy.
- [parameter/money] Minimum account sizes: $2,000 for a US margin account (Carver's futures broker wants $10,000); the US Pattern Day Trader rule requires $25,000 for frequent day traders — irrelevant if you don't day trade.
- [rule/operations] Choose regulated brokers (SEC in US, FCA in UK); shun offshore domiciles with dubious-broker histories (Israel, Cyprus cited); prefer listed firms with transparent accounts; check financial stability yourself (MF Global showed visible warning signs).
- [rule/money] Judge brokers on true all-in cost, not headline deals: "zero commission" usually hides wider trading spreads; pick cheapest only after stability, regulation and product fit.
- [exception/operations] Ignore broker marketing: flashy apps, generous maximum leverage, and free trading 'insight' (which costs you in fees); API automation only matters later.
- [parameter/money] Starter System capital floor: $1,500/£1,100 (or broker minimum if higher) — money you can afford to lose entirely; never borrowed, never a house deposit.

### §Introduction to Trading Systems (actionable)
- [quote/psychology] AHL anecdote: a Very Senior Person demanded dumping bond futures on a ministry tip; "we cannot override the strategy which the computer is running" — systematic means no exceptions.
- [definition/analysis] Systematic trading = following all rules, always; not selectively, not when convenient; overrides come only later, with proven experience, and never for sizing.
- [process/analysis] A trading system has two jobs: (1) when to open a position and which side; (2) position size and holding period — everyone should systematize (2), almost everyone (1).
- [rule/psychology] Core human bias: selling winners quickly while nursing losers is irrational (the market ignores your entry price) but psychologically comfortable — a system must reverse it.
- [principle/psychology] Systems beat humans five ways: no behavioural biases; exploit others' biases (Starter System = trend-following/momentum against the disposition effect); repeatable in any mood; back-testable (expected drawdowns, trade frequency); automatable and diversifiable across instruments — diversification is finance's holy grail.
- [rule/entry] Direction may be 'art' for a few gifted, experienced traders; position size and trading frequency are science — always follow set rules there.
- [checklist/validation] Good system = three traits: no excessive risks; doesn't trade too often; doesn't assume the past repeats exactly.
- [analysis/risk] Ramping leverage past sensible levels turns a winning strategy into a sure loser (chapter five); right-sized leverage trades a tiny chance of a huge payoff for survival.
- [analysis/money] Trading faster means paying certain spread/commission on every extra trade against uncertain extra profit — good systems trade slowly and cheaply.
- [analysis/validation] Over-fitting: complex rules with dozens of parameters look fantastic on history then disappoint live; it's the systematic cousin of trader overconfidence — prefer simpler systems.
- [checklist/validation] Novice-specific system requirements: simple enough to actually follow; runs on free website data + spreadsheet; cheap enough for small capital (Starter System trades on $1,500/£1,100).
- [analysis/validation] Avoid bought systems, EAs and robots: advertised track records are over-fitted or fabricated back-tests because honest sellers can't compete with fakers on headline returns.
- [analysis/validation] Copy trading flaws: real records but leaderboard scoring rewards maximum risk, ignores differing track-record lengths, and traders run multiple accounts so you only see the lucky one.
- [exception/money] System vendors often take broker kickbacks per trade — the more you trade and lever, the more they earn, guaranteeing conflicted advice.
- [analysis/psychology] Footnote evidence: LTCM lost 90% (~$5bn) in weeks despite Nobel laureates; prospect theory (Kahneman-Tversky 1979) explains shifting risk aversion; institutions 'sell fast, buy slow' (Akepanidtaworn 2018); momentum verified over 200 years (Geczy-Samonov 2016).

## Recall audit
1. Leverage = borrowed money betting on price; house example: $500k house, $100k deposit, $400k loan at 4% = $16k interest vs $20k rent → +$4k carry; 10% price rise = $50k = 50% on deposit = factor 5. (§Introduction to leveraged trading) — matches.
2. Ratio = borrowed/cash; factor = total/cash = ratio+1; margin% = 1/factor; 2:1 ratio → factor 3 → 33.3% margin. (§Introduction to leveraged trading) — matches.
3. Mark to market: daily revaluation; shortfall → margin call; refusal → auto-liquidation at poor prices; housing analogy: 1% drop lifts factor 5→5.21, $5k top-up restores 5.0. (§Introduction to leveraged trading) — matches.
4. Three product axes (physical/derivative, dated/undated, exchange/OTC); dated carry embedded in price so long and short pay the same carry, no financing spread. (§Introduction to leveraged trading) — matches.
5. Product map: margin stocks/shorting/ETFs physical-exchange-undated (Reg T ratio 1:1 = factor 2); FX physical-OTC-undated (pips, 30:1 offers); CFDs & spread bets derivative-OTC-undated (CFD £10k GBPUSD contracts; SB £1/point on 13,333 points); futures derivative-exchange-dated (GBPUSD £62,500, $1,800 margin). (§Introduction to leveraged trading) — CORRECTED: wrote Reg T "2:1" first; text says ratio limited to 1:1 (factor 2).
6. Dividends on derivatives: long share CFDs get 80-90% of dividends, shorts pay 100%, adjusted on ex-dividend date; dated products embed dividends in price. (§Introduction to leveraged trading) — CORRECTED: initially recalled that spread bets pay no dividends; text says long share spread bets receive dividend credits like CFDs.
7. Chapter Two three choices: cheap setup ($300 laptop, free data, spreadsheet); minimum sizes FX < CFD (£1,000) < spread bet (£1,333) < futures (£6,250); futures cheapest, CFD/SB marked up; clearing houses (30+ years without failure) safer than OTC brokers (Lehman/Bear/MF Global). (§Chapter Two) — CORRECTED: initially recalled CFDs as cheapest product; futures are cheapest.
8. Broker checklist: execution policy in writing; no after-hours OTC trading; SEC/FCA regulation; financial stability; product+wrapper coverage; multiple brokers and split capital; true cost beats "zero commission" headlines; ignore apps/max-leverage/advice marketing. (§Chapter Two) — matches.
9. Chapter Three: systems have two jobs (direction; size/holding); always systematize sizing; humans sell winners/hold losers and systems reverse this via momentum; good system = no excessive risk, low frequency, no over-fitting. (§Introduction to Trading Systems) — CORRECTED: initially attributed the three good-system traits to Chapter Two; they sit in §Introduction to Trading Systems.
10. Avoid third-party systems/robots/copy trading: fabricated or over-fitted back-tests win the marketing war; leaderboards reward risk and hide multiple accounts; vendor kickbacks per trade. (§Introduction to Trading Systems) — matches.

Diff outcome: 10 closed-book summaries, 5 corrections (Reg T ratio, spread-bet dividends, cheapest product, good-system-traits section, none else material). End: drift=0 after 5 corrections over 10 summaries.

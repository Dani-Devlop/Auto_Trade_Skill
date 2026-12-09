# chunk_5 pages 377-470

Source: Larry Harris, "Trading and Exchanges: Market Microstructure for Practitioners" (Oxford University Press, 2003), pdf pages 377-470. Page cites below are pdf pages.

## Coverage
- actionable: 93 pages (377-430, 432-470)
- skipped: 1 page (431 — blank except site watermark)
- Note: pdf 419 (Table 19-3) and 446 (Table 21-1) have badly garbled table OCR; pdf 428 (Roll derivation math) partially garbled. Flagged (?garbled) inline.

## Distilled notes

### p.377 (actionable)
- [example/intermarket] Lucent-Ortel merger arb example: announced Feb 7, 2000, ratio 3.135 Lucent shares per Ortel share; guidance was close by quarter ending June 30, 2000, but deal actually closed April 28. (p.377)
- [example/entry] Feb 8, 2000: Ortel closed 161.5; Lucent closed 54 3/16; implied Ortel value 169.88 = 3.135 x 54 3/16; Ortel traded at a 5% discount to theoretical value; discount narrowed steadily to zero by the April 28 close. (p.377)
- [formula/intermarket] Merger-arb return build-up: 5% spread + ~1% short-sale interest over 80 days = 6% total ≈ 32% annualized; if deal had closed June 30: 5% + ~1.5% short interest − 2 cents/share dividend (0.04%) ≈ 17% annualized over ~5 months. (p.377)
- [principle/risk] Arbitrageurs must be compensated for risk via favorable prices; they skip risky arbitrages when expected profits are small, so arbitrage price bounds are wide when arbitrage is risky. (p.377)
- [definition/risk] Implementation risk = risk that actual transaction costs exceed expected ones; rule: trade only when expected transaction costs < expected basis reversion, else profit shrinks or turns to loss. (p.377)
- [rule/microstructure] With market orders, implementation risk is execution-price uncertainty: greater-than-expected price impact, adverse drift between submission and fill; probability of better-than-expected fills is lower than of worse-than-expected fills because competing arbitrageurs/informed traders push the basis to narrow. (p.377)

### p.378 (actionable)
- [example/intermarket] Seagram-Vivendi merger (June 20, 2000): floating-ratio collar; exchange rate set by 20-day average of Vivendi daily closes (Paris Bourse, in dollars) ending 3 days before effective date: avg < 96.6875 → 0.8 Vivendi per Seagram; avg > 124.3369 → 0.6221; between cutoffs → ratio = 77.35 / average price. (p.378)
- [formula/intermarket] Replicating portfolio for the collared deal (assuming effective-date price equals the average): long pure-discount bond worth $77.35 at effective date + long 0.6221 Vivendi calls struck 124.3369 + short 0.8 Vivendi puts struck 96.6875, all expiring at the effective date; that portfolio's value must equal a Seagram share if the deal closes. (p.378)
- [warning/validation] The spot=average assumption is too unrealistic for usable valuation/hedge formulas; the merger agreement embeds option characteristics, and Vivendi also held options on 19.9% of Seagram at $77.35 that must be adjusted for. (p.378)
- [example/entry] July 26, 2000 marks: Seagram $57 3/8 NYSE close; Vivendi €88.90; at 0.9429 (printed rate) dollar equivalent $83.83; implied Seagram value $67.06; Seagram traded at a discount because upside is capped until Vivendi >124 and traders doubted the deal would close. (p.378)

### p.379 (actionable)
- [figure/intermarket] Figure 17-1: value of a Seagram share at effective date vs Vivendi average closing price (x-axis $70-150, y-axis $50-100), assuming spot price = 20-day average ending 3 days before effective date; payoff is a collar: value falls linearly (slope 0.8) below the 96.6875 cutoff, is flat at $77.35 between cutoffs, rises linearly (slope 0.6221) above 124.3369 — i.e., deal value has bounded downside slope and capped upside. (p.379)
- [rule/entry] With limit orders, implementation risk is execution (non-fill) uncertainty: if prices move away, must cancel/resubmit at worse prices or abandon; abandoning before any fill costs only the opportunity, but abandoning after 1+ legs fill forces reversals with additional transaction costs. (p.379)
- [warning/entry] Unfilled legs are the serious case: until the whole hedge portfolio is in place, positions are poorly hedged and interim price moves dominate P&L — so try to trade all legs at the same time. (p.379)
- [rule/microstructure] Use market orders to stay synchronized when bid/ask spreads are small and market-order price uncertainty is small relative to limit-order non-fill uncertainty (typical in liquid markets). (p.379)
- [rule/entry] One leg liquid, one illiquid: trade the illiquid leg first, then the liquid leg — cheap to cancel the arbitrage if the basis closes before the illiquid leg fills. (p.379)
- [rule/entry] Both legs illiquid: split each order into parts and interleave fills to minimize unhedged exposure; use limit orders because market-order execution-price risk is large. (p.379)
- [rule/risk] Implementation risk is greatest when the market moves quickly and price impact is hard to estimate; worst when arbitrage spread is small vs short-term volatility and the submit-to-fill interval is long. (p.379)
- [analysis/psychology] Ice-floe metaphor: arbitrageurs are safe when fully hedged (both legs on the same floe) but risk being "soaked" when stuck mid-arbitrage with one leg on and one off — put-on/take-off sequencing matters. (p.379)

### p.380 (actionable)
- [analysis/intermarket] Takeover spread mechanics: after a stock-for-stock merger agreement, target price x conversion ratio ≈ acquirer price; target usually trades at a slight discount (occasionally a premium) due to relative mispricing or doubt the deal closes; the spread must compensate for deal-break loss plus hedge financing costs. (p.380)
- [warning/entry] When deal close is near-certain, basis is small vs stock volatility; leg-sequencing risk: buying long first risks loss if prices fall before the short leg; selling short first risks loss if prices rise before the long leg (symmetric profit if the opposite happens). (p.380)
- [example/sizing] Darlene's balanced-position algorithm (75 ABC long / 60 XYZ short target in illiquid markets): open with simultaneous limits (buy 25 ABC, sell 20 XYZ); after a fill in one instrument, submit a more aggressively priced limit in the other; if both second orders fill, add the next ABC tranche; if neither fills, cancel/replace with still more aggressive price; never add ABC until XYZ fills (hedge first); if basis closes while unhedged, cancel unfilled orders and reverse one completed leg. Boat-loading metaphor: don't load one side first or you capsize. (p.380)
- [definition/risk] Basis risk = risk the arbitrage basis moves the wrong direction, so the hedge portfolio loses value; adverse moves come from instrument-specific factor divergence or mispriced common factors; for many arbitrages it is the dominant risk. (p.380)

### p.381 (actionable)
- [rule/intermarket] Index arbitrage mechanics: program trades vs futures; futures orders fill faster than stock orders due to market-structure differences; to synchronize, submit the program trade, then half the futures order when stocks start to fill, then the remainder when most stock orders have filled. (p.381)
- [analysis/risk] Basis risk differs by basis type: mean-reverting (pure) arbitrages are less risky in the long run than nonstationary (speculative) ones; in the short run both can be very risky. (p.381)
- [rule/sizing] Total basis risk is proportional to arbitrage portfolio size: hold smaller portfolios when basis risk is high; leverage up when basis risk is small. (p.381)
- [warning/risk] Never leverage to the maximum capital allows: forced liquidations happen when the basis widens — exactly when a pure arbitrage is most attractive — and traders without staying power must exit at the worst time. (p.381)
- [definition/risk] Model risk (analytic risk) = failing to understand fundamental value relations; consequences: entering the arbitrage on the wrong side, unrecognized hedge-portfolio risks, wrong hedge ratios. (p.381)
- [warning/validation] Most common arbitrageur error: treating any basis change as an arbitrage opportunity; some changes move the basis toward fair value — estimate the fair value of the basis, which is hardest when it changes frequently. (p.381)
- [analysis/validation] Fair value of the basis depends on cost-of-carry factors (interest rates, storage, spoilage) in all arbitrages; on common fundamental factors when relations are nonlinear; and on instrument-specific valuation factors for speculative arbitrages. (p.381)

### p.382 (actionable)
- [example/risk] LTCM timeline and magnitudes: July 31, 1998 — ~$125B assets on $4.1B equity; gross notional > $500B exchange-traded futures, > $750B swaps, > $150B options/OTC derivatives; mostly long illiquid vs short liquid = selling liquidity; Russia's Aug 1998 default widened credit/liquidity spreads; by Sept 21 near-certain default; Sept 23 consortium injected $3.6B new equity for 90% of the firm; partners lost nearly everything even though many positions stayed profitable. (p.382)
- [warning/validation] Model-risk controls: estimate fair value of the basis with as much practical information as possible; avoid arbitrages whose value you cannot derive; when losing, re-examine whether the model is wrong vs conditions changed. (p.382)
- [definition/risk] Carrying cost risk = hedge portfolio costs more than expected to carry: larger-than-expected portfolio, longer holding period, higher interest rates, physical storage/insurance costs, security borrowing costs. (p.382)

### p.383 (actionable)
- [example/intermarket] "Buying the stub": when a parent's stake in subsidiaries exceeds the parent's total market value, buy the parent and short pro rata undistributed subsidiary shares; check parent liabilities first — heavy debt can make the implied stub negative (apparent arbitrage may be unreal). (p.383)
- [rule/sizing] Stub hedge ratios must include unrealized capital-gains tax liabilities (they grow with subsidiary values, so the government shares ownership); omitting them makes shorts too large — hedge portfolios lose if subsidiary values rise. (p.383)
- [analysis/risk] Carry components to net: finance longs; store/insure physicals; perishables spoil/depreciate; pay borrow fees and dividends on shorts; offsets are dividends received on longs, lending fees earned, and interest on short-sale proceeds; fair value of the basis depends on these carrying costs (Table 17-3, p.385). (p.383)
- [rule/risk] For finite-horizon arbitrages the biggest carrying-cost risk is a large unexpected rise in hedge-portfolio prices: gains on longs are offset by losses on shorts that must be funded immediately. (p.383)

### p.384 (actionable)
- [example/validation] Fischer Black and the ValueLine futures: ValueLine index is a weighted sum of log price relatives (geometric), whose exact futures fair value depends on individual stock volatilities, not just prices; Goldman Sachs traded the arbitrage against approximation-based arbitrageurs, at one point holding 30% of open interest, and earned > $125 million. (p.384)
- [analysis/intermarket] Why Goldman won: cash settlement guaranteed the basis would close by expiration (pure arbitrage), so the majority's mispricing could not persist; in a speculative arbitrage the majority's valuation error could influence prices indefinitely. KCBT lost index-futures share to CME's arithmetic S&P 500 contract; its reformulated arithmetic ValueLine contract never gained share. (p.384)

### p.385 (actionable)
- [table/risk] Table 17-3 Carrying Cost Factors — increase costs: interest paid/forgone to finance longs; fees to borrow securities sold short; dividends paid on short positions; storage of physicals; spoilage/depreciation of perishables; insurance. Decrease costs: interest earned on short-sale proceeds; fees earned from lending securities; dividends received on long positions. (p.385)
- [rule/risk] Forced liquidations triggered by short-position funding calls need not occur when the basis is widest, but price rises are often correlated with basis volatility, so losing the option to continue is costly — repeat: leave margin for staying power. (p.385)
- [rule/risk] Slow convergence: for arbitrages without finite horizons the dominant carrying-cost risk is a longer-than-expected holding period; success requires valuing the basis correctly AND predicting when it will close. (p.385)
- [rule/risk] Unexpected buy-ins: lenders can demand borrowed securities back; if no replacement loan, forced buy-in terminates the arbitrage early; buy-ins cluster after the security has appreciated (basis already moved against you) — especially costly; short squeezers can deliberately squeeze arbitrageurs when the basis has widened greatly and positions look most attractive forward. (p.385)

### p.386 (actionable)
- [example/validation] Intermedia/Digex stub failure: Intermedia owned ~62% of Digex; Dec 1999–early June 2000 the stub was ~50% of Intermedia's market value and looked linear and mean-reverting (average 16); Marcia bought Intermedia/sold Digex at the historic low of 10 (June 30, 2000); days later Intermedia warned on its own business (not Digex); stub fell below zero to −3 by July 21. Lesson: firm-specific news can shift the fair value of the stub — always test whether news is already impounded before fading a "mean-reverting" spread. (p.386)
- [formula/microstructure] Index futures carry: fair value of futures = current cash index value − expected interest cost of carrying the cash position + expected dividends; buy the futures when priced below fair value; unexpected rate rises or smaller-than-expected dividends cut arbitrage profit. (p.386)
- [analysis/intermarket] Two causes of arbitrage opportunities: (1) slow price adjustment — common-factor values change but some dependent prices lag or overshoot; (2) uninformed liquidity demand — values constant but uninformed buying/selling pushes prices across markets away from value. (p.386)
- [rule/entry] Knowing the cause improves execution: arbitrageurs who recognize why the spread exists trade more profitably and avoid mistaking fair-value basis changes for opportunities. (p.386)

### p.387 (actionable)
- [example/sizing] Plug Power/Mechanical Technology (MKTY) stub, Jan 6, 2000: MKTY owned ~32% of PLUG; stub ≈ $0.30/share after unrealized capital-gains adjustment; hedge ratio ≈ 0.64 PLUG per MKTY (function of tax rate, shares outstanding, executive options, PLUG holdings); closes: MKTY 23.5, PLUG 36.25 — buy 1,000 MKTY ($23,500) / sell 640 PLUG ($23,200) = $300 stub value. (p.387)
- [formula/risk] Stub carrying cost arithmetic: at 8%/yr cost of funds with no short-proceeds interest, carry = $5.15/day = 0.515 cents per stub per day — stub must appreciate > 0.5 cent/day to profit; by March 10 both stocks quadrupled (MKTY 90, PLUG 149.75): stub = −$5.84, position loss $6,140 + >$325 financing over 63 days; broker required cumulative $72,640; carry rose to $21.01/day = 2.1 cents/stub/day (stub must gain > $1 per 50 days). (p.387)
- [example/exit] Outcome: by March 14 the stub recovered to $12.60; selling then would net ≈ $12,000 after all costs — the funding call (margin for short losses) is the binding constraint on stub arbitrages. (p.387)
- [rule/entry] Cause-dependent execution: in slow price adjustment, trade fast and DEMAND liquidity before news/value traders and quote adjustment close the gap; in uninformed liquidity demand, there is more time — possibly wait for further dislocation and SUPPLY liquidity (competing mainly with value traders and out-of-balance dealers), without trading too aggressively. (p.387)

### p.388 (actionable)
- [analysis/microstructure] In the uninformed-demand scenario arbitrageurs compete with value traders to supply liquidity and also supply dealers whose inventories are out of balance. (p.388)
- [definition/microstructure] Crossed markets: a buyer bids more than a seller offers for the same instrument — immediate arbitrage profit buying low/selling high, usually without a hedge portfolio; arise in fast markets when slow traders fail to withdraw quotes/bids. (p.388)
- [analysis/microstructure] Price vs quantity characterization: price view — arbitrageurs are informed traders on relative values who enforce the law of one price; quantity view — they are disciplinarians (slow price adjustment) or shippers/repackagers of common-factor risk (uninformed demand), which explains why other traders resent them. (p.388)
- [analysis/microstructure] Risk repackaging in derivatives: arbitrageurs buying cash / selling derivatives manufacture long contracts (open interest rises when the seller is not covering); the reverse manufactures shorts; covering trades reduce open interest. (p.388)
- [definition/intermarket] Arbitrage spread = basis − fair value of the basis = the compensation arbitrageurs expect for their services; price discrepancies are signals to offer productive services. (p.388)

### p.389 (actionable)
- [analysis/microstructure] Dealers vs arbitrageurs: dealers serve buyers/sellers arriving at different TIMES in the same market (inventories span time gaps); arbitrageurs serve buyers/sellers arriving at the same TIME in different MARKETS (hedge portfolios span spatial gaps); both need mean reversion — dealers in prices, arbitrageurs in the basis. (p.389)
- [analysis/microstructure] Dealers dislike arbitrageurs (competition lowers dealing profit) but welcome them when dealer price adjustments to unload imbalanced inventory widen the basis — arbitrageurs then absorb the unwanted inventory. (p.389)
- [analysis/microstructure] Symmetrically, dealers reduce the price impact of uninformed trades, making prices (and bases) less mean-reverting and shrinking arbitrage profits — each side's liquidity provision destroys the other's opportunity. (p.389)
- [rule/system_design] Traders able to act as BOTH dealer and arbitrageur choose, per order-flow imbalance, whether to supply liquidity from inventory or by constructing a hedge portfolio — always picking the higher-profit method. (p.389)
- [analysis/microstructure] Arbitrageurs also compete with brokers: both match buyers with sellers, but brokers do it on agency (commissions) and arbitrageurs on principal (spread); the matching skill set overlaps. (p.389)

### p.390 (actionable)
- [definition/microstructure] Options-market-maker box: an option CLASS = all options on one underlying; a SERIES = one strike/expiry/type; MMers quote every series and can offset risk within the class or in the underlying — flexibility that permits much larger positions per series. (p.390)
- [formula/microstructure] Options Greeks (footnote defs): delta = option value change per unit underlying change (≈ per $1; calls positive, puts negative); gamma = rate of delta change per underlying change; vega = option value change per volatility change (puts and calls both positive); net exposure = sum of position sizes x deltas; perfectly hedged portfolio delta = 0; public traders mostly buy options, so dealers typically run NEGATIVE net vega — profiting when volatility falls or prices stay quiet into expiration. (p.390)
- [analysis/microstructure] Track net gamma to know how much underlying must be traded to re-hedge after underlying price moves; track net vega for volatility P&L. (p.390)

### p.391 (actionable)
- [analysis/microstructure] Competition among arbitrageurs narrows spreads; with free entry/exit, equilibrium spreads leave most arbitrageurs only normal economic profits on average; arbitrage spread width reflects the cost of doing arbitrage — expensive arbitrage ⇒ wide bounds. (p.391)
- [rule/system_design] Survivorship specialization: in markets where the arbitrage relation is easy to understand, winners are high-speed excellent traders; where relations are hard, winners are excellent analysts. (p.391)
- [rule/intermarket] Lowest-cost arbitrageurs are often those with a natural pre-existing interest in one leg (e.g., commodity operators at the futures delivery point) — they were going to trade that leg anyway. (p.391)
- [principle/intermarket] Summary roles: enforce the law of one price, discipline slow traders, connect buyers to sellers, repackage risk; in pure arbitrages the basis must revert (but reversion can take too long); in speculative arbitrages the nonstationary component may dominate so the basis never reverts. (p.391)

### p.392 (actionable)
- [checklist/intermarket] 17.10 Points to remember: arbitrageurs trade similar risks in related markets; are dealers/value traders in their hedge portfolios; convert assets/risks by type, form, location; are cross-sectional dealers; a large basis signals to move liquidity across markets or convert risk form; the basis pays for their services; arbitrage enforces the law of one price across fragmented markets; successful arbitrageurs are low-cost traders. (p.392)
- [analysis/system_design] Ch.17's open questions include what limits arbitrage profits, whether arbitrage trading can push prices away from fundamentals, and how option bid/ask spreads relate to underlying spreads — useful prompts for cost-feasibility modeling. (p.392)

### p.393 (actionable)
- [principle/entry] Order submission strategy is the most important determinant of execution quality that traders control: when to use market vs limit orders, where to place limit prices, and when/how to resubmit after non-fill. (p.393)
- [checklist/entry] Large-trader display decisions (the most important trading decisions large buy-side traders make): seek the other side actively vs wait; show full interest vs hide; break the order over time vs all at once; one broker vs multiple brokers to hide total interest; one market vs many. (p.393)
- [rule/microstructure] Display and order-type choices are linked: those wanting to show interest use limit orders; those hiding use market orders — but confidential brokers and systems permitting undisclosed limit orders decouple the two. (p.393)
- [analysis/system_design] Optimal strategy depends on the trading problem: informed traders with soon-public material information, value traders, deadline-driven cash raisers, and index rebalancers all should trade differently. (p.393)

### p.394 (actionable)
- [principle/microstructure] Order submission drives liquidity: market orders demand liquidity; limit orders supply it — understanding submission strategy is required to understand liquidity itself. (p.394)
- [rule/microstructure] Equilibrium-spread benchmark (ch.14): if all traders were identical, spreads would adjust until traders were indifferent between market and limit orders — strategy would not matter; in practice traders differ in impatience and exposure sensitivity. (p.394)
- [rule/entry] Impatient traders should use market orders; patient traders limit orders; traders who must not display often use market orders to avoid exposing limits. (p.394)
- [rule/entry] The market-vs-limit decision hinges on the bid/ask spread: wide spreads make taking liquidity expensive and offering attractive; narrow spreads favor market orders; judge width against chapter-14 spread determinants. (p.394)
- [rule/entry] Limit price placement = explicit trade-off of execution price vs execution probability: aggressive limits fill more often at inferior prices; price-focused traders lean limit, trade-focused traders lean market. (p.394)
- [rule/entry] Consider what happens on non-fill: must-fill traders cut adverse-selection risk with market orders or near-market limits; not-committed traders (dealing strategies) use limits/firm quotes to earn the spread and simply cancel/reprice on non-fill. (p.394)

### p.395 (actionable)
- [warning/microstructure] "Take liquidity when spread is small, offer when large" is valid ONLY when you know nothing about value: with market 48 bid/50 ask and true value 45, a market SELL is excellent and a market BUY poor; an aggressive limit buyer at 48 (after a normal 40/50 market) helps market sellers only. (p.395)
- [analysis/microstructure] A new aggressive bid lowers the fill probability of limit buys below it, making market orders more attractive to buyers — but less attractive than the abnormally narrow spread alone would suggest. (p.395)
- [analysis/backtest] Limit-order fill probability vs limit price depends on: total limit-order size at better prices, price volatility, and trader interest; vendors sell optimized order generators; experience is the alternative source of this mapping. (p.395)
- [rule/system_design] Market-not-held orders delegate timing discretion to the broker, who is expected to continuously re-evaluate strategy using market conditions and experience. (p.395)

### p.396 (actionable)
- [definition/microstructure] Order-exposure spectrum: from publicizing interest via widely displayed limits, through partial display, to hiding until an exchange/broker presents an opportunity, to anonymous settlement where neither side knows the counterparty. (p.396)
- [analysis/microstructure] Display benefits: buyers and sellers find each other most easily when both show intent — this explains consolidation into central markets. (p.396)
- [definition/microstructure] Parasitic traders = order anticipators who profit only by exploiting other traders; defensive liquidity suppliers use exposed information to step aside so large price-discriminating traders ultimately pay more for liquidity. (p.396)
- [analysis/microstructure] Small traders are usually ignored by parasites, but many small same-side orders can aggregate into a large-order footprint; no single small trader has incentive to manage the collective exposure (free-rider problem). (p.396)

### p.397 (actionable)
- [example/microstructure] Dimensional Fund Advisors: buys large blocks of small-firm stock; finds it cheaper to WAIT for opportunities than to continuously search small-firm markets; gets better prices by letting sellers come to it — successful liquidity-selling strategy. (p.397)
- [definition/microstructure] Reactive traders trade in response to opportunities others present; proactive traders articulate their interests first; two reactive traders never trade with each other, and proactive traders must expose orders to attract reactive liquidity. (p.397)
- [analysis/system_design] Reactive/proactive maps onto passive/aggressive: low search cost ⇒ proactive; expensive search ⇒ reactive; reactive is cheaper when suitable opportunities are rare, but risks proactive traders taking valuable opportunities first. (p.397)
- [analysis/microstructure] Exposure can reveal three exploitable things: (1) trader motives, (2) potential price impacts of future trades, (3) valuable trading options embedded in standing orders. (p.397)
- [checklist/psychology] Traders who must hide motives: well-informed traders (avoid competition/refusals); corporate-control battlers (minimize defense time, protect target-selection analysis); obligation traders (avoid front runners and squeezers); squeezers building corners; bluffers (avoid being called). (p.397)

### p.398 (actionable)
- [analysis/psychology] Reputable informed traders ("Tom") face a squeeze from both sides: competitors front-run or compete away his positions; counterparties withdraw liquidity or offer inferior prices and little size; the best-known traders have the hardest time finding liquidity — exposure raises costs, hiding makes trading hard. (p.398)
- [rule/microstructure] Order flow itself transmits value information (informed buy low/sell high), so anonymity may not prevent inference. (p.398)
- [rule/psychology] Informed traders sometimes WANT to be seen: after establishing positions, visible trading is the most credible way to move prices to value and stabilize them; bluffers expose on entry to attract momentum traders, then hide on exit. (p.398)

### p.399 (actionable)
- [rule/microstructure] Front runners need not know WHY a large trader trades — only that a large impatient trade will complete; front running raises large traders' costs by taking liquidity that would have gone to them. (p.399)
- [definition/microstructure] Quote matching = front-running standing limit orders to harvest their free option: profit fully if prices move favorably, cap losses by trading back with the large patient trader; large patient traders must control exposure to kill this option value. (p.399)
- [checklist/entry] Three defensive families against parasites: evasive (keep intentions unknown), deceptive (induce wrong inferences), offensive (attack the parasites). (p.399)

### p.400 (actionable)
- [warning/microstructure] Evasive toolkit: use brokers for anonymity; use MULTIPLE brokers so no one (including any single broker) knows the full interest; prefer electronic systems that do not display identity to defeat dishonest/incompetent brokers; sequence selective display starting with the counterparties most likely to trade and least likely to exploit the information. (p.400)
- [rule/microstructure] Selective display sequencing is the core skill of block trading — built from relationships, market observation, knowing portfolio managers' wants and holdings; it is the brokerage service computerized systems are least likely to replicate. (p.400)
- [rule/microstructure] Cap displayed interest: break large orders into small parts and show only a piece at a time. (p.400)
- [parameter/microstructure] Undisclosed-order systems circa 2003: eSpeed, POSIT, Global Instinet Crossing, GLOBEX, Euronext, Island — accept and manage undisplayed orders discoverable only by committing to trade (fill-or-kill inquiry); such systems mainly serve proactive traders. (p.400)
- [rule/microstructure] Order indications (Autex, Bridge, Instinet) are non-binding and cheap to fake (claim filled/canceled or quote absurd prices), so they carry little information; responding to an indication can leak your interest. (p.400)
- [rule/entry] Passive-waiting variant: let someone else expose a firm commitment first, then hit it with a market order — zero exposure until the trade itself. (p.400)

### p.401 (actionable)
- [example/psychology] Cost of lying: Max sells 100,000 shares through a block broker while claiming no further interest; the broker drums up buyers; Max then sells another 100,000 through a second broker at a substantially depressed price — first broker's clients lose, first broker's reputation is damaged, and Max likely loses that broker's future service. (p.401)
- [checklist/psychology] Deceptive strategies: publicize a small opposite-side trade or indication; claim you are done or want only a small position; express interest in markets you don't care about; cancel orders you want filled to create uncertainty; cultivate leaky brokers to unwittingly spread false information. (p.401)
- [rule/psychology] Discount talk from sources with no stake in its accuracy; information from brokers dependent on your business is far more reliable than from strangers. (p.401)
- [rule/entry] The sting (offensive): display an order on the false side; when the front runner trades ahead of it, trade with him (possibly via a broker) and cancel the false order — success hands your trading problem to the front runner; failure (false order filled by anyone, or the trap recognized) leaves you opposite-positioned and needing to trade 2x-3x the originally intended size. (p.401)

### p.402 (actionable)
- [warning/psychology] Some deceptive and offensive strategies may be illegal in some jurisdictions — check competent legal authority before using them. (p.402)
- [rule/microstructure] Market design remedies for front running: a time-precedence rule (cannot trade before a standing order at the same price) plus a large minimum price increment makes front running expensive. (p.402)
- [rule/microstructure] Undisclosed-order facilities let large traders make firm offers discoverable only by commitment; completely confidential systems work best for traders who already know what they want (proactive, not reactive). (p.402)
- [rule/microstructure] Anti-front-running infrastructure: detailed accurate audit trails to identify/prosecute frauds; dual-trading prohibitions (no acting as both broker and dealer) for members. (p.402)
- [analysis/microstructure] Delayed trade reporting protects position-builders from size inference but raises other traders' costs (someone must be hurt for someone to benefit); it helps dealers more than brokers, so it is more common in dealer-organized markets. (p.402)
- [empirical/microstructure] Harris's Paris Bourse / Toronto Stock Exchange study (1994-1995): large traders submitted MORE undisclosed orders when the minimum price increment was a SMALL fraction of price — tick size controls exposure incentives. (p.402)

### p.403 (actionable)
- [example/microstructure] Liquidnet (circa 2003): ATS reads clients' order blotters; when a buy matches a sell it posts indications on both workstations; traders negotiate via anonymous messaging; Liquidnet crosses so neither side knows the counterparty; fee = 2 cents per share per side; can set a minimum counterparty order fraction; shows counterparty response/negotiation success rates and ranks candidates by order size; success came from NOT requiring order submission. (p.403)
- [principle/entry] Exposure decisions are the most important decisions large traders make: good traders know when and to whom to expose; poor traders expose to the wrong traders, at wrong times, or fail to expose when they should; standard tools are anonymous brokers, order splitting, market orders instead of limits, and selective exposure. (p.403)

### p.404 (actionable)
- [example/microstructure] SOES bandits: exploited Nasdaq's Small Order Execution System against dealers who adjusted quotes seconds too slowly; dealers recovered losses by widening spreads; Nasdaq tried to classify/restrict them as professional short-term traders; later dealers got faster and more liquidity came from public limit order traders — who now absorb high-frequency exploitation without organized complaint. (p.404)
- [rule/microstructure] Time precedence + an economically significant tick increment protect exposed orders; because regulators set tick size, they can tune how much exposure traders accept; exchanges offering undisclosed-order facilities can win order flow from traders who otherwise split orders. (p.404)
- [checklist/entry] 18.8 Points to remember: match order submission to the trading problem; the market-vs-limit choice depends on the price of liquidity, standing limit orders' size/price placement, and the consequences of failing to trade; offer liquidity when it is expensive, buy it when cheap; exposure decisions dominate for large traders; the art of trading large orders is knowing when and how to expose interest. (p.404)

### p.405 (actionable)
- [analysis/system_design] Ch.18 thought questions worth carrying into rule design: do defensive liquidity suppliers make prices more or less informative; are parasitic traders truly parasitic long-run; how to model the limit-price vs execution-probability trade-off theoretically vs econometrically. (p.405)

### p.406 (actionable)
- [analysis/microstructure] Part V frame: liquidity is the successful outcome of a bilateral search (buyers seek sellers, sellers seek buyers); total volatility splits into fundamental and transitory components, and transitory volatility tracks the transaction costs uninformed traders bear. (p.406)

### p.407 (actionable)
- [definition/microstructure] Liquidity = the ability to trade large size quickly, at low cost, when you want to trade; the most important characteristic of well-functioning markets. (p.407)
- [analysis/microstructure] Everyone affects liquidity: impatient traders take it; dealers, limit order traders, and some speculators offer it; brokers and exchanges organize it. (p.407)
- [principle/microstructure] Transaction costs are market frictions: they slow activity like mechanical friction and, when high enough, stop trading altogether. (p.407)

### p.408 (actionable)
- [example/entry] Unilateral search worked example (camera): keep searching while expected benefit of one more inquiry > expected cost; Fred ($30/hr time) finds $112, then $109, then $119; best plausible improvement $10 at probability ≤0.25 gives expected gain < $2.50 vs search cost > $2.50 per 5-minute inquiry ⇒ stop and buy at $109. (p.408)
- [definition/microstructure] Liquidity is the object of bilateral search: a buyer who finds a seller at mutually acceptable terms has found liquidity, and vice versa. (p.408)
- [rule/entry] Unilateral-search stopping rule: continue while expected benefit of another inquiry exceeds its cost; both the probability of improvement and the possible improvement shrink as search proceeds; with costly search you rarely find the best possible match — luck and searcher skill (knowing where to look first) set the outcome. (p.408)

### p.409 (actionable)
- [analysis/microstructure] Exchanges and electronic quote services are search engines: they collect and organize who wants to trade so buyers find lowest offers and sellers find highest bids cheaply; low-cost search makes markets more competitive. (p.409)
- [rule/entry] Bilateral vs unilateral search: you can search actively or passively, and your best match may be gone when you try to return (the other side keeps searching too); the stopping rule must add the potential LOSS of your previous best match to the cost of continuing — pushing you to stop sooner than in a unilateral search. (p.409)
- [rule/microstructure] Impatient traders search actively and demand liquidity; patient traders are passive searchers and supply liquidity. (p.409)
- [rule/microstructure] Passive traders display to be found: limit orders, quoted markets, bulletin-board indications, broker notifications; the widest displayers typically trade first; posted FIRM commitments raise the chance active traders call (lower search cost for them). (p.409)

### p.410 (actionable)
- [analysis/microstructure] Large traders' display dilemma: they either actively search for liquidity or go passive WITHOUT display (latent demand) because they fear front runners and liquidity withdrawal. (p.410)
- [table/microstructure] Table 19-1 Types of displayed and undisclosed liquidity (expands a George Sofianos/Goldman Sachs classification): displayed quotes/orders (dealer quotes; exposed open-book limit orders) — strategy: take it; not displayed at venue (undisclosed size in limit order books; undisclosed floor-broker orders) — offer to trade; displayed indications — ask; not displayed at broker-dealers (upstairs agency orders; liquidity dealers will offer but not display) — ask; not displayed at buy side (desk-blotter orders not yet sent out) — ask / use Liquidnet; latent (liquidity buy-side traders will offer when asked) — ask. (p.410)
- [rule/microstructure] Brokers search more efficiently than clients because they know more about who wants to trade — large traders use brokers precisely to avoid displaying. (p.410)
- [analysis/microstructure] Search-cost variation: liquidity is easiest to find when many participants on both sides search simultaneously; widely held and news-covered instruments are liquid; liquidity dries up near holidays when attention/workforce shrinks. (p.410)

### p.411 (actionable)
- [definition/microstructure] The three liquidity dimensions from the search production function (input = search time; outputs = price and size): immediacy = how quickly a given size trades at a given cost (market orders demand it); width = cost per unit of liquidity (for small trades, the bid/ask spread plus commissions; traders call wide width "market breadth"); depth = size available at a given cost. (p.411)
- [table/microstructure] Table 19-2 Liquidity trade-offs (holding one input fixed): spend more time searching at fixed size ⇒ expect better average price or more size; increase size at fixed price/time ⇒ expect worse average price or more search time; offer a better price at fixed size ⇒ expect less search time or more size. (p.411)
- [analysis/microstructure] Breadth and depth are duals: minimizing cost for a given size and maximizing size at a given cost are the same optimization; both reduce to efficient search. (p.411)
- [analysis/psychology] Dance-floor taxonomy of liquidity supply: ask directly (proactive), display interest without committing (passive displayers), wallflower (wait to be asked) — most traders prefer judging the partner before committing. (p.411)

### p.412 (actionable)
- [definition/microstructure] Liquidity as a function: probability of trading a given size at a given price given the time invested in search. (p.412)
- [checklist/microstructure] Conditional liquidity factors: WHY you trade (markets are liquid for known-uninformed traders, illiquid for known-informed; persuading others you are uninformed buys price/size); WHAT is traded (popular instruments are liquid); how well fundamental values are known (opaque values ⇒ illiquid); WHEN (harder when markets closed or stale-information suspected); what other traders are doing (easier to buy while prices fall); displayed order imbalances (cheap for one side, expensive for the other); WHO trades (good traders complete more trades). (p.412)
- [definition/microstructure] Market resiliency = the fourth liquidity dimension: how quickly prices revert after large uninformed order-flow imbalances. (p.412)

### p.413 (actionable)
- [analysis/microstructure] Liquidity supply classification: traders offer liquidity whenever they trade in response to orders others initiate; order type is not a reliable indicator — market orders can supply liquidity when responding to another's request; undisplayed orders still supply liquidity. (p.413)
- [definition/microstructure] Passive liquidity suppliers (dealers, value traders) supply for profit; precommitted liquidity suppliers offer liquidity only to cheapen trades they already intend — they would demand liquidity if not supplying it, and may demand it if their limits don't fill. (p.413)
- [rule/microstructure] Liquidity suppliers profit from buying low/selling high; profitability depends on whether their orders execute and how prices move afterward. (p.413)

### p.414 (actionable)
- [analysis/microstructure] Decomposing behavior into characteristic strategies helps traders attribute profits to each strategy and find their comparative advantage. (p.414)
- [analysis/microstructure] Market makers: trade very frequently, buy after selling and vice versa; avoid large inventories (weak knowledge of fundamental values); discover prices that balance two-sided flow; supply immediacy; quote narrow markets for SMALL size but widen for large size to protect against informed traders; passive — use quotes to solicit balancing trades; may demand liquidity when very uncomfortable. (p.414)
- [rule/microstructure] Market makers supply liquidity only when confident they can recover from uninformed traders what they lose to informed ones; they avoid informed traders but can't always identify them; their order-flow visibility gives an order-anticipating-speculator advantage. (p.414)
- [analysis/system_design] Market-maker capital: investors dislike funding market making (incentive problems, not inventory risk) — externally financed firms impose tight per-dealer capital limits and equity-like compensation to align trader and shareholder interests. (p.414)

### p.415 (actionable)
- [warning/microstructure] Capital adequacy rules only ensure dealers CAN offer liquidity, not that they will; under heavy adverse selection no amount of capital induces supply. (p.415)
- [analysis/microstructure] Block dealers: facilitate large customer blocks/portfolios; know their clients and screen counterparties; generally refuse immediacy (impatient traders are often informed); supply DEPTH to uninformed clients; need big capital and risk systems that slow trading; typically live inside large firms; beat market makers for large traders (they know who wants to trade) while market makers beat them for small traders (speed, price discovery); the best either distribute blocks into the market (great traders) or place them with clients (great salesmen). (p.415)

### p.416 (actionable)
- [definition/microstructure] Value traders: informed traders who gather economically sensible information, estimate fundamental values, and trade when prices differ substantially — typically only when SUPPLYING liquidity. (p.416)
- [analysis/microstructure] Two divergence scenarios: values changed and prices lag (news traders act here) vs prices moved without value change (uninformed demand) — value traders exploit the second, buying underpriced/selling overpriced in response to others' liquidity demands. (p.416)
- [principle/microstructure] Value traders are the ultimate liquidity suppliers: they supply depth, solve adverse selection by knowing values best, and don't care whom they trade with; they are slow, and when many value traders react to the same event, the quickest earn the most (lowest transaction costs). (p.416)
- [principle/microstructure] Value traders create resiliency: markets are resilient when uninformed trading has little price effect and effects die quickly — requires well-capitalized, well-informed, willing value traders. (p.416)
- [analysis/microstructure] The outside spread (value traders' buy/sell prices) is much wider than market maker spreads because of larger size and research funding; value traders take bigger adverse-selection risk per trade (larger size, longer holds) and lose only to better-informed news traders and better value estimators. (p.416)

### p.417 (actionable)
- [analysis/microstructure] Inventory layoffs: uncomfortable market makers shed positions to value traders — low prices after buying from uninformed sellers attract value-trader bids; high prices after selling attract value-trader offers. (p.417)
- [analysis/microstructure] Precommitted traders: place limits near the market for trades they already intend; often the most aggressive liquidity suppliers; bid/ask spreads are small in auction markets with many precommitted traders. (p.417)
- [rule/microstructure] Precommitted traders can drive dealers out (no business costs to recover, so they can price inside dealer quotes); dealers' offsetting advantages: faster quote adjustment and the choice — to their own benefit — of whether to fill an incoming marketable order themselves or let the book fill it. (p.417)
- [rule/microstructure] Precommitted traders supply immediacy and sometimes very narrow spreads but little depth: large traders won't display standing limits because quote matchers exploit them. (p.417)
- [definition/intermarket] Arbitrageurs are porters (not suppliers) of liquidity: they demand liquidity where it is most available and supply it where it is demanded; low-risk arbitrage lets them move substantial depth between markets. (p.417)

### p.418 (actionable)
- [analysis/microstructure] Arbitrageurs connect same-time/different-market buyers and sellers; dealers connect different-time/same-market — hence they compete. (p.418)
- [checklist/microstructure] Supplier niches summary: market makers — little value/client knowledge, immediacy for small anonymous traders; block dealers — client knowledge, depth for uninformed clients; value traders — best value knowledge, ultimate depth; precommitted traders — trade for other reasons, supply immediacy; arbitrageurs — relative-value knowledge, make depth in any market accessible when arbitrage risk is low. (p.418)
- [example/microstructure] Section 19.4 setup: impatient (self-informed) seller of a large XYZ block on the NYSE floor; specialist quoting 40 bid / 40.05 ask for small size; specialist and floor broker Florence assume the client is informed because of the aggressive size. (p.418)

### p.419 (actionable)
- [table/microstructure] Table 19-3 "Who Offers Liquidity" summary matrix (rows: Market makers, Block dealers, Value traders, Precommitted traders, Arbitrageurs; columns cover knowledge of fundamental values, knowledge of other traders, liquidity form supplied, and effect such as "Increase market [resiliency]" and "Know relative [values]") — TEXT LAYER SEVERELY GARBLED; only row/column fragments legible (?garbled). (p.419)

### p.420 (actionable)
- [example/microstructure] XYZ block execution sequence: book too small; specialist pages floor brokers suspected of interest; collective interest shows price must drop to $37; specialist matches book orders (precommitted + value traders) all at 37 (immediacy, little size); floor brokers' clients supply real depth at 37 with the specialist acting as unpaid broker; specialist takes the remainder for his own account at 37 (depth at substantial cost). (p.420)
- [rule/microstructure] Post-block quote management: specialist re-quotes 37 bid / 37.30 ask for MODERATE (not small) size — quoting small size would signal an empty bid side and invite price-pressuring predators against his large long inventory; he uses quotes to solicit liquidity for his own account. (p.420)

### p.421 (actionable)
- [example/intermarket] Options arbitrageur buys moderate stock size at 37.30 via SuperDOT while selling calls and buying puts at the same strike/expiry (short synthetic stock ≈ short stock); she demands immediacy in stock but supplies depth; synchronized legs cut arbitrage risk. (p.421)
- [example/microstructure] Hours/days later a value trader buys moderate size at 38.25 (quote 38.10/38.25) — supplying depth and restoring price (resiliency); days/weeks later the specialist is quoting near 40 again with inventory at target. (p.421)
- [warning/psychology] The large seller lost by trading too aggressively: his aggressiveness fooled the market into treating him as informed; once traders concluded otherwise, prices rose; he would have been better off not trading, or convincing others he was uninformed. (p.421)

### p.422 (actionable)
- [principle/microstructure] Ch.19 summary: liquidity = ability to trade large size quickly at low cost (depth, immediacy, width); exchanges/dealer networks with price-priority matching act as search engines so small impatient traders need only find the best price; patient small traders use limits (better prices when filled, non-fill risk); large-trader markets are opaque and search strategy drives execution price. (p.422)
- [checklist/microstructure] 19.6 Points to remember: liquidity is the object of a bilateral search; it is the ability to trade when you want at low cost; brokers and exchanges organize liquidity traders offer; liquidity has several related dimensions; market makers supply immediacy; upstairs traders supply depth; value traders make markets resilient. (p.422)

### p.423 (actionable)
- [definition/microstructure] Volatility = the tendency for prices to change unexpectedly; episodic volatility = episodes of large price changes in short intervals. (p.423)
- [definition/microstructure] Two volatility types: fundamental (unanticipated changes in instrument values) and transitory (uninformed trading activity pushing prices from values). (p.423)
- [rule/regime] Traders must split the two types to predict future volatility, dealing-strategy profitability, and transaction costs; regulators can affect transitory volatility but have no lasting effect on fundamental volatility. (p.423)
- [analysis/backtest] Volume-volatility correlation is not simple — its sign/structure depends on the origins of the volatility (informed vs uninformed flow). (p.423)

### p.424 (actionable)
- [analysis/microstructure] Information-diffusion pattern: when new fundamental information is common knowledge, prices may gap without trading (killer-frost orange-juice example); when only a few know, prices move on HIGH volume as informed traders work the information in. (p.424)
- [analysis/microstructure] Dealers' adverse-selection spread component (inferences from order flow) produces price changes that count as fundamental volatility. (p.424)
- [checklist/analysis] Fundamental volatility factors by instrument class: commodities — cash supply/demand, interest rates, storage costs; bonds — interest rates, issuer credit quality; stocks — management quality, resources/technologies, product- and input-market conditions, interest rates; currencies — national inflation, macro policies, trade and capital flows. (p.424)
- [principle/backtest] Expected fundamental changes do NOT move informative prices; only unexpected events create fundamental volatility — the signature of fundamental volatility in fully informative prices is unpredictable change (random walk). (p.424)

### p.425 (actionable)
- [exception/backtest] Predictable creep compensating carry/risk (zero-coupon bond prices rising toward maturity) does not add fundamental volatility; an unexpected interest-rate move does. (p.425)
- [analysis/regime] High-storage-cost commodities are volatile: thin inventories deplete fast in shortages (price spikes until new production arrives) and get discounted when inventories are large; volatility rises with production-pipeline length, demand variation, and demand inelasticity; low-storage-cost goods are buffered by inventories. (p.425)
- [parameter/regime] US producer working storage (year-2000 EIA data): 9 days of gasoline consumption and 18 days of distillate fuels; with highly inelastic fuel demand, weather/refinery/economic shocks cause substantial price variation. (p.425)
- [analysis/regime] Perishables (worthless if unused before spoiling) are especially volatile — surpluses collapse prices fast, shortages spike them; technology stocks are volatile because values hinge on uncertain research outcomes and markets that do not yet exist. (p.425)

### p.426 (actionable)
- [empirical/regime] Volatility-prone equity profiles: high P/E stocks (growth expectations rest on many uncertainties); political-risk instruments (emerging-market sovereign debt, nationalization-exposed industries; extreme case = war); highly leveraged firms (equity absorbs asset volatility; small asset changes ⇒ large equity changes when equity is thin). (p.426)
- [example/regime] Electricity is the ultimate perishable (storage prohibitively expensive — used as produced or lost), so spot power is extremely volatile; California 2000-01 saw dramatic short-period spikes when demand exceeded generation. (p.426)
- [definition/microstructure] Transitory volatility: impatient uninformed demand pushes prices from fundamental values; the changes revert; the simplest form is bid/ask bounce (market orders buy at ask, sell at bid). (p.426)
- [warning/backtest] Perishable spot-price series show extreme NEGATIVE serial correlation from fundamentals (each spot price is for a different delivery date), which naive observers misread as transitory volatility; futures on the same perishable show far less negative serial correlation, so negative serial correlation in those futures is primarily transitory volatility. (p.426)

### p.427 (actionable)
- [analysis/microstructure] Bid/ask bounce is generated by the transaction-cost (transitory) spread component and feeds transitory volatility; large uninformed orders/imbalances also displace prices, and value traders/arbitrageurs push them back. (p.427)
- [principle/microstructure] Transitory volatility and the transaction costs of uninformed traders are closely correlated: uninformed price impact IS the cost they bear; transitory volatility is small in liquid markets, and high transitory volatility flags illiquidity to regulators. (p.427)
- [formula/backtest] Total volatility = fundamental + transitory; measured via variance (average squared deviation of price changes), standard deviation (its square root), or mean absolute deviation. (p.427)
- [principle/backtest] Identification principle: fundamental changes are random and do not revert; transitory changes revert — so reversion ⇒ negative serial correlation in price changes (reversals outnumber continuations), a strong transitory-volatility indicator. (p.427)
- [parameter/backtest] Horizon mapping: bid/ask bounce produces negative serial correlation transaction-to-transaction; large-order and imbalance impacts produce it over minutes, hours, days, or even months. (p.427)

### p.428 (actionable)
- [formula/microstructure] Roll's serial covariance spread estimator — model setup (box; OCR math garbled, standard identities preserved): trade price P_t = V_t ± S/2 (+ for buyers, − for sellers, S = spread); fundamental value follows a random walk with zero-mean innovation variance σ²; buyer/seller probability ½ and independent across trades; then Var(ΔP_t) = σ² + S²/2 (fundamental + transitory components) and Cov(ΔP_t, ΔP_{t−1}) = −S²/4 (?garbled OCR; standard Roll identities consistent with printed derivation). (p.428)
- [formula/microstructure] Inverting the serial covariance gives S = 2·sqrt(−SCov(ΔP_t, ΔP_{t−1})); Roll's estimator substitutes the sample serial covariance for the expected one (?garbled OCR notation). (p.428)

### p.429 (actionable)
- [formula/backtest] Roll estimator interpretation: total price-change variance = fundamental variance + bid/ask-bounce variance, the latter proportional to S²; estimate both from total variance and the serial covariance of price changes. (p.429)
- [warning/backtest] Roll model limitation: it predicts only ADJACENT price changes are negatively correlated; if reversion takes longer than one trade, the model UNDERESTIMATES transitory volatility; complex variance-component models (random walk + multi-lag mean-reverting component) are needed for longer-horizon reversion. (p.429)
- [principle/backtest] Ch.20 takeaways: fundamental volatility is necessary for resource allocation; transitory volatility = impatient uninformed liquidity seeking; both transitory volatility and transaction costs are high in illiquid markets; transitory volatility is identified by reversal-induced negative serial correlation. (p.429)

### p.430 (actionable)
- [analysis/backtest] Ch.20 thought questions include: which spread components feed which volatility components; how to measure time-varying volatility; how Roll's estimator changes if spread is itself a random variable with constant mean/variance independent of everything else. (p.430)

### p.431 (skipped)

### p.432 (actionable)
- [principle/system_design] Part VI frame: you cannot manage what you cannot measure; separate the portfolio selection/composition problem from the portfolio implementation problem; few profit-motivated traders consistently outperform the market — most active traders lose by trading too much and paying too much to trade; costs eventually overwhelm informational edge. (p.432)

### p.433 (actionable)
- [principle/microstructure] Transaction costs matter most for frequent or large traders and are, for most active traders, the most significant determinant of total returns; poor speculators usually fail because costs exceed the value of their strategies. (p.433)
- [checklist/microstructure] Who measures costs and why: exchanges (market-quality marketing, evaluating brokers/dealers/specialists); brokers (document performance, best-execution duty — critical when payment for order flow exists); investment sponsors — ERISA/DOL: commissions are fund assets that must be conserved, so trustees audit commission value; regulators — SEC requires market centers (exchanges, ECNs, dealers) to collect and publish highly disaggregated execution-quality data by order type and size. (p.433)

### p.434 (actionable)
- [definition/microstructure] Transaction cost taxonomy: explicit (commissions, exchange fees, taxes, plus desk setup/staffing/running costs), implicit (bid/ask spread paid, price impacts of large trades), and missed trade opportunity costs (unfilled or untimely orders). (p.434)
- [example/microstructure] Missed-opportunity worked example: wanted 100 cotton futures at 65c/lb; placed 64.95 limit that never filled; price rose to 68c; filling at 65.25 would have earned 2.75c/lb = $1,375 per 50,000-lb contract ⇒ $137,500 lost — track opportunity costs to know whether you trade aggressively enough. (p.434)
- [analysis/microstructure] Explicit costs are simple accounting; implicit and opportunity costs need counterfactual benchmarks (what price would have prevailed without the trade; what average price an unfilled order would have gotten), making cost measurement difficult and imprecise. (p.434)

### p.435 (actionable)
- [formula/microstructure] Benchmark cost formula: Estimated Cost = Trade Size x (Trade Price − Benchmark Price) for purchases; (Benchmark Price − Trade Price) for sales; compactly Estimated Cost = Trade Size x Trade Sign x (Trade Price − Benchmark Price), Trade Sign = +1 buy / −1 sell. (p.435)
- [analysis/microstructure] Zero-sum property: estimated costs of all buyers and sellers in a trade sum to exactly zero — liquidity demanders pay costs, liquidity suppliers have negative transaction costs. (p.435)
- [analysis/microstructure] Sell-side paradox: lower transaction costs raise buy-side volume, and increased volume plus falling service costs have RAISED sell-side profits over the long run even as per-trade costs fell. (p.435)

### p.436 (actionable)
- [parameter/microstructure] Common benchmark prices: VWAP; opening price; closing price; average of open/high/low/close; average of bid and ask near trade time. (p.436)
- [definition/backtest] Money flow (technical indicator) = volume on upticks − volume on downticks, read as net aggressive buying vs selling; same trade-signing logic underlies cost studies. (p.436)
- [definition/microstructure] Lee-Ready algorithm: sign a trade by comparing price to the quote — closer to ask ⇒ buyer-initiated; closer to bid ⇒ seller-initiated; at exact midpoint use the tick test (uptick/zero-uptick ⇒ buyer-initiated, else seller-initiated). (p.436)
- [warning/microstructure] Lee-Ready shortcomings: it overstates costs for the average trader (most traders do not exclusively demand liquidity) and cannot detect multi-fill orders — with impact between fills, order cost is underestimated. (p.436)

### p.437 (actionable)
- [definition/microstructure] Effective spread (aka liquidity premium) = 2 x signed difference between trade price and the time-of-trade quotation midpoint (midpoint = average of bid and ask). (p.437)
- [definition/microstructure] Realized spread = 2 x signed difference vs the quotation midpoint observed AFTER the trade — most commonly 5, 10, 15, or 60 minutes later. (p.437)
- [definition/microstructure] Implementation shortfall = transaction cost vs the quote midpoint at the time the portfolio manager DECIDED to trade; popularized by Andre Perold (1988, Journal of Portfolio Management); Jack Treynor called the same idea "paper portfolios" seven years earlier. (p.437)
- [parameter/microstructure] Consultant benchmark map (ca. 2003): Abel/Noser — VWAP; SEI — closing price; Plexus Group — implementation shortfall; TAG (Transaction Auditing Group) — effective spread; Elkins/McSherry (State Street) — average of daily open/high/low/close across a 42-country universe. (p.437)

### p.438 (actionable)
- [formula/microstructure] VWAP = Σ(size_i x price_i) / Σ(size_i), i.e., dollar volume ÷ share volume, weight w_i = size_i/total volume; daily alternatives: opening, closing, or average of open/high/low/close. (p.438)
- [formula/microstructure] Effective spread exactly measures a round trip when the midpoint is static: buying at the ask costs ask − midpoint = half the spread; selling at the bid costs midpoint − bid = half the spread. (p.438)
- [analysis/microstructure] Effective spread equals the quoted spread when trades print at bid/ask; inside-quote fills (price improvement) make it smaller; fills outside the quote (large orders) make it larger; retail market-order traders informally use it to sanity-check their fills. (p.438)
- [definition/microstructure] Realized spread: twice the signed distance from the post-trade midpoint; equals effective spread if the midpoint is unchanged; smaller when quotes move in response to aggressive trades. (p.438)

### p.439 (actionable)
- [principle/microstructure] Spread decomposition identities: quoted spread − effective spread = price improvement dealers give; effective spread − realized spread = dealers' losses to well-informed traders. (p.439)
- [definition/microstructure] Paper portfolio = imaginary portfolio of what you would have done; implementation shortfall = value difference between the actual and the paper portfolio; the decision-time quote midpoint is a naive best estimate of value at decision time, so paper portfolios usually outperform actual ones. (p.439)
- [formula/microstructure] Implementation shortfall split: if the order (partially) filled, cost = total filled size x signed(average trade price − decision-time midpoint); the unfilled part = unfilled size x (current price − benchmark) = missed trade opportunity cost. (p.439)
- [warning/backtest] Paper-portfolio cost assumptions are decisive: too low ⇒ adopt unprofitable strategies; too high ⇒ reject profitable ones; standard practice assumes midpoint + premium on buys and midpoint − discount on sells, calibrated from cost studies. (p.439)
- [analysis/microstructure] Sponsors who only get daily share-weighted average price reports must use daily benchmarks; VWAP answers whether they beat the average trader that day. (p.439)

### p.440 (actionable)
- [rule/microstructure] Data-requirement property: daily-benchmark estimates are cheap (daily summaries only); quotation-midpoint estimates need intraday trades and quotes. (p.440)
- [definition/backtest] Noise property: estimates should be unaffected by random events unrelated to implementation (late-day bad news makes a good morning buy look terrible vs the closing benchmark); the farther the benchmark in time from the trade, the noisier — effective spread (contemporaneous) is the least noisy; daily open/close benchmarks are noisier than averages, and all daily benchmarks share one price across the day's trades. (p.440)
- [analysis/microstructure] Trade-timing property: managers giving brokers timing discretion expect them to exploit short-term predictable moves (sell immediately when prices are high after uninformed buying; wait on buys); brokers paid only on completed trades prefer filling to waiting. (p.440)

### p.441 (actionable)
- [rule/backtest] Timing-measurement property: the effective spread is nearly useless for evaluating broker timing; estimators measure timing best when the benchmark is independent of trade time, or (like realized spread) when the trade-to-benchmark interval is long. (p.441)
- [warning/backtest] Accuracy vs timing power trade-off: accurate estimates need close benchmarks; timing detection needs distant ones — hence timing effects must be measured across MANY trades. (p.441)
- [checklist/backtest] Bias checklist (21.4.4): order splitting; trading decisions conditioned on past price changes; informed trading; broker awareness that it is being measured. (p.441)

### p.442 (actionable)
- [rule/microstructure] Split-order property: cost estimators should measure the WHOLE order's cost, not the sum of apparent per-piece costs; the last piece is usually the most expensive because earlier pieces moved the market. (p.442)
- [example/microstructure] Split-order numeric example: 4,000-share buy in two 2,000-share lots — first at 30.10 (quote 30 bid/30.10 ask), second at 30.20 (quote 30.10/30.20); liquidity premium is 0.05/share ($200) on each, but the second trade was truly costlier because the first trade's impact raised the quotes it traded against. (p.442)
- [warning/microstructure] VWAP bias for large orders: if the trader was the day's only buyer, VWAP cost = 0 (his trades ARE the average) despite paying the spread and impact — VWAP underestimates large-order costs whenever the order's impact feeds the benchmark. (p.442)

### p.443 (actionable)
- [rule/microstructure] Split-order rule: bias arises when the benchmark depends on the filling trades — effective spread and VWAP underestimate total cost; implementation shortfall (benchmark set BEFORE impact) is immune: with decision midpoint 30.05, the example order costs 5c/share + 15c/share = 10c/share = $400 total. (p.443)
- [example/microstructure] Closing-price benchmark pathology: if the market closes at 30.20, closing-benchmark costs are −10c/share + 0 = −$200 (looks like profit); it is a $200 unrealized profit, but realizing it costs the spread — selling 2,000 at 30.10 (30.10/30.20) then 2,000 at 30.00 (30.00/30.10) locks a 10c/share = $400 round-trip loss. (p.443)
- [analysis/backtest] Momentum/contrarian bias: momentum traders (buy after rises, sell after falls) OVERestimate costs vs the opening benchmark (their buys happen when the open is low relative to trade price, sells when the open is high); contrarians UNDERestimate; bias hits opening-price benchmarks and, less severely, VWAP. (p.442)

### p.444 (actionable)
- [rule/backtest] Informed-trader bias: prices rise after informed buys and fall after informed sells, so post-trade benchmarks UNDERestimate informed traders' costs (they measure smaller realized than effective spreads); underestimation is worst for closing/VWAP benchmarks and for short-lived information. (p.444)
- [definition/microstructure] Gaming = brokers arranging trades to optimize their measured evaluation instead of delivering best execution; classic effective-spread game: only offer liquidity (buy at bid, sell at ask) and chase the market when it moves away — estimated costs are always negative but service is poor, because the benchmark moves with the market so waiting is never penalized. (p.444)
- [example/microstructure] Opening-benchmark game: near day-end buy order — fill immediately if prices fell during the day; hold overnight if prices rose so a high-priced buy never lands on a low-open day. (p.444)

### p.445 (actionable)
- [rule/microstructure] Gaming mitigations: measure VWAP over a longer window (week around the trade) to reduce the value of delaying; but longer windows add noise. (p.445)
- [warning/microstructure] Benchmark-mimicry games: spread fills across the day to land average price ≈ VWAP, or execute only at the close to show zero cost vs a closing benchmark. (p.445)
- [principle/microstructure] Implementation shortfall CANNOT be gamed because its benchmark is fixed before the broker receives the order. (p.445)
- [analysis/microstructure] What each benchmark measures: contemporaneous midpoint = execution quality vs quotes (blind to cumulative split-order impact and timing skill); late benchmarks capture impact/timing but also portfolio-composition skill; pre-decision benchmarks are split-immune but pick up composition decisions conditioned on past prices. (p.445)
- [principle/microstructure] Estimator selection rule: with unlimited data budget, implementation shortfall is best (subject to none of the listed biases); retail uses effective spread (roughly unbiased for small orders); sponsors lacking order-timing data use VWAP despite its bias/gaming/noise. (p.445)
- [rule/backtest] Averaging over many transactions improves reliability but fixes neither bias nor gaming; broker comparisons are meaningful only across similar trading problems — otherwise difficult-problem brokers look unproductive. (p.445)

### p.446 (actionable)
- [table/microstructure] Table 21-1 "Properties of Transaction Cost Price Benchmark Estimators" — TEXT LAYER SEVERELY GARBLED (?garbled). Recoverable fragments: rows for effective spread/liquidity premium, realized spread (interval after transaction), implementation shortfall, VWAP/daily benchmarks, open/close benchmarks; columns on data needs, noise, and biases; legible cell fragments include "Underestimates" (split-order costs), "overestimate costs", "underestimate", "No bias if order [filled at t]", "Trade only at t" (gaming cells). Content is fully reconstructed from pp.440-445 prose. (p.446)

### p.447 (actionable)
- [formula/microstructure] Average absolute transaction price change: exactly equals the bid/ask spread when quotes are constant and trades print only at bid/ask; in practice UNDERestimates when quotes move in increments smaller than the spread and OVERestimates otherwise; trimming very small and very large price changes improves it. (p.447)
- [formula/microstructure] Serial-covariance logic: negative serial covariance of price changes (average product of adjacent changes) signals transaction costs, since efficient prices should show zero serial covariance absent costs; Roll's estimator: Effective Spread = 2 x sqrt(−SCov). (p.447)
- [warning/backtest] Roll estimator unbiasedness requires: large sample; aggressive buyers and sellers arriving at random with equal probability; effective bid/ask changes uncorrelated with the trader sequence; violations bias it DOWNWARD — use only when quotation data are unavailable. (p.447)
- [analysis/microstructure] Order-flow models: regress price changes on SIGNED trade size (side identified via Lee-Ready) to estimate the price effect of aggressive trading directly. (p.447)

### p.448 (actionable)
- [formula/microstructure] Glosten-Harris spread-component model (box): observed price P_t = V_t + Θ_t where Θ_t = a·Q_t + b·Q_t·Size_t (transitory cost = FIXED part a per trade-sign + PROPORTIONAL part b per signed size), and ΔV_t = A·Q_t·Size_t + ε_t (permanent/adverse-selection impact proportional to signed size; ε_t = non-order-flow value news). (p.448)
- [formula/microstructure] Glosten-Harris regression: ΔP_t = A·(Q_t·Size_t) + a·ΔQ_t + b·Δ(Q_t·Size_t) + ε_t — regressors are signed size, change in trade sign, change in signed size; OLS properties make the error uncorrelated with regressors, matching its information interpretation; estimated A, a, b price the permanent and transitory components of any trade; interpretable as a benchmark model whose benchmark is unobserved fundamental value. (p.448)

### p.449 (actionable)
- [example/microstructure] Missed-trade opportunity example: decided to sell 100,000 DINE at midpoint $1.00; limit filled only 30,000; price now $0.82; implementation-shortfall opportunity cost = 70,000 x 18c = $12,600. (p.449)
- [warning/backtest] Opportunity-cost measurement depends on the measurement DATE (if DINE returns to $1.00 a week later, measured cost = 0) and on the counterfactual (selling 100,000 at $1.00 and rebuying at $0.82 would have earned $18,000). (p.449)
- [rule/backtest] Practice: measure opportunity costs at a fixed interval after the decision or after abandoning the order — one day, one week, or one month. (p.449)
- [warning/sizing] Order-size reasonableness gate: an unfilled 4,000,000-share sell order (10% of shares outstanding, 50x the 80,000-share ADV) yields a $714,600 "opportunity cost" that is absurd — the trade was never realistically executable; size the counterfactual to what could actually have traded. (p.449)

### p.450 (actionable)
- [definition/microstructure] Plexus decomposition of implementation shortfall: manager timing (aka system/model timing) = signed difference from decision price (usually prior day's close) to desk submission; trader timing = signed difference from desk submission to broker release, measured per part when the desk splits; market impact = signed difference from broker release to execution price (intraday, per trade); missed trade opportunity = signed difference from decision price to the price 30 trading days after the decision, on the unfilled part. (p.450)
- [parameter/microstructure] Plexus "Iceberg of Transaction Costs" magnitudes (institutional equity clients): 12 bps commissions + 20 bps market impact visible above water; 53 bps timing + 16 bps missed trades hidden below; hidden costs exceed visible costs; the four components sum to total implementation shortfall. (p.450)
- [warning/microstructure] Cost-category shifting trap: visible costs can appear reduced merely by migrating into timing categories — measure all four components together. (p.450)

### p.451 (actionable)
- [rule/sizing] Aggressiveness balance rule: trade more aggressively when the extra transaction costs are less than the opportunity costs saved; trade less aggressively when the saved costs exceed the added opportunity costs; most traders assume marginal = average costs, but marginal transaction costs should be estimated from the LAST fills of the order. (p.451)
- [rule/microstructure] Explicit prediction inputs: contractual commissions/fees plus displayed liquidity — trading less than displayed size gives a confident UPPER bound on impact (assuming you can access the liquidity first). (p.451)
- [checklist/microstructure] Why displayed liquidity understates true liquidity: fear of front runners; preserving option values; protecting proprietary information about values/positions; avoiding price-discriminating or informed counterparties — so estimate the liquidity hiding behind displayed liquidity. (p.451)

### p.452 (actionable)
- [warning/regime] Cost prediction from past orders is valid only when liquidity conditions are stable; substantial evidence says liquidity varies through time — model that variation. (p.452)
- [checklist/backtest] Transaction-cost prediction regressors: ORDER — size and price placement (large and aggressive ⇒ higher costs); CONTEMPORANEOUS MARKET — bid/ask spread, displayed size (width/depth), recent volume, recent price changes (momentum), money flow (uptick vs downtick volume); GENERAL MARKET — average volume and volatility (low costs in active, stable markets), with market capitalization as the standard liquidity proxy (large firms more liquid). (p.452)

### p.453 (actionable)
- [rule/system_design] Strategist-trader interface: strategists must state WHY they are trading and give price limits reflecting the information's value; short-term information ⇒ trade aggressively and willingly pay substantial costs rather than miss the trade. (p.453)
- [principle/system_design] Incentive design: joint contracts rewarding total performance beat contracts that try to separately reward strategist vs trader contributions when those contributions cannot be disentangled. (p.453)
- [checklist/microstructure] Uses of cost data: verify commission value from brokers; balance transaction vs opportunity costs to optimize submission; confirm strategies are profitable after implementation; measurement is noisy but still valuable. (p.453)
- [principle/system_design] For many managers, cutting implementation costs improves performance more than the same effort spent improving selection. (p.453)

### p.454 (actionable)
- [checklist/microstructure] 21.10 closing points: transaction costs lower performance; missed trade opportunity costs can exceed transaction costs; measurement requires benchmarks and many trades; informed trading, contrarian trading, order splitting, and gaming bias estimates; brokers game by deferring trades or mimicking benchmarks; buy-side costs = sell-side revenues; good managers price transaction costs into composition decisions. (p.454)
- [analysis/backtest] Ch.21 thought questions include the ask-benchmark/bid-benchmark variant of implementation shortfall and the relation between opportunity costs and transaction costs at optimum aggressiveness. (p.454)

### p.455 (actionable)
- [principle/portfolio] Speculation gate: successful speculators must predict prices well enough to beat the market on average; the most important decision is WHETHER to trade; unsuccessful speculators should stop and hold index funds instead; likewise the most important sponsor decision is whether to employ active managers at all. (p.455)
- [definition/portfolio] Passive managers buy and hold; the most common passive strategy is index replication of a broad market index. (p.455)

### p.456 (actionable)
- [warning/portfolio] Past performance does not necessarily predict future returns; misunderstanding this likely causes more trading losses than any other trader mistake. (p.456)
- [analysis/portfolio] Performance decomposes into management quality + unpredictable macro factors (rates, economic activity, productivity, exchange rates) + micro factors (industry supply/demand, technology, government intervention) + firm-specific events; investment policies can also force exposure or avoidance that helps or hurts. (p.456)

### p.457 (actionable)
- [example/risk] Sizzler E. coli case (July 2000): 42 patrons infected in Milwaukee, 17 hospitalized, one child died; stock fell 35% on lawsuit/reputation fears; well-researched buyers were simply unlucky — some shocks are unpredictable however good the analysis. (p.457)
- [analysis/portfolio] "A rising tide lifts all boats": fully-invested portfolios track the market regardless of skill — market rallies mask bad management, declines mask good management; evaluations must strip out market and other non-manager factors. (p.457)

### p.458 (actionable)
- [table/psychology] Luck x skill quadrant table: skilled+lucky = Blessed; unskilled+lucky = Insufferable; skilled+unlucky = Cursed; unskilled+unlucky = Doomed — luck is random, so no skill/luck relation exists. (p.458)
- [principle/portfolio] Relative performance evaluation beats absolute evaluation: benchmarks represent expected performance without active management, isolating the manager's contribution. (p.458)
- [definition/portfolio] Total return = % change in portfolio value, including cash/security inflows (dividends, interest, securities-lending fees) and outflows (commissions, management fees, margin interest, borrow fees, short dividends) and all variation margin on futures/options/swaps/short positions. (p.458)
- [definition/portfolio] Internal rate of return (IRR) = the compounded rate a savings account would need to replicate the portfolio's capital flows (beginning/ending balances matched); approximately a time- and value-weighted geometric average of returns between capital flows; use when investors add/withdraw money. (p.458)

### p.459 (actionable)
- [example/validation] Beardstown Ladies audit: claimed 23.4% average annual return for the 10 years ending 1993; recomputed with Price Waterhouse = 9.1% vs S&P 500's 14.9% — an ~6%/yr underperformance hidden by wrong return math (likely failure to account for regular contributions or a 2-year vs 10-year mixup); always audit claimed returns. (p.459)
- [definition/portfolio] Holding period return = what $1 invested at the start of the period would have become, assuming distributions are reinvested; differs from IRR when capital flows are not pro rata across owners. (p.459)

### p.460 (actionable)
- [warning/portfolio] Never sum arithmetic returns: +100% then −50% sums to +50% but the true holding-period return is 0%; compute geometrically (add 1 to each return, multiply, subtract 1). (p.460)
- [example/portfolio] ProFunds UltraOTC: −94.7% from March 10, 2000 to April 4, 2001, then +95.6% to May 2, 2001; $10,000 became $1,037 — "symmetric" percentage moves are not symmetric in wealth. (p.460)
- [definition/portfolio] Current yield = income (interest + dividends) ÷ portfolio value (e.g., $10M dividends on $100M = 10%); capital gains return = total return − current yield; the split matters when ordinary income and gains are taxed differently; a portfolio's asset yield can differ from the yield its owners receive. (p.460)
- [analysis/portfolio] Valuation of illiquid holdings uses last trade price or bid/ask midpoint; infrequently traded instruments need comparable-sales estimates (real estate appraisals, similar bonds) — a major source of evaluation noise. (p.460)

### p.461 (actionable)
- [warning/portfolio] Value-smoothing detection: managers of illiquid-asset funds may lag markdowns to look stable; forced sales on withdrawals reveal the gap; reported returns that show POSITIVE serial correlation indicate smoothing (and hidden risk). (p.461)
- [parameter/portfolio] AIMR-PPS (Association for Investment Management and Research performance presentation standards): mandated comparable presentation because exotic contracts, infrequently traded instruments, FX, and complex ownership structures let reasonable people differ on the same data. (p.461)
- [definition/portfolio] Market-adjusted return = portfolio return − corresponding market index return; better than raw returns for most purposes. (p.461)
- [definition/portfolio] Beta = market-risk sensitivity (beta 0.5 ⇒ 0.5% move per 1% market move); portfolio beta = value-weighted average of security betas; value-weighted average beta across all securities = 1. (p.461)

### p.462 (actionable)
- [table/portfolio] Table 22-1 Common benchmark indexes: large-cap US — S&P 500, S&P 100, Russell 1000, NYSE Composite; small-cap US — Russell 2000, Wilshire Small Cap 1750; total US market — Russell 3000, Wilshire 5000; utilities — Dow Jones, S&P, NYSE utility indexes; oil — CBOE OIX, AMEX XOI; large-cap US tech — Nasdaq 100, Merrill Lynch 100 Technology, Goldman Sachs Technology Industry Composite; Germany — DAX; London — FTSE 100; Tokyo — TOPIX, Nikkei 225; France — CAC 40; Europe — MSCI Europe; world — MSCI World; SE Asia — MSCI Pacific Free; commodity futures/some hedge funds — LIBOR, Goldman Sachs Commodity Index, 3-month T-bill yields; IG US corporates — Lehman Brothers Corporate Intermediate, Merrill Lynch Long-term Corporate; high yield — Lehman Brothers High Yield, CSFB High Yield, Merrill Lynch High Yield Master; US municipals — Lehman Brothers Municipal; money market — 6-month T-bill yields, Merrill Lynch 6-month T-bill Index. (p.462)

### p.463 (actionable)
- [analysis/portfolio] Beta exposure effect: low-beta portfolios underperform rising markets and outperform falling ones; high-beta portfolios do the opposite — strip this out before judging selection skill. (p.463)
- [formula/portfolio] Realized alpha (risk-adjusted excess return) = raw portfolio return − (average portfolio beta x market return); tests selection skill after removing market risk. (p.463)
- [definition/portfolio] Market timing = changing portfolio beta to exploit market-direction forecasts; lower beta via selling into cash, swapping high-beta for low-beta assets, selling index futures, buying puts, selling calls, or short selling; raise beta by the opposites. (p.463)
- [rule/backtest] Compute risk-adjusted returns FREQUENTLY using the CONCURRENT beta (beta changes whenever assets are swapped); market-timing return = beta x market return − market return. (p.463)

### p.464 (actionable)
- [formula/portfolio] Return decomposition: Raw Return = (Raw Return − Beta x Market Return) + (Beta x Market Return − Market Return) + Market Return = Excess Return + Market Timing Return + Market Return; attributes performance to the market, timing skill, and everything else (selection); extends to multifactor models — most common extra equity factors are firm size and expected growth. (p.464)
- [definition/portfolio] Buy-and-hold benchmark = return of the beginning-of-period portfolio had the manager not traded — a direct manager-contribution measure, but it only credits in-period performance: multi-year ideas get no credit after year one, biasing managers toward short-term ideas and year-end delays. (p.464)
- [rule/backtest] Fix for buy-and-hold benchmark bias: benchmark each trade as if executed ONE YEAR later, so every trade gets a full year of evaluation. (p.464)
- [analysis/regime] Regulation FD (SEC, 2000): material information disclosed to any outsider must be disclosed publicly immediately — destroyed the informational edge of interview-skilled managers, so their past performance stopped predicting. (p.464)

### p.465 (actionable)
- [checklist/portfolio] Three conditions for past performance to predict future returns: (1) past performance reflected SKILL, not luck; (2) those skills will still generate good returns (skills can be regime-dependent — bull-market skills may fail in bears); (3) the manager STILL has the skills (staff departures, lost resources, aging). If any fails, prediction fails — verify all three before extrapolating. (p.465)
- [analysis/backtest] Skill-detection methods: analytic (identify the actual skills behind performance — hard) vs statistical (show luck alone cannot explain performance); most people skip verification entirely, and past→future prediction is notoriously imprecise. (p.465)
- [analysis/psychology] Evolutionary hardwiring: natural selection rewarded learning from the past, so humans are biased to assume performance persists. (p.465)

### p.466 (actionable)
- [empirical/portfolio] Fund-persistence evidence: essentially NO correlation between best-performing funds one year and the next; good past performers are about equally likely as poor ones to be good future performers; ONLY the very worst funds persist at the bottom (overtrading + high management fees persist). (p.466)
- [empirical/backtest] Robustness of non-persistence: holds for equity funds, bond funds, and commodity pools; uniform across years and countries; similar quarterly or monthly; insensitive to the top-fund criteria — statistical prediction of future performance from past returns is unreliable. (p.466)
- [analysis/portfolio] Why skill is hard to see: informed competition keeps prices informative and caps even skilled managers' average returns; unpredictable factors swamp management value in short samples. (p.466)

### p.467 (actionable)
- [definition/backtest] Skill t-test: ratio of the manager's average market-adjusted return to the standard error of the mean; a large t-ratio means luck alone probably cannot explain the returns. (p.467)
- [parameter/backtest] t-test calibration: under no skill, P(t > 1.64) = 5% (one-sided) ⇒ 95% confidence test; critical value 1.31 for 90% confidence; 0 for 50% confidence (luck alone gives positive market-adjusted returns 50% of the time); significance level = 1 − confidence level. (p.467)

### p.468 (actionable)
- [parameter/backtest] Historical skill ceiling: most professional managers would be delighted to beat the market by 2%/year; Warren Buffett beat the market by an average 11.8%/year over 36 years through 2000 but 6.8%/year over 1991-2000; Peter Lynch beat it by 12.7%/year over 13 years at Fidelity Magellan but 5.1%/year in his last five; assume typical skilled-manager edge = 2%/year. (p.468)
- [formula/backtest] Market-adjusted return standard deviation: σ_adj = sqrt(σ_port² + σ_mkt² − 2ρ·σ_port·σ_mkt) (?garbled OCR; standard identity consistent with printed formula); with typical diversified parameters σ_port = 16%, σ_mkt = 14.5%, ρ = 0.9 ⇒ σ_adj = 7.0%/year. (p.468)
- [checklist/backtest] t-test power factors: power rises as confidence level falls; rises with true skill; falls as luck's share of returns rises; rises with years of data (luck washes out). (p.468)

### p.469 (actionable)
- [table/backtest] Table 22-2 — Power of the standard one-sided t-test (monthly returns, annual σ_adj = 7.0%): true skill 0% ⇒ power = confidence level (50/75/95) for any number of years; skill 2%: confidence 50% ⇒ power 61% (1yr), 74% (5yr), 82% (10yr); confidence 75% ⇒ 34/48/59; confidence 95% ⇒ 8/15/23. Skill 4%: confidence 50% ⇒ 71/90/96; 75% ⇒ 45/72/87; 95% ⇒ 12/35/56. (p.469)
- [warning/backtest] Headline result: at 95% confidence, detecting a 2%-skill manager takes luck-resistant sample sizes — only 15% power with 5 years of monthly data, 23% with 10 years. (p.469)
- [rule/backtest] Confidence/power trade-off: a 75%-confidence test mislabels an unskilled manager as skilled 1 time in 4 and still finds skilled managers only 48% (5yr) to 59% (10yr) of the time. (p.469)

### p.470 (actionable)
- [warning/backtest] One year of data: the probability of correctly identifying a truly skilled manager is under 10% in ANY test that does not regularly mislabel unskilled managers as skilled — last year's return is essentially worthless for judging skill. (p.470)
- [table/backtest] Table 22-3 — Years of monthly data required (σ_adj = 7.0%/yr): skill 2%/yr — confidence 50%: 0 / 6 / 33 years for power 50/75/95%; confidence 75%: 0 / 22 / 66; confidence 95%: 0 / 66 / 132. Skill 4%/yr — confidence 50%: 0 / 2 / 8; confidence 75%: 0 / 6 / 17; confidence 95%: 0 / 17 / 33. Example: 75% confidence + 75% power at 2% skill needs 22 YEARS. (p.470)
- [rule/backtest] Coin-flip baseline: a 50%-confidence test detects skilled managers only 74% (5yr) to 82% (10yr) of the time vs 50% for a coin flip — statistical skill detection needs more data than usually available. (p.470)
- [principle/portfolio] Choosing confidence/power by use case: when a false "skilled" label is costly (you would invest with an unskilled manager), set confidence high; this reasoning is the statistical argument for indexing. (p.470)

## Chunk stats
entries=318 figures=10 actionable=93 skipped=1 needs_ocr=[419,428,446]

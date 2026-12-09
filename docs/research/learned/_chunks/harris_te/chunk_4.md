# chunk_4 pages 283-376

Source: Larry Harris, "Trading and Exchanges: Market Microstructure for Practitioners" (Oxford University Press, 2003), pdf pages 283-376. Page cites below are pdf pages.

## Coverage
- actionable: 92 pages (283-288, 291-334, 335-350, 351-359, 360-376)
- skipped: 2 pages (p.289 blank except watermark URL; p.290 Part III divider "Liquidity Suppliers" — chapter-preview text only)

## Distilled notes

### p.283 (actionable)
- [exception/risk] Convicting bluffers of manipulation requires proof they knowingly spread false information or ran wash trades; manipulative-intent testimony is rare, so bluffing is hard to prosecute (p.283).
- [principle/microstructure] Liquidity suppliers who do not know fundamentals price by supply and demand: prices should rise when liquidity demanders are net buyers and fall when they are net sellers — a rule bluffers can exploit by manipulating observed flow (p.283).
- [example/microstructure] Worked bluff with size-dependent impact: suppliers move prices 10 cents per 100 contracts for 1,000-contract orders but only 5 cents per 100 for 500-contract orders; a bluffer buys 4,000 contracts in four 1,000-lots then sells eight 500-lots (contract = 1,000 units; start price 10; buys at 11–14, avg 12.5; sells 13.75 down to 12, avg 12.875); profit = 4,000 × 0.375 × 1,000 units = 1.5 million dollars (p.283).
- [warning/microstructure] Bluff-damage tell: a fully offsetting round trip that still leaves the last price (12) far from the start price (10) proves suppliers set prices inconsistently with supply-and-demand principles (p.283).

### p.284 (actionable)
- [example/microstructure] Symmetric short-side bluff also earns 1.5 million dollars: four 1,000-contract sales then eight 500-contract covers, with price falling 10 → 8 (p.284).
- [rule/microstructure] Anti-bluff discipline: liquidity suppliers must adjust prices up or down at the same rate per quantity traded regardless of whether quantities are large or small (p.284).
- [example/microstructure] With a uniform impact rate (10 cents per 100 contracts for any size), the same buy-then-sell sequence loses 3 million dollars (avg buy 12.5 vs avg sell 11.75; identical loss for the sell-first sequence) (p.284).
- [rule/microstructure] Splitting volume into small trades cuts bluff losses: 100-contract lots, 40 buys then 40 sells, lose only 0.4 million dollars because small trades move prices less (p.284).
- [principle/microstructure] Bluffs profit only when buy and sell price impacts differ: buy first then sell if selling has less impact; sell first then buy if buying has less impact (p.284).

### p.285 (actionable)
- [figure/microstructure] Fig 12-1 (price vs position; arrow slope = price impact per unit traded): bluffing when buys B1,B2 have more impact per unit than sells S1,S2; buy first, sell later; profitable because average buy price < average sale price (p.285).
- [figure/microstructure] Fig 12-2: mirror case — sells S1,S2 have greater impact per unit than buys B1,B2; sell first, buy later; profitable because average sale price > average buy price (p.285).

### p.286 (actionable)
- [figure/microstructure] Fig 12-3: equal buy/sell impact per unit makes bluffing unprofitable — average buy price exceeds average sale price, with per-unit loss marked on the chart (p.286).
- [rule/microstructure] Full impact-discipline conditions when counterparties cannot be identified: equal (opposite) impact per quantity for buys and sells; the same rate for fast and slow order arrival; the same regardless of when and how orders arrived — otherwise bluffers can arrange profitable sequences (p.286).
- [warning/microstructure] Bluffing is transaction-intensive; commissions and spreads can significantly reduce manipulation profits, so even bluffers must control transaction costs (p.286).

### p.287 (actionable)
- [table/psychology] Table 12-3 bluffing techniques and legality: rumormonger spreading false fundamental information (illegal in most jurisdictions; easy to prosecute if caught); rumormonger presenting true information to cause misinterpretation (questionable legality; intent hard to prove); price manipulator arranging legitimate trades to change value opinions (questionable legality; very hard to prove intent); wash trades with confederates (illegal in most jurisdictions; easy if caught) (p.287).
- [principle/psychology] Traders most vulnerable to bluffers are momentum traders and liquidity suppliers — both trade in response to trades they observe, which bluffers can stage (p.287).
- [principle/entry] Value traders can call a bluffer's bluff: trading against displaced prices makes bluffs hard to control and failed bluffs very expensive for the bluffer (p.287).
- [checklist/psychology] Ch-12 key points: bluffers fool traders into offering liquidity unwisely and hope to pass as informed; profitable when buy/sell impacts differ and costs are small; bluffing destabilizes prices; large value traders can break bluffs (p.287).

### p.288 (actionable)
- [analysis/psychology] Ch-12 review questions flag applied vulnerabilities: bluffing's effect on price efficiency/volatility/serial correlation, why bluffers target growth over value stocks, squeeze risk faced by short-selling value traders, and the effect of 24-hour trading on bluffing (p.288).

### p.291 (actionable)
- [definition/microstructure] Dealers are merchants who profit by buying low and selling high; they supply liquidity so other traders can trade when they want to trade (p.291).
- [definition/microstructure] Dealers buy from and sell to their clients; distributors buy from suppliers and sell to clients — traders act as distributors in new-issue work and large block distribution (p.291).
- [checklist/system_design] Universal dealer problems regardless of instrument: set prices, market services to acquire clients, manage inventories, and avoid trading with better-informed traders (p.291).
- [condition/risk] Dealer losses concentrate when market conditions force them to sell low or buy high — typically after trading with informed traders (p.291).
- [definition/microstructure] Dealers are passive traders: they trade when others want to, so they must be careful how and to whom they offer liquidity (p.291).
- [definition/entry] Immediacy — the ability to buy or sell quickly when desired — is the liquidity service dealers sell; the buy-low/sell-high price difference compensates for it (p.291).

### p.292 (actionable)
- [principle/entry] All traders must understand dealer behavior because dealer decisions affect anyone deciding whether to take or offer liquidity (p.292).
- [definition/microstructure] Dealer aliases: scalpers, day traders, locals, market makers (futures exchanges); specialists or market makers (stock and options exchanges) (p.292).
- [definition/entry] Individuals submitting limit orders via internet brokers act as dealers without recognizing it, so they may not appreciate the risks they bear (p.292).
- [definition/system_design] Some markets register dealers who must supply liquidity in exchange for special privileges (p.292).
- [definition/microstructure] Spread traders profit exclusively from buying at the bid and selling at the ask; position traders speculate — in intensely competitive markets dealers must speculate successfully to stay in business (p.292).
- [principle/psychology] Dealer speculation tools: inferring why traders demand to trade, and quote-matching strategies that capture the option values of visible limit orders (p.292).

### p.293 (actionable)
- [definition/microstructure] Bid price = dealer's buy price; ask (offering) price = dealer's sell price; bid/ask spread = ask − bid; narrow/tight when close, wide when far apart (p.293).
- [definition/microstructure] "Take the offer" = buy from a quoted seller; "hit the bid" = sell to a quoted buyer (p.293).
- [rule/microstructure] Buy-at-bid/sell-at-ask quoting is profitable only if dealers fill both sides without changing prices — difficult because buy/sell volumes are unequal and unforeseen price changes are common (p.293).
- [definition/microstructure] Realized spread = difference between the prices dealers actually buy and sell; realized spreads are often smaller than quoted spreads (p.293).
- [example/microstructure] Realized-spread arithmetic: Dell quotes 35.0 bid / 35.3 ask (0.3 spread); a client sells at 35.0; bad news forces the bid down to 34.6 and ask to 34.9; a buyer takes 34.9; round-trip realized spread = 34.9 − 35.0 = −0.1 — a loss from holding through the value drop (p.293).
- [definition/microstructure] Two-sided market = quoting both bid and ask; one-sided market = quoting one side; dealers aggressively price only their preferred side (high aggressive bid + high uncompetitive ask when wanting to buy; both low when wanting to sell) (p.293).
- [definition/microstructure] Inside spread = highest bid − lowest ask; usually much narrower than the average dealer spread and no wider than the narrowest individual dealer spread (p.293).
- [definition/microstructure] Firm quotes obligate trading at quoted (firm) prices up to a dealer-specified maximum quantity; soft quotes can be revised or refused — mere indications of interest (p.293).
- [condition/risk] Successful dealers tolerate risk well but dislike bearing it; many dealers have gone bankrupt on risks that failed, so they demand compensation for large risk-bearing (p.293).

### p.294 (actionable)
- [figure/microstructure] Fig 13-1: inside-spread construction in RobertsonBooks.com — price scale 99.9–100.8 with five dealers' two-sided quotes plotted; best bid Teri 100.3, best offer Charles 100.4 → 10-cent inside spread vs each dealer's own 50-cent spread (p.294).
- [table/microstructure] Table 13-1 dealer quotes: Charles 99.9/100.4; Cheryl 100.0/100.5; Goldie 100.1/100.6; Larry 100.2/100.7; Teri 100.3/100.8 (p.294).
- [rule/session] Quote firmness regimes: corporate bond and some FX dealers quote only on request with limited-life quotes; quote-driven stock markets (e.g., Nasdaq) require registered dealers to post continuous firm two-sided prices (p.294).
- [parameter/microstructure] Firm quotes carry bid sizes and ask sizes = maximum quantities the dealer must trade at quoted prices; dealers often agree to larger sizes on request (p.294).
- [definition/session] Oral futures markets: shouted bids/offers are good "only for as long as the breath is warm" — traders must hit or take immediately (p.294).
- [condition/session] Quote lifetimes are short in actively traded markets with volatile prices or narrow spreads (p.294).
- [analysis/microstructure] Dealers frequently trade at better-than-quoted prices; better prices go to smaller customers, more active customers, and customers believed uninformed about fundamental values (p.294).
- [definition/microstructure] Net price basis: institutions trading directly with dealers pay no explicit commissions; fees are embedded in the bid and ask (p.294).

### p.295 (actionable)
- [definition/microstructure] Price improvement = executions at better than the quoted prices; brokers may expect it in some markets (p.295).
- [definition/microstructure] Order preferencing = a broker directs an order to a specific dealer; stable broker-dealer relationships lower total trading costs (Nasdaq-style) (p.295).
- [definition/microstructure] Wholesalers = dealers trading primarily with traders introduced by retail brokers, usually under preferencing relationships (p.295).
- [rule/entry] Negotiation discipline: ask for a two-sided quote before disclosing buy/sell intent — essential in thin-dealer markets where a known buyer or seller would be exploited (p.295).
- [definition/microstructure] A dealer's order flow is the stream of trade requests other traders make of the dealer (p.295).
- [checklist/microstructure] Order-flow attraction tools: quoting aggressive prices, showing large sizes, high-quality service at low prices, advertising, marketing relationships, and buying order flow (p.295).
- [rule/microstructure] Large-size quotes attract large traders; where quotes are not public or price improvement is common, reputation for good prices/service/size substitutes for posted quotes (p.295).

### p.296 (actionable)
- [checklist/microstructure] Relationship-building services that attract client flow: market information, research, training, electronic order-routing and accounting systems, and extensive entertainment (Super Bowl, NBA finals, NCAA Final Four, World Series) (p.296).
- [empirical/microstructure] Payment for order flow: U.S. payments currently average less than 1 cent per share; past highs about 3 cents per share for certain stocks; paying dealers typically buy only market orders; deals may be nonpecuniary services or reciprocal flow (p.296).
- [definition/microstructure] Payment for order flow = dealers acquiring order flow by buying orders from brokers who collect them (p.296).
- [checklist/microstructure] The core dealer quotation decisions: where to place bid and offer prices, what spread to set, and what sizes to quote — placement is the most important and most difficult (p.296).
- [definition/risk] Dealer inventory = current position (long or short) in traded instruments; rises when dealers buy more than they sell; drops when traders buy from dealers and rises when traders sell to them (p.296).
- [definition/risk] Target inventory = the position the dealer wants; inventory imbalance = actual inventory minus target inventory (p.296).
- [condition/risk] If long and short positions are equally costly to create and hold, a pure dealer's target inventory is zero; where shorts cost more to create or hold, dealers try to hold positive inventories (p.296).

### p.297 (actionable)
- [condition/portfolio] Dealer targets reflect side objectives: dealers who also speculate run long target inventories when they think instruments undervalued or when they anticipate excess demand (p.297).
- [warning/risk] Inventory blowups: when imbalances exhaust capital for purchases or short sales, the clearing party forces liquidation; with losses the dealer may go bankrupt (p.297).
- [rule/microstructure] Inventory control via quotes: to decrease inventory — lower bid and ask prices, decrease bid sizes, raise ask sizes; to increase — raise both prices, increase bid sizes, decrease ask sizes (p.297).
- [rule/microstructure] Fast rebalancing demands liquidity from others (buy at their ask, sell at their bid); it solves the inventory problem quickly but produces negative realized spreads (p.297).
- [definition/risk] Inventory risk = exposure to financing costs and serious losses if prices move against held positions (p.297).
- [definition/microstructure] Two-sided order flow = a mix of buyers and sellers wanting to trade equal quantities; dealers set prices to obtain it (p.297).
- [definition/microstructure] Price discovery process = the search for prices that produce balanced two-sided flow; prices that balance supply and demand determine market values (p.297).
- [principle/microstructure] Dealing is most profitable with immediate round trips (sell right after buying, or buy right after selling), minimizing the time inventories sit out of balance (p.297).

### p.298 (actionable)
- [table/microstructure] Table 13-2 inventory tactics: inventories too low / clients net buyers → raise bid price, increase bid size (encourage sells), raise ask price, decrease ask size (discourage buys), take another trader's offer (immediate build), buy a correlated instrument (hedge); inventories too high / clients net sellers → lower ask price, increase ask size, lower bid price, decrease bid size, hit another trader's bid (immediate cut), sell a correlated instrument (hedge) (p.298).
- [definition/risk] Two inventory-risk types, distinguished by correlation of future price changes with imbalances: diversifiable inventory risk (independent) and adverse selection risk (inversely correlated) (p.298).
- [principle/risk] Diversifiable inventory risk is benign: price changes are unpredictable with zero mean, so dealers gain and lose with equal probability — scary but not systematically unprofitable (p.298).
- [rule/portfolio] Dealers minimize total inventory risk by dealing in many instruments, letting unexpected gains offset unexpected losses (p.298).

### p.299 (actionable)
- [rule/portfolio] Dealer firms spread diversifiable inventory risk across hundreds or thousands of instruments (p.299).
- [principle/risk] Adverse-selection signature for dealers: prices tend to fall after dealers buy and rise after dealers sell, making round trips unprofitable — realized spreads go small or negative after informed trades (p.299).
- [principle/risk] Informed trading is one-sided, so it pushes dealer inventories off target; losses hit if prices move before inventories are restored — economists call these adverse selection losses (p.299).
- [rule/microstructure] The best adverse-selection defense is quoting near fundamental values so informed traders will not want to trade (p.299).
- [analysis/microstructure] Dealers devote most attention to discovering market values (prices that balance flow), not fundamental values; fundamentals are discovered as a by-product (p.299).
- [principle/risk] Adverse selection is the most important determinant of dealer profitability (p.299).

### p.300 (actionable)
- [principle/microstructure] Cake-dividing analogy: two-sided quotes divide the price line; the choose-a-half logic implies dealers must set bids below and offers above fundamental values to blunt adverse selection (p.300).
- [principle/microstructure] Tight pre-trade spreads signal fair dealing: transaction costs will be small and the trade price close to the dealer's best value estimate (p.300).
- [rule/microstructure] After suspecting a purchase from a well-informed seller: lower both bid and ask — the lower bid deters more informed selling, the lower ask recruits buyers to absorb the inventory before prices drop (p.300).
- [rule/microstructure] After suspecting a sale to a well-informed buyer: raise both bid and ask — the higher ask deters informed buying, the higher bid recruits sellers to rebuild inventory before prices rise (p.300).
- [rule/risk] Dealers who dislike held positions unload immediately by buying at others' asks or selling at their bids — expensive, but it sheds unwanted risk fast (p.300).
- [rule/microstructure] The art of dealing lies in knowing when to deploy the informed-trade response tactics (Table 13-3) (p.300).

### p.301 (actionable)
- [table/microstructure] Table 13-3 informed-trade responses: sold to an informed buyer → raise ask price, lower ask size, raise bid price, raise bid size, buy from another trader at his ask, buy a correlated instrument; bought from an informed seller → lower bid price, lower bid size, lower ask price, raise ask size, sell to another trader at his bid, sell a correlated instrument (hedge + speculate on the information) (p.301).
- [rule/microstructure] To avoid informed traders, set bids just below and asks just above fundamental values (p.301).
- [principle/microstructure] Order-flow inference rule: values probably exceed current prices if informed traders are buying and are lower if they are selling; dealers raise or lower quotes accordingly, which makes prices reflect informed information (p.301).
- [condition/microstructure] Quote-adjustment magnitude scales with (a) confidence the counterparty is informed and (b) the believed significance of the information; dealers must adjust substantially when both are high (p.301).

### p.302 (actionable)
- [condition/microstructure] Informed traders hide behind brokers and claim to be uninformed, so dealers generally cannot identify them reliably (p.302).
- [checklist/microstructure] Dealer informativeness heuristics (useful but not always reliable): traders for large actively managed portfolios are often informed; large traders beat small; impatient traders beat patient; small retail traders tend to be uninformed (p.302).
- [rule/microstructure] Because identification fails, dealers draw value inferences from ALL orders, weighting each by suspicion; prices move more for suspected informed orders (p.302).
- [definition/microstructure] Material information = information that will significantly affect prices when it becomes well known (p.302).
- [condition/microstructure] Highly material private information is likelier for instruments whose public fundamentals are scarce or ambiguous — hard-to-value, highly volatile instruments (p.302).
- [definition/microstructure] Adverse selection spread component (information view) = the difference between value estimates conditional on the next trader being a buyer vs a seller; asks are set on the buyer-conditional estimate, bids on the seller-conditional estimate (p.302).

### p.303 (actionable)
- [example/microstructure] Madoff box (2001): largest dealer in NYSE-listed stocks, trading ≈15% of NYSE-listed transaction volume (share of total volume smaller due to smaller average trade size); not an NYSE member; sources retail flow via order-preferencing with retail brokers; accepts only clients believed uninformed, mainly large-firm common stock (p.303).
- [example/microstructure] Madoff's Time Slicing: computers slice large institutional orders into small pieces traded at periodic intervals — attractive for low impact and time-weighted average prices, gives dealers time to adjust inventories while filling, and screens out immediacy-demanding informed traders (p.303).
- [rule/microstructure] Quote width scales with the estimated probability the next trader is informed: high probability → asks substantially above bids (p.303).
- [warning/microstructure] Large orders are priced as informed: dealers believe large traders are informed (research costs amortize over big portfolios; informed traders maximize profit with size) and they reprice aggressively against suspected order-splitting — hence large anonymous orders carry substantial market impact (p.303).

### p.304 (actionable)
- [principle/psychology] Good dealers resemble card players: remember who traded what, estimate conditional probabilities quickly and accurately, decide fast on all available information, and conceal intentions completely (p.304).
- [rule/microstructure] Some dealers refuse to trade with informed traders outright when they can identify them and regulations do not force them to trade (p.304).
- [definition/microstructure] Bearding the trade = informed traders using brokers to arrange trades so their identities stay hidden (p.304).
- [checklist/microstructure] Client-screening patterns: some dealers serve only retail customers; some refuse large actively managing institutions; some serve only known customers — anonymous traders are presumed informed and denied liquidity (p.304).
- [rule/microstructure] Dealers prefer not to display large size; forcing traders to ask for size lets them vet the requester — informed requesters get refusal or a substantial price concession (p.304).
- [analysis/microstructure] Two dealer pricing mistakes: under-adjusting after informed trades (inventory losses when prices move) and over-adjusting without cause (moving prices off value creates opportunities for value traders and shrinks realized spreads) (p.304).
- [analysis/microstructure] Dealers harvest information beyond their own flow: trades and quote changes resulting from other dealers' orders, plus electronic news services interpreted for fundamental impact (p.304).

### p.305 (actionable)
- [table/microstructure] Table 13-4 response matrix vs buyer type: informed buyer — raise quotes (correct: blocks follow-on informed trades, raises odds of covering before prices move, cuts realized spreads), do nothing (mistake: more informed buyers follow, losses when prices change), initiate buy at ask (sometimes right: limits losses if prices will rise soon). Uninformed buyer — raise quotes (mistake: value traders sell to you, cutting realized spreads), do nothing (correct: full quoted spread earned if the next client is a seller), initiate buy at ask (big mistake: needlessly pays for liquidity, greatly cuts realized spreads) (p.305).
- [example/warning] Bagging a front-running dealer: feed a speculating dealer a small buy order; when he builds size on the leaked "signal," sell real size anonymously through a broker — the dealer loses when prices fall (p.305).
- [rule/microstructure] Dealers sometimes deliberately trade with known informed traders: the information gained (whether their prices are too low or too high) can more than offset the wrong-side cost, enabling future quote correction and secondhand speculation (p.305).
- [condition/risk] When trading with informed traders, dealers must cap the liquidity offered and be able to trade out of positions quickly, or they hold the wrong side when prices move (p.305).

### p.306 (actionable)
- [empirical/intermarket] FX volumes (April 2001): total daily dollar volume in all major FX markets ≈ 1.21 trillion dollars ≈ 15× annual world GDP and 40× the dollar value of all international trade; most trades are dealer-to-dealer (p.306).
- [analysis/microstructure] Opaque FX markets force interdealer churn: dealers must keep trading to stay in the information flow (a dealer who does not trade when called stops being called), passing unwanted positions until one dealer's target inventory absorbs them (p.306).
- [empirical/intermarket] FX trading volumes fell 19% between April 1998 and April 2001, attributed to growing transparency and better buyer-seller matching (p.306).
- [analysis/microstructure] Poorly informed dealers more often mistake uninformed clients for informed ones, rebalance too quickly, and earn smaller realized spreads; they survive on fast turnover in active markets as day traders/scalpers (p.306).
- [example/microstructure] Dealer layoffs: uninformed buying drains dealer inventories; dealers raise asks and bids; a value trader sees price above fundamental value, sells to the dealers, and waits for prices to fall — the dealers effectively lay off their short positions on the value trader (p.307).

### p.307 (actionable)
- [principle/microstructure] Well-informed dealers can hold larger positions longer and wait for flow to come to them, earning larger realized spreads; traders willing to take large positions are called block traders (p.307).
- [definition/microstructure] Value traders = extremely well-informed dealers who trade when prices diverge significantly from fundamental values — from dealer mistakes or risk-averse dealers' large-position price concessions (p.307).
- [definition/microstructure] Value traders primarily supply depth where dealers supply immediacy; a market is deep when traders can buy or sell substantial size without significantly impacting prices (p.307).
- [rule/microstructure] Anti-bluff quote discipline for dealers: with unidentified counterparties, adjust prices at one uniform rate per quantity traded — same for buys and sells, fast or slow arrival, large or small size, and regardless of preceding same-type orders (p.307).

### p.308 (actionable)
- [principle/microstructure] Dealer summary: quotes exist to obtain two-sided flow and control inventories; order flow is watched closely because it partially reveals informed traders' value beliefs (p.308).
- [principle/microstructure] Ask prices embed what a buyer arrival teaches (values may be higher) and bid prices embed the seller-arrival lesson — these anticipations constitute the adverse selection spread component (p.308).
- [checklist/microstructure] Ch-13 key points: dealers quote to control inventories and get two-sided flow; aggressive quotes and inducements attract order flow; informed trading hurts dealers; dealers learn values from flow; the adverse selection spread component increases with trade size (p.308).
- [analysis/microstructure] Dealing is a continuous classification problem: judging who is informed, who is bluffing, and who trades for other reasons while discovering prices that balance flow (p.308).

### p.309 (actionable)
- [analysis/system_design] Ch-13 review questions probe applied issues: whether a computer can trade profitably as a dealer, why uninformed flow can still be one-sided and how to respond, effects of large minimum price increments on quoting, and dealers' vs public limit traders' vulnerability to quote matchers (p.309).

### p.310 (actionable)
- [definition/microstructure] The bid/ask spread is the price impatient traders pay for immediacy and the compensation dealers and limit order traders receive for providing it (chapter title OCR'd as "Bidllisk" (?garbled) but content clean) (p.310).
- [rule/entry] Spread width steers order choice: wide spreads make market orders costly and limit-order strategies attractive; narrow spreads make market orders attractive (p.310).
- [rule/microstructure] Spread width also governs dealer entry/exit: too narrow and dealing is unprofitable (dealers quit); wide enough and new dealers enter (p.310).
- [principle/microstructure] Named spread determinants: adverse selection from well-informed traders, volatility, and market activity (p.310).
- [principle/risk] The chapter's headline lesson: uninformed traders lose to informed traders whether they submit limit or market orders — they lose because they trade; minimizing trading is the defense (p.310).
- [formula/microstructure] Dealer profitability: revenues depend on effective spreads earned on round-trip trades, on inventory turnover frequency, and on losses to informed traders (p.310).
- [checklist/microstructure] Dealer expense stack: inventory financing, staff wages, exchange dues, telecommunications, research, trading-system development, clearing and settlement, accounting, office space, utilities (p.310).

### p.311 (actionable)
- [analysis/microstructure] Monopoly dealers set spreads where the extra revenue from a slight spread cut equals the extra cost of the added liquidity demanded; optimal monopoly width tracks client cost sensitivity (p.311).
- [condition/microstructure] Dealer monopolies rarely persist: entry barriers are low, dealers hunt profitable markets, and the threat of entry disciplines pricing even without incumbents (p.311).
- [example/microstructure] NYSE specialists are unique dealers in their specialty stocks yet hardly monopolists — they compete with public limit order traders and with dealers at other exchanges trading the same securities (p.311).
- [principle/microstructure] Competitive dealer equilibrium: free entry and exit drive spreads to levels where dealers earn only normal profits (p.311).
- [definition/microstructure] Economic profit = revenues minus total economic costs (all business costs plus a fair return on invested capital plus fair compensation for entrepreneurial effort); normal profits mean zero economic profit (p.311).
- [analysis/microstructure] Public limit orders compete directly with dealer quotes — both are offers others can take — so aggressive public limit traders undercut dealers and cap their effective spreads (p.311).

### p.312 (actionable)
- [definition/microstructure] Transaction cost spread component = the spread portion compensating normal business costs, plus any monopoly profits and any risk premium for bearing inventory risk (p.312).
- [definition/microstructure] Adverse selection spread component = the spread portion compensating losses suffered when trading with well-informed traders; it lets dealers earn from uninformed traders what they lose to informed ones (p.312).
- [rule/validation] Dealers never quote the components separately (they quote only bid and ask); analysts must estimate the components with econometric methods (p.312).
- [definition/microstructure] Transitory spread component = alias for the transaction cost component: price changes from bid↔ask jumps regularly reverse (p.312).
- [definition/microstructure] Bid/ask bounce = minor price volatility caused by impatient traders bouncing between bid and ask prices; produced by the transitory component (p.312).
- [condition/microstructure] If all traders knew values with complete certainty, the transaction cost component would be the entire spread — competition would set it to normal business costs (wider under monopoly) (p.312).
- [definition/microstructure] Traders are asymmetrically informed when some know more than others; informed traders choose their market side and dealers end up losing to them (p.312).

### p.313 (actionable)
- [definition/microstructure] Permanent spread component = alias for the adverse selection component: its price changes do not systematically reverse (subsequent up and down moves equally likely) (p.313).
- [principle/validation] Efficient value estimates produce unpredictable revisions — random-walk behavior where every change permanently shifts all later values (p.313).
- [principle/microstructure] The adverse selection component has two equivalent views: information (difference between buyer- and seller-conditional value estimates) and accounting (charge recovering expected informed-trade losses from uninformed traders); the Glosten-Milgrom theorem proves they match (p.313).
- [definition/microstructure] Pricing error = the difference between the proper value of an instrument and the dealer's original value estimate (p.313).
- [formula/microstructure] Information-view adverse selection spread component = pricing error (assuming the trader is informed) × probability of trading with an informed trader — dealers discount the pricing error by the informed-probability after every trade (p.313).

### p.314 (actionable)
- [figure/microstructure] Fig 14-1 "The Components of the Total Spread" (value/price axis): dealer starts from unconditional estimate Vo; conditional estimates VB (next trader a buyer) and VS (next trader a seller) sit equally distant from Vo when informed-buyer/seller probabilities and expected pricing errors match; the VB−VS gap is the adverse selection component; ask = buyer-estimate + half the transaction cost component, bid = seller-estimate − half (p.314).
- [rule/microstructure] Quote updating after a buyer arrival (P0 = Ask0): both bid and ask rise by half the adverse selection spread component; if nothing more is learned, the new unconditional estimate equals the previous conditional estimate (p.314).

### p.315 (actionable)
- [figure/microstructure] Fig 14-2 "Quotation Adjustments After a Buyer Arrives" (value/price axis): the bid and ask both step up by half the adverse selection component, straddling the updated value estimate (p.315).
- [formula/microstructure] Accounting-view adverse selection component = average loss per trade to informed traders = informed-trade loss × probability of an informed trade; equals the information-view amount when the loss equals the pricing error (i.e., dealers cannot restore target inventories before prices reflect the information) (p.315).
- [condition/microstructure] Glosten-Milgrom caveats: if dealers never recognize informed trades, cumulative losses equal the original pricing error (theorem still holds); if dealers alone recognize it, they act as speculators on the informed side and stop offering liquidity on the other side (p.315).

### p.316 (actionable)
- [method/validation] Spread-component decomposition: estimate equations explaining current and future price changes from buyer- vs seller-initiated trade indicators; the transaction cost component shows as bid/ask bounce, the adverse selection component as random-walk-like unpredictable changes (p.316).
- [empirical/microstructure] Econometric finding: in most markets the adverse selection spread component accounts for more of the total spread than the transaction cost component (p.316).
- [principle/entry] Uninformed limit order traders lose both ways: overpriced bids / underpriced offers fill quickly against informed traders (regret trading); correctly priced limits competing with informed traders on the same side often never fill (regret missing the move) (p.316).
- [principle/risk] Uninformed market order traders pay the adverse-selection-widened spread — effectively a fee dealers charge market order traders for bearing adverse selection risk (p.316).
- [principle/risk] Even coin-flip side selection loses: being right half the time does not cover order-filling costs (p.316).
- [principle/risk] Uninformed traders lose however they trade; the only escape is not trading (p.316).
- [definition/microstructure] Continuous order-driven auction markets arrange trades by matching an arriving market order (or marketable limit order) with a standing limit order (p.316).

### p.317 (actionable)
- [table/entry] Table 14-1 why uninformed traders lose: limit order + informed traders on the other side → filled, price moves against the position → regrets trading; limit order + informed on the same side → order competes and does not fill, price moves away → regrets not trading; market order → dealer fills at spreads widened by informed trading, bid/ask bounce moves price against the position → loses half the spread (p.317).
- [rule/entry] Limit orders get good prices when filled but risk non-execution and later chasing at worse prices; market orders get immediate execution but pay the spread (p.317).
- [analysis/microstructure] The equilibrium-spread analysis foundation is the Cohen, Maier, Schwartz, and Whitcomb paper on equilibrium spreads (p.317).
- [condition/backtest] Baseline model assumptions: identical traders, equal sizes, no information edge, no risk aversion, zero time value, no urgency, instantaneous value knowledge, no forecasting ability, free instantaneous cancel/replace, and commissions independent of order type (p.317).

### p.318 (actionable)
- [formula/microstructure] Baseline expected cost of a market order = half the bid/ask spread (no timing profits possible because limit traders reprice instantly to value) (p.318).
- [principle/microstructure] Equilibrium spread = the width that makes limit and market order strategies equally attractive (indifference condition); traders discover it through strategy switching (p.318).
- [principle/microstructure] Self-correcting spread dynamics: too-wide spreads push traders from market to limit orders (few limit traders set lazy prices) and then spreads narrow; too-narrow spreads push limit traders into market orders and spreads widen (p.318).
- [analysis/microstructure] In the zero-sum baseline, expected transaction costs of limit strategies must equal expected trading profits of market strategies and vice versa, forcing both expected costs to zero (p.318).

### p.319 (actionable)
- [formula/microstructure] Zero-spread result: in the fully symmetric baseline model the equilibrium bid/ask spread is zero (expected market-order cost = half the spread = 0) (p.319).
- [formula/microstructure] Differential commissions: if limit-order commissions exceed market-order commissions, the equilibrium spread equals the difference between the two commissions (traders must share it equally) (p.319).
- [example/system_design] Quoted-spread engineering: charging commissions only on market and marketable limit orders lowers quoted spreads by exactly the commission differential with no equilibrium change — Cantor Fitzgerald's eSpeed does this in government bonds; ECNs like Archipelago charge differential order-type fees (p.319).

### p.320 (actionable)
- [rule/entry] Costly limit-order management: with cancel/replace fees and attention costs, limit traders adjust prices only when values diverge significantly from their limits; the trigger divergence grows with adjustment cost (p.320).
- [principle/entry] Stale limit prices hand a timing option to market traders: they observe value first, buy at stale limit sells when value rises, and wait for limit sellers to drop prices when value falls (p.320).
- [principle/risk] Exercised timing options are adverse selection against limit traders: when limit traders trade they wish they had repriced; when they do not trade they wish they had (p.320).
- [condition/entry] Timing-option value peaks when market traders can react faster than limit traders can reprice and when few market traders compete for the same option (many competitors force quick exercise) (p.320).
- [formula/microstructure] Equilibrium spread with management costs = expected cost of managing limit orders + twice the value of the timing option (the spread is the round-trip cost of two market orders) (p.320).
- [parameter/microstructure] Equilibrium spread also depends on the average time to successfully cancel a limit order: slow cancellation → wider spreads (p.320).
- [rule/microstructure] When cancellation is slow, spreads widen with instrument volatility — the timing option is most valuable on volatile instruments (p.320).
- [rule/microstructure] Equilibrium requires limit and market traders to share limit-order management costs equally (p.320).

### p.321 (actionable)
- [example/entry] Timing-option worked example: contract value 20 dollars; over 5 minutes value moves ±12 cents or stays flat (each equally probable); limit seller Lisbet posts a 20.00 sell; price-insensitive buyer Mark arrives with probability 1/2 (independent of value); opportunistic buyer Tim trades only when value rises and Mark is absent → probability 1/3 × 1/2 = 1/6, earning 12 cents per contract; expected value of Tim's strategy = 2 cents (p.321).
- [formula/entry] Example outcomes: Lisbet's expected sale price = 19.97 without Tim vs 19.96 with Tim (loses 1 cent — she never gets 20.06 and sometimes gets 20 instead); dealer Dieter (always bidding 6 cents below value) expects 3 cents profit without Tim vs 2 cents with Tim (p.321).
- [analysis/microstructure] Tim's 2-cent expected profit decomposes into 1 cent extracted from Lisbet's timing option plus 1 cent of quote matching in front of Dieter's bid (p.321).

### p.322 (actionable)
- [rule/microstructure] Time value widens equilibrium spreads (limit strategies take longer to implement); the spread is the price of immediacy — market order traders buy time, limit order traders sell time (p.322).
- [condition/risk] Risk split by size: limit traders risk chasing a runaway market; market traders risk unexpected prices and unpredictable impact; for small traders limit strategies are generally riskier, for large traders market strategies probably are (p.322).
- [rule/microstructure] More risk aversion → wider equilibrium spreads; the most risk-averse/time-valuing traders use market orders while risk-tolerant traders with cheap monitoring supply liquidity (p.322).
- [empirical/microstructure] Inside-spread sizes are typically small, implying small traders predominantly set inside spreads — so limit-order execution risk has a stronger effect on spreads than market-order price risk (p.322).
- [definition/system_design] Indexed (floating) limit orders (e.g., Primex Auction System): limit prices auto-adjust with a linked index, cutting limit-strategy costs and therefore equilibrium spreads (p.322).
- [definition/system_design] Automated limit-order management (e.g., ITG Quantex): programmable rules such as replacing unfilled limit orders with market orders after a set time — lowers limit costs and equilibrium spreads (p.322).
- [condition/backtest] Equal-ignorance caveat: results survive if all traders share the same value estimates, but estimate volatility < true value volatility would imply smaller spreads under uncertainty (p.322).

### p.323 (actionable)
- [warning/microstructure] The equal-ignorance model implies uncertainty narrows spreads, but practice shows the opposite — resolved once traders are asymmetrically informed (p.323).
- [principle/entry] Informed traders race each other and therefore submit market orders; limit orders execute when on the wrong side and fail when on the informed side — adverse selection that widens spreads (the adverse selection spread) (p.323).
- [rule/microstructure] Information asymmetry varies inversely with how well traders can estimate values: instruments most traders cannot easily value carry the widest spreads (p.323).
- [checklist/microstructure] Equilibrium spread drivers, ranked: degree of information asymmetry, limit-order cancellation speed, and volatility first; management costs, time value, commission differences, and risk aversion behind (p.323).
- [rule/microstructure] When traders differ, the equilibrium spread sets liquidity supply equal to demand: high-time-value, material-information, risk-averse traders take liquidity; fast-adjusting, risk-tolerant, low-time-value traders offer it (p.323).

### p.324 (actionable)
- [table/microstructure] Table 14-2 equilibrium spread determinants: information asymmetry among traders (increases spreads; importance Great), time to cancel limit orders (increases; High), volatility (increases; High), limit-order management costs (increases; Moderate), value of trader time (increases; Moderate), limit-vs-market commission difference (one-for-one; depends on the difference), trader risk aversion (increases; Low) (p.324).
- [analysis/microstructure] Public limit traders carry no dealer business costs, can quote more aggressively, and can push spreads below dealer break-even — potentially driving dealers out of the market (p.324).
- [principle/microstructure] Dealers survive narrow spreads through order-flow advantages: they see more flow and reprice faster, enabling quote matching, order anticipation, and trade timing strategies public traders cannot match (p.324).
- [warning/microstructure] When dealers regularly exploit order flow, limit strategies become less attractive to public traders, who then use more market orders — spreads end up wider than in exploitation-free markets (p.324).

### p.325 (actionable)
- [definition/microstructure] Cross-sectional spread predictions rest on three primary determinants: information asymmetries, volatility, and utilitarian trading interest (trading for non-profit benefits) (p.325).
- [definition/validation] Proxy = an observable variable used to infer an unobservable one; empirical economics is a contest over good proxies (p.325).
- [parameter/microstructure] Trading activity is the best observable spread predictor (proxy for utilitarian interest) — many authors would call it a primary determinant (p.325).
- [definition/microstructure] Relative spread = spread ÷ price; cross-instrument comparisons require it (e.g., a 10-cent spread on a 1-dollar stock = 10% vs a 1-dollar spread on a 100-dollar stock = 1%) (p.325).
- [principle/microstructure] Primary determinants interact: wide spreads discourage uninformed investors, cutting volume and widening spreads further (p.325).
- [rule/microstructure] Spread predictions generalize to other liquidity dimensions: depth (cost of large orders) and resiliency (speed of reversal after uninformed moves) (p.325).

### p.326 (actionable)
- [rule/microstructure] Asymmetric-information channel: spreads are widest where informed traders hold material information with immediate and significant value effects if it became common knowledge (p.326).
- [rule/microstructure] Volatility channel: spreads widen when limit traders and dealers cannot reprice quickly, because volatility raises the value of the timing options standing quotes give away (p.326).
- [condition/risk] Volatility also adds an inventory-risk premium to the transaction cost component for risk-averse dealers — probably important only for highly volatile instruments (p.326).
- [principle/microstructure] Volatility is a strong secondary spread proxy for asymmetric information: instruments whose fundamentals change quickly are hardest to stay fully informed about (p.326).
- [definition/portfolio] Utilitarian traders = investors, borrowers, hedgers, asset exchangers, and gamblers — they trade for benefits besides profit; markets cannot exist without them because purely profit-motivated traders cannot all profit among themselves (p.326).
- [rule/microstructure] Utilitarian interest narrows spreads two ways: high activity (cost spreading, easier inventory control) and dilution of informed flow (smaller adverse selection component) (p.326).
- [rule/microstructure] Active markets shrink spreads: fixed costs amortize over more volume, inventory imbalances lay off quickly, and public limit traders commit more (faster fills; less valuable timing options when many market traders compete) (p.326).
- [condition/microstructure] Inactive markets support few dealers, who may then exercise market power — spreads in small markets can be wider than otherwise expected (p.326).

### p.327 (actionable)
- [rule/validation] Secondary spread determinants are correlated, so observed statistical effects can reverse predicted signs (emerging-industry firms get volume-driven narrow spreads despite information problems) — use statistical methods to disentangle (p.327).
- [example/microstructure] Accounting-standards gap: German GAAP's hidden reserves and smoothed earnings make values hard to estimate, implying wider spreads than U.S. GAAP reporting; the NYSE requires U.S. GAAP or similar International GAAP for listings (p.327).
- [rule/microstructure] Information disclosure rules (reliable, comprehensive, timely audited reporting) decrease information asymmetry and narrow spreads (p.327).
- [rule/microstructure] Market condition reports — commodity markets publishing extensive supply/demand data (often via government agencies) — narrow spreads (p.327).
- [rule/microstructure] Analyst coverage narrows spreads: published analysis reduces information asymmetry among traders (p.327).
- [rule/microstructure] Financial-press coverage narrows spreads, same information-dilution mechanism (p.327).
- [rule/intermarket] Contracts on economywide risks (oil, gold, silver, wheat, soybeans, currencies, financial futures) have very small spreads because information about economywide supply/demand is dispersed — few traders hold material economywide information (p.327).

### p.328 (actionable)
- [example/intermarket] Macro futures (stock index, Treasury bond, T-bill) trade with very narrow spreads because few people have reliable information about interest rates and macro activity; the Fed chair and FOMC members may have it but cannot trade on it or share it (p.328).
- [rule/intermarket] Diversified portfolios carry smaller relative spreads than their constituents: information about a single asset is rarely material to the whole portfolio, and valuation mistakes on one asset can offset mistakes on others — hence stock index futures have smaller spreads than individual stocks (p.328).
- [rule/microstructure] Diversified stocks (conglomerates) have smaller spreads than similar-size single-line firms, for the same information-dilution reason (p.328).
- [rule/microstructure] Established industries (value stocks) get smaller spreads than emerging industries (growth stocks): predictable cash flows vs uncertain future growth prospects (p.328).
- [rule/microstructure] Young firms get wider spreads: untested technologies and immature management systems are hard to value (p.328).
- [rule/microstructure] Effectively enforced insider-trading rules narrow spreads by preventing trades on certain material information, protecting liquidity suppliers (p.328).
- [rule/microstructure] Spreads widen around expected information events: before earnings announcements (illegal insider trading) and after them (differential ability to evaluate the news) (p.328).

### p.329 (actionable)
- [example/microstructure] Orange juice futures spreads widen in winter when Florida freezes threaten the crop — volatility plus an informational advantage for meteorologists and local farmers (p.329).
- [checklist/risk] Volatility drivers by asset class (each widens spreads when significant): stocks — financial leverage, operating leverage, uncertain growth opportunities; commodities — uncertain supply/demand, perishability, high storage costs, low inventories, weather-dependent supply; currencies — political stability, inflation, interest rates; bonds — inflation, interest rates, credit quality (p.329).
- [rule/microstructure] Trading activity measures (volumes, numbers of transactions) are the top utilitarian-interest proxy: sustained high volume requires traders who trade without expecting profit (p.329).
- [rule/microstructure] Large firms' stocks carry smaller relative spreads than small firms': heavy investor interest, press/analyst coverage, and lower average volatility (mature, diversified, established technologies) (p.329).
- [rule/microstructure] Large debt issues start with small spreads that rise as they age (buy-and-hold attrition thins activity); government issues are most liquid when on-the-run (p.329).
- [definition/intermarket] On-the-run issues = the government's most recently issued debt for a maturity bucket; they become seasoned issues when a new issue with the same initial maturity is sold (p.329).

### p.330 (actionable)
- [rule/intermarket] Risk-replication contracts: commodity contracts that closely replicate risks bothering many potential traders (with roughly balanced natural long/short hedging interest) attract hedgers and trade with small spreads (p.330).
- [principle/microstructure] Volatility's secondary effect via gambling and hedging interest runs opposite its primary effect: volatile instruments can be actively traded and thus carry narrow spreads (p.330).
- [definition/microstructure] Market failure = spreads so wide (severe asymmetric information or negligible utilitarian interest) that no trading occurs — the market fails to exist (p.330).
- [example/portfolio] Tommy's Burgers box: small businesses cannot fund via public equity because dealers fear better-informed counterparties; banks and venture capitalists substitute with due diligence and supervisory rights feasible only in confidential relationships (p.330).
- [condition/microstructure] Dealers refuse to make markets when expected losses to informed traders plus value-discovery costs exceed potential trading revenues (p.330).

### p.331 (actionable)
- [principle/microstructure] Ch-14 summary: spreads price adverse selection both as recovery from uninformed traders and as anticipation of what each side's arrival reveals; the component is large when informed flow is heavy and information highly material (p.331).
- [principle/entry] Volatility raises the option values of standing quotes and limit orders; liquidity suppliers widen or withdraw to shrink the timing options they give away (p.331).
- [principle/entry] On average limit order strategies execute at slightly better prices than market order strategies because market traders must compensate limit traders for management time, price risk, and timing options (p.331).

### p.332 (actionable)
- [checklist/microstructure] Ch-14 key points: competition from dealers and limit traders keeps spreads small; dealer spreads depend on their costs; informed trading makes spreads wide; uninformed traders pay the widened spread; active markets for well-known assets have small spreads; large anonymous traders are widely thought informed; limit traders give timing options to faster traders (p.332).
- [analysis/system_design] Review questions flag: insider-rule scope, intraday/seasonal/earnings-window variation in adverse selection, minimum-increment constraints on spread competition, and why better limit-order fill prices alone do not compensate liquidity provision (p.332).

### p.333 (actionable)
- [formula/microstructure] Glosten-Milgrom setup: unconditional value V; next trader equally likely buyer or seller; P = probability the trader is well informed (uninformed probability 1 − P); value is V + E if an informed trader wants to buy and V − E if an informed trader wants to sell (p.333).
- [formula/microstructure] Conditional value estimates: E[value | buyer] = (1 − P)·V + P·(V + E) = V + P·E; E[value | seller] = V − P·E (p.333).
- [formula/microstructure] Information-perspective adverse selection spread component = 2·P·E, the difference between the two conditional estimates (p.333).

### p.334 (actionable)
- [formula/microstructure] Accounting-perspective derivation: E[profit | seller] = V − B − P·E; E[profit | buyer] = A − V − P·E; expected profit per trade = ½(A − B) − P·E (p.334).
- [formula/microstructure] Break-even condition ⇒ quoted spread A − B = 2·P·E — identical to the information-perspective component (Glosten-Milgrom theorem) (p.334).
- [condition/microstructure] Both derivations ignore the dealer's normal costs of doing business (p.334).

### p.335 (actionable)
- [definition/microstructure] Block trade = any trade from an order too large to fill easily using normal trading procedures; typically more than a day's normal trading volume (p.335).
- [parameter/microstructure] Practitioner block threshold: exceeding a quarter of a day's average trading volume in an actively traded stock; in thin instruments, a few thousand shares or tens of contracts (p.335).
- [definition/microstructure] Block dealers fill client large orders from their own accounts; block brokers find other traders to fill them; both arrange trades mostly by telephone in the upstairs block market (p.335).
- [definition/microstructure] Block initiator = the trader starting the large trade; block liquidity suppliers = the dealers and large buy-side traders who fill it (p.335).
- [analysis/microstructure] Blocks are a small fraction of all trades but often much of total volume; arranged mostly for large institutions and very wealthy individuals (p.335).
- [rule/microstructure] Block dealers and brokers want only uninformed clients who honestly disclose true order sizes — so initiators (informed or not, honest or not) must convince suppliers they are uninformed and honest (p.335).
- [principle/validation] Understanding block trading is prerequisite to interpreting volumes and prices, since blocks significantly affect both (p.335).

### p.336 (actionable)
- [parameter/microstructure] NYSE statistical block definition: 10,000 shares or more, regardless of trading activity or price level (p.336).
- [example/microstructure] Fixed-size definitions misclassify: 10,000-share trades are routine on the floor for actively traded and low-priced stocks, but in thin or very high priced stocks (Berkshire Hathaway priced above 70,000 dollars per share at writing) sub-10,000-share trades often cannot be arranged on the floor (p.336).
- [checklist/microstructure] The four block-trading problems: latent demand (finding hidden counterparties), order exposure (fear of moving the market by advertising), price discrimination (suppliers fear more size will follow), and asymmetric information (suppliers fear the initiator is informed) (p.336).
- [definition/microstructure] Latent trading demand = willingness to trade if asked, without standing orders — because orders are costly to manage or because traders do not yet realize they would trade (p.336).
- [example/portfolio] Latent-demand economics: a trader willing to buy hundreds of stocks 5% below market cannot post all those bids (a market-wide drop would trigger them all beyond his capital); he waits to see which stocks drop and must be discovered (p.336).
- [definition/microstructure] Responsive traders = willing-but-non-initiating traders who respond to liquidity demands; most liquidity suppliers are responsive traders (p.336).

### p.337 (actionable)
- [rule/microstructure] Block traders discover latent demand by telephoning likely counterparties and by moving prices (buyers bid up, sellers offer down) — initiators give price concessions to recruit responsive suppliers (p.337).
- [checklist/microstructure] Block-trader knowledge base: who is interested in various securities, who traded them in the past, and what instruments will appeal to whom (p.337).
- [example/system_design] Broker network math: 20 clients yield 190 trade pairings at 20 hours/week, 780 at 40 hours, 1,770 at 60 hours — hard work compounds the network externality (p.337).
- [analysis/microstructure] Sales traders in large wirehouses also broker blocks by identifying latent demands on both sides of a trade (p.337).
- [definition/microstructure] Shop the block = exposing an order while searching for liquidity; widely shopped blocks leak and hang over the market; exposing foolishly spoils the market as prices run away (p.337).
- [warning/microstructure] Order-exposure dynamics: front runners trade the block's side first, same-side traders accelerate their trades, opposite-side traders delay theirs — all three accelerate or worsen the block's price impact (p.337).
- [rule/microstructure] Block traders screen counterparties for front-running (watching prices, volumes, who-is-trading data) and permanently stop exposing orders to suspects; untrustworthy traders lose future block participation and early information (p.337).

### p.338 (actionable)
- [table/microstructure] Table 15-1 strategies around a hanging block: front runners trade the same side before the block (profit from its impact; accelerates it); same-side traders accelerate intended trades (avoid the impact; accelerates it); opposite-side traders delay intended trades (harvest the impact; drains liquidity so same-side trades hit harder) (p.338).
- [rule/microstructure] Confidentiality tools: crossing systems like POSIT arrange trades completely confidentially; hidden limit orders are permitted at Euronext, GLOBEX, and Island; otherwise honest brokers expose orders selectively or orders are broken into small pieces (p.338).
- [rule/microstructure] Price discrimination problem: liquidity suppliers will not be first to offer size unless convinced of the initiator's true total size — credible size disclosure earns better prices (p.338).
- [condition/microstructure] Credible size disclosure requires non-anonymous trading: in anonymous markets lying is costless because the only penalty — losing an honest reputation — cannot form (p.338).
- [principle/microstructure] Most large traders transact too rarely to build honesty reputations, so they hire block traders who acquire reputations by consistently telling the truth (p.338).
- [rule/microstructure] Block traders police their clients' honesty; dishonest clients improperly exploit the honest reputations of their agents (p.338).

### p.339 (actionable)
- [rule/microstructure] Block traders embed themselves in large investment banks offering advice, research, banking, and clearance/settlement, so they know clients well and can penalize lying (p.339).
- [parameter/microstructure] 13F Holdings Reports: U.S. institutions must report portfolio holdings quarterly to the SEC; data vendors such as CDA/Spectrum disseminate them (p.339).
- [rule/microstructure] Block traders use 13F data to verify ex post whether clients were truthful and to estimate the maximum size a large trader might trade (p.339).
- [example/portfolio] Size-bound inference: a seller whose investment policy prohibits short sales can sell no more than it owns — a full-position sale tells the block trader no further size will follow (p.339).
- [principle/risk] Asymmetric information problem: large traders can amortize research fixed costs over bigger portfolios and informed traders want size to maximize profit — so large trades are presumed informed and priced with very large concessions (p.339).
- [rule/microstructure] Anonymous traders are presumed informed (they avoid reputations and front runners); the remedy is revealing identity, holding an uninformed reputation, or submitting to an audit of trading intentions (p.339).
- [example/microstructure] Hot-IPO discipline: banks controlling hot-issue allocation withhold shares from dishonest initiators and front runners — a costly penalty for untrustworthy behavior (p.339).

### p.340 (actionable)
- [principle/psychology] Wolves and sheep: profitable traders must appear uninformed when they trade; otherwise they will not trade at low cost (p.340).
- [checklist/microstructure] Block-initiator disclosure requirements: reveal the desire to trade (latent demand), expose only to the most trustworthy (exposure), credibly reveal full order size (price discrimination), and convince suppliers they are uninformed (asymmetric information) (p.340).
- [condition/microstructure] Exchanges and dealer networks handle only price and size information — that is why most block trades are arranged by telephone in the upstairs market (p.340).
- [definition/microstructure] Sunshine trading = announcing to the market who you are, what you intend to do, the full extent of your order, and why you intend to trade (p.340).
- [condition/microstructure] Sunshine trading works only for very large, well-known traders known to be uninformed and honest; if disclosure reliably bought liquidity, informed traders would pose as uninformed (wolves in sheep's clothing) — verifying announcers requires investigations impossible on floors or screens (p.340).

### p.341 (actionable)
- [warning/microstructure] Announcing intended trades gives free trading options to the market, attracting front runners, quote matchers, and (sometimes) squeezers — sunshine traders may end up with higher costs than controlled exposure would give (p.341).
- [example/system_design] LOR sunshine case: portfolio insurance replicates a covered put (buy as the market rises, sell as it falls; a Black-Scholes formula specifies trade size); LOR pre-announced its S&P 500 futures orders and fill timing, leveraging its known uninformed status to cut costs (p.341).
- [definition/microstructure] The upstairs market serves large traders who cannot convey credible information about motives and intentions in the regular market; named for wirehouse trading desks located above street level near the NYSE floor (p.341).
- [definition/microstructure] Block dealers (also block positioners, block facilitators) take client positions onto their own books, then trade out — so they must predict their liquidation transaction costs, and some invest heavily in transaction cost analysis (p.341).

### p.342 (actionable)
- [rule/risk] Block dealers must avoid trading with informed clients and with clients who have more size pending (which would compete with the dealer's own liquidation); they therefore have a strong direct interest in client motives (p.342).
- [principle/entry] Initiators pay block dealers to take their trading problems — cheaper than self-brokering, especially when trading quickly, since initiators would incur greater transaction costs breaking orders up themselves (p.342).
- [definition/microstructure] Block brokers (block assemblers) assemble the many traders needed to fill large orders (p.342).
- [rule/microstructure] Block brokers' reputation capital depends on screening clients (informativeness and honesty about size); they cultivate reputations by estimating transaction costs for clients to demonstrate good average service (p.342).
- [parameter/microstructure] Block brokers charge initiators commissions and, in many markets, also collect commissions from the block liquidity suppliers (p.342).
- [rule/microstructure] Comparative advantage split: dealers handle impatient traders and small blocks (they can position first and trade out patiently); brokers handle the largest trades because dealers are unwilling to hold very large positions (p.342).
- [principle/microstructure] Most block traders are dual broker-dealers, doing whatever best serves the client at the moment; participating brokers stake wealth, not just reputation (p.342).

### p.343 (actionable)
- [example/microstructure] Guillotine analogy: brokers who trade alongside proposed liquidity suppliers put "a finger in the guillotine," credibly assuring suppliers the trade serves them (p.343).
- [principle/risk] Dealing with informed traders is like passing a hot potato: take the position, then pass it along before its true value becomes known (p.343).
- [rule/microstructure] Full and timely trade-reporting rules favor block brokers over block dealers: brokers' work ends at arrangement, while dealers must liquidate positions afterward (p.343).
- [warning/microstructure] Timely block reports enable front-running of dealers' necessary liquidations and let others infer whether initiators were informed — raising dealer losses and the value of pre-trade client audits (p.343).
- [empirical/microstructure] The weakest trade reporting lives in dealer markets: U.S. corporate bond markets (pure dealer markets) had no trade-reporting requirement; the SEC pressed for a bond reporting system against dealer resistance (p.343).
- [rule/microstructure] Trading-motive audit: block traders research clients' motives; apparent utilitarian reasons unrelated to fundamental values support an "uninformed" conclusion (p.343).

### p.344 (actionable)
- [rule/microstructure] Audit confidence falls when the initiator has discretion over which instrument or when to trade — discretion suggests strategic choice (see Table 15-2) (p.344).
- [table/microstructure] Table 15-2 motive interpretations: liquidating a diversified portfolio for a project → probably uninformed; covering a losing short → probably uninformed (ask: can other assets be liquidated?); diversifying a fresh inheritance → probably uninformed; diversifying a 2-year-old inheritance → possibly informed (why now?); insider selling founder's stock for tuition → possibly informed (why now?); legatee buying a single stock → probably informed (why not a basket?); baker hedging an army contract with grain futures → probably uninformed; large grain operator selling futures against stored bushels → possibly well informed (does the firm speculate?); distributor buying 50 million dollars of Bolivian bolivianos for a joint venture → probably uninformed (need the money now?) (p.344).
- [parameter/microstructure] Trade-reporting latencies: the LSE once allowed dealers 7 days to report largest blocks, now requires all trades within 90 minutes; U.S. equity traders must report within 90 seconds while markets are open (p.344).
- [warning/microstructure] Skeptics argue volatile prices make block-trader audit reputations uncultivable (adverse moves confound trade effects with noise), so block traders may shirk audits and each supplier must self-research (p.344).

### p.345 (actionable)
- [example/microstructure] "Distributor" pattern: broker-dealers recommend to retail clients the stocks they recently acquired by positioning blocks; such recommendations historically underperformed the market (p.345).
- [rule/psychology] The brokers most likely to exploit clients are those with least to lose — typically hard-sell shops acquiring unsophisticated retail accounts (p.345).
- [example/portfolio] ERISA divestiture signal: a pension plan at its legal limit in sponsor stock must divest after a stock-for-stock merger; the forced sale is recognizably non-informational (p.345).
- [method/microstructure] Block-initiation classification: a block price nearer the prevailing bid implies seller-initiated; nearer the ask implies buyer-initiated — accurate because initiators usually pay a concession (p.345).
- [empirical/microstructure] Sellers initiate approximately 80 percent of all large block trades in U.S. stock markets (p.345).
- [analysis/microstructure] The 80% asymmetry maps to three problems: latent demand (sellers can sell to anyone; buyers need owners when shorting is difficult), price discrimination (non-shortable sellers credibly cap size; buyers' holding limits rarely bind), and information (sellers have convincing uninformed stories — raising cash, de-risking concentrated portfolios — while uninformed buyers should diversify) (p.345).

### p.346 (actionable)
- [rule/microstructure] U.S. listed-equity rule: exchange members must print upstairs block trades at an exchange while the market is open, presenting matched orders so order-precedence rules protect all traders (p.346).
- [rule/microstructure] U.S. size precedence rule: crosses exceeding 25,000 shares outsize the book at the trade price (they jump ahead of time precedence); all better-priced standing orders are incorporated at the block price and displace some matched orders, which the block trader must clean up (p.346).
- [analysis/microstructure] The 25,000-share compromise protects block traders' arranging effort (and exchange print revenues) while preserving price-priority incentives for standing limit traders (p.346).
- [rule/microstructure] To avoid limit orders breaking up their blocks, block traders often print crosses at regional exchanges whose books hold fewer standing orders (p.346).

### p.347 (actionable)
- [rule/microstructure] Price priority pushes block brokers to access exchange liquidity before hunting latent interest — identifying exchange liquidity is cheaper than discovering latent demand; the 25,000-share threshold limits time-precedence violations to very large crosses (p.347).
- [example/microstructure] LIFFE block facility (April 1999): members and qualified wholesale clients could trade blocks larger than a predetermined size at bilaterally negotiated prices (p.347).
- [rule/microstructure] Futures markets require all trades inside their systems (floor or screen) to prevent abuses — brokers directing orders to confederates offering inferior prices — hence historically weak or cumbersome block facilities (p.347).
- [rule/microstructure] Futures block-trading experiments: sizes above a specified quantity, only among eligible participants (sophisticated sell-side traders and institutional buy-side professionals), with block prices required to be fair and reasonable given market conditions (p.347).
- [definition/microstructure] EFP (exchange for physical) = exchanging a long physical position for a long futures position plus cash; developed by clearinghouses for agricultural commercial hedgers; usable away from the exchange and after hours (p.347).
- [definition/microstructure] Transitory EFP = after-close CME currency-futures EFPs in which the floor trader simultaneously buys or sells the cash currency with a bank (p.347).

### p.348 (actionable)
- [example/microstructure] Wheat EFP mechanics: farmer Frank (short hedge at CBOT) delivers wheat to operator Oscar for cash plus a long futures position that cancels Frank's hedge; Oscar's delivered long leaves him short futures, hedging his newly acquired cash wheat (p.348).
- [example/microstructure] German marks transitory EFP: Geraldine gives dollars plus mark futures to a bank trader for marks, simultaneously selling the marks — divesting an unwanted overnight position (p.348).
- [checklist/microstructure] Ch-15 problem recap: latent suppliers do not express interest; initiators fear spoiling markets by exposure; suppliers fear order splitting (price discrimination); suppliers fear initiators are informed (p.348).
- [rule/microstructure] Anonymous traders cannot establish reputations, so they have no incentive to reveal information honestly — anonymous matching systems cannot easily arrange block trades (p.348).
- [rule/risk] Block dealers must be confident prices will not move against them before divestment; block brokers must be confident prices will not hurt the clients they recruit, or those clients will stop participating (p.348).

### p.349 (actionable)
- [table/microstructure] Table 15-3 block-trader skills: identify latent demands (dealers: to trade out and predict exit costs; brokers: to arrange trades); conduct effective client audits (dealers: avoid trading losses; brokers: preserve reputations); trade at low cost in the market (dealers: needed for gradual liquidation; brokers: not necessary); analyze transaction costs (dealers: predict costs; brokers: cultivate a profitable-delivery reputation); predict transaction costs (dealers: to price block trades; brokers: useful but not essential) (p.349).
- [checklist/microstructure] Ch-15 key points: block markets serve large uninformed traders; order exposure is critical; informed traders may pose as uninformed for cheaper liquidity; order splitting = price discrimination; block dealers lose capital and block brokers lose reputations when they misjudge clients; delayed trade reporting favors informed traders and block dealers over uninformed traders and block brokers (p.349).

### p.350 (actionable)
- [analysis/system_design] Ch-15 review questions probe block-threshold definitions (fixed size, value, volume fraction, fraction of shares outstanding), split-order sequencing (sequential vs simultaneous), when size should outrank time at a price, delayed reporting, and how informed traders should arrange trades for cheap liquidity (p.350).

### p.351 (actionable)
- [definition/entry] Value traders = speculators who form value opinions from all available information, buying undervalued instruments and selling overvalued ones (chapter title OCR'd as "Ualue" (?garbled); content clean) (p.351).
- [principle/microstructure] Value traders are also liquidity providers — the ultimate suppliers of market liquidity, trading when no one else will (p.351).
- [definition/psychology] Winner's curse = suffering regret after winning an auction because you paid too much or sold for too little (p.351).
- [principle/entry] Value trading is profitable only when price differs from fundamental value, via two routes: new information shifts value away from price, or uninformed traders push price away from value (p.351).
- [rule/entry] Route assignment: news traders profit on the first route (first to receive information; trading pushes price to the new value); value traders profit on the second (research reveals mispricing; trading pushes price back) (p.351).

### p.352 (actionable)
- [definition/microstructure] Uninformed liquidity demanders = the trader(s) whose liquidity demands move prices — one or more large traders, or numerous small traders on the same side (p.352).
- [rule/microstructure] Mispricing mechanism 1: dealers who do not know clients mistake uninformed same-side flow for informed flow and adjust prices away from fundamental value (p.352).
- [rule/microstructure] Mispricing mechanism 2: dealers knowingly absorb one-sided flow, then demand substantial price concessions for off-target inventory risk — largest when the other side of the market is hard to find (p.352).
- [rule/microstructure] In dealer-less order-driven markets, prices move when one-sided demand exhausts the liquidity supplied on that side (p.352).
- [rule/entry] Value-trader responses: direct (limit orders the demanders take; block-broker requests to fill client orders) and indirect — dealers stuck with inventory drop quotes below value and value traders buy substantial size at the discounted ask (p.352).

### p.353 (actionable)
- [principle/microstructure] The indirect channel lets both sides profit: dealers sell inventory above what they paid the uninformed demanders; value traders profit when prices return to fundamental values (p.353).
- [definition/microstructure] Market resiliency = prices resist substantial movement by uninformed trading; value traders standing ready to trade provide it (p.353).
- [rule/microstructure] Resilient markets let dealers take larger positions with uninformed clients, because they can rely on value traders to restore their target inventories (p.353).
- [definition/microstructure] Outside spread = the prices at which a value trader is willing to trade; rarely quoted, because quoting reveals value estimates and gives free trading options to the market (p.353).
- [checklist/risk] The two serious value-trading risks: adverse selection (supplying liquidity to better-informed traders) and the winner's curse (misestimated values) — both arise from incomplete information (p.353).

### p.354 (actionable)
- [rule/risk] Value traders must especially avoid news traders holding information they lack; losses come when prices move as the news spreads (p.354).
- [rule/microstructure] Value traders respond to adverse selection exactly as dealers do: widen spreads to recover from uninformed traders what they lose to better-informed ones (p.354).
- [rule/entry] The adverse-selection defense is research — knowing everything possible about values; because research takes time, value traders are often slow to respond to apparent opportunities (p.354).
- [definition/entry] Common value = a value identical for everyone; most trading instruments have common values (cash flows), unlike artworks (p.354).
- [principle/entry] Winner's-curse mechanism: the highest bidders in an auction tend to be buyers who overestimate value, and extreme estimates are rarely as accurate as central ones — buyers who pay near their estimates overpay when they win (p.354).
- [rule/entry] Curse avoidance: lower bids to reflect what winning reveals — winning implies your estimate was probably the highest, which you did not know when bidding (p.354).

### p.355 (actionable)
- [rule/entry] Shade bids down more when competing against many buyers: outbidding many bidders signals gross overestimation; the correction depends on the expected size of valuation errors given a win (p.355).
- [warning/psychology] The object is not to win but to win at a satisfactory price — better to lose than to win and pay too much (p.355).
- [rule/entry] Few-bidder market-power case: bid low hoping to win at a discount to value; aggressive bidding matters only when competing against several traders (p.355).
- [rule/entry] Greater value uncertainty → larger extreme estimation errors → shade bids down more when values are hard to estimate (p.355).
- [rule/exit] Sellers' mirror image: sellers who will receive their offered prices should raise their offers to avoid the winner's curse (p.355).
- [warning/entry] Do not compete against foolish bidders: you cannot profit against strategies that ensure losses — late-1990s Internet entrepreneurs illustrate the cost (p.355).
- [example/entry] Oil and gas lease auctions: companies systematically overpaid until they accounted for the winner's curse; geologists were correct on average but overestimated the tracts they won and slightly underestimated those they lost (p.355).
- [principle/entry] Two-sided single-price auctions largely escape the winner's curse: the clearing price sits near the median estimate and nobody trades at their own bid or offer (p.355).

### p.356 (actionable)
- [principle/entry] Continuous markets restore the curse: traders execute at their own quotes with market impact, and information aggregation is sequential rather than simultaneous — significant over/underestimators lose by pushing prices away from fundamentals (p.356).
- [rule/psychology] Do not feel obligated to short everything considered overvalued: estimate uncertainty dictates speculating only on significant mispricing, and the greater the perceived mispricing, the more likely you made a mistake (p.356).
- [example/risk] Internet-stock volatility (late 1990s): hard-to-value instruments plus many estimators made the winner's curse dangerous, so value traders used very wide outside spreads — some volatility was price bouncing within those spreads (p.356).
- [rule/entry] Value-trader error sources: wrong economic models, omitted significant information, and misinterpreted information; losses arise via market impact from trading when they should not (p.356).
- [rule/entry] The cure is wider outside spreads; when estimates vary, outside spreads overlap and an extreme optimistic buyer may trade with an extreme pessimistic seller (p.356).
- [rule/risk] Outside spreads must recover research costs — including analysis of instruments that never present a profitable trade, since most analyzed instruments are properly priced (p.356).

### p.357 (actionable)
- [checklist/risk] Outside spreads exceed dealer spreads due to trade speed, position sizes, research costs, adverse selection and winner's-curse exposure, and total volume (p.357).
- [principle/microstructure] Dealers quote narrow spreads because they trade in and out quickly, care only about current market values, and correct mistakes quickly using one-sided flow signals (p.357).
- [principle/entry] Value traders trade when flow is one-sided, so they cannot use flow to detect their own errors — they set market values rather than discover them and carry greater winner's-curse exposure (p.357).
- [rule/risk] Value traders control adverse selection by being the best-informed traders and by vetting whether counterparties are uninformed; both activities are expensive and widen outside spreads (p.357).
- [rule/risk] Value positions are held until prices reflect fundamentals — financing costs plus news risk while waiting (adverse if correlated with the position, diversifiable if not) widen outside spreads further (p.357).
- [principle/microstructure] Dealers spread fixed business costs over much greater volumes than value traders can (p.357).

### p.358 (actionable)
- [principle/microstructure] Round-trip asymmetry: dealers can earn the entire spread on a completed round trip; the best a value trader can hope for is half the outside spread when price returns to fundamental value (p.358).
- [principle/entry] Value vs news traders: value traders offer liquidity to profit from uninformed displacement; news traders take liquidity on new information; each loses to the other when misidentified (value traders mistaking news traders for uninformed; news traders trading on information already in price) (p.358).
- [rule/entry] Value-trading discipline: confirm possession of all available fundamental information (at minimum all public information) and form a view on why uninformed traders are demanding liquidity (p.358).
- [rule/entry] News-trading discipline: verify the information is not already in price — know its source, when it first became available, who else might know it, and check the price history since availability (p.358).
- [principle/microstructure] Value traders are liquidity suppliers of last resort: they trade when dealers carry large positions or fear informed traders, supplying depth (p.358).

### p.359 (actionable)
- [principle/risk] Only best-informed traders can afford large value positions; spreads widen to recover occasional losses to news traders and to other value traders (p.359).
- [principle/microstructure] By making markets resilient, value traders let dealers offer more immediacy — dealers expect to lay off inventories quickly when value traders closely follow the market (p.359).
- [checklist/entry] Ch-16 key points: value traders are the ultimate liquidity suppliers; the winner's curse hurts the highest bidders and lowest offers who ignore what winning reveals; the outside spread is wider than the inside spread (p.359).

### p.360 (actionable)
- [definition/entry] Arbitrageurs = speculators trading on relative values: they buy instruments that seem relatively cheap and sell those that seem relatively expensive, profiting when prices converge (chapter title OCR'd as "flrbitrageurs" (?garbled); content clean) (p.360).
- [principle/entry] Dual characterization of arbitrage: price view (informed trading whose impacts cause convergence and enforce the law of one price) and quantity view (supplying liquidity, moving liquidity, producing financial products) (p.360).
- [principle/system_design] The quantity view explains why arbitrage opportunities arise and why restricting arbitrage is costly — it benefits other traders and the economy, not just arbitrageurs (p.360).
- [example/intermarket] Some commentators blame index arbitrageurs for part of the 1987 stock market crash — understanding arbitrage is needed to trace cross-market volatility transmission (p.360).
- [principle/microstructure] Dealers often lose to arbitrageurs because arbitrageurs are usually better-informed traders about relative values (p.360).

### p.361 (actionable)
- [principle/entry] All trades are relative value trades — money-mediated trades are just special barters with money on one side (barter box) (p.361).
- [definition/entry] Correlated prices rise and fall together via common fundamental factors or correlated uninformed demands (p.361).
- [definition/entry] An arbitrage opportunity arises when correlated instruments diverge from their normal relation; arbitrageurs buy the relatively cheap, sell the relatively expensive, and profit from convergence (p.361).
- [definition/entry] Put on the arbitrage = establish positions; unwind (take off) = close them; unwinds usually occur at convergence, and positions must be watched because bases can re-diverge afterward (p.361).
- [definition/portfolio] Hedge portfolio = the arbitrageur's constructed position set; its positions are the legs; generally built to minimize total portfolio risk at a given size (p.361).
- [rule/portfolio] Hedge portfolios can consist of only short or only long positions when instrument returns are inversely correlated — e.g., a long put hedges a long position in the underlying (p.361).
- [definition/portfolio] Arbitrage numerator (reference instrument) = the leg used to measure portfolio size, usually the instrument most identified with the common risk factor; for derivative-vs-cash arbitrages it is typically the cash instrument (p.361).
- [definition/portfolio] Portfolio hedge ratios = ratios of other legs' holdings to numerator holdings, chosen to minimize total risk (p.361).

### p.362 (actionable)
- [definition/portfolio] Long hedge portfolio = long the arbitrage numerator (still contains short legs); short hedge portfolio = short the numerator (contains long legs) (p.362).
- [definition/portfolio] Long-short portfolios = actively managed, approximately zero net market exposure, with roughly equal aggregate long and short sizes; the market-correlated return slice is deadweight, and well-designed long-short books have none (p.362).
- [definition/portfolio] Futures hedging terms: a long hedger holds the cash position hedged with a short futures position (short hedge); a short hedger hedges a short cash position with a long futures position (p.362).
- [definition/risk] Carrying costs = costs of holding the hedge portfolio: interest paid or forgone, dividends owed on short positions, physical storage fees, spoilage depreciation; offset by dividends, interest income, lending fees on longs, and interest earned on short-sale proceeds (p.362).
- [definition/entry] Basis = the price difference between instruments in the hedge portfolio; the fair value of the basis is the basis under correct relative pricing, and it depends on carrying costs (p.362).
- [definition/entry] Arbitrage spread = basis minus fair value of the basis; arbitrageurs trade when it is sufficiently large (p.362).
- [definition/entry] Arbitrage bounds = the basis values at which arbitrageurs are just willing to trade; they sit on either side of fair value, and positions go on only when the basis is outside the bounds (p.362).
- [definition/risk] Basis risk (also residual risk) = the risk the hedge portfolio loses value; caused by instrument-specific factors (fundamental or uninformed-flow price impacts) that no long/short combination can eliminate — diversification shrinks it, and stock index arbitrage portfolios have very little residual risk (p.362).

### p.363 (actionable)
- [example/entry] An EFP is essentially a barter trade in the hedge portfolio: one trader offers a futures contract, the other the physical commodity, with cash making up the difference (p.363).
- [definition/entry] Dealer-type arbitrageurs = high-frequency traders of the hedge portfolio: they profit from short-term reversals caused by uninformed flow, offer immediacy, care more about short-term basis behavior than fair value, and refuse large size without fair-value certainty (p.363).
- [definition/entry] Value-type arbitrageurs = large-position takers who must be very certain of fair value; they supply depth and often absorb the positions dealer-type arbitrageurs lay off (p.363).
- [definition/entry] Pure arbitrages have strictly mean-reverting hedge portfolio values; speculative arbitrages (risk arbitrages) have nonstationary hedge portfolio values (p.363).
- [definition/backtest] Mean-reverting variable = values tend to return to a long-run average (best long-range estimate is the mean, independent of the current value); dice sums averaging seven illustrate (p.363).
- [principle/risk] Pure arbitrages are not very risky in the long run (the mean converges to fair value) but may be quite risky short-run if the factors that widened the spread keep widening the basis after entry (p.363).
- [rule/entry] Pure-arbitrage ingredients: instruments whose fundamental values depend on nearly identical factors, plus a mechanism ensuring eventual basis closure with strong bounds on basis width (p.363).

### p.364 (actionable)
- [checklist/entry] Pure-arbitrage taxonomy by convergence mechanism: shipping arbitrage (basis bounded by shipping cost between markets), delivery arbitrage (bounded by contract delivery costs), conversion arbitrage (bounded by costs of converting risk from one form to another) (p.364).
- [example/risk] Corn delivery squeeze: sell futures and buy cash corn for delivery; when price rises and the basis keeps widening, the arbitrageur faces margin calls and a close/hold/double-down decision — the answer depends on understanding the arbitrage relation, financing capacity, and risk aversion (p.364).
- [rule/entry] Shipping arbitrage bounds = costs of shipping the instrument between markets plus financing while in transit; spreads wider than these costs make the arbitrage essentially risk-free (p.364).
- [warning/entry] Competition pushes shipping arbitrages onto spreads narrower than shipping costs (arbitrageurs hope to unwind without shipping) — profitable if unwound, loss-making if they must ship (p.364).
- [principle/microstructure] Shipping arbitrages arise from excess demand in one market and excess supply in the other; by trading opposite sides, arbitrageurs connect them and supply liquidity, competing with local dealers (p.364).
- [definition/entry] Virtual shippers never physically ship (they hope to unwind at a profit); actual shippers physically move the instrument between markets (p.364).

### p.365 (actionable)
- [example/intermarket] Crude oil arbitrage (New York vs London): when oil is significantly dearer in New York, traders sell New York and buy London; the ultimate arbitrageurs are shippers with Gulf oil in transit, who hedge cargoes by selling futures near the expected delivery port and reroute ships between Europe and New York, transferring hedges by buying London futures and selling New York futures (p.365).
- [rule/intermarket] Oil basis anatomy: the normal basis reflects delivery-specification differences (higher-grade delivery = higher price), local storage and delivery conditions, and cannot exceed transatlantic shipping costs; in practice it equals the difference in shipping costs from the common source (Persian Gulf or Gulf of Mexico) to the two markets, since crude is never shipped between the two markets (p.365).
- [example/entry] Wheat delivery arbitrage: buy cash wheat and sell futures only when the futures price exceeds the combined costs of buying cash wheat, financing and storing it to delivery, and shipping it to the delivery point; on the cheap-futures side, buy futures and sell cash short by borrowing wheat from a grain operator, returning it on delivery or unwinding (p.365).
- [rule/entry] Near expiration, grain operators who can handle delivery-point wheat are the primary delivery arbitrageurs because the options to demand or take delivery are valuable to them (p.365).
- [rule/risk] Virtual shippers lay off their positions (typically at a loss) to actual shippers when they cannot or will not bear the carrying risks and costs (p.365).

### p.366 (actionable)
- [example/entry] Stock index futures arbitrage: excess demand for futures exposure lifts futures above the cash index; arbitrageurs sell futures and buy a representative basket via program trade, reversing at convergence or expiry; rolling positions into later delivery months avoids stock transaction costs (p.366).
- [rule/portfolio] Representative index baskets: the largest index firms plus a carefully selected set of smaller firms, overweighted to compensate for omitted ones; successive same-side program trades include previously omitted small stocks so the combined portfolio replicates better (p.366).
- [formula/intermarket] Index futures normally trade at a slight premium to cash: the premium ≈ financing cost of holding the long cash portfolio minus expected dividends (futures holders forgo them); imperfect forecasts of financing costs and dividends make index arbitrage non-risk-free (p.366).
- [definition/system_design] Financial engineering = the technical body of knowledge for managing risk and converting it between forms; unlike physical processes, most financial-engineering processes are completely reversible (p.366).
- [rule/entry] Delivery-arbitrage convergence: the delivery mechanism forces the basis to zero plus or minus delivery costs and benefits at maturity; before maturity the basis reflects the underlying's carrying costs — buy cash and sell the contract when cash is cheap vs the contract, and reverse when cash is expensive (p.366).

### p.367 (actionable)
- [principle/microstructure] Option manufacturing: public investors want to buy more option contracts (calls and puts) than they will sell; since contracts are in zero net supply, arbitrageurs fill the excess demand by hedging with underlying stock (p.367).
- [rule/entry] Delta hedging is hard: option value is a nonlinear function of the underlying, so hedge ratios change as prices move, requiring constant monitoring (p.367).
- [rule/entry] Hedge adjustment is infrequent (trading is costly) — arbitrageurs rebalance only when hedges become intolerably risky, leaving imperfect hedges exposed to price moves (p.367).
- [rule/risk] Gap risk cuts both ways: fast stock drops leave the hedge overstocked (stock losses exceed short-call gains); fast rises leave it understocked (short-call losses exceed stock gains) — price moves in either direction cause losses (p.367).
- [formula/risk] Expected hedging costs set option premiums: anticipating high volatility, arbitrageurs require substantial premiums — an explanation of why option values depend on volatility (p.367).
- [example/entry] Index enhancement funds switch between the cash index portfolio and futures + short-term debt (e.g., T-bills) when prices diverge, ratcheting returns from a long position; plain index funds buy whichever alternative is cheaper when investing new cash (p.367).
- [definition/entry] Conversion arbitrage = the purchase and sale of two or more instruments embodying essentially the same risks in different forms; the arbitrageur acts as a manufacturer producing financial instruments traders want (p.367).
- [rule/entry] Conversion-arbitrage bounds depend on the costs of doing the conversion and carrying the hedge portfolio; when these are high, traders must pay large spreads to induce risk conversion (p.367).

### p.368 (actionable)
- [principle/risk] Once option positions exist, arbitrageurs hope volatility stays small; realized volatility above expectations produces losses (p.368).
- [rule/microstructure] Options dealers do most stock-options arbitrage, limiting risk by hedging with underlying stock or related options and managing combined risk profiles rather than each arbitrage separately (p.368).
- [definition/entry] Moneyness: calls are in the money when stock > strike, puts when stock < strike; both at the money at equality; far-out-of-the-money option values barely respond to small underlying moves, deep-in-the-money options respond nearly one-for-one (p.368).
- [formula/entry] Delta = the rate of option value change per unit change in the underlying; positive for calls, negative for puts, near zero far out of the money, near 1 in absolute value deep in the money; hedge shares = delta × shares covered by the options contract (p.368).
- [note/entry] Deltas are computed with pricing models; the Black-Scholes option-pricing model is among the simplest (p.368).
- [rule/entry] Conversion-arbitrage profits accrue to the lowest-cost converters and lowest-carry holders — often traders with natural reasons to transact (p.368).
- [definition/entry] Dynamic hedge = a continuously monitored, periodically adjusted hedge, required whenever one instrument's value is not an exact linear function of another's; volatile markets make dynamic hedges perform poorly (p.368).
- [example/entry] The soybean crush is the most interesting conversion arbitrage: a three-legged trade across soybean, soybean oil, and soybean meal futures (p.368).

### p.369 (actionable)
- [example/entry] Soybean crush mechanics: millers crush beans into meal (sold to feedlots) and oil (sold to food processors and chemical firms); CBOT lists all three contracts; the bean notional value ≈ meal + oil values − milling cost ± net storage-cost differences; pit arbitrageurs buy beans and sell oil + meal when beans are cheap, and reconstitute (reverse) when beans are expensive (p.369).
- [rule/microstructure] Exchange locals do most pit crush arbitrage (they are fastest) and lay off positions to millers — for whom the crush is a portfolio of three delivery arbitrages — when risk or financing binds (p.369).
- [rule/entry] Asymmetric crush bounds: physical crushing costs bound one side of the spread (cheap beans → millers crush, raising bean prices and lowering meal/oil); no bound exists on the other side because oil and meal cannot be recombined into beans — expensive beans persist until consumption rebalances prices (p.369).
- [definition/entry] Cyclic arbitrage = exchanging A for B, B for C, and C for A; currency cross-rate arbitrages are examples (p.369).
- [definition/backtest] Nonstationary variable = any rise or fall in its current value raises or lowers all expected future values; it wanders without a mean, and long-run averages of its values also wander (p.369).
- [rule/backtest] Mean-reverting + nonstationary = nonstationary (the nonstationary properties dominate in the long run), but when short-run mean-reverting variation is large relative to the nonstationary variation, the process can appear mean-reverting (p.369).

### p.370 (actionable)
- [example/entry] Cross-rate cyclic arbitrage: dollar-yen 110 yen/dollar and dollar-euro 1.10 dollars/euro imply yen-euro 100 yen/euro; if the actual yen-euro rate is 99.9, cycling 1 million euro → 99.9 million yen → (via euro) 1.10 million dollars → 100 million yen nets 0.1 million yen ≈ 1,000 dollars (p.370).
- [rule/entry] Cross-rate mispricings vanish quickly through the price pressure of the arbitrage trades (each currency appreciates against the next in the cycle); dealers, as the fastest traders, are the natural currency arbitrageurs, and such opportunities arise when traders miss price changes in related currency markets (p.370).
- [definition/backtest] Random walk = the canonical nonstationary process (a coin-flip head-minus-tail count); fully informative prices seem to follow random walks because unpredictable changes appear random (p.370).
- [definition/entry] Speculative arbitrage = a nonstationary hedge portfolio believed to mean-revert in the short run; the nonstationariness comes from instrument-specific valuation factors, and the mean reversion from inconsistently priced common factors or mispriced specific factors (p.370).
- [warning/risk] Speculative arbitrages (risk arbitrages) can be very risky because the hedge portfolio value never converges to a mean — engage only when short-run mean reversion is expected to dominate nonstationariness (p.370).
- [formula/risk] Arbitrage risk metric: the volatility expected in the basis over the holding period; because the basis is nonstationary, expected volatility grows with period length — arbitrages expected to converge slowly are riskier (p.370).
- [definition/entry] Spreads (arbitrage sense) = purchase and sale of instruments identical except one respect: maturity spreads differ by maturity/expiration; credit spreads differ by issuer credit quality (p.370).

### p.371 (actionable)
- [table/entry] Table 17-1 factor examples: Ford/GM common factors — automotive industry fundamentals, interest rates, labor conditions; specific — consumer product acceptance, management quality. IBM vs S&P 500 futures — common: marketwide risk; specific: IBM-specific risk. June vs July gold futures — common: gold spot conditions; specific: anticipated inter-month differences and future interest rates (p.371).
- [rule/entry] Maturity spreads are among the least risky speculative arbitrages: prices are highly correlated (especially with distant maturities close together), fundamental values differ only via events between maturity dates (which makes the basis nonstationary), yet the mean-reverting component usually dominates in practice (p.371).
- [definition/entry] Calendar spreads = futures or option contracts maturing on different dates; yield curve spreads = bonds maturing on different dates (p.371).
- [definition/entry] Pairs trading = identify mispriced pairs and buy the apparently cheap leg while selling the apparently expensive leg (p.371).
- [rule/entry] Pairs profits arise when the divergence reflects inconsistently priced common factors or mispriced specific factors (informed buyers lifting one leg, uninformed sellers sinking the other, or one leg lagging a common-factor move) and convergence occurs before specific factors widen the spread (p.371).
- [warning/entry] Pairs trading is unprofitable when the relative-price change reflects genuinely changed specific valuation factors — the basis then cannot be expected to converge (p.371).

### p.372 (actionable)
- [example/entry] Low-risk oat calendar spread: December normally cheaper than March (March sellers carry inventory longer; the normal relation depends on interest rates, storage costs, and expected spoilage); a September overshoot of that discount → sell March, buy December — little risk because most valuation factors are shared (p.372).
- [example/entry] High-risk oat calendar spread: May normally trades at a substantial premium to July (May is delivered from prior-harvest storage, July from the new crop); in March, an oversized May premium → buy July, sell May — highly risky because the new harvest size and May-ending inventories cannot be estimated (p.372).
- [example/entry] Successful pairs trade (Washington Mutual vs FirstFed): macro rate news lifts the large bank while the small S&L with similar interest-rate exposure (size-adjusted) lags → buy FirstFed, short WaMu; next-day exit: +3% on the long, −0.2% on the hedge = 2.8% net on position size, 5.2% on committed capital (half the position was borrowed) (p.372).
- [rule/risk] Pairs trading is risky even when the arbitrage is correctly identified: instrument-specific events can permanently move either price; good and bad events offset on average (no expected loss from misidentification), but establishment and financing costs remain (p.372).

### p.373 (actionable)
- [example/entry] Failed pairs trade (Ford vs GM): Ford rises with no fundamental reason → buy GM, short Ford; the spread never closes — Ford's Excursion sales came at GM's Suburban's expense; exit at a slight loss including transaction and financing costs (p.373).
- [rule/entry] Pairs-trader success factors: predict whether spread changes are mean-reverting or permanent; monitor order flow to distinguish uninformed from informed pressure; assess how quickly and efficiently each market aggregates new information (p.373).
- [rule/entry] Be reluctant to trade against markets that aggregate information quickly and efficiently — their prices already reflect fundamental values (p.373).
- [definition/entry] Statistical arbitrage = factor models generalizing pairs trading to many instruments: returns = a weighted sum of common factors + an instrument-specific factor; the weights (factor loadings) are unique per instrument and must be estimated (p.373).
- [checklist/backtest] Factor selection: specify factors (typically interest rates, inflation rates, industrial production, credit spreads, stock index levels, market volatility) or extract them statistically (factor analysis, principal components, canonical correlations) (p.373).
- [rule/entry] Statistical-arb workflow: estimate current factor values → find instruments priced inconsistently with the factor representation → sell overpriced, buy underpriced; some arbitrageurs also forecast future factor values and trade on the forecasts (p.373).
- [rule/system_design] Statistical arbitrageurs select instruments and quantities via sophisticated risk and transaction-cost models and numeric optimization, balancing risk control against expected returns (p.373).
- [definition/entry] Risk arbitrage (common usage) = speculations and arbitrages around firms that may or will soon merge — typically buying target shares and selling acquirer shares (p.373).
- [rule/entry] Announcement price pattern: target prices frequently rise (bidders pay a control premium); bidder prices sometimes fall on announcement because investors suspect overpayment (p.373).

### p.374 (actionable)
- [example/entry] GE vs S&P 500 futures spread: the spread can widen two ways — (1) GE rises while the index is flat, or (2) GE stays flat while the index falls; profitability depends on which cause operated (common factors: interest rates, economic health, trader sentiment) (p.374).
- [analysis/entry] Scenario odds: situation 1 — uninformed GE buying (profitable, probable), GE-specific fundamental news (unprofitable, probable), marketwide rise missed by the index (profitable, unlikely given index-futures efficiency). Situation 2 — marketwide drop with slow stock response (profitable, likely: futures respond faster to marketwide factors via focus and activity), offsetting GE-specific positives (unprofitable, improbable), uninformed index-futures selling (profitable, possible but unlikely: index futures are highly liquid) (p.374).
- [principle/entry] Conclusion: fading an index drop with a lagging stock is more reliably profitable than fading a stock rise against a static index (p.374).

### p.375 (actionable)
- [table/entry] Table 17-2 GE/index contingencies: GE rises, index flat — GE-specific positive factors (no arbitrage; possible), uninformed GE buying (yes; possible), marketwide rise with slow index (yes; highly unlikely). GE flat, index falls — marketwide drop with slow GE (yes; likely), offsetting GE-specific positives (no; improbable), uninformed index-futures selling (yes; possible but unlikely) (p.375).
- [definition/entry] Merger offer types: cash offer (fixed sum or a sum depending on observable variables); stock offer (shares exchanged per target share); fixed rate stock offer (constant exchange ratio); constant value stock offer (ratio varies inversely with acquirer price so offer value is constant); mixed offers (cash + stock) (p.375).
- [rule/entry] Merger terms define the target's value and hence the arbitrage relation between target and acquirer prices (p.375).

### p.376 (actionable)
- [rule/entry] Portfolio structure by offer type: cash or constant-value offers turn the target into a debt-like instrument maturing at deal completion (long/short target vs short/long short-term debt); fixed-rate stock offers make the target equivalent to acquirer stock (long target vs short acquirer) (p.376).
- [rule/entry] Risk arbitrageurs trade when instrument prices are inconsistent with merger terms; the risks are deal failure, term changes, and closing delays (p.376).
- [rule/entry] On-schedule, on-terms closing pulls the basis back to theoretical fair value (a pure arbitrage in the long run); short-run deviations persist when traders are unaware of related markets or one-sided flow pushes prices apart (p.376).
- [rule/entry] Failed deals leave a nonstationary basis: the target then trades freely; targets usually drop on failure, so doubted deals trade at discounts to deal-implied values — with high failure probability, risk arbitrage becomes risky speculation (p.376).
- [rule/entry] Position expression: buy the arbitrage portfolio if you believe the deal will close; sell it if you believe it will fail (p.376).
- [example/risk] Rumor-driven reversal (Broadwing–Intermedia, June 8, 2000): a CNBC report of acquisition talks moved Intermedia +16% and Broadwing −13% on very high volumes; next-day reports that talks failed over an accounting issue reversed them (−14% / +7%) (p.376).
- [definition/risk] Collars = merger-agreement clauses that modify terms based on the acquirer's price, injecting option-like characteristics that force dynamic hedging (p.376).
- [checklist/risk] Four arbitrage risks: implementation risk (trading at worse-than-expected prices), basis risk (the basis moves against the position), model risk (misunderstanding relative values), and carrying cost risk (costlier carry than expected) — each must be managed (p.376).

## Chunk stats
entries=488 figures=6 actionable=92 skipped=2 needs_ocr=[]

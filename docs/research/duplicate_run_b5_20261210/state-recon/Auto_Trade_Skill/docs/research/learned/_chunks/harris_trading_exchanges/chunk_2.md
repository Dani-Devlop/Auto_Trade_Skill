# chunk_2 pages 111-220
Source: Larry Harris, Trading and Exchanges: Market Microstructure for Practitioners (OUP 2003), pdf pp.111-220 — tail of Ch.5 Market Structures, all of Ch.6 Order-Driven Markets, all of Ch.7 Brokers, Part II opener + Ch.8 Why People Trade, opening of Ch.9 Good Markets.

## Coverage
- actionable: 110 pages (111-220, every page)
- skipped: 0 pages
- Offset note: running heads give book page = pdf page − 13 (pdf p.111 = book p.98; pdf p.126 = book p.113; pdf p.216 = book p.203).
- Pages 119, 146, 212 are figure-only pages; captured as figure bullets rather than skipped.

## Distilled notes

### p.111 (actionable)
- [definition/market_structure] Securities Information Processors (SIPS): almost all U.S. markets require dealers, brokers, and trading systems to send their trades to SIPS for consolidation and redistribution (p.111)
- [analysis/market_structure] market members can access more market information than unaffiliated traders, and usually get it faster — membership is an information privilege (p.111)
- [definition/market_structure] market data systems report trades and quotes to the public; markets sell this data to vendors (p.111)

### p.112 (actionable)
- [rule/regulation] U.S. Vendor Display Rule: data vendors must construct consolidated quotes from all markets' feeds, not show only one venue (p.112)
- [analysis/market_structure] data vendors compete on easy-to-use presentation, useful formats, and low cost; both graphic and numeric displays offered (p.112)

### p.113 (actionable)
- [table/market_structure] Table 5-4: equity option expiration month designators — call months coded A (January) through K (November), put months coded M (January) through W (November), one letter per month (p.113)
- [analysis/market_structure] single-letter month coding embeds expiry in option symbols; parsing must know call vs put letter ranges (p.113)

### p.114 (actionable)
- [table/market_structure] Table 5-6: options on futures use a different month code set — calls F (Jan), G (Feb), H (Mar), J (Apr), K (May), M (Jun), N (Jul); puts A through I, L (Jan-Jul) (p.114)
- [analysis/market_structure] equity options vs futures options have disjoint letter schemes; symbol logic is instrument-type specific (p.114)

### p.115 (actionable)
- [table/market_structure] Table 5-7 transparency: U.S. equity/equity-option exchanges display only the best bid and offer, trades reported within 90 seconds; Nasdaq shows all dealer quotes immediately (p.115)
- [table/market_structure] U.S. futures quotes reach you only via your floor broker's representative; OTC corporate/muni bonds generally unquoted; FX trades not reported; Toronto aggregates all orders at the five best prices on both sides; Euronext Paris shows all orders; LSE splits SEAQ dealer quotes from SETS order-book display (p.115)
- [analysis/market_structure] same asset classes run the full transparency spectrum — cross-venue comparisons and spread estimates must adjust for display rules (p.115)

### p.116 (actionable)
- [example/market_structure] QuantEX (ITG): dedicated Sun workstation taking real-time trade/quote feeds with a high-speed link into ITG order routing; clients program rules to analyze data and auto-generate orders — used for large trading programs and high-frequency proprietary strategies (p.116)
- [analysis/execution] electronic order routing is faster, more accurate, and cheaper than phone/runner delivery, but only handles standardized instructions; special handling still goes by telephone (p.116)
- [analysis/cost] internet-entered retail orders are cheaper for brokers to process than phone orders, so brokerages price internet commissions lower (p.116)

### p.117 (actionable)
- [analysis/market_structure] floor-trader latency edge: best market data systems report in under 3 seconds and best routing passes orders in under 5 seconds (runner-based slower) — off-floor traders react on a multi-second handicap (p.117)
- [analysis/market_structure] floor traders observe all floor information including who is trading, letting them guess motives and representation; data feeds strip this identity layer (p.117)
- [example/market_structure] American Stock Exchange hand signaling descends from the NY Curb Exchange: telegraph clerks in upstairs offices signaled incoming orders down to street brokers; indoor floor (from 1921) replicated the street with galleries (p.117)

### p.118 (actionable)
- [analysis/market_structure] before the telegraph, information moved at horse speed, so every major city had its own exchange and the same instrument traded at widely different regional prices; the telegraph let traders see other cities' conditions and route orders there (p.118)
- [analysis/execution] institutions send orders over dedicated (often broker-provided, free) phone lines and increasingly over proprietary vendor networks such as Bloomberg, Reuters, and Bridge (p.118)

### p.119 (actionable)
- [figure/market_structure] full-page figure mapping the U.S. trading-venue landscape: NYSE, AMEX, Nasdaq, regional exchanges (Boston, Chicago, Cincinnati, Pacific, Philadelphia) and CME/CBOT, tied to systems like the Intermarket Trading System, Trade Order Processing System, National Securities Trading System, and Midwest Automated Execution network (p.119)

### p.120 (actionable)
- [analysis/market_structure] screen-based systems are the successors to board-based trading where clerks wrote orders on big boards; most boards are now electronic, though some infrequently traded stocks still use physical boards (p.120)
- [example/market_structure] the NYSE once displayed orders on boards hung on its floor (p.120)

### p.121 (actionable)
- [example/market_structure] electronic messaging lets traders negotiate in writing: Instinet, Nasdaq, and Liquidnet messaging for equities; Cantor Fitzgerald's eSpeed bond system shows traders what they transmitted to the broker (p.121)
- [example/psychology] a 1992 Lehman Brothers bond-desk episode used such a system to catch verbal errors — written records reduce miscommunication costs (p.121)

### p.122 (actionable)
- [example/market_structure] Hong Kong Futures Exchange: brokers' cell phones near windows let trading drift outside the audio tape's microphone coverage, so the exchange installed a fix to keep negotiations recorded (p.122)
- [analysis/regulation] audit-recording requirements actively reshape market behavior and floor geography, not merely document it (p.122)

### p.123 (actionable)
- [principle/market_structure] market structure determines who supplies liquidity, who knows conditions best, and who acts first — hence liquidity, transaction costs, price efficiency, and ultimately who trades profitably (p.123)
- [definition/market_structure] three trade-arrangement archetypes: quote-driven markets (dealers arrange trades and supply all liquidity), order-driven markets (rules match public orders), brokered markets (brokers search for counterparties) (p.123)
- [definition/market_structure] other structural axes: call vs continuous timing; floor vs distributed access; screen, oral, or phone negotiation; transparent vs opaque information (p.123)

### p.124 (actionable)
- [principle/market_structure] chapter takeaways: access to order and trade information is extremely valuable; public traders favor transparent markets (p.124)
- [analysis/market_structure] opening questions on hours design: around-the-clock trading, lunch recesses, and the NYSE's 1985 open shift from 10:00 to 9:30 — trading hours are strategic structure choices (p.124)

### p.125 (actionable)
- [principle/market_structure] order-driven family spans oral auctions, single-price auctions, continuous electronic auctions, and crossing networks; nearly all of the world's most important exchanges are order-driven, and new systems overwhelmingly choose electronic auctions (p.125)
- [analysis/market_structure] trading strategies depend on market structure — the same intent fills differently by venue type (p.125)

### p.126 (actionable)
- [definition/market_structure] oral auction mechanics: buyers and sellers call out bids and offers and accept by shouting agreement; making a bid or offer supplies liquidity, accepting one takes liquidity (p.126)
- [rule/market_structure] trading rules organize auction exchange to ensure fairness and move the information needed to arrange trades efficiently (p.126)

### p.127 (actionable)
- [definition/market_structure] oral auction quotes live only briefly — a quote is good roughly while the bidder's breath is warm; traders repeat quotes continuously in active markets to hold precedence (p.127)
- [rule/market_structure] time precedence rewards aggressive price improvement: beating an existing quote jumps ahead of everyone who stood at the inferior price (p.127)

### p.128 (actionable)
- [example/regulation] Common Cents Stock Pricing Act (introduced March 1997 by Rep. Mike Oxley and others) would have forced decimal trading; it never passed, but exchanges decimalized voluntarily — a rare congressional attempt to micromanage trading rules (p.128)
- [analysis/regulation] minimum price increments are a political as well as economic lever; decimalization later narrowed spreads and undercut order-flow payments (p.128)

### p.129 (actionable)
- [strategy/execution] price discrimination worked example: Sally sells 100 soybean futures into two counterparties without revealing size — 40 contracts at 602 cents/bushel, 60 at 601.5, averaging 601.7; keeping the order hidden saves 10,000 dollars (contracts are 50,000 bushels) (p.129)
- [analysis/execution] large traders get their best prices from those most willing to trade and worst from the reluctant; disclosed size would have worsened both quotes (p.129)
- [definition/market_structure] futures oral auctions run in stepped pits; securities trade at posts (counters); assigned-post/pit rules concentrate each instrument's flow to help counterparties find each other and ease rule enforcement (p.129)

### p.130 (actionable)
- [rule/market_structure] order-matching systems rank buy and sell orders separately with hierarchical order precedence rules, then match highest-precedence first; price priority tops the hierarchy (p.130)
- [example/market_structure] pro rata allocation example: standing buys of 10 and 20 contracts share any arriving sell in proportion to size — one third and two thirds (p.130)

### p.131 (actionable)
- [table/market_structure] Table 6-1 worked orders used all chapter: nine orders 10:01-10:29 from Bea, Sam, Ben, Sol, Stu, Bif, Bob, Sue, Bud priced 19.8-20.2 plus one market buy of 4 (p.131)
- [rule/market_structure] matching procedure: top-ranked buy meets top-ranked sell; the smaller order fills fully, the remainder matches the next opposite-side order, repeating until no trade is possible (p.131)

### p.132 (actionable)
- [rule/market_structure] because processing follows decreasing price priority, the last successful match is often bid price equal to offer price; the next candidate fails since the bid is below the offer (p.132)
- [analysis/market_structure] call markets run one matching sweep right after the call; continuous markets re-run matching whenever a new order arrives (p.132)

### p.133 (actionable)
- [table/market_structure] Table 6-4 book after the 10:30 call: remaining buyers Bud 7 at 19.8 plus Ben 2 and Bea 2 at 20.0; remaining sellers Sam 2 at 20.1 and Stu 5 at 20.2 — leftovers created by excess demand at the clearing price (p.133)

### p.134 (actionable)
- [example/market_structure] Arizona Stock Exchange (AZX): an alternative trading system running single-price auctions in listed and Nasdaq names with continuous price/volume indications up to each auction — richer feedback than the NYSE open, but limited commercial success (p.134)
- [analysis/market_structure] auction timing and the eligible-security list are active design choices that shape adoption (p.134)

### p.135 (actionable)
- [rule/market_structure] discrete prices and sizes mean single-price auctions often end with excess supply or demand at the clearing price; secondary precedence rules then decide which same-price orders fill (p.135)
- [rule/market_structure] the clearing price is the one allowing the most volume: 20.0 (7 units) beats 20.1 (6 units) in the worked example (p.135)
- [table/market_structure] Table 6-5 schedule construction: sum sizes bid/offered at each price, accumulate across prices (demand from high to low, supply from low to high); excess demand = demand minus supply at each price (p.135)

### p.136 (actionable)
- [figure/market_structure] Figure 6-1: step-plot of the supply and demand schedules crossing at the clearing price 20.0; the steps are jumpy because order prices and quantities are discrete (p.136)
- [analysis/market_structure] plotting cumulative schedules per price level makes the clearing price visually obvious (p.136)

### p.137 (actionable)
- [figure/market_structure] Figure 6-2: after the auction the schedules no longer cross — no further mutually acceptable trades exist at any price (p.137)
- [analysis/market_structure] trader surpluses require assumed valuations (limit prices stand in for values), so surplus measurement is model-dependent (p.137)

### p.138 (actionable)
- [example/market_structure] Treasury single-price auction: 6 billion dollars of two-year 5⅜ notes bid in yield terms; John values at 5.400 but bids 5.500 hoping to sway price; clearing yield 5.495 equals a price of 99.776 per 100 face, so his too-low bid misses a trade he wanted — bid honestly in uniform-price auctions (p.138)
- [definition/market_structure] yield bidding inverts price: higher yield means lower price (p.138)
- [table/market_structure] Table 6-7: single-price auction surpluses total 1.6 — Sol 0.2, Bob 0.2, Bif 1.2 (market buyer valued at 20.3), others 0 (p.138)

### p.139 (actionable)
- [rule/market_structure] continuous rule-based two-sided auctions price trades with the discriminatory pricing rule — the same rule oral auctions use; each fill takes the price of the standing limit order it trades against (p.139)
- [definition/market_structure] the continuous auction keeps an order book with buy and sell sides separately sorted by precedence; arrivals are matched immediately (p.139)

### p.140 (actionable)
- [definition/market_structure] quote notation: 20.0-20.1 3 X 2 reads as "20 to a dime, 3 by 2" — bid, offer, bid size, offer size (p.140)
- [rule/market_structure] same-price orders queue by arrival time: Ben's bid stacks behind Bea's, and displayed market size aggregates both (p.140)

### p.141 (actionable)
- [example/execution] a market buy of 4 walks the book: fills Sam's 2 at 20.1 then 2 of Stu at 20.2, average 20.15 — marketable orders pay multiple prices under discriminatory pricing (p.141)
- [analysis/execution] Bif benefits from discriminatory pricing relative to uniform pricing because he pays only the prices he actually crosses (p.141)
- [example/market_structure] post-trade book: 20.0 bid for 4, 3 offered at 20.2 after the fills (p.141)

### p.142 (actionable)
- [example/market_structure] final book after nine orders: 19.8-20.2 7 X 3 — Bud's unfilled 7 at 19.8 bid and Stu's residual 3 at 20.2 offered (p.142)

### p.143 (actionable)
- [rule/market_structure] under both pricing rules the limit price sets precedence and trading probability, but sets the trade price only under the discriminatory rule; uniform pricing lets limit orders fill at better prices, so traders bid and offer more aggressively (p.143)
- [warning/market_structure] continuous markets cannot enforce uniform pricing: large traders split orders into sequences and recreate discrimination themselves, whereas discriminatory markets do the splitting internally (p.143)
- [rule/market_structure] halts followed by a single-price auction reopen switch pricing from discriminatory to uniform; halts may also damp volatility by warning liquidity suppliers of unusual imbalances (p.143)

### p.144 (actionable)
- [table/market_structure] Table 6-9: continuous-auction total surplus is 1.0 versus 1.6 for the single-price auction on identical order flow — Sam and Stu traded at their own valuations, contributing nothing (p.144)
- [analysis/execution] the market buyer paid up (average 20.15, surplus 0.6 versus 1.2 at the call); immediacy has a measurable price (p.144)

### p.145 (actionable)
- [principle/market_structure] dealers extract profits but also help markets allocate the traded item between buyers and sellers; their behavior differs across call and continuous structures (p.145)
- [warning/backtest] a single-price auction produces lower volume than a continuous auction on the same order flow — volume alone is a poor proxy for a market's surplus-generating ability (p.145)

### p.146 (actionable)
- [figure/market_structure] full-page figure on crossing networks: how crossing prices are set relative to NYSE closing prices and which allocation rules distribute fills when crossing buy and sell volumes mismatch (p.146)

### p.147 (actionable)
- [analysis/liquidity] crossing networks fill under 10 percent of submitted order volume; traders use them because crossing commissions run only 1 to 2 cents per share and crossing has no immediate price impact (p.147)
- [rule/market_structure] POSIT pro rata example: one 3,000-share sell against buys of 5,000 and 10,000 — sell volume is 20 percent of buy volume, so the seller fills fully and each buyer fills 20 percent (1,000 and 2,000 shares) (p.147)
- [analysis/market_structure] price ownership conflict: primary markets claim crossing venues skim the easiest order flow using prices they did not pay to produce; crossing users counter that non-participants should not fund price discovery (p.147)

### p.148 (actionable)
- [analysis/market_structure] 4 P.M. crosses price off stale closes while values keep moving (regional exchanges to 4:30, Nasdaq after-hours, Chicago index futures/options to 4:15 Eastern) — informed traders pick their side, an adverse-selection problem for everyone else (p.148)
- [rule/market_structure] both evening crossing systems exclude stocks with significant after-hours news to blunt that adverse selection (p.148)
- [analysis/execution] derivative pricing invites manipulation: a 1,000-share sell at 1:29:30 pushing IBM down 3 cents saves 15,000 dollars on a 500,000-share contract for a 30-dollar cost (p.148)

### p.149 (actionable)
- [example/psychology] Jesse Livermore bucket-shop episode (retold in Reminiscences of a Stock Operator): bucketeers are bookies taking customer bets on stocks, with settlement practices rigged for the house (p.149)
- [analysis/market_structure] legitimate exchanges may choose final settlement prices to represent fair values when market prices look wrong — the institutional opposite of bucket-shop pricing (p.149)

### p.150 (actionable)
- [principle/market_structure] pricing rules assign power: the discriminatory rule favors large liquidity demanders, the uniform rule favors small liquidity suppliers, and the derivative rule favors informed traders and manipulators (p.150)
- [rule/market_structure] price priority is self-enforcing; secondary precedence rules (time, display, public order, size) are not, and need a large minimum increment to matter economically (p.150)
- [principle/market_structure] chapter points to remember: single-price auctions maximize trader surplus; continuous auctions generate more volume for given flow; derivative pricing is manipulation-prone (p.150)

### p.151 (actionable)
- [analysis/market_structure] design questions: should the minimum increment be tiny with secondary precedence abolished, and can continuous markets ever effectively enforce uniform pricing? (p.151)
- [analysis/validation] enforcing uniform pricing continuously would require blocking order splitting or repricing earlier trades — difficult mechanism design (p.151)

### p.152 (actionable)
- [definition/market_structure] brokers are agents arranging trades for clients for commissions and trade client orders; dealers trade their own accounts (p.152)
- [analysis/market_structure] automated order-driven execution systems are essentially electronic brokers competing with traditional brokers, yet regulators classify some as exchanges and near-identical ones as brokers (p.152)

### p.153 (actionable)
- [table/market_structure] Table 7-1 brokered transaction types: order flow (small/medium sizes matched against displayed orders and quotes), block (large sizes needing search for hidden counterparties), new and seasoned offerings (distribution for issuers), mergers and acquisitions (company-level deals run by investment banks) (p.153)
- [analysis/market_structure] brokers are low-cost trade arrangers because they solve clearing and settlement cheaply, access venues clients cannot, and know who might trade (p.153)

### p.154 (actionable)
- [analysis/market_structure] clearing and settlement is the most important yet least appreciated reason to use brokers: when settlement lags negotiation, counterparties carry performance risk (p.154)
- [analysis/market_structure] brokers are also better negotiators than most clients and can represent orders when clients are unavailable (p.154)

### p.155 (actionable)
- [rule/market_structure] in a brokerless market every trader must credit-check every counterparty, so the number of required checks grows with the square of participants; brokers centralize credit evaluation (p.155)
- [analysis/market_structure] centralized credit clearing is a network-economies service that gets cheaper per participant as volume grows (p.155)

### p.156 (actionable)
- [example/psychology] first-time floor visitors see sensory chaos (jackets, shouting, hand signals, bells) that is actually highly organized (p.156)
- [rule/market_structure] membership examinations protect markets from unskilled traders who would slow trading, confuse others, and generate mistakes (p.156)

### p.157 (actionable)
- [analysis/market_structure] brokers give retail traders dealer access: direct dealer relationships are too expensive to establish for the volume retail does (credit, clearance, settlement fixed costs) (p.157)
- [analysis/market_structure] retail clients also use brokers for market information and order handling they cannot self-provide (p.157)

### p.158 (actionable)
- [analysis/market_structure] block brokers face a circularity: clients only spend time with brokers who are players, but new brokers become players only by knowing clients — trust must be bootstrapped (p.158)
- [analysis/market_structure] the block broker's core inventory is knowledge of who wants to take the other side (p.158)

### p.159 (actionable)
- [analysis/psychology] floor traders scrutinize brokers' mannerisms like poker tells; brokers negotiating without a personal stake are less emotionally involved than clients (p.159)
- [analysis/execution] delegating negotiation to an unvested agent can get poor negotiators better prices (p.159)

### p.160 (actionable)
- [analysis/system_design] brokerage firms are structured as largely independent businesses (trading front office, back office, research) under one brand (p.160)
- [example/market_structure] Archer Daniels Midland box: why a corporate client routes agency orders through a broker rather than trading directly (p.160)

### p.161 (actionable)
- [analysis/system_design] back-office responsibilities: maintaining accounts, clearing and settling trades, and record keeping that supports the firm and its clients (p.161)
- [example/market_structure] 1968 Wednesday trading halts: U.S. equity volume outran brokerage paperwork capacity, halting markets — back-office throughput is systemic infrastructure (p.161)

### p.162 (actionable)
- [analysis/system_design] data systems with different protocols integrate poorly, so the trading-software industry develops shared communication standards (p.162)
- [example/market_structure] squawk boxes broadcast order-flow chatter across brokerage desks so dispersed traders share one audio room (p.162)

### p.163 (actionable)
- [analysis/system_design] the cashier's department invests client cash balances fully and runs securities lending, converting idle balances into revenue (p.163)
- [analysis/regulation] licensing examinations recur even for college-educated hires inside brokerage firms (p.163)

### p.164 (actionable)
- [definition/market_structure] broker revenue stack: commissions primary; payments for order flow, interest on cash balances, margin interest, underwriting fees, M&A consulting, and securities lending fees secondary (p.164)
- [analysis/market_structure] brokerage commissions are negotiable in most countries; posted rate cards are anchors, not prices (p.164)

### p.165 (actionable)
- [table/cost] Table 7-2 (2001 retail commissions): deep-discount brokers 12 dollars per market order and 15 per limit stock trade, 1 dollar per option contract (minimum 15), 3 dollars per bond (minimum 35), 40 dollars per Treasury trade, 7 dollars per futures contract round-turn (p.165)
- [analysis/cost] discount brokers ~30 dollars per stock trade and options at 29 plus 1.6 percent of principal; full-service stock commissions are per-share with 100-250 dollar minimums and highly negotiable, or clients pay 1-2 percent of assets annually; discount FCMs ~30 dollars per futures round-turn, full-service 80-125 (p.165)

### p.166 (actionable)
- [analysis/regulation] U.S. fixed commissions ended May 1, 1975; before deregulation, automation and institutional volume made fixed rates highly profitable, so brokers competed for order flow with services instead of price (p.166)
- [definition/market_structure] soft commissions: brokers pay for client services (research, data) out of commission revenue — non-price competition for flow (p.166)

### p.167 (actionable)
- [analysis/regulation] funds prefer soft-dollar purchases because volatile returns hide expense lines from cost-sensitive investors (p.167)
- [rule/regulation] SEC rules adopted 1995 require investment companies (mainly mutual funds) to report the value of goods and services brokers provide on their behalf (p.167)

### p.168 (actionable)
- [rule/regulation] ERISA treats commissions as pension plan assets, so private pension trustees must return any recaptured commissions and generally avoid recapture deals (p.168)
- [definition/market_structure] payments for order flow are dealer payments to brokers for their clients' orders; at E*TRADE these were 24 percent of transaction revenue in 1997 but only 15 percent by Q2 2001 as decimalization narrowed dealer spreads (p.168)
- [formula/cost] margin pricing ladder: broker call money rate sits about 2.5 points above short-term T-bill rates; small loans under 5,000 dollars price 2 points above call, loans over 1 million price 1 point below call; brokers earn 70 dollars per year per 1,000 dollars of unremunerated cash at 7 percent (p.168)

### p.169 (actionable)
- [definition/risk] futures margin is a performance bond: initial margin (clearinghouse minimum, brokers may require more) posted in cash or securities to cover potential losses (p.169)
- [rule/risk] variation margin: losses are deducted from the account as they occur, keeping exposure collateralized daily (p.169)

### p.170 (actionable)
- [definition/risk] synthetic short position built from options or futures (long put plus short call at the same strike and maturity plus a bond, per put-call parity) replicates short-sale economics and lets sophisticated retail sellers monetize short proceeds (p.170)
- [analysis/execution] synthetics sidestep the stock-loan channel that otherwise controls access to short-sale proceeds (p.170)

### p.171 (actionable)
- [analysis/system_design] brokerage units run as entrepreneurial fiefdoms with pay tied to unit performance, which both motivates effort and discourages key staff from spinning out (p.171)
- [analysis/psychology] brokers who generate their own order flow are paid mainly on commission (p.171)

### p.172 (actionable)
- [analysis/system_design] information technologies show economies of scale: average cost per unit of output falls with usage, so large brokerages enjoy structural cost advantages (p.172)
- [analysis/market_structure] fixed system costs spread over more accounts push brokerage toward concentration among big firms (p.172)

### p.173 (actionable)
- [analysis/execution] broker service quality means buying low, selling high, and not missing subsequent moves — but clients cannot observe whether the best available prices were obtained or why a trade never happened (p.173)
- [analysis/validation] broker-performance measurement is structurally noisy: missing counterparty demand and insufficient aggressiveness are observationally equivalent to clients (p.173)

### p.174 (actionable)
- [definition/execution] in practice best execution means the execution a client expects given fees paid and the client's auditing limits — best execution is defined relative to monitoring cost (p.174)
- [definition/market_structure] dual traders (broker-dealers) trade both for clients and for themselves, an unavoidable conflict of interest (p.174)

### p.175 (actionable)
- [analysis/market_structure] brokers owning dealer subsidiaries internalize order flow by routing it to themselves; payments for order flow are the pecuniary and nonpecuniary inducements dealers offer brokers for that flow (p.175)
- [rule/market_structure] broker-dealers also swap order flow reciprocally by instrument when one lacks a dealing subsidiary in that product (p.175)

### p.176 (actionable)
- [analysis/regulation] fraud deterrence rests on supervision of trading, investigation of suspicious practices reported by honest traders, and audit trails recording every order's submission, disposition, and market conditions (p.176)
- [analysis/regulation] broker dishonesty tracks incentive math: fraud rises when gains exceed expected costs (lost business, ruined reputation, sanctions) (p.176)
- [analysis/regulation] brokers are more honest in transparent markets with strong audit trails and where reputations are valuable; penny-stock fraud clusters in small, young firms (p.176)

### p.177 (actionable)
- [example/regulation] NASD Regulation's Central Registration Depository (CRD) stores broker employment, registrations, disciplinary events, complaints, arbitrations, and civil actions — a public vetting tool (p.177)
- [analysis/regulation] public databases lower the information cost of avoiding dishonest brokers (p.177)

### p.178 (actionable)
- [definition/regulation] front running: a broker improperly lets one order trade ahead of another so the first profits from the second's price impact; it harms front-run traders (worse fills) and their brokers (lost business) (p.178)
- [definition/regulation] inappropriate order exposure: showing a client's order for someone else's benefit — a small trader buys ahead of Earl's large buy, and a dealer lifts offers to avoid filling Earl cheaply, raising Earl's average price (p.178)
- [rule/regulation] brokers may expose orders only for client benefit; when a counterparty cannot fill the full size, only a partial exposure is appropriate (p.178)

### p.179 (actionable)
- [definition/regulation] fraudulent trade assignment: when one broker executes same-side orders for multiple clients, the dishonest broker assigns the best fills to favorites; broker-dealers may quietly keep the best trades for themselves (p.179)
- [definition/regulation] prearranged trading: the broker trades a client's order with a confederate at off-market prices, hiding the worse execution from the client (p.179)

### p.180 (actionable)
- [definition/regulation] churning: trading a client's account frequently without accomplishing anything, monetized through commissions — the churn-and-burn sales model (p.180)
- [analysis/regulation] churn-heavy firms must constantly acquire new clients as they exhaust old ones, so they over-invest in acquisition and advertising (p.180)

### p.181 (actionable)
- [definition/market_structure] bearer bonds: possession implies ownership; holders clip coupons for interest and principal, which was economical when tracking ownership changes was costly (p.181)
- [rule/market_structure] most new bonds are now registered because U.S. regulations require it — registration supports taxation and theft protection (p.181)

### p.182 (actionable)
- [example/market_structure] short sales create overvoting risk: a street-name lender's client and the record owner of the borrowed shares both believe they own the same 100 shares (p.182)
- [rule/market_structure] only holders of record may vote; beneficial owners merely recommend how their broker votes, and brokers prorate votes when shares have been lent (p.182)
- [example/market_structure] The Depository Trust Co. holds about 20 trillion dollars of assets for participants, mostly registered to its nominee Cede & Co. (folklore: Cede stands for Central Depository) (p.182)

### p.183 (actionable)
- [example/regulation] Sunpoint Securities (Longview, Texas; began 1989, ceased operations November 18, 1999) failed with insufficient assets to cover client liabilities; the SEC alleged its CEO and CFO stole 25 million dollars from a client money market account (p.183)
- [analysis/regulation] broker theft of client cash motivates SIPC insurance and segregation rules (p.183)

### p.184 (actionable)
- [rule/regulation] SIPC (created 1970): nearly all SEC-registered broker-dealers are members (exempt: pure mutual-fund distributors, variable annuity/insurance sellers, offshore-only firms); street-name securities and cash pass to clients pro rata with coverage capped at 100,000 dollars cash and 500,000 dollars combined (p.184)
- [rule/regulation] SIPC is funded by member assessments and fund interest, and may borrow up to 1 billion dollars from the U.S. Treasury; claims must be filed roughly within 30-60 days of published bankruptcy and never later than 6 months (p.184)
- [example/regulation] the largest SIPC payout was Sunpoint's: 31 million dollars to 9,738 investors (p.184)

### p.185 (actionable)
- [example/regulation] complaint channels: NASD Regulation, the SEC complaint portal, and National Futures Association dispute programs collect and attempt to resolve public complaints (p.185)
- [analysis/regulation] grievance programs are a deterrence layer that only visibly works when abused — deterrence looks unnecessary when effective (p.185)

### p.186 (actionable)
- [principle/regulation] chapter takeaway: brokerage operations and clearing/settlement mechanisms are designed to shrink fraud opportunities (p.186)
- [analysis/regulation] best-execution enforcement is bounded by what clients can audit (p.186)

### p.187 (actionable)
- [analysis/regulation] chapter questions: are order-flow payments kickbacks, what is best execution, and why should clients value broker reputation (p.187)
- [analysis/cost] commission design question: deep-discount flat per trade, institutional fixed per share, other institutional value-based — pricing follows service and size (p.187)

### p.188 (actionable)
- [principle/market_structure] Part II plan: Chapter 8 explains why traders trade using 32 trader types and each type's benefit; Chapter 9 evaluates what makes markets good (p.188)
- [analysis/psychology] traders often do not know why they trade, so they trade when they should not and abstain when they should (p.188)

### p.189 (actionable)
- [principle/market_structure] the eight motives for trading: invest, borrow, exchange assets, hedge risks, distribute risks, gamble, speculate, deal (p.189)
- [analysis/psychology] understanding why people trade is prerequisite to using markets effectively and to recognizing your own edge (p.189)

### p.190 (actionable)
- [analysis/psychology] many traders hold multiple identities at once — investing, speculating, and gambling simultaneously (p.190)
- [analysis/market_structure] benefits traders obtain depend on their motives, so market-structure decisions must be weighed against each trader type (p.190)

### p.191 (actionable)
- [definition/market_structure] utilitarian traders trade for benefits other than trading profits: investors, borrowers, asset exchangers, hedgers, gamblers, fledglings, cross-subsidizers, and tax avoiders (p.191)
- [principle/market_structure] profit-motivated traders can only profit because utilitarian and futile traders are present — counterparties are structural (p.191)

### p.192 (actionable)
- [analysis/market_structure] ballpark 2000 figures: U.S. personal consumption 7 trillion dollars (1 trillion health); retirees consumed about 2 trillion, financed 1.3 trillion after 0.7 trillion of government transfers (p.192)
- [analysis/market_structure] total 2000 U.S. equity volume exceeded 43 trillion dollars; retiree equity selling would be about 3 percent of volume if stocks were their only asset, about 0.6 percent if they sold all capital assets pro rata; workers' saving adds roughly 0.6 percent — investment-motivated trading is at most 1.2 percent of volume (p.192)
- [warning/backtest] even inflating the estimate tenfold leaves investing under one-eighth of equity volume — do not model order flow as primarily buy-and-hold investing (p.192)

### p.193 (actionable)
- [definition/market_structure] borrowers create debt (bonds, commercial paper, mortgages, bank loans, card debt) to move money from future to present; only creditworthy large corporations and governments can issue directly to the public (p.193)
- [analysis/macro] individuals and small businesses cannot issue public debt because public investors cannot assess their creditworthiness, so banks and finance companies intermediate (p.193)

### p.194 (actionable)
- [analysis/macro] where property rights and contract enforcement are weak, financial markets barely function: lending retreats into family networks and strongmen dominate public credit (p.194)
- [analysis/macro] wealth-moving technology substitutes for markets in underdeveloped economies — market quality is a development variable (p.194)

### p.195 (actionable)
- [definition/market_structure] asset exchangers swap one asset for another with greater current use; the venues for such trades are called cash or spot markets (p.195)
- [example/market_structure] carryout food purchases are a cash market example — immediate delivery, immediate payment (p.195)

### p.196 (actionable)
- [definition/risk] hedgers trade to exchange risks they do not want for positions that offset them, using forwards, futures, options, and swaps (p.196)
- [definition/risk] unhedged exposed positions are called naked (p.196)

### p.197 (actionable)
- [analysis/risk] a farmer-baker forward pair offsets farming and baking losses so total profits stop depending on grain prices (p.197)
- [rule/risk] forwards fail as mass hedging vehicles for three reasons: counterparties must find each other, each must trust the other to perform, and delivery terms must match (p.197)
- [definition/risk] futures solve all three: standardization makes everyone trade the same instrument and a clearinghouse interposes itself as buyer to every seller and seller to every buyer, eliminating bilateral credit risk (p.197)

### p.198 (actionable)
- [definition/risk] because the clearinghouse stands opposite every position, traders offset by selling or repurchasing contracts instead of delivering; few traders make or take delivery (p.198)
- [example/risk] the North Dakota farmer hedges by selling September Chicago Board of Trade wheat futures short (p.198)

### p.199 (actionable)
- [formula/risk] S&P 500 futures contract value is 250 times the index; December final settlement uses a special opening quotation of the index on the third Friday of December (p.199)
- [formula/risk] index hedge sizing: Jack believes Apple beta is 1.0, so he targets 550,000 dollars of index exposure; with the index at 1,084, selling 2 contracts gives about 542,000 dollars (2 x 250 x 1,084) (p.199)
- [principle/risk] hedging the market leaves only the stock-specific view — speculators do best exposing themselves only to risks they understand best (p.199)

### p.200 (actionable)
- [analysis/risk] a put hedge is nonlinear: deep in-the-money puts offset further stock declines nearly one-for-one, while out-of-the-money puts barely offset rises — insurance that strengthens as losses grow (p.200)
- [rule/risk] the option premium is the price of downside protection with upside retained; the hedge works whether or not the puts are exercised (p.200)

### p.201 (actionable)
- [definition/risk] swaps exchange cash flows: one side pays a rate fixed at inception, the other pays a variable rate indexed to a benchmark like LIBOR (p.201)
- [example/risk] Wilshire swaps fixed for variable receipts so rising short rates that raise deposit costs are offset by the swap leg (p.201)

### p.202 (actionable)
- [table/market_structure] Table 8-1: successful hedging markets span agricultural products (corn, wheat, oats, soybeans, meal, oil), industrial products (copper, gold, platinum, silver, crude oil, heating oil), and financials (Treasury bonds/notes/bills, Eurodollars, Euroyen) (p.202)

### p.203 (actionable)
- [definition/psychology] gamblers are not speculators: speculators use information to predict price changes better than most traders and trade to profit; gamblers trade for entertainment (p.203)
- [example/market_structure] off-track betting shops parallel storefront gambling venues — legal recreational betting markets (p.203)

### p.204 (actionable)
- [example/psychology] Brad's paper portfolio beat the market for years, so he went live — and live results diverge from simulated ones (p.204)
- [analysis/validation] paper trading omits execution friction and psychological pressure, making it a weak validation signal (p.204)

### p.205 (actionable)
- [rule/regulation] capital gains are taxed on realization in many countries, so realizing losses and deferring gains cuts current taxes — the tax-deferral trade (p.205)
- [analysis/regulation] tax avoiders are utilitarian traders whose motive is exploiting such loopholes (p.205)

### p.206 (actionable)
- [rule/regulation] U.S. capital loss exclusion: individuals may offset up to 3,000 dollars of taxable labor income per year with capital losses; beyond that losses only offset gains (p.206)
- [example/regulation] Ron holds individual stocks instead of a mutual fund so he can harvest year-end losers for the exclusion (p.206)

### p.207 (actionable)
- [principle/market_structure] utilitarian traders pick instruments that solve their problems: tolerable risk, needed assets, correlated hedges, exciting bets (p.207)
- [principle/market_structure] profit-motivated traders trade only when they expect to profit — the discipline is refusing trades without an edge (p.207)

### p.208 (actionable)
- [definition/market_structure] parasitic traders: order anticipators — front runners (act on decided trades), sentiment-oriented technical traders (predict undecided trades), squeezers (act on forced trades) — plus bluffers (rumormongers, price manipulators); none use fundamental information (p.208)
- [definition/market_structure] technical traders split into information-oriented (informed: find prices inconsistent with fundamentals using prices, volumes, short interest, money flows, block and insider data) and sentiment-oriented (order anticipators) (p.208)
- [definition/market_structure] dealer varieties: market makers supply small-size liquidity on demand and trade in and out many times a day; block facilitators take days or weeks to unwind large positions and serve chosen clients (p.208)

### p.209 (actionable)
- [table/market_structure] Table 8-4 maps profit-motivated strategies to proprietary information: informed traders (value, news, technical, arbitrage — fundamental data), order anticipators (others' trades: submitted, likely, or forced), bluffers (who can be fooled), dealers (relation between prices and order flow) (p.209)
- [principle/market_structure] every successful profit-motivated trader needs an informational advantage others lack (p.209)

### p.210 (actionable)
- [definition/market_structure] informed traders know fundamental values better via superior data access and analysis, profiting when prices track those values (p.210)
- [analysis/psychology] oxymoron box: active investment managers are speculators betting on their own skill; passive/index managers are investors — label versus behavior (p.210)

### p.211 (actionable)
- [example/risk] Nick Leeson at Baring Futures Singapore (1994) was believed to run low-risk OSE/SIMEX Nikkei 225 arbitrage but was making unhedged directional bets (p.211)
- [example/risk] after the January 17, 1995 Kobe earthquake he bought heavily to support the Nikkei ahead of a February 24 bonus date; losses of 1.38 billion dollars bankrupted Barings, and ING bought it in 1995 for one pound (p.211)
- [warning/risk] Leeson was both head trader and head of settlements, letting him hide losses — separation of duties is the control that failed (p.211)

### p.212 (actionable)
- [figure/market_structure] figure continuing the trader taxonomy: the parasitic traders branch (order anticipators and bluffers) hanging off the profit-motivated division (p.212)

### p.213 (actionable)
- [definition/market_structure] futile traders are unskilled, irrational, or poorly advised; they expect profit but consistently lose (p.213)
- [principle/market_structure] utilitarian and futile traders lose on average to profit-motivated traders and are the source of their profits — profitable trading requires understanding why the losing side trades (p.213)
- [definition/psychology] disentangle investing (uninformed traders moving money forward), speculating (predicting prices), and gambling (paying for excitement) — commonly confused (p.213)

### p.214 (actionable)
- [analysis/risk] question: with Apple beta 1.3 the futures hedge ratio scales up proportionally, changing the exposure analysis (p.214)
- [analysis/market_structure] questions: interest-rate effects on dividend-capture trades and whether financial gambling should be discouraged (p.214)

### p.215 (actionable)
- [principle/regulation] standing market-structure debates: consolidate all orders into a central limit order book; quote-driven versus order-driven; allow internalization and preferencing; impose price limits or halts; floor versus screen; dealer concessions; electronic market links; trading hours; limit-order-book visibility; market-data ownership; tradable products (p.215)
- [principle/market_structure] any structural change moves liquidity, transaction costs, volatility, price quality, and the distribution of trader profits (p.215)
- [analysis/regulation] the chapter introduces a welfare-economics paradigm for judging structural changes (p.215)

### p.216 (actionable)
- [analysis/regulation] structure is contested by legislators, regulators, administrators, judges, exchanges/brokers/clearing agencies/information providers, issuers (via listing venue choice), traders (via where they trade), voters, and lobby groups (p.216)
- [analysis/regulation] welfare economics supplies the decision framework; the author notes pure self-improvement readers may skip the chapter (p.216)

### p.217 (actionable)
- [definition/regulation] positive analyses are objective (same assumptions plus data should yield same results); normative analyses are subjective welfare judgments (p.217)
- [rule/regulation] a proper normative argument has four parts: list reasonable alternatives, specify welfare criteria and acceptable trade-offs, run positive analysis of each alternative, choose the welfare-maximizing policy (p.217)
- [warning/regulation] the policy-as-objective trap: when a policy becomes the goal rather than the path to welfare, results are poor (p.217)

### p.218 (actionable)
- [analysis/market_structure] dealers prefer quote-driven markets (no competition from public liquidity suppliers); since trading is zero-sum in profits, dealer profits are buy-side transaction costs, so buy-side traders who value liquidity below its cost prefer order-driven markets — irreconcilable preferences (p.218)
- [definition/market_structure] market welfare economics needs a social welfare function to rank alternative structures; private benefits accrue to traders, public benefits to everyone (p.218)
- [principle/liquidity] markets serve utilitarian traders best when liquid: high transaction costs push investors, borrowers, exchangers, hedgers, and gamblers to substitutes outside markets (p.218)

### p.219 (actionable)
- [definition/market_structure] zero-coupon bonds maturing at various dates attract both investors (exact future payoff) and borrowers (clean liabilities) (p.219)
- [principle/market_structure] primary profit-motivated traders: dealers sell liquidity to impatient traders who want to trade now; speculators trade expected future price changes (p.219)

### p.220 (actionable)
- [principle/macro] efficiency requires equal expected marginal benefit of each resource across all its uses; reallocating from low to high marginal-benefit projects raises welfare (p.220)
- [analysis/macro] efficient allocation demands extraordinary information about needs, production, and distribution — highly interrelated decisions (p.220)
- [analysis/macro] command economies fail on information volume and quality, political distortion of plans, implementation incentives, and accountability (p.220)

## Chunk highlights (for assembly)

### Key definitions
- **market structure archetypes** (p.123): quote-driven (dealers supply all liquidity and arrange trades), order-driven (rules match public orders), brokered (brokers search for counterparties)
- **call vs continuous markets** (p.123): call markets trade only when called; continuous markets trade whenever open — also floor vs distributed, screen vs oral vs phone, transparent vs opaque
- **liquidity supply/take** (p.126): bidding or offering supplies liquidity; accepting a bid or offer takes liquidity
- **order precedence hierarchy** (p.130): price priority first, then secondary rules (time, display, public order, size) that decide same-price queuing and excess fills
- **trade pricing rules** (p.150): discriminatory (each fill at the standing limit's price; favors large takers), uniform (one clearing price; favors small suppliers), derivative (crossing networks; favors informed and manipulators)
- **crossing network** (p.147): confidential, anonymous system crossing at derivative prices; fills under 10 percent of volume at 1-2 cents/share with no immediate impact
- **stale and manipulated prices** (p.148): a stale price no longer reflects value; a manipulated price was deliberately moved — the two failure modes of derivative pricing
- **broker vs dealer** (p.152): brokers are commission-paid agents trading client orders; dealers trade own accounts; dual traders are broker-dealers (p.174)
- **payments for order flow** (p.168): dealer-to-broker payments for client orders; 24 percent of E*TRADE transaction revenue in 1997, 15 percent by Q2 2001
- **front running / inappropriate order exposure / fraudulent assignment / churning** (p.178-180): the four canonical broker frauds against client orders
- **futures contract** (p.197): standardized forward with a clearinghouse interposed between every buyer and seller, removing bilateral credit risk
- **trader taxonomy** (p.191, 207, 213): utilitarian (invest, borrow, exchange, hedge, gamble, learn, subsidize, avoid tax) vs profit-motivated (informed, technical, anticipators, bluffers, dealers) vs futile (unskilled, irrational, poorly advised)
- **best execution** (p.174): the execution a client expects given fees paid and audit limitations
- **SIPC** (p.184): 1970 brokerage-failure backstop; 100,000 cash / 500,000 combined coverage, pro rata distribution of street-name assets

### Parametrized formulas / rules
- [TE-F01] trader surplus (p.138, 144): surplus = (assumed value − average trade price) × size; example totals 1.6 for single-price auction vs 1.0 for continuous auction on identical flow
- [TE-F02] clearing price selection (p.135): pick the price maximizing min(demand, supply) cumulative volume; 20.0 with 7 units beat 20.1 with 6
- [TE-F03] excess demand schedule (p.135): excess demand = cumulative demand − cumulative supply at each price; sign decides which side's secondary precedence applies
- [TE-F04] pro rata allocation (p.130, 147): fill fraction = own size ÷ total same-side size (10 vs 20 contracts → 1/3 and 2/3; 3,000 sold into 15,000 bought → buyers fill 20 percent)
- [TE-F05] discriminatory pricing walk (p.139-141): marketable order fills sequentially at each standing limit price (2 at 20.1 then 2 at 20.2 → average 20.15)
- [TE-F06] floor latency bounds (p.117): best data <3 seconds, best routing <5 seconds — the off-floor reaction handicap floor traders exploit
- [TE-F07] S&P 500 futures notional (p.199): contract = 250 × index; 2 contracts at index 1,084 = 542,000 dollars; hedge ratio = beta × target notional ÷ (multiplier × index)
- [TE-F08] margin rate ladder (p.168): broker call money ≈ T-bill + 2.5 points; loans <5,000 dollars price call + 2, loans >1,000,000 price call − 1
- [TE-F09] crossing fill cap (p.147): expected crossing fill <10 percent of submitted volume at 1-2 cents per share
- [TE-F10] investment-motivated volume share (p.192): ≤1.2 percent of 43 trillion dollars of 2000 U.S. equity volume; even 10x error stays under one-eighth
- [TE-F11] SIPC caps (p.184): 100,000 dollars cash, 500,000 dollars combined, claims within 30-60 days of publication, absolute 6-month limit
- [TE-F12] efficiency condition (p.220): allocation efficient when expected marginal benefit of each resource is equal across all uses

### Playbook candidates
- TE-tick-regime (p.128, 168): split backtests at decimalization (2000-2001) — tick size changes spread costs and order-flow economics; model regime-dependent spreads
- TE-floor-latency (p.117): for pre-electronic venues, impose ≥8 second reaction delay on off-floor strategies (data <3s + routing <5s) before acting on signals
- TE-crossing-fill-cap (p.147): cap expected fills from crossing-style venues at 10 percent of submitted volume and charge 1-2 cents/share passive fees
- TE-stale-price-guard (p.148): refuse fills priced off a close that predates post-close information flow; apply an adverse-selection haircut to fixed-price crosses
- TE-queue-time-priority (p.127, 130, 140): simulate limit-order fills with price-time precedence — same-price arrivals queue FIFO and behind earlier orders
- TE-book-walk-fills (p.139-141): price marketable orders as a walk across standing limit levels (discriminatory pricing), never a single price
- TE-auction-routing (p.135, 143-144): route large passive orders to call auctions; uniform pricing yields more surplus (1.6 vs 1.0 in the example) than continuous discriminatory fills
- TE-pro-rata-fills (p.130, 147): if a venue allocates pro rata, expected fill = order size ÷ total same-side size at the clearing price
- TE-vol-not-liquidity (p.145): never proxy market quality by volume alone — identical order flow yields different volume under call vs continuous structures
- TE-split-large-orders (p.129, 143): split large orders across counterparties/time; hidden size earned Sally 10,000 dollars of price discrimination savings vs a single sweep
- TE-news-blackout-cross (p.148): block crossing/closing-price executions for names with significant after-hours news events
- TE-beta-futures-hedge (p.199): hedge index exposure with futures sized notional × beta ÷ (250 × index level); keep only the alpha view unhedged
- TE-put-insurance-hedge (p.199-200): model nonlinear put hedges as downside insurance with premium cost, not delta-one protection
- TE-tax-loss-harvest (p.205-206): realize capital losses near year-end to offset gains or up to 3,000 dollars of ordinary income
- TE-margin-finance-cost (p.168): price leverage financing at broker call money ≈ T-bill + 2.5 points with size tiers (+2 small, −1 large)
- TE-commission-schedule (p.165): cost model per 2001 tiers — 12/15 dollars stock, 1 dollar/contract options (min 15), 3 dollars/bond (min 35), 7 dollars futures round-turn, or 1-2 percent annual fee basis

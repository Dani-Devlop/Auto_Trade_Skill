# chunk_6 pages 551-657
Source: Larry Harris, *Trading and Exchanges: Market Microstructure for Practitioners* (Oxford University Press, 2003), pdf pages 551-657 = book pages 538-644 — end of ch.26 Competition Within and Among Markets (§26.5.3-26.9), ch.27 Floor Versus Automated Trading Systems, ch.28 Bubbles, Crashes, and Circuit Breakers, ch.29 Insider Trading, then Bibliography and Index.

## Coverage
- actionable: 62 pages (551-612)
- skipped: 45 pages (p.613: blank scanned page carrying only a site watermark; p.614: bibliography introduction page; p.615: bibliography; p.616: bibliography; p.617: bibliography; p.618: bibliography; p.619: bibliography; p.620: bibliography; p.621: bibliography; p.622: bibliography; p.623: bibliography; p.624: bibliography; p.625: bibliography; p.626: bibliography; p.627: bibliography; p.628: bibliography; p.629: bibliography; p.630: bibliography; p.631: blank scanned page carrying only a site watermark; p.632: index; p.633: index; p.634: index; p.635: index; p.636: index; p.637: index; p.638: index; p.639: index; p.640: index; p.641: index; p.642: index; p.643: index; p.644: index; p.645: index; p.646: index; p.647: index; p.648: index; p.649: index; p.650: index; p.651: index; p.652: index; p.653: index; p.654: index; p.655: index; p.656: index; p.657: back-cover endorsement blurbs, no book content)
- pdf→book page offset: book page = pdf page − 13 (running heads, e.g. pdf p.551 = book 538, pdf p.612 = book 599)

## Distilled notes

### p.551 (actionable)
- [principle/market_structure] Race to the bottom: unregulated intermarket competition forces every venue to match the smallest minimum price increment offered anywhere; the US tick reduction started in the 1990s and culminated in 2001 decimalization — weaker markets (AMEX, ECNs) cut increments first because they had few limit order traders to protect (p.551)
- [condition/liquidity] Without consolidated secondary order precedence rules, no market can enforce order-exposure protections, so public limit order traders supply less liquidity than in a consolidated system with an economically meaningful tick (p.551)
- [definition/regulation] Market services split into private (order routing, accounting — meterable, priced to users) and public (price continuity, insider-trading and manipulation policing — benefits leak to everyone), so unregulated competition undersupplies regulatory services (p.551)
- [analysis/market_structure] §26.6: two consolidation waves — telegraph/telephone era eliminated duplicative city exchanges; the post-1990 wave driven by the order flow externality, computing shifting variable costs to fixed (scale economies), and loosened cross-border rules (p.551)

### p.552 (actionable)
- [strategy/market_structure] Academic proposal: regulators consolidate all trading of each issue into one market; markets then compete for listings annually instead of order flow — preserves competition while capturing consolidation benefits; only academics have shown interest (p.552)
- [principle/market_structure] The order flow externality extends to similar instruments sharing common valuation factors: venues trading any similar instrument attract each other's flow — explains successful domestic market mergers and why stocks trade poorly outside home markets (p.552)
- [analysis/market_structure] §26.7 summary: liquidity attracts liquidity — trading is easiest and cheapest where other traders of the instrument or similar instruments trade; fragmentation wins when differentiation benefits exceed consolidation benefits (p.552)
- [principle/psychology] Clientele mapping: small traders want widely exposed orders, large traders want exposure control; uninformed traders want identification and better prices, informed traders want anonymous consolidated markets; impatient traders prefer quote-driven, patient traders order-driven structures (p.552)

### p.553 (actionable)
- [example/market_structure] RISC vs CISC box: market-structure debates mirror microprocessor architecture debates — a simple processor executing limited instructions fast versus a complex instruction set; a useful analogy for rule-based electronic versus flexible floor trading (p.553)
- [analysis/market_structure] Software parsing complex instructions into simple ones parallels how electronic systems decompose floor traders' multifaceted tasks into mechanical steps (p.553)

### p.554 (actionable)
- [principle/market_structure] Chapter 26 takeaways: a better market structure may never emerge if it cannot attract enough traders from the incumbent to become liquid; the order flow externality is strongest where search costs are highest (p.554)
- [principle/market_structure] Sufficient quote/order transparency that predicts a market order's average execution price lets dealer preferencing weaken the incumbent's externality; arbitrageurs help consolidate fragmented markets when they can observe and act on all segments (p.554)
- [analysis/regulation] Because externality problems pervade the competition for order flow, unregulated competition may not produce the best market structures (p.554)

### p.555 (actionable)
- [analysis/market_structure] Question 13: an innovative market fails when the cost of convincing traders it is beneficial exceeds the extra benefits — the failure condition depends on who bears education costs and whether the market can charge for the benefits delivered (p.555)
- [analysis/market_structure] Question 14: CISC/RISC vendor competition differs from competition among markets because markets internalize the order flow externality while chip vendors do not (p.555)

### p.556 (actionable)
- [analysis/market_structure] Chapter 27 framing: NYSE, CBOT, CME, NYMEX and nearly all US options exchanges remain floor-based; the open question is whether floors cause their liquidity or merely inherit it (p.556)
- [analysis/market_structure] Head-to-head evidence is mixed: Paris Bourse automation took French large-cap trading from London after 1989 (helped by the 1994 stamp-tax repeal); electronic DTB took German T-bond futures from floor-based LIFFE via German bank repatriation (p.556)
- [analysis/market_structure] Electronic challengers vs NYSE largely failed (Optimark collapsed, Arizona Stock Exchange disappointed, Instinet/Archipelago/Island beat Nasdaq but not NYSE) while the electronic ISE captured 16% of traded US equity-option issues within 18 months of its 2000 launch (p.556)

### p.557 (actionable)
- [example/market_structure] Bangladesh replaced its trading floor with automation in 1999 the same year the NYSE weighed a new floor — members view the floor structure itself as the franchise bet, since losing it risks the whole liquidity network (p.557)
- [definition/market_structure] §27.1: two fairness concepts — operational fairness (rules uniformly applied, no cheating) and fair access (equal chance to exploit opportunities); few systems achieve pure fair access (p.557)
- [analysis/market_structure] Automated systems are the fairest because they implement rules exactly; oral-auction scandals involve front running, improper order exposure, fraudulent trade assignment, and prearranged trading; audit trails recording every order submission and disposition keep floor brokers honest (p.557)

### p.558 (actionable)
- [example/execution] Eli's DJIA futures roll: 10-lot June/Sep spread with a 75-point limit (premium to sell side) filled at 70 — bought June at 11,060, sold September at 11,130; at $10/point × 10 contracts the 5-point shortfall = $500; the floor then "corrected" the September price to 11,137 (p.558)
- [warning/execution] Four explanations span typo to deliberate misreporting; the correction plus two points suggests placating the client — automated systems make this entire dispute class impossible, illustrating the audit-trail and fraudulent-trade-assignment argument (p.558)
- [definition/market_structure] §27.1.2 fair access: markets provide fair access when all traders have equal access with no special advantages (p.558)

### p.559 (actionable)
- [parameter/execution] Floor speed gap quantified: best market data systems report in under 2 seconds, best order routing passes an order in under 5 seconds, runner-delivered orders slower — floor traders act on developments before off-floor traders even see them (p.559)
- [analysis/psychology] Floors reveal who is trading and answers to "is this your full size?" — information no data feed carries; brokers with honest size reputations obtain better prices (p.559)
- [analysis/psychology] Pit anatomy advantages: large traders claim best sight-line real estate and bump; tall, loud, and shrill voices (high-frequency sound is directional) win attention; automated markets instead favor keyboard skill, abstract visualization, and computer-generated orders (p.559)

### p.560 (actionable)
- [analysis/market_structure] Oral auctions have a hard capacity limit: too many participants cause time-precedence and price-priority violations, so exchanges declare "fast markets" to excuse brokers from best-price fills; electronic matching is far more scalable because the system enforces precedence (p.560)
- [analysis/market_structure] Negotiation speed: shouting may beat typing a quote, but automated systems finish whole trades faster because price/size/time recording is automatic; oral trading stays faster only for size negotiation (p.560)
- [example/market_structure] Microsoft/NYSE box: Microsoft stayed on Nasdaq partly for distributed-access ideology; the NYSE reportedly reserved the single-letter symbol "M" for it (p.560)

### p.561 (actionable)
- [strategy/liquidity] Size negotiation protocol: parties alternate proposing successively larger sizes until one exceeds what the other accepts — trade size is the last agreed size; fast orally, but against computers accepting only firm orders traders must split orders to hide size (p.561)
- [strategy/liquidity] Two electronic fixes for the display problem: screen-messaging negotiation (Liquidnet, Instinet) and undisclosed-size (iceberg) limit orders matched at the minimum of buy/sell sizes — used in Euronext, GLOBEX, Island (p.561)
- [condition/liquidity] Floors dominate when traders must vet counterparts: everyone avoids well-informed traders and large price-discriminating traders; large traders instruct brokers to deal only with uninformed, non-speculative institutions and refuse bank prop groups (p.561)
- [rule/execution] Brokers ask how much more size follows on the other side; expected continuation justifies worse terms now — the price-discrimination logic of chapter 15 (p.561)

### p.562 (actionable)
- [principle/psychology] Size claims are reputation capital: a broker who says he has no additional size and soon returns for more loses trust permanently; brokers resent clients who lie about full size; most electronic systems offer no credible channel to signal remaining size (p.562)
- [analysis/liquidity] Floor brokers also know latent counterparties who will not display orders until approached — trades an electronic book cannot arrange (p.562)
- [analysis/execution] §27.6: automated systems report market data faster and more accurately because quotes/trades are born electronic; floor reporting needs manual entry by traders or reporters (p.562)
- [analysis/cost] §27.7: both system types carry high creation costs; screen systems run cheap, floors are expensive to operate (p.562)

### p.563 (actionable)
- [warning/system_design] Unreliable-network failure modes: unknown order status after a dropped link risks trading twice; a failed leg between two arbitrage sides leaves the Nasdaq-100-vs-S&P-500 spread unhedged; a connection loss after entry prevents the planned 15-minute exit — the fix is standing stop-loss orders (p.563)
- [analysis/system_design] Reliability playbook: fault-tolerant hardware, redundant systems, dual network paths via different vendors, backup power, a replicated hot disaster-recovery site, excess capacity for demand surges, rigorous QA and redundant data backup (p.563)
- [analysis/system_design] Security and speed requirements: encryption and user authentication against hackers/impersonators; in active markets prices change every second, so stale information means poor decisions (p.563)

### p.564 (actionable)
- [parameter/cost] Off-the-shelf automated exchange systems (pure price-time precedence) cost about 5 million dollars to purchase and set up — popular with emerging markets (p.564)
- [analysis/cost] Electronic systems trade over private data networks: secure but costly (dedicated leased lines run underused); the future is encrypted Internet delivery; operating costs reduce to communications and data backup (p.564)
- [example/system_design] GLOBEX box: after Australian traders feared distance-based delay, designers guaranteed a minimum service quality worldwide; when two computerized traders run the same strategy, the one whose orders arrive first — possibly by under a millisecond — wins (p.564)

### p.565 (actionable)
- [analysis/cost] Floors need highly trained floor brokers plus sales brokers relaying orders — an extra costly, slowing layer; in direct-access electronic systems brokers merely guarantee and settle trades, or add value only through order-submission strategy (p.565)
- [table/market_structure] Table 27-1 contrasts floor vs automated systems: speed (slow vs very fast), information exchange (unlimited vs limited order instructions), order-exposure strategies, distributed access, scalability (limited vs highly scalable), initial/communications/labor costs, fairness (surveillance-heavy vs very fair), audit trails (effortful vs perfect) (p.565)
- [principle/market_structure] §27.8: different strengths appeal to different clienteles — no single market structure will dominate all trading (p.565)

### p.566 (actionable)
- [analysis/market_structure] Active, small-order markets automate first: Madoff Securities and Knight Capital Markets serve high small-order volume well; options markets (many orders, small sizes) will keep automating (p.566)
- [principle/market_structure] Floor systems win at information exchange and broker search — the services large institutions pay for; the NYSE is increasingly an institutional market and its floor will not disappear while it adds unique value (p.566)
- [principle/market_structure] Electronic markets exploit huge scale economies, driving exchange mergers; the order flow externality keeps an incumbent liquid even with inferior technology, so floor survival proves nothing about technological superiority (p.566)
- [principle/system_design] §27.9 takeaways: electronic systems give better audit trails and faster access and scale; floors let brokers exchange information essential for arranging good large trades (p.566)

### p.567 (actionable)
- [analysis/market_structure] Questions: labor savings from floor-to-automation conversion — which jobs vanish (dealers, floor brokers, sales brokers, clerks, surveillance) and where survivors sit; screen-vs-floor choice may depend on asset class (futures, stocks, bonds, currencies, spot commodities, pollution credits, options) (p.567)
- [analysis/cost] Question 2 implies a hidden-cost audit: displaced floor personnel still need office space and communications infrastructure — someone must pay after conversion (p.567)

### p.568 (actionable)
- [definition/risk] Chapter 28: bubbles occur when prices sit far above fundamental values; crashes are very fast falls ("market breaks"; "meltdowns" when volume overloads order handling); the wealth created, destroyed, and redistributed is enormous (p.568)
- [principle/risk] Broad-based bubbles/crashes hitting many instruments at once are rare; most extreme price changes hit single instruments (p.568)
- [analysis/risk] Chapter plan: bubble/crash dynamics, historical examples chosen for microstructure lessons, then how market structure and politics shape regulatory responses (p.568)

### p.569 (actionable)
- [principle/risk] The price accelerator: rising prices transfer wealth from pessimistic shorts to optimistic longs; newly wealthy optimists buy more, and margin-called pessimists buy back shorts — both push prices further up (Treynor's canonical bubble) (p.569)
- [analysis/risk] Bubble dynamics: over-optimistic buyers on new-technology promises ignite it; momentum traders and order anticipators accelerate it; value traders and arbitrageurs fail to cap it — no positions, insufficient capital, short-sale difficulty, or doubt their own value estimates (p.569)
- [definition/risk] Bubbles "pop"; crashes often follow bubbles but occur independently; crashes driven by uninformed liquidity demand are transitory volatility, and panic overshoots below value produce a bounce (p.569)

### p.570 (actionable)
- [analysis/psychology] Confidence is everything: value traders will not fight majority opinion unless sure they are right; because markets aggregate information so well, contrarians must doubt themselves — so bubbles form disproportionately in unproven-technology stocks nobody can value (p.570)
- [analysis/risk] Crash mechanics: aggressive sellers flip sentiment; momentum buyers exit, margin calls and stop-loss orders force sales, order anticipators front-run both; the combined selling crashes prices, then a dead cat bounce follows the overshoot (p.570)
- [definition/risk] Fundamental vs transitory volatility: news-driven changes are permanent; liquidity-driven changes reverse when value traders and arbitrageurs act; bubbles mix both — good news starts them (fundamental), pseudo-informed overreaction extends them (transitory) (p.570)
- [analysis/psychology] Timing box: value traders selling or shorting too early lose the ride; waiting too long forfeits the profit — asymmetric payoff forces timing courage (p.570)

### p.571 (actionable)
- [analysis/risk] 1999-2000 Internet stocks fell on record earnings announcements: the extreme response reflected the prior overpricing, not overreaction to news — bad fundamentals merely trigger the crash; the bubble is the true cause (p.571)
- [analysis/risk] 1929 crash: DJIA fell 13% on Oct 28 and 12% on Oct 29 1929, rebounded 12% and 3% the next two days, but by July 8, 1932 sat at 11% of its Sept 7, 1929 peak; no new high until November 1954 (p.571)
- [analysis/macro] The 1920s bubble: DJIA rose almost 300% from the start of 1924 to the Sept 1929 peak, attributed to speculators borrowing excessively for radio-era technology/media names — RCA needed 34 years to make a new high (p.571)

### p.572 (actionable)
- [figure/risk] Figure 28-1: DJIA around the 1929 crash, plotted at 1929-1932 scale (axes to 400) (p.572)
- [analysis/risk] "Market failures or market corrections?" box: analysts generally cannot attribute large broad-market price changes to identifiable news events (p.572)

### p.573 (actionable)
- [figure/risk] Figure 28-2: DJIA 1980-1992, showing the 1987 crash within a rising decade (p.573)
- [definition/strategy] Portfolio insurance: a dynamic strategy replicating a portfolio plus a put option via a Black-Scholes-based formula — buy as prices rise, sell as they fall, the same price effect as stop orders; the guaranteed minimum corresponds to the put's strike (p.573)
- [warning/risk] "Portfolio manager insurance": in practice insurers ratcheted the put strike up as portfolios rose, locking in gains — which forces more selling in downturns than a fixed strike would (p.573)
- [analysis/macro] Crash context: the Dow rose 44% from the start of 1987 to the Aug 25 high; after the crash it rose 2% (Oct 20) and 10% (Oct 21), made a new high Aug 24, 1989, and still finished 1987 up 2% (p.573)

### p.574 (actionable)
- [parameter/risk] Insurance scale pre-Oct 1987: US market cap ≈ 2 trillion dollars, institutions controlled ≈ 50%, ≈ 10% of institutional funds insured → ≈ 100 billion dollars insured; typical option delta ≈ 0.4, so a 1% market drop forces ≈ 0.4% of 100 billion ≈ 10 million shares of selling against 160 million shares/day total NYSE volume (p.574)
- [analysis/risk] Overhang mechanism: order anticipators sell at the first downtick and buyers withdraw once they expect insurance selling — expectations alone can crash the market even if insurers never trade; nobody knew the aggregate insured amount, and that uncertainty deterred buyers (p.574)
- [condition/risk] Exchange-listed puts would have made insured exposure observable via open interest; dynamic replication hides the aggregate risk transfer — a transparency failure, not just a strategy failure (p.574)
- [analysis/macro] Pre-crash run-up: prices fell 9% in the week before the crash including 5% on Friday; Oct 19 opened hard down; plausible fundamentals (trade deficit, German tensions, rates, dollar, anti-takeover bill, the Iranian platform attack) cannot explain the 36% Dow drop from the Aug 25 high to the Oct 19 close (p.574)

### p.575 (actionable)
- [figure/risk] Figure 28-3: DJIA September-November 1987 around the crash (p.575)
- [analysis/system_design] 1987 capacity failure: crash volumes exceeded NYSE/floor processing; SuperDot orders queued over an hour behind dot-matrix printers, several of which broke down; traders who could not confirm fills phoned in duplicate sells — uncertainty fed panic (p.575)
- [analysis/risk] Futures led cash down (faster system, pure index-risk focus) and the two markets disconnected; managers who trusted insurance protection shifted bond allocations into stocks, possibly building a small bubble in the first three quarters of 1987 (p.575)

### p.576 (actionable)
- [analysis/cost] Dynamic option replication is expensive and unobservable: replication trades always arrive after the price moves that require them, plus they carry price impact — traders routinely underestimate these costs (p.576)
- [analysis/risk] Crash climax distortion: before the Oct 19 1987 close the S&P 500 futures traded more than 10% below the cash index because arbitrageurs could not get reliable stock executions; the unprecedented discount itself scared traders into more selling (p.576)
- [analysis/risk] Nasdaq dealers were unreachable during the crash (overwhelmed; some took phones off the hook); the crash's chief cause was confusion — about insurance selling, execution ability, and the cash-futures spread's meaning (p.576)

### p.577 (actionable)
- [figure/risk] Figure 28-4: DJIA September-November 1989 around the Mini-Crash (p.577)
- [analysis/macro] Global confusion: the 1987 crash was worldwide, with percentage falls abroad often exceeding the US — so US-only explanations fail; Asian/European markets crashed Monday Oct 19 before the US opened, suggesting they anticipated it (p.577)
- [analysis/macro] Agreed transmission channels: US economic size and recession fears, cross-border ownership with shared strategies and cross-market margin sales, and correlated real interest rates across open economies (p.577)

### p.578 (actionable)
- [analysis/risk] Oct 13, 1989 Mini-Crash: the market fell 7% starting at 2:54 PM after a bank consortium refused financing for the UAL leveraged buyout; UAL and takeover-target stocks collapsed and index futures led cash down; recovery took weeks (p.578)
- [analysis/risk] Liquidity-condition explanation: warm Indian-summer weather sent many NYSE and Chicago traders home early by 2:30, so the UAL news hit an unusually thin market unable to absorb the liquidity demand (p.578)
- [example/risk] No Quorum box: the CME rule required a Price Limit Committee quorum to halt S&P 500 futures; on Oct 13, 1989 too many members had left the pit early — a halt-rule design that fails when liquidity disappears (p.578)

### p.579 (actionable)
- [figure/risk] Figure 28-5: mean absolute daily DJIA returns by calendar month, 1901-2000 — autumn months stand out (p.579)
- [analysis/risk] Rumor audit: SEC and CFTC reports cite no manipulation evidence for the Mini-Crash; without proof beyond the UAL news, publicly alleging a marketwide bluff would itself shake confidence (p.579)
- [analysis/risk] Palladium cold fusion bubble begins: Fleischmann-Pons announced cold fusion Mar 23, 1989; a few days later enthusiastic traders bought palladium futures expecting demand to rise (p.579)

### p.580 (actionable)
- [parameter/risk] Why October: 1929, 1987 crashes and the 1989 Mini-Crash all landed in October; Octobers 1929, 1931, 1932, 1987 sit in the 10 most volatile months of the twentieth century; three random extreme events among 1,200 months land in one calendar month with probability 12 × C(100,3)/C(1200,3) ≈ 0.68% — chance is unlikely (p.580)
- [analysis/psychology] Competing explanations: anniversaries as psychological focal points (Oct 1997 volatility on the 10-year anniversary fits); post-recess government intervention season; end-of-summer darkness raising risk aversion (p.580)
- [analysis/risk] The last two theories predict fall-month volatility generally — consistent with figure 28-5 (p.580)

### p.581 (actionable)
- [figure/risk] Figure 28-6: London daily palladium price fixings 1989, annotated at the cold fusion announcement (p.581)
- [analysis/risk] Palladium spiked 24% in three weeks with several closes at the 6-dollar daily price limit, then fell back as labs failed to replicate — classified as fundamental (rational-expectations) volatility, not transitory: traders rationally priced unresolved uncertainty (p.581)
- [definition/analysis] Great company ≠ great investment box: Iomega made excellent products yet was a poor 1996 investment because it was overpriced; a good company is a good investment only if price is not too high (p.581)
- [example/risk] Iomega numbers: intraday high 55 1/8 dollars in early 1996; P/E near 1,000 on 1995 earnings; best-year earnings just 1.26 dollars per split-adjusted share (p.581)

### p.582 (actionable)
- [figure/risk] Figure 28-7: Iomega split-adjusted closing prices 1994-2001; all-time closing high May 23, 1996, three days after a 2-for-1 split (splits: 5-for-4 Nov 25, 1994; 3-for-1 Feb 1, 1996; 2-for-1 Dec 23, 1997) (p.582)
- [analysis/risk] Iomega's peak market value exceeded 10% of IBM's before the stock crashed in 2001 under cheap CD/DVD optical competition (p.582)
- [analysis/risk] Nasdaq bubble mechanics: momentum investors poured money into recently high-performing concentrated funds; the funds recycled inflows into their own holdings, compounding returns; small public floats in technology names amplified it (p.582)

### p.583 (actionable)
- [figure/risk] Figure 28-8: Nasdaq Composite Index 1991-2002 charting the bubble and collapse (p.583)
- [analysis/risk] "You should live so long" box: Nasdaq peaked at 5132.52 in March (printed March 10, 2001); investors who bought the top wait years; Japanese-equity buyers near the Nikkei 38,916 peak (Dec 1989) wait alongside (p.583)
- [analysis/macro] The equity-faith narrative (long-run stocks always beat other assets, evidence drawn mostly from US markets) emboldened holders; Internet brokerages also brought timid, uninformed traders into the market, feeding the bubble (p.583)

### p.584 (actionable)
- [figure/risk] Figure 28-9: Nikkei 225 Stock Average 1960-2000 — the Japanese asset bubble peaked at end-1989 and equity and real estate markets never recovered (p.584)
- [analysis/macro] Japanese monetary policy contribution: extremely low interest rates and rapid money-supply growth in the mid/late 1980s, plus home-biased investors who kept money domestically, pushed up equity and real estate prices (p.584)
- [principle/risk] §28.2.8 summary: crashes resemble vehicle crashes — multiple factors create confusion; uncertainty about risk triggers panic; survivors rarely repeat mistakes, so repeat crashes come from new participants; crashes usually restore rational pricing rather than mark a transitory fault (p.584)

### p.585 (actionable)
- [definition/regulation] Circuit breakers = trading rules that limit activity: trading halts (stop until imbalance resolved or time passes), price limits (all trade prices within a daily range), transaction taxes, margin requirements and position limits, and collars restricting system access (p.585)
- [analysis/liquidity] Halts are most defensible when uninformed order imbalances cause the move: they cut panicking traders off, publicize imbalances, and let liquidity suppliers step in (p.585)
- [principle/liquidity] Key pricing mechanism: a halt switches the resumption from continuous discriminatory pricing (limit orders fill at their limits) to uniform single-price auction pricing — protected limit buyers all get one price, so limit traders offer more liquidity ex ante (p.585)

### p.586 (actionable)
- [rule/regulation] Coordinated post-1987 halt rules (NYSE Rule 80B): Level 1 halt at ≈10% DJIA drop from prior close — 1 hour if before 2:30 PM, 30 minutes between 2:30-3:30, none after 3:30; Level 2 at ≈20% — 2 hours before 1 PM, 1 hour 1-2 PM, none after 2; Level 3 at 30% closes the day (p.586)
- [example/regulation] The rules fired once: Oct 27, 1997 — DJIA down 350 points (4.5%) by 2:35 PM triggered a 30-minute halt, and 200 more points by 3:30 closed the day; exchanges amended to the 10/20/30% schedule in early 1998 (p.586)
- [warning/risk] Gravitational effect: traders fearing a halt push orders in earlier, attracting flow to the price limit and raising volatility; discretionary floor-official halts are less predictable and thus have little gravitational effect (p.586)
- [analysis/liquidity] Halt downside: value traders may stop monitoring if the media will announce halts, thinning liquidity between halts and producing more halts; one market halting diverts flow elsewhere, so regulations must be coordinated (p.586)

### p.587 (actionable)
- [example/risk] Am-I-bankrupt example: 1-million-dollar long futures position, 100,000-dollar margin, 10,000 dollars per point, 100,000 dollars other assets → bankrupt below a 20-point drop; an immediate 25-point drop forfeits only the margin while the broker chases 150,000 dollars (p.587)
- [analysis/risk] Limit-down 5 points/day stretches the loss over five days; an uncertain trader who does not know the total drop keeps posting voluntary margins — halts and limits obscure bankruptcy and ease margin collection, letting markets set lower margin requirements (p.587)
- [condition/regulation] If the gravitational effect is strong, discretionary halts beat rule-triggered ones because traders cannot time around them (p.587)

### p.588 (actionable)
- [analysis/regulation] Margin/tax proposals evaluated trader-by-trader: restricting informed traders slows fundamental price discovery; restricting value traders and dealers raises transitory volatility and cuts liquidity; restricting order anticipators and bluffers lowers transitory volatility (p.588)
- [principle/regulation] Utilitarian traders (investors, borrowers, hedgers, asset exchangers) are uninformed, so restricting them would cut short-run transitory volatility but is foolish — markets exist to solve their problems (p.588)
- [analysis/risk] Margins shrink positions via carrying costs and capital constraints; transaction taxes penalize high-frequency strategies over buy-and-hold (p.588)

### p.589 (actionable)
- [analysis/regulation] Tax incidence: a transaction tax burdens frequent traders — gamblers, bluffers, anticipators (good) but also dealers (bad); dealer exemptions are hard to draw credibly (p.589)
- [principle/risk] Removing uninformed traders can raise long-run transitory volatility: informed traders fund research from uninformed losses, so starving the flow starves value discovery (p.589)
- [analysis/regulation] §28.3.4: circuit breakers surely slow fundamental price changes but their transitory-volatility effect is indeterminate — Rule 80A collars probably slightly raise it (they bind arbitrageurs), halts may lower it (they protect liquidity suppliers); empirical studies inconclusive for rare events (p.589)

### p.590 (actionable)
- [rule/regulation] NYSE Rule 80A collar: after the DJIA moves ≈2% up or down, index arbitrageurs must trade S&P 500 stocks with tick-sensitive orders instead of market orders (p.590)
- [analysis/execution] Collar workarounds: route through floor brokers, split program trades into fewer than 15 SuperDot orders to avoid program classification, hedge with non-index stocks — all raise costs modestly, so the collar's market effect is small (p.590)
- [analysis/liquidity] Arbitrage normally shuttles liquidity to where demand is greatest, canceling imbalances across cash and futures; the collar forces each market to clear separately and probably raises transitory volatility; futures look more volatile intraday because they discover index fundamentals faster, not because they are riskier (p.590)

### p.591 (actionable)
- [rule/regulation] SuperSoes: pre-1987 dealer participation was voluntary and shunned; after the crash Nasdaq made it mandatory — midday withdrawal costs a 20-trading-day lockout from that stock (p.591)
- [analysis/regulation] New products for portfolio insurers (long-dated options) flopped because managers will not buy insurance whose cost is visible (p.591)
- [principle/regulation] §28.4 regulatory risk: initial Rule 80B halted only at a 12% Dow drop — which had happened once ever — a nearly meaningless rule adopted to answer post-crash clamor: adopt and no crash → credit; adopt and crash → no blame (p.591)

### p.592 (actionable)
- [table/regulation] Table 28-1 payoff matrix: adopt breakers → no cost if a crash follows, some benefit if not; don't adopt → high cost if a crash follows, no cost if not — adopting dominates for self-interested regulators (p.592)
- [principle/regulation] Mild vs severe: severe breakers risk blame both ways (crash follows → blamed for causing/mishandling; no crash → blamed for overreacting), so mild breakers dominate severe ones (p.592)
- [example/regulation] Odd/even gas rationing box: 1974 price-controlled rationing created lines without rationing effectively — an archetype of ineffective, blame-safe regulation (p.592)

### p.593 (actionable)
- [table/regulation] Table 28-2: mild breakers (some cost if crash, none if not) dominate severe breakers (possibly high cost if crash, high cost if not) — consistent with regulators acting indecisively under uncertainty (p.593)
- [principle/regulation] Regulatory capture via rent-seeking: specialists and arbitrageurs compete as liquidity suppliers (specialists move liquidity across time; arbitrageurs across markets); Rule 80A restricts arbitrage and benefits specialists (p.593)
- [parameter/market_structure] Power asymmetry at the NYSE (Nov 1997): 470 of 1,366 members were full-time specialists while only 20 members conducted 95% of program trades (p.593)

### p.594 (actionable)
- [analysis/regulation] Specialist political advantage: floor brokers' loyalties lie with specialists; exchange management aligns with specialists because specialist trading benefits only the NYSE while arbitrage also feeds competing futures markets (p.594)
- [analysis/regulation] Rule 80A vs 80B design tells the story: the collar triggers on far smaller moves (±2%, symmetric up/down; imposed almost daily until the 1999 amendment) while halts trigger rarely and only on declines — differential design serves specialists (p.594)
- [principle/risk] §28.5 summary: large price changes usually stem from human error, most commonly overvaluing assets; bubbles pop when confidence fails; regulation arrives too late and treats crashes, not bubble formation; halts/limits at best make extreme moves orderly (p.594)

### p.595 (actionable)
- [strategy/regulation] Anti-bubble policy: empower value traders by cutting information costs, and remove short-sale impediments — consider eliminating the uptick short-sale rule and easing access to short interest on sale proceeds (p.595)
- [principle/psychology] §28.6 points: the most common trader mistake is equating a good company with a good investment; momentum traders are the most susceptible to bubble/crash losses; do not trade instruments you cannot value (p.595)
- [principle/risk] Portfolio insurance destabilizes when widely used and when total insured funds are unknown; it transfers risk, it does not remove fundamental equity risk; halts/limits protect liquidity suppliers by switching discriminatory to uniform pricing, and can stop panics by buying analysis time — but the gravitational effect can raise volatility (p.595)

### p.596 (actionable)
- [analysis/regulation] Questions: why the Fed left margins unchanged post-1987 while other agencies acted; margin rates differ across equities, options, and futures for equivalent exposure — should they be standardized (p.596)
- [analysis/system_design] Questions: how much crash capacity should systems carry, can circuit breakers lower optimal capacity, and was the post-9/11 closure (bonds and futures resumed Thursday, equities Monday Sept 17) wise (p.596)

### p.597 (actionable)
- [definition/regulation] Chapter 29: insider trading = trading on material nonpublic information about value; most of it uses corporate managers' private information; illegal in most countries but only the US, Canada, and Britain enforce seriously (p.597)
- [definition/regulation] Inside information = material information about a security's value unavailable to public traders; material = would move prices if widely known; insiders and their friends cannot trade until public release (p.597)
- [analysis/regulation] Stakes: insider trading affects investor confidence, price efficiency, and liquidity in markets, plus the managerial labor market and executive decisions economy-wide (p.597)

### p.598 (actionable)
- [definition/regulation] SEC working definition: trading a security in breach of a fiduciary duty or trust while possessing material nonpublic information — extended to tipping, tippee trading, and misappropriation cases (p.598)
- [example/regulation] Texas Gulf Sulfur: insiders bought stock and calls Nov 12, 1962-Apr 16, 1964 while the stock rose from 17 3/8 to 29 3/8 dollars; the firm called drilling "inconclusive" on Apr 12, 1964, announced the Ontario ore discovery Apr 16, and the stock hit 71 dollars; the SEC suit succeeded (p.598)
- [principle/regulation] Information status survives any number of handoffs (a tip through a barber chain remains inside information) until broadly released via press release or filing; analysis of purely public data is not insider information; misappropriated information (government reports, unpublished analyst work) cannot be traded (p.598)

### p.599 (actionable)
- [example/regulation] Chiarella: a financial printer's markup man deduced five takeover targets from partially masked documents, bought targets and sold after announcements for about 30,000 dollars over 14 months; convicted under 10(b)/rule 10b-5, the Supreme Court reversed in 1980 for lack of fiduciary duty — the later misappropriation doctrine would convict him today (p.599)
- [analysis/regulation] Enforcement mechanics: exchange surveillance flags large price moves on high volume, then checks for an explaining public release; large pre-news volume/price moves suggest insiders or confederates (p.599)
- [parameter/regulation] US insider trade reporting: initial purchases reported within 10 days; subsequent trades within the first 10 days of the following month; reporting obligations persist 6 months after losing insider status — traders follow these filings as information (p.599)

### p.600 (actionable)
- [example/regulation] Heard on the Street case: WSJ columnist R. Foster Winans leaked column contents to Kidder, Peabody brokers Peter N. Brant and Kenneth P. Felis, Oct 1983-Mar 1984; the scheme made 600,000 dollars, Winans took 31,000 dollars; an observant SEC investigator broke the pattern (p.600)
- [definition/regulation] Misappropriation doctrine: Winans' 1985 conviction (59 counts of securities fraud and conspiracy) rested on violating the Journal's confidentiality, not corporate fiduciary duty (p.600)
- [parameter/regulation] Sentences: Winans 18 months and a 10,000-dollar fine; Felis 6 months; cooperating Brant 8 months; weekend service permitted; all profits disgorged (p.600)

### p.601 (actionable)
- [rule/regulation] Safe harbors and windows: SEC prearranged trading programs let insiders trade while knowing material nonpublic information (plans need not be disclosed); short-swing profits (positions opened and closed within six months) must be returned to the issuer; insiders may not short their employer's stock (p.601)
- [definition/regulation] Trading windows: firms commonly allow employee trading only for one or more weeks after the quarterly earnings announcement week — reducing the perception of trading on nonpublic information (p.601)
- [example/regulation] Regulation FD (fall 2000): intentional disclosures of material nonpublic information must be simultaneous and public, non-intentional ones prompt; analysts opposed it as a price-informativeness loss and a privilege removal (p.601)
- [analysis/regulation] §29.2: insiders rarely trade themselves — they hand information to confederates, so identifying who trades on insider information is often impossible (p.601)

### p.602 (actionable)
- [analysis/regulation] Investigation method: build the list of everyone who knew the information and the list of everyone whose trades benefited from the revelation; intersections become suspects; degrees-of-separation databases (neighbors, coworkers, classmates, vital records, marketing profiles, government records) trace information paths (p.602)
- [example/regulation] Colt Industries: Israel Grossman learned of the July 20, 1986 recapitalization through a shared secretary at the family's law firm; July 11-18 he called 40 friends and relatives who bought 1,400 deep out-of-the-money options for 38,000 dollars — worth 1.5 million dollars the day after the announcement (p.602)
- [analysis/regulation] Detection tail: Philadelphia Stock Exchange surveillance computers flagged the trades and map-pinning showed all buyers lived within a few Brooklyn blocks; Grossman convicted on 38 counts — 2 years prison, 25,000-dollar fine (p.602)

### p.603 (actionable)
- [rule/regulation] Bounty hunting: the SEC may pay up to 10% of collected civil penalties to informants whose information leads to penalties (p.603)
- [analysis/regulation] Proof problem: a sophisticated trader will claim independent analysis of public data and call well-timed trades coincidence; prosecution is nearly impossible absent a discrete information event (multi-year research successes go unannounced for years) (p.603)
- [example/regulation] Ambiguity box: Spencer buys ABC before XYZ's premium bid — insider tip, skilled speculation, or advice that moved the CEO? Alternative D (guilty insider claiming skill) shows the government's evidentiary burden (p.603)

### p.604 (actionable)
- [parameter/regulation] Penalty schedule: sanctions scale with proximity to the information source; remote tippees are rarely severely punished; US maximums are 10 years in prison and a 1-million-dollar criminal fine, with a civil penalty of three times profit gained or loss avoided (p.604)
- [analysis/regulation] Expected-cost logic: expected cost = detection probability × penalty, so low detection probability demands severe penalties; typical penalties add disgorgement of profits (p.604)
- [principle/regulation] §29.3: three arguments for restricting insider trading — fairness/investor confidence, liquidity/transaction costs, and corporate control (p.604)

### p.605 (actionable)
- [analysis/regulation] Fairness argument and rebuttals: rules boost confidence, raising investment and cutting capital costs; counter — firms could contract for it; reply — directors won't bind themselves and detection needs government backing (p.605)
- [analysis/liquidity] Liquidity argument: insider trading is informed trading that widens dealer spreads and raises uninformed costs; limit order traders lose both ways — no fills when they would win, fills when they would regret; in the zero-sum accounting, informed profits equal uninformed transaction costs (p.605)
- [analysis/liquidity] Rebuttal: one slow, well-capitalized insider is the worst case; many simultaneous insiders race, quickly moving prices and revealing the information; illegality then pushes insiders toward slow, collusive trading to avoid detection (p.605)

### p.606 (actionable)
- [analysis/liquidity] Bluffer extension: if slow trading buys better liquidity, bluffers trade fast as if informed and exit slowly — manipulation risk interacts with insider-trading policy (p.606)
- [principle/portfolio] Compensation channel: when insiders can trade, the opportunity substitutes for salary, lowering direct compensation and raising reported earnings; on net corporate value is roughly unchanged but high-frequency traders bear the cost (p.606)
- [analysis/macro] Cross-country implication: US CEOs earn more than Japanese or German counterparts partly because the US restricts insider trading effectively — insider-trading opportunity is an implicit indirect benefit (p.606)

### p.607 (actionable)
- [principle/regulation] Corporate control argument (least recognized, possibly most important): insider-trading rules keep managerial labor markets efficient and firms productive (p.607)
- [analysis/regulation] Information-hoarding damage: when sharing information erodes a manager's trading edge, directors and shareholders learn less — weakening control and valuation (p.607)
- [analysis/regulation] Abuse channels: managers may choose projects that maximize their informational advantage rather than shareholder value, and may front-run corporate trades (buybacks, issuances, M&A, commodity trades), spoiling executed prices and diluting shareholders (p.607)

### p.608 (actionable)
- [analysis/regulation] Informative-prices argument: insiders push prices toward fundamentals, aiding allocation efficiency; rebuttal — the value depends on acceleration speed, and for information due out tomorrow the gain is small (p.608)
- [analysis/regulation] Enforcement-cost argument: confederate trading is nearly undetectable, so no feasible punishment deters determined violators; enforcement costs may exceed the economic value created, and selective prosecution risks unfairness (p.608)
- [principle/regulation] Rebuttal/rejoinder: most compliance is ethical, not fear-driven; the reply — respect for law tracks enforcement, so lax enforcement erodes compliance (p.608)

### p.609 (actionable)
- [example/regulation] War on drugs analogy: prohibition inflates prices, funds territorial monopolies, and breeds crime and corruption — arguments that unenforceable bans can backfire, applied cautiously to insider-trading laws (p.609)
- [principle/regulation] Manne's entrepreneurship argument: insiders self-select into risk-bearing compensation — buying stock before implementing ideas and selling after success rewards only believers without shareholder evaluation (p.609)

### p.610 (actionable)
- [principle/portfolio] Option-compensation parallel: stock options work best when employees choose salary vs options — employees become insider traders using salary to buy options (p.610)
- [analysis/regulation] Incentive-design constraint: entrepreneurial incentives require downside risk — insiders must establish positions before knowing outcomes, or they take excessive project risk; regulation should bar trading on soon-released short-term information while permitting long-term positioning (p.610)
- [rule/regulation] Short-position asymmetry: insiders with net short positions gain from destroying value, and destroying value is easier than creating it — so nearly all regulators prohibit insider short positions in their firms (p.610)

### p.611 (actionable)
- [principle/regulation] §29.4: restriction aims to remove one informed class, protect liquidity suppliers, control managers — it narrows spreads and makes prices less informative in the short run; repeal is unlikely, so the live question is enforcement spending (p.611)
- [principle/regulation] Points to remember: profitable insider trading hurts dealers and uninformed traders; detection is hard, especially for information firms will not soon reveal; insider profits are largest when insiders do not compete with each other (p.611)
- [analysis/regulation] Profitable insider trading correlates with lower insider salaries, and it may encourage managerial entrepreneurship (p.611)

### p.612 (actionable)
- [analysis/regulation] Questions: when can a manager safely trade; when can non-insider trading be presumed clean; why do traders follow insider-trade reports (p.612)
- [analysis/regulation] Questions: should analysts get privileged management access and with what trading limits; how would a clever insider structure trades to minimize prosecution odds while maximizing gains (p.612)

## Chunk highlights (for assembly)

### Key definitions
- **Order flow externality, extended** (p.552): liquidity draws liquidity across an instrument and across instruments sharing common valuation factors — the force behind venue mergers and home-market listing.
- **Public vs private market services** (p.551): routing/accounting are meterable private services; price continuity, manipulation and insider-trading policing are public services that unregulated competition undersupplies.
- **Operational fairness vs fair access** (p.557): uniform rule application without cheating vs equal opportunity to exploit market chances.
- **Iceberg (undisclosed-size) order** (p.561): system knows full size, displays none, matches at min(buy, sell) size — the electronic substitute for floor size negotiation.
- **Bubble / crash / dead cat bounce** (p.568-570): prices far above fundamentals; very fast falls; the post-crash overshoot rebound.
- **Portfolio insurance** (p.573): dynamic replication of portfolio-plus-put via a Black-Scholes delta rule — buys rallies, sells declines, behaves like stop orders.
- **Circuit breakers** (p.585): trading halts, daily price limits, transaction taxes, margin/position limits, and collars.
- **Gravitational effect** (p.586): fear of an approaching halt/limit accelerates order submission and raises volatility near triggers.
- **Inside information** (p.597): material, nonpublic information about a security's value; survives unlimited handoffs until broad public release.
- **Short-swing profits / trading window** (p.601): six-month round-trip profits returned to issuer; firm-designated employee trading windows after earnings.

### Parametrized formulas / rules
- [TE-xxx] Coordinated halt schedule (p.586): Level 1 ≈10% DJIA drop — halt 1h before 2:30 PM, 30min 2:30-3:30, none after; Level 2 ≈20% — 2h before 1 PM, 1h 1-2 PM; Level 3 ≈30% — close for day (NYSE Rule 80B; 10/20/30% thresholds adopted early 1998).
- [TE-xxx] Portfolio insurance sell requirement (p.574): insured funds F with option delta δ sell δ × (market % drop) × F per day; 1987 calibration: δ≈0.4, F≈100 billion dollars → ≈10M shares per 1% drop vs 160M shares/day total volume.
- [TE-xxx] Rule 80A collar (p.590): after ±≈2% DJIA move, S&P 500 index-arbitrage program trades must be tick-sensitive, not market orders.
- [TE-xxx] Bankruptcy/margin cascade (p.587): margin m, position value V, per-point value k → bankruptcy at drop (m + other assets)/k; limit-down 5 pts/day spreads margin calls across days, extracting voluntary margins from uncertain traders.
- [TE-xxx] October-clustering probability (p.580): three random extreme events among 1,200 months share one calendar month with probability 12 × C(100,3)/C(1200,3) ≈ 0.68%.
- [TE-xxx] Insider penalty schedule (p.604): maximum criminal 10 years + 1 million dollars; civil penalty 3× profit gained or loss avoided; penalties scale with proximity to the information source.
- [TE-xxx] Insider reporting deadlines (p.599): initial purchases within 10 days; subsequent trades within the first 10 days of the next month; 6 months of reporting after insider status ends.
- [TE-xxx] Surveillance trigger (p.601-602): large price change + high volume immediately before unexplained news → open insider-trading investigation; intersect who-knew × who-benefited lists.
- [TE-xxx] Floor speed parameters (p.559): best data feeds <2 s, best order routing <5 s, runner delivery longer — the floor's information/act edge over off-floor traders.
- [TE-xxx] System cost benchmarks (p.564): turnkey price-time-precedence exchange system ≈5 million dollars; electronic operating costs ≈ communications + data backup.

### Playbook candidates
- TE-ICEBERG (p.561): use undisclosed-size orders (match at min of both sides) to work size without displaying it; prefer venues supporting icebergs for orders above typical displayed depth.
- TE-SIZE-CREDIBILITY (p.562): never reveal full size until the counterparty commits to the same size; treat counterparties' size claims as a reputation variable worth tracking.
- TE-STOPRISK (p.563): place stop-loss orders immediately at entry so positions survive network/execution outages; never run unhedged single-leg arbitrage across a fragile link.
- TE-MILSEC (p.564): in same-strategy competition, order-arrival latency decides profits — prioritize colocation/connection speed over marginal strategy tuning.
- TE-PI-DETECT (p.574): flag delta-proportional selling into falling markets as portfolio-insurance flow; expect cascades when insured aggregate is large and unknown, and avoid buying ahead of it.
- TE-GRAVITY (p.586): backtest order-flow acceleration near price-limit/halt thresholds; shorten holding times and pre-position before predictable trigger times.
- TE-HALT-UNIFORM (p.585): post-halt resumption prices via uniform single-price auction — standing limit orders capture uniform pricing; submit passive orders when a halt seems imminent.
- TE-FUTLEAD (p.575-576): use index futures price action as the leading indicator for cash execution timing during stress; treat cash-futures spread blowouts as a panic signal, not an arbitrage invitation.
- TE-OCTSEASON (p.579-580): tilt volatility exposure/position sizing for autumn months — October carries the top-10 twentieth-century volatility clustering.
- TE-MOM-DRAWDOWN (p.595): momentum strategies bear the worst bubble/crash losses — add drawdown-based de-risking rather than trend persistence alone.
- TE-CONFIDENCE-GAP (p.570): require wider price-vs-value margins before contrarian entries when valuation uncertainty is unresolved (unproven-technology regimes); size by conviction only when information is orthogonal.
- TE-INSIDER-FLOW (p.599): use insider transaction disclosures (10-day reporting cycle, 6-month post-status tail) as conditioning signals for entry/exit in the named names.
- TE-SURVEILLANCE-MIMIC (p.602): screen pre-news volume/price anomalies the way exchange surveillance does — early detection of informed flow ahead of public release.
- TE-COLLAR-MODEL (p.590): model cash-futures convergence as slower during Rule 80A collar windows; expect arbitrage-bound cash markets to lag futures by roughly the collar's friction.

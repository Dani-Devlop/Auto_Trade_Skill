# Learned: Trading and Exchanges (Larry Harris)

**book_id:** harris_te · **author:** Larry Harris · **source sha256:** `f222769f84db…` · **pages:** 657 (pdf) · **distilled entries:** 2376 · **figure notes:** 69 · **needs_ocr pages:** 12 (1, 2, 7, 14, 15 = front matter/dividers; 233, 289, 431, 495, 613, 631 = part dividers; 657 = index — none carry body text)

Page convention: all cites below are pdf pages (chunk files cite pdf pages directly; no offset applied).

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/harris_te/ (chunk_1..chunk_7); this file is the book-level consolidation + accounting.
- All numbers below are transcribed from the chunks as printed; OCR-flagged garbles are retained with (?garbled) markers, never silently repaired (e.g., p.43 FX markup prints 0.002 dollar/pound where arithmetic implies 0.0002; p.224 seasoned-offering operators garbled but verified by worked numbers; p.224/471 fraction reconstructions noted by the chunks themselves).
- 15 further pages carry garbled table/figure text layers (68, 69, 100, 119, 146, 212, 419, 428, 446, 471, 472, 473, 503, 517, 532); their content is captured as flagged entries reconstructed from surrounding prose — the chunks mark each (?garbled).
- Entry kinds and doctrine areas counted by tag across all 2376 bullets; totals reconcile exactly (see tables).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-94 | 78 | 293 | 7 | 2 (pp.68-69, garbled futures-exchange directory tables) |
| chunk_2 | 95-188 | 94 | 299 | 24 | 3 (pp.100, 119, 146, garbled rotated tables) |
| chunk_3 | 189-282 | 93 | 362 | 10 | 1 (p.212, garbled trader-taxonomy figure) |
| chunk_4 | 283-376 | 92 | 488 | 6 | 0 |
| chunk_5 | 377-470 | 93 | 318 | 10 | 3 (pp.419, 428, 446 — Tables 19-3/21-1, Roll math partially garbled) |
| chunk_6 | 471-564 | 92 | 391 | 0 | 6 (pp.471-473, 503, 517, 532 — table fractions/fragments) |
| chunk_7 | 565-657 | 48 | 225 | 12 | 0 |
| **total** | 1-657 | **590** | **2376** | **69** | **15 chunk-flagged garbled pages** |

- actionable pages (590): 590 of 657 total.
- skipped (67 pages), consolidated with reasons:
  - pp.1-15 (15 pp): front matter — cover/series list/title/copyright/dedication/acknowledgments/TOC (chunk_1).
  - p.44 (1 p): Part I divider, chapter-preview text only (chunk_1).
  - p.233 (1 p): blank except site-footer watermark (chunk_3).
  - p.289 (1 p): blank except watermark URL; p.290 (1 p): Part III divider, chapter-preview text only (chunk_4).
  - p.431 (1 p): blank except site watermark (chunk_5).
  - p.495 (1 p): blank except watermark URL; p.496 (1 p): Part III divider, preview text only (chunk_6).
  - p.613 (1 p): blank/footer-only; pp.614-630 (17 pp): bibliography; p.631 (1 p): blank/footer-only; pp.632-656 (25 pp): index; p.657 (1 p): blank/footer-only (chunk_7).
- Per-chunk verification: actionable + skipped = page range everywhere — chunk_1 78+16=94, chunk_2 94+0=94, chunk_3 93+1=94, chunk_4 92+2=94, chunk_5 93+1=94, chunk_6 92+2=94, chunk_7 48+45=93.
- pages missing from accounting: none — 590 + 67 = 657.
- FLAG (accounting descriptions): index.json labels 233/289/431/495/613/631 as "part dividers", but the chunks record those pages as blank/footer-only and place the Part III divider preview text on pp.290 and 496; recorded per chunks, not silently reconciled. Also chunk_2 counts p.188 (a Part II divider carrying substantive preview text) as actionable, and 15 garbled-text pages listed above remain actionable with flagged entries.

## Entry kinds (S4)
| kind | count |
|---|---|
| rule | 637 |
| definition | 486 |
| principle | 236 |
| example | 221 |
| analysis | 174 |
| parameter | 111 |
| warning | 101 |
| empirical | 100 |
| checklist | 92 |
| table | 79 |
| formula | 64 |
| condition | 34 |
| figure | 27 |
| exception | 5 |
| question | 5 |
| method | 2 |
| note | 1 |
| **total** | **2376** |

## Doctrine areas (S5)
| area | count |
|---|---|
| microstructure | 969 |
| entry | 240 |
| risk | 223 |
| regime | 185 |
| system_design | 167 |
| portfolio | 119 |
| intermarket | 97 |
| psychology | 89 |
| analysis | 85 |
| validation | 76 |
| backtest | 56 |
| session | 35 |
| execution | 14 |
| sizing | 11 |
| exit | 9 |
| warning (tag anomaly: one [example/warning] p.305) | 1 |
| **total** | **2376** |

## Definitions
- **Market microstructure** (p.16): the branch of financial economics studying trading and market organization; the field grew after the October 1987 crash.
- **Market structure** (p.20, p.102): trading rules + systems + information presentation/communication; determines what traders can do and know, and who profits.
- **Dealer vs broker** (p.18, p.45): dealers trade own accounts profiting bid-vs-ask; brokers (agency traders) arrange client trades for commissions; buy side buys exchange services (liquidity), sell side sells it.
- **Liquidity dimensions** (p.411-412): immediacy (speed at a given cost/size), width (cost per unit — spread plus commissions), depth (size at a given cost), resiliency (reversion speed after uninformed displacement).
- **Bid/ask spread** (p.83, p.293): best ask minus best bid; aliases inside spread, touch, vigorish; firm quotes bind up to quoted sizes, soft quotes are indications.
- **Market vs limit orders** (p.24, p.84, p.86): market orders trade now at best available prices; limits cap worst price and rest until filled/expired/cancelled; marketable limits execute immediately at capped concessions.
- **Order-type risk swap** (p.99): market traders are uncertain of price but certain of trading; limit traders fix price but are uncertain of trading.
- **Limit orders as free options** (p.20, p.88): standing limits grant trading options (sell limits = calls on inventory, buy limits = puts) to the whole market; value rises with proximity to market, standing time, and volatility.
- **Stop, stop-limit, MIT** (p.91-93): stops activate into market orders at a stop price (no guaranteed fill price); stop-limits add an execution bound; MIT triggers into market orders at a touch price (guarantees a fill, not a price).
- **Execution price uncertainty / ex post regret** (p.86, p.90): risk of worse-than-expected fills from quote moves plus large-order concessions; regret = filling, then price moves through the limit against the position.
- **Adverse selection** (p.90, p.299): losses from trading better-informed counterparties; the most important determinant of dealer profitability and of the spread's permanent component.
- **Spread components** (p.312-313): transaction-cost (transitory) component compensates business costs and reverses with bid/ask bounce; adverse-selection (permanent) component prices informed losses and does not systematically reverse.
- **Effective vs realized spread** (p.437): effective = 2 × signed distance to the contemporaneous quote midpoint; realized = 2 × signed distance to a later midpoint (5/10/15/60 minutes); implementation shortfall benchmarks to the decision-time midpoint.
- **Fundamental value** (p.235-236): expected present value of all benefits/costs using currently available information (not perfect foresight); noise = fundamental value minus price.
- **Trader taxonomy** (p.190): profit-motivated (speculators, dealers), utilitarian (investors, borrowers, exchangers, hedgers, gamblers, fledglings, cross-subsidizers, tax avoiders), futile (irrational expectation-holders); utilitarians = liquidity traders (p.206).
- **Informed styles** (p.207, p.240): value traders (total value, all information), news traders (value changes), information-oriented technical traders (systematic errors), arbitrageurs (relative values); order anticipators and bluffers are parasitic (p.207-208).
- **Winner's curse** (p.351, p.354): regret from winning auctions at overestimated values; extreme estimates are the least accurate, so bids must be shaded by what winning reveals.
- **Basis, fair value, arbitrage spread** (p.362): basis = price gap in the hedge portfolio; fair value = basis under correct relative pricing given carrying costs; arbitrage spread = basis − fair value; trade when outside arbitrage bounds.
- **Pure vs speculative arbitrage** (p.363): pure hedge-portfolio values are strictly mean-reverting; speculative (risk) arbitrage values are nonstationary — mean reversion assumed only in the short run.
- **Block trade** (p.335-336): too large for normal procedures; NYSE definition 10,000+ shares; practitioner threshold ~quarter of a day's average volume; upstairs market arranges by telephone.
- **Sunshine trading** (p.340): pre-announcing identity, size, and motive; works only for known-uninformed, honest, very large traders (e.g., LOR portfolio insurance, p.341).
- **Internalization / preferencing / PFOF** (p.527): dealers filling their clients' orders; brokers routing marketable orders to paying dealers; payments for order flow = inducements to brokers (p.175, p.296).
- **Fragmentation vs consolidation** (p.537): same instrument trading in multiple centers vs one center; coalescence requires free cross-segment information plus some traders free to route (p.546-547).
- **Order flow externality** (p.20, p.539, p.548): offering to trade gives others valuable options uncompensated; a network externality binding traders to markets and producing winner-take-all consolidation.
- **Fundamental vs transitory volatility** (p.423, p.426-427): fundamental = unexpected value changes (permanent, random-walk); transitory = uninformed liquidity demands (reverting, identified by negative serial correlation).
- **Peso problem** (p.481): mostly-small-gain strategies carrying rare huge losses; t-tests misread them as skill.
- **Insider trading / inside information** (p.597): trading on material nonpublic value information; material = would move prices if known; information chains keep inside status until public release (p.598).

## Parametrized numeric facts & formulas (THE critical section)

### A. Spread components (Glosten-Milgrom core)
1. **Information view** (p.333): unconditional value V; P = probability next trader is well informed; value is V+E if an informed trader wants to buy, V−E if informed sell. Conditional estimates: E[value|buyer] = V + P·E; E[value|seller] = V − P·E; adverse-selection spread component = **2·P·E**.
2. **Accounting view** (p.334): E[profit|seller] = V − B − P·E; E[profit|buyer] = A − V − P·E; expected profit per trade = ½(A−B) − P·E; break-even ⇒ quoted spread **A − B = 2·P·E** — identical to the information view (theorem); both derivations exclude normal business costs (p.334).
3. **Component identity** (p.313): adverse-selection component = pricing error (assuming informed) × probability of trading with an informed trader; accounting view = average informed loss per trade × P(informed trade); views match when dealers cannot restore inventories before prices adjust (p.315).
4. **Quote updating** (p.314): after a buyer arrival (P0 = Ask0) both bid and ask rise by **half** the adverse-selection component, straddling the updated estimate (Fig 14-1/14-2).
5. **Total spread** (p.312): total = transaction-cost component (business costs + monopoly profits + inventory-risk premium) + adverse-selection component; dealers never quote components separately — analysts estimate them econometrically (p.312, p.316).
6. **Empirical split** (p.316): in most markets the adverse-selection component exceeds the transaction-cost component; decomposition regresses price changes on buyer/seller-initiated trade indicators (bounce = transitory; random-walk changes = adverse selection).

### B. Equilibrium spread and limit-vs-market economics (Cohen-Maier-Schwartz-Whitcomb line)
7. **Market-order cost** (p.318): expected cost of a market order = half the bid/ask spread (baseline: identical traders, no information edge, instant repricing, free cancel/replace, type-independent commissions, p.317).
8. **Indifference condition** (p.318): equilibrium spread = width making limit and market strategies equally attractive; self-correcting — too-wide pushes traders to limits (spreads narrow), too-narrow pushes limit traders to market orders (spreads widen).
9. **Zero-spread baseline** (p.319): fully symmetric zero-sum model ⇒ equilibrium spread = 0; with differential commissions, spread = the commission difference, shared equally; charging commissions only on takers lowers quoted spreads with no equilibrium change (eSpeed, ECN fee schedules, p.319).
10. **Management costs & timing option** (p.320): equilibrium spread = expected limit-management cost + **2 × timing-option value**; slow cancellation widens spreads; spreads widen with volatility (option most valuable on volatile instruments, p.320).
11. **Timing-option worked example** (p.321): value 20 ±12 cents per 5 minutes (each outcome equally likely); price-insensitive buyer arrives w.p. 1/2; opportunistic buyer trades only when value rises and Mark is absent (prob 1/6), earning 12 cents → expected 2 cents (1 cent from the stale limit + 1 cent quote-matching the dealer); limit seller's expected price falls 19.97 → 19.96; dealer's expected profit 3 → 2 cents.
12. **Risk split by size** (p.322): small traders find limit strategies riskier (chase risk); large traders find market strategies riskier (impact); more risk aversion widens spreads; inside spreads are small ⇒ small traders predominantly set them, so limit-order execution risk affects spreads more than market-order price risk; indexed limits (Primex) and automated management (Quantex) lower spreads (p.322).
13. **Determinant ranking** (p.323-324, Table 14-2): information asymmetry (Great) > time to cancel limit orders (High) ≈ volatility (High) > limit-management costs (Moderate) ≈ time value (Moderate) > commission difference (one-for-one) > risk aversion (Low); equilibrium allocates liquidity supply (fast-adjusting, risk-tolerant, low-time-value) vs demand (impatient, informed, risk-averse).

### C. Cross-sectional spread/depth predictors
14. **Primary determinants** (p.325-326): asymmetric information, volatility, utilitarian trading interest; trading activity is the best observable proxy; relative spread = spread ÷ price (10 cents on 1 dollar = 10% vs 1 dollar on 100 = 1%).
15. **Volatility channels** (p.326): raises timing-option values given away by standing quotes; adds an inventory-risk premium for risk-averse dealers (only important for highly volatile instruments); volatility is a secondary proxy for asymmetric information (p.326).
16. **Information-structure predictions** (p.327-329): disclosure rules, analyst/press coverage, and published market-condition reports narrow spreads; economywide-risk contracts (oil, gold, FX, macro futures) carry tiny spreads because no private trader holds material economywide information (p.327-328); diversified portfolios/stocks and value stocks < growth stocks; young firms wider; spreads widen around expected information events (p.328); orange-juice spreads widen in freeze season (p.329); volatility drivers by class: stocks (leverage, growth uncertainty), commodities (storage, weather, perishability), currencies (politics, inflation), bonds (rates, credit) (p.329); large firms and on-the-run governments narrow; seasoned issues widen as they age (p.329).
17. **Market failure condition** (p.330): dealers refuse markets when expected informed losses + value-discovery costs exceed potential revenue; small businesses fund via banks/VC instead of public equity (Tommy's Burgers).

### D. Price-impact and depth measurement
18. **Linear-impact informed-trader model** (p.249): average purchase price P = 0.3 + Q/(4ℓ) (Q = quantity, ℓ = depth parameter); expected profit (π−0.3)Q − Q²/(4ℓ) maximized at **Q* = 2ℓ(π−0.3)**; max expected profit = ℓ(π−0.3)².
19. **Depth-vs-edge anchor** (p.250): ℓ = 10,000 with π = 40% earns $100; ℓ = 100 with π = 100% earns $49 — slightly informed in a liquid market beats perfectly informed in an illiquid one.
20. **Roll spread estimator** (p.428, p.447): with P_t = V_t ± S/2 and random-walk V_t: Var(ΔP_t) = σ² + S²/2; Cov(ΔP_t, ΔP_{t−1}) = −S²/4; invert: **S = 2·sqrt(−SCov(ΔP))**; unbiased only with large samples, random 50/50 buyer-seller arrival, uncorrelated spread changes — violations bias it downward; use only when quote data are unavailable (p.447); underestimates transitory volatility if reversion takes longer than one trade (p.429).
21. **Glosten-Harris regression** (p.448): P_t = V_t + Θ_t with Θ_t = a·Q_t + b·Q_t·Size_t (fixed a per trade-sign + proportional b per signed size); ΔV_t = A·Q_t·Size_t + ε_t; regress ΔP_t on A·(Q_t·Size_t) + a·ΔQ_t + b·Δ(Q_t·Size_t) + ε_t to price permanent vs transitory components of any trade.
22. **Benchmark cost formula** (p.435): Estimated Cost = Trade Size × Trade Sign × (Trade Price − Benchmark), sign +1 buy/−1 sell; buyer+seller costs sum to exactly zero per trade (liquidity suppliers have negative costs).
23. **Spread-decomposition identities** (p.439): quoted − effective spread = price improvement granted; effective − realized spread = dealer losses to informed traders.
24. **VWAP** (p.438): Σ(size_i × price_i)/Σ(size_i); effective spread equals the quoted spread when trades print at bid/ask and the midpoint is static; inside-quote fills shrink it, out-of-quote fills enlarge it.
25. **Large-order impact evidence** (p.85): orange juice 400 contracts walked from 84.25 to 85.15 (price raised 0.90 cents); broker-2 ladder 5@84.60, 75@84.80, 45@85.00, 75@85.15 against 84.55/84.60 quotes; ANN 300-share sell filled 23.38 vs 23.35 bid (3-cent improvement obligation, p.85).
26. **Institutional fill ladder** (p.31-32): 400,000 XOM filled at average 39.898 (48,000 POSIT @39.84; 200,000 block @39.87; 20k/32k/28k @39.88/39.90/39.95; 72,000 from the book @40.00); illiquid diagnostics for USLM: spread 1% of price, 500 shares displayed, 10× ADV, zero trades by 11:32 (p.32); SLKC block quotes 4.70/5.05 for 10,000 vs screen 4.78/6.62 for 100 (p.33).

### E. Market-maker inventory models
27. **Inventory control via quotes** (p.297, Table 13-2 p.298): decrease inventory — lower bid and ask, shrink bid size, grow ask size, hit others' bids, sell correlated instruments; increase — raise both prices, grow bid size, shrink ask size, take offers, buy hedges.
28. **Informed-trade responses** (p.300, Table 13-3 p.301): suspected informed seller → lower both quotes (bid deters more informed selling, ask recruits buyers); suspected informed buyer → raise both quotes; quote-adjustment magnitude scales with confidence the counterparty is informed × believed significance of the information (p.301).
29. **Two inventory-risk types** (p.298): diversifiable (price changes uncorrelated with imbalances; zero-mean; spread across many instruments) vs adverse-selection (inversely correlated; prices fall after dealer buys, rise after dealer sells — realized spreads go small/negative after informed trades).
30. **Realized-spread arithmetic** (p.293): Dell quoted 35.0/35.3; client sells 35.0; bad news drops quotes to 34.6/34.9; buy cover at 34.9 → realized spread −0.1 (holding through a value drop).
31. **Inside-spread construction** (p.294): five dealers' 50-cent spreads (Charles 99.9/100.4 … Teri 100.3/100.8) produce a 10-cent inside spread (best bid 100.3, best offer 100.4).
32. **Anti-bluff quote discipline** (p.283-284, p.307): uniform impact per quantity — with size-dependent impact (10 cents/100 contracts for 1,000-lots vs 5 cents/100 for 500-lots) a buy-then-sell bluff nets $1.5M; at one uniform 10-cents/100 rate the same sequence loses $3M; 100-contract lots lose only $0.4M.

### F. Execution-cost measurement
33. **Effective/realized/IS definitions** (p.437): effective = 2 × signed(price − contemporaneous midpoint); realized = 2 × signed(price − midpoint 5/10/15/60 min later); implementation shortfall = cost vs the decision-time quote midpoint (Perold 1988; Treynor's "paper portfolios" earlier).
34. **IS worked example** (p.442-443): 4,000-share buy split 2,000 @30.10 + 2,000 @30.20; liquidity premium 0.05/share each ($200 each) understates true cost; implementation shortfall with decision midpoint 30.05 = 5c + 15c = 10c/share = $400; closing-benchmark version shows −$200 ("profit") that costs a $400 round trip to realize.
35. **Plexus iceberg** (p.450): institutional equity implementation shortfall decomposes into commissions 12 bps + market impact 20 bps (visible) and timing 53 bps + missed trades 16 bps (hidden); missed trades measured to the price 30 trading days after the decision; hidden > visible; measure all four together (cost-category shifting trap).
36. **Opportunity-cost examples** (p.434, p.449): 100 cotton futures wanted at 65c, 64.95 limit never filled, price to 68c — filling at 65.25 would have earned 2.75c/lb = $1,375/contract = $137,500; DINE: 100,000 wanted at $1.00 midpoint, 30,000 filled, price $0.82 → 70,000 × 18c = $12,600.
37. **Order-size reasonableness gate** (p.449): an unfilled 4,000,000-share sell (10% of shares outstanding, 50× the 80,000 ADV) yields an absurd $714,600 "opportunity cost" — size counterfactuals to what could actually have traded.
38. **Trade signing** (p.436): Lee-Ready — closer to ask = buyer-initiated, closer to bid = seller-initiated, midpoint = tick test (uptick/zero-uptick = buy); overstates costs for average traders and misses multi-fill impact.
39. **Bias checklist** (p.441-445): order splitting (VWAP/effective underestimate when impact feeds the benchmark), momentum traders overestimate vs opening benchmarks, contrarians underestimate, informed traders' costs underestimated by post-trade benchmarks, broker gaming (offer-only + chase, VWAP-window spreading, close-only fills); implementation shortfall cannot be gamed (benchmark fixed pre-order); estimator selection: IS best with full data, effective spread for retail small orders, VWAP only when timing data absent (p.445).
40. **Aggressiveness rule** (p.451): trade more aggressively when extra transaction costs < opportunity costs saved; marginal (not average) costs come from the last fills; displayed size gives a confident upper bound on impact when traded size < displayed (p.451); liquidity predicts from order (size, placement), contemporaneous market (spread, displayed size, recent volume/price changes, money flow), and general market (average volume/volatility, market cap) regressors (p.452).

### G. Limit-order placement economics
41. **Option-value drivers** (p.88): limit price (far = worthless, exceptional = picked off), expected standing time, volatility; valuable near-market limits vanish quickly (p.88); volatility widens spreads because limit traders reprice farther out to shrink given-away option value (p.89).
42. **Placement trade-off** (p.90): far limits = better prices, lower fill probability, longer adverse-selection exposure; near limits fill faster, shorten exposure, accept worse prices; chasing example — GM limit 48.05 unfilled into 48.15/48.20, chase costs 9 cents vs immediate market order 48.11, while a 48.05 fill would have been 6 cents better.
43. **Equilibrium compensation** (p.90, p.331): spreads adjust so limit strategies average slightly better execution than market orders — payment for management time, price risk, and timing options.
44. **Tick economics** (p.94, p.127-128, p.513): minimum increment = price paid (via price priority) to jump the queue; too small weakens time precedence and price competition, too large makes improvement expensive; decimalization (6.25 cents → 1 cent, 2001; 1/8 → 1/16 in 1997) gutted time precedence and public-order precedence value, slashed displayed size, raised specialist participation/profitability; tick-sensitive orders pay one tick to forgo taking liquidity (p.94).
45. **Placement vocabulary** (p.87, Table 4-1): marketable > at the offer/bid > inside the spread (making a new market) > at the market > behind the market; round-number tactics exploit quote clustering at integers (p.104).

### H. Arbitrage, carry, and convergence numbers
46. **Index-futures fair value** (p.366, p.386): premium ≈ financing cost of the long cash portfolio − expected dividends; FV = cash index − interest cost + expected dividends; unexpected rate rises or dividend shortfalls cut arbitrage profit.
47. **Merger-arb build-up** (p.377): Lucent-Ortel ratio 3.135, Ortel at a 5% discount, +~1% short-sale interest over 80 days ≈ 6% total ≈ 32% annualized; June-close alternative ≈ 17% annualized after dividends/fees; collared deals embed option replication (Seagram-Vivendi: bond worth $77.35 + 0.6221 calls struck 124.3369 − 0.8 puts struck 96.6875, p.378).
48. **Stub arithmetic** (p.383, p.387): hedge ratios must include unrealized capital-gains tax liabilities; Plug/MKTY: 0.64 hedge ratio, $0.30 stub, carry $5.15/day at 8% funds cost (0.515 cents/stub/day), later −$5.84 stub with $21.01/day carry and $72,640 cumulative margin, $6,140 loss + >$325 financing, exit at stub $12.60 ≈ $12,000 profit — funding calls are the binding constraint.
49. **LTCM magnitudes** (p.382): ~$125B assets on $4.1B equity; >$500B exchange-traded futures, >$750B swaps, >$150B options/OTC; $3.6B consortium infusion for 90% of the firm.
50. **Crush relation** (p.369): bean notional ≈ meal + oil values − milling cost ± net storage-cost differences; bounds asymmetric (crushing bounds one side only).
51. **Index hedge sizing** (p.200): sell (position value × beta) notional; $550,000 stock, beta 1.0, index 1,084, $250 multiplier → 2 contracts = $542,000; agricultural hedge: 150 carloads × 3,300 bu ÷ 5,000 bu = 99 contracts (p.36).

### I. Fee, commission, and flow-economics parameters
52. **Retail commission table** (p.165, p.26): deep discount — stocks $12/trade market / $15 limit, options $1/contract ($15/trade min), corporates $3/bond ($35 min), treasuries $40/trade, futures $7/contract round-turn; discount — stocks $30/trade, options $29 + 1.6% of principal, futures $10/side ($20 round-turn); full service — cents/share with $100-250 minimums, options $50-100/trade, futures $80-125 round-turn, fixed income as principal markups; wrap accounts 1-3% of assets (p.165).
53. **Institutional commissions** (p.165): US equities fixed cents/share — average 5-6 cents, range 1-12; most other countries use transaction-value rates; Hong Kong mandates a 0.25% minimum (p.164).
54. **PFOF** (p.296, p.168, p.174): payments average <1 cent/share (past highs ~3 cents); E*TRADE PFOF = 24% of transaction revenue 1997 → 15% by Q2 2001 after decimalization; dealers paid brokers ~1 cent/share for market orders pre-1997/2000 reforms.
55. **Margin/short/cash economics** (p.168-170): broker call money ≈ T-bills +2.5 pts; client margin from call+2 (<$5,000) to call−1 (>$1M); $1,000 non-interest-bearing cash earns the broker $70/yr at 7%; short rebate = fed funds/LIBOR less ~10 bps borrowing fee for easy names ("on special" otherwise); short proceeds on $100,000 at 5% = $5,000/yr; retail futures cash drag: $20,000 idle at 5% = $1,000/yr ≈ 50 round-turns at $20; IPO underwriting ≈ 7% + options (p.170).
56. **Reporting/settlement latencies** (p.27, p.49, p.110, p.344): T+3 regular way (T+5 until June 1995; T+1 targeted June 2005); Nasdaq telephone trades reported within 90 seconds; US equities 90 seconds while open; LSE largest blocks once 7 days, now 90 minutes; SEC fee levied on sellers (p.28); out-trade rates up to 4% in large open-outcry pits vs ~95% clean clearing match (p.39, p.120).
57. **Crossing networks** (p.147, p.30): fills <10% of submitted volume; commissions 1-2 cents/share with no immediate impact; POSIT crosses 8× daily (9:40, 10:00, 10:30, hourly 11-3 ET) at the primary-market midpoint sampled at a random time within 7 minutes; short side fills fully, long side pro rata.
58. **Blocks and program trades** (p.335-336, p.346, p.503): NYSE block = 10,000+ shares; crosses >25,000 shares jump the book at the trade price; sellers initiate ~80% of blocks; program trade = 15+ orders totaling $1M+ ≈ 27% of NYSE volume; index arbitrage ≈ 9% of program volume ≈ 2.4% of total.
59. **Circuit breakers and rules** (p.586, p.590, p.591, p.524): Rule 80B halts at DJIA −10% (1 hr before 2:30, 30 min 2:30-3:30), −20% (2 hr before 1:00, 1 hr 1-2), −30% (rest of day); the coordinated halt rules fired once — Oct 27, 1997 — under the original point triggers (−350 pts/4.5% 30-min halt, then −200 more closed the day); the 10/20/30% thresholds were adopted in early 1998 and have never triggered; Rule 80A collar at ~±2% forces tick-sensitive index-arb orders; SuperSoes withdrawal penalty 20 trading days; Nasdaq dealers 20-day wait after quitting a volatile stock.
60. **Portfolio-insurance overhang arithmetic** (p.574): ~$2T market cap, ~50% institutional, ~10% of institutional funds insured → ~$100B; typical replicated-put delta ~0.4 → a 1% drop demanded ~10M shares of selling vs 160M daily volume; S&P 500 futures traded >10% below cash just before the Oct 19, 1987 close (p.576).

### J. Performance-evaluation statistics (validation gates)
61. **Skill t-test** (p.467): t = average market-adjusted return ÷ standard error; 1.64 = 95% confidence (one-sided), 1.31 = 90%, 0 = 50%; σ_adj = sqrt(σ_port² + σ_mkt² − 2ρ·σ_port·σ_mkt); typical σ_port 16%, σ_mkt 14.5%, ρ 0.9 → σ_adj = 7.0%/yr.
62. **Power table** (p.469, Table 22-2, monthly data, σ_adj 7%): 2% true skill at 95% confidence → power 8% (1 yr), 15% (5 yr), 23% (10 yr); at 75% confidence → 34/48/59; 4% skill at 95% → 12/35/56.
63. **Years-of-data table** (p.470, Table 22-3): 2% skill at 95% confidence + 75% power needs 66 years; 75% confidence + 75% power needs 22 years; one year of data identifies skill with <10% probability without mislabeling (p.470).
64. **Skill economics** (p.471-473): assume 2%/yr pre-expense skill; average fund underperformed S&P 500 by 1.4%/yr 1962-1997 ⇒ expenses ≥1%/yr; after expenses skilled +1%/yr, unskilled −2%/yr; index fund drag −0.15%/yr; optimal-test value ceiling = (1/3)×1.15% = 0.383%/yr, 10 years of data capture only 8.6 bps of it (Table 22-5).
65. **Best-of-group luck** (p.474-478, Tables 22-6/22-7): best of 10,000 unskilled managers beats the market by a median ~27% in one year (>28% one year in four; ~31% one in twenty) and >8%/yr median over ten years; ρ = 0.25 among managers shrinks effective group 10,000 → ~2,000; closet-indexer noise 7% → 5% (ρ .95) → 2.6% (ρ .99) raises 5-yr/95% power 15% → 22% → 52%; 1.9% residual σ would require R² 98.6% — unattainable (one-factor R² = 0.81 = 0.9²).
66. **Named-track records** (p.476, p.488, p.494, p.468): Buffett book value 2,078-fold 1965-2000 = 23.6%/yr vs 11.8% S&P (t = 4.9; selection-conditional P = 0.5-5%); 1965-90 +13.2%/yr vs 1991-2000 +6.84%/yr (regression to mean; forward t = 1.95, P ≈ 4%); Lynch +1.03%/month (SD 2.21%/month) over 13 years; typical skilled-manager edge assumed 2%/yr.
67. **Fund-flow facts** (p.501): active managers run >100%/yr turnover charging 1-3%; passive 0-10% turnover under 15 bps; only ~one-fourth of funds beat the market per quarter, ~half if costs are added back — costs cause underperformance; extreme losers are the stable set (they trade too much); index funds slightly underperform their indexes yet regularly beat three-quarters of active managers (zero-sum accounting).

### K. Session/venue/structure parameters
68. **Sessions and crosses** (p.105, p.30): NYSE/Nasdaq 9:30-4:00 ET; Tokyo's lunch recess; after-hours sessions; call auctions for opens/restarts; halts switch pricing from discriminatory to uniform, protecting limit traders (p.142, p.585-586).
69. **Specialist parameters** (p.509, p.513, p.523): 482 NYSE specialists, 3-6 stocks each, 8 firms (5 firms = 95% of dollar volume); firm consolidation 230 (1933) → 59 (1983) → 8 (2001); commissions only on limit orders held >5 minutes; participation rate = fraction of incoming orders the specialist fills.
70. **Latency and capacity** (p.117, p.559, p.564, p.575): best data feeds <3 seconds (later <2 s), best routing <5 seconds client→broker; GLOBEX submission-time gaps under 1 millisecond (colocation); off-the-shelf exchange systems ~$5M; the 1987 bottleneck was SuperDot dot-matrix printers — orders waited >1 hour to print.
71. **Market-size anchors** (p.58, p.62, p.51, p.71-72, p.195, p.306, p.499): 250 most-active NYSE stocks = 62% of 2000 volume; Nasdaq $20,274B vs NYSE $11,060B 2000 dollar volume; DTC holds ~$20T; Fed SOMA $533B with 24 primary dealers ($44B unmatched + $4.4T matched 2000); Reuters Dealing 3000: 7,500 workstations, 38 spot pairs; Garban >$200B/day, Cantor >$160B/day pre-9/11; spot FX $1.2T/day April 2001 (~10× global equities; ≈15× annual world GDP per p.306) and −19% 1998→2001; Barclays index funds $571B vs ~$31T world equity cap.
72. **Tax/friction distortions** (p.79): Brazil's 0.38% transaction tax cut Bovespa volume from 1.2B reais (1997, $1.08B) to 350M (2001, $136M) with 32 ADRs trading more in New York.

## Rules & principles
- Free entry/exit drives trading strategies toward equal average net profits after costs — explains spreads, dealer profits, informed profits, and submission strategies (p.21).
- Trading is zero-sum vs the market average; do not trade without expecting to win; understand why the other side accepts loss (p.17, p.21, p.189).
- Impatience is paid for: patient traders get better prices; urgency follows information decay — trade fast only when information will soon be public (p.18, p.29).
- Orders either offer or take liquidity; submission strategy is the most important determinant of trading success traders control (p.81, p.393).
- Uninformed traders lose however they order — limit fills regret trading, non-fills regret missing, market orders pay the adverse-selection-widened spread; minimizing trading is the defense (p.310, p.316-317).
- Offers to trade are options; expose only to those most likely to trade with you; front-running and quote matching extract exposed option value (p.18, p.20, p.88, p.261-262).
- Dealers quote to attract two-sided flow and control inventories; aggressive quotes and inducements buy order flow (p.295, p.308).
- The best adverse-selection defense is quoting near fundamental values; respond to suspected informed flow by moving both quotes in the informed direction (p.299-301).
- Spread width steers order choice — wide spreads favor limit strategies, narrow favor market orders; judge width against the ch.14 determinant set (p.310, p.394).
- Take liquidity when the spread is narrow and you know nothing about value; with a value edge, the rule inverts (48 bid/50 ask with true value 45: a market sell is excellent) (p.394-395).
- Price priority is self-enforcing; secondary precedence rules (time, display, size) are not — they need an economically significant minimum increment to matter (p.126, p.150, p.271).
- Calls (single-price auctions) maximize total trader surplus for a given order flow; continuous auctions produce more volume but less surplus; volume is a poor market-quality proxy (p.136, p.143, p.145).
- Discriminatory pricing favors large takers; uniform pricing protects small suppliers; derivative (crossing) pricing favors informed traders and manipulators (p.141, p.150).
- Markets exist for utilitarian traders; profit-motivated traders cannot profit trading only among themselves; protect utilitarian welfare first, then informative prices and liquidity (p.219, p.229, p.232).
- Informed traders need uninformed counterparties: profits require losses somewhere; most common informed-trader mistake is trading without a comparative advantage (p.251, p.256).
- Prices aggregate estimates — an optimally weighted average weighted by position size; trade aggressively while your information is still private; go stealth when the edge is durable (p.237-239).
- Stale information is worthless: verify the source, timing, and price action since availability before trading news (p.243, p.358).
- Momentum must be first: early momentum corrects errors, late momentum causes overreaction; technical trading shrinks as markets mature (p.245).
- Arbitrageurs enforce the law of one price, discipline slow traders, connect markets, repackage risk; the basis pays for their services (p.360, p.388, p.391-392).
- Trade arbitrages only when expected transaction costs < expected basis reversion; hold smaller portfolios when basis risk is high; never use maximum leverage — forced liquidations arrive when the basis widens and need not occur exactly at its widest (p.377, p.381, p.385).
- Implementation risk is non-fill risk with limit orders and price uncertainty with market orders; sync legs; trade the illiquid leg first (p.379-380).
- Order exposure is the large trader's most important decision: use multiple brokers, split orders, prefer undisclosed-order systems, sequence display to most-likely counterparties (p.159, p.393, p.400, p.403).
- Stops do not guarantee prices (gap fills; cotton 70-cent stop filled 66.90) and add momentum; only options guarantee exits; beware stop-gunning (silver: buy through 5.00 at avg 4.98, sell to triggered stops, 0.4% per episode) (p.91-92, p.270-271).
- Bubbles are corrections of pricing errors more than market failures; the common trader mistake is overvaluing assets; the best anti-bubble policy empowers value traders (p.572, p.584, p.594).
- Circuit breakers: halts protect liquidity suppliers and switch to uniform pricing, but gravitational effects pull orders into limits; uncoordinated breakers across linked markets raise volatility (p.585-587).
- Insider-trading restrictions trade price informativeness for liquidity; laws are enforceable mainly against information that will soon be public (p.231, p.604-605, p.608, p.611).
- past performance predicts future returns only with skill, persistence, and retained capability — all three verified; regression to the mean is the default (p.456, p.465, p.487-488).
- Luck dominates skill over human time frames: judge stars against the unseen denominator of equally lucky failures (20,480-letter fraud; best-of-10,000 tables) (p.473-476, p.486).

## Tables & checklists
- Table 2-1 (p.32): Bob's 400,000-share XOM fill ladder with venues and prices.
- Tables 3-1/3-2 (p.46-47): buy-side (investors/borrowers/hedgers/exchangers/gamblers) and sell-side (dealers/brokers/broker-dealers) taxonomies.
- Table 3-4 (p.58): U.S. markets by class — capital wealth vs instruments vs volume (stocks 20% of wealth, real estate 50%, munis 1,000,000 instruments).
- Table 3-5 (p.62): 2000 U.S. equity dollar volumes by venue; Table 3-6 (p.64) international; Tables 3-7/3-8 (p.66) options volumes; Table 3-10 (p.70) top-40 futures exchanges (Eurex 435.1M contracts).
- Table 4-3 (p.97): validity instructions with usage frequencies (day/GTC common; IOC/FOK, MOO/MOC occasional; good-until rare).
- Table 4-4 (p.100, garbled): order-property matrix — every order type trades execution certainty against price/impact control.
- Tables 5-1..5-8 (p.109-119): execution-system summary; nonprofessional real-time data fees (Nasdaq Level II $10/mo); ticker/delivery-month/option-code tables; transparency league; routing systems (5-8 garbled).
- Tables 6-1..6-10 (p.131-146): worked order book, price-time ranking, call vs continuous trade blotters, surplus accounting (call total 1.6 vs continuous 1.0), crossing-market comparison (6-10 garbled).
- Tables 7-1/7-2 (p.153, p.165): brokered-transaction types; typical 2001 retail commission schedule.
- Tables 8-1..8-4 (p.203-209): successful hedging markets; recent contract introductions (Eurodollar 1981, S&P 1982, crude 1983); utilitarian-trader summary; profit-motivated strategies mapped to chapters.
- Tables 10-1..10-3 (p.244-248): news-trader mistakes → value-trader responses (underreaction → continuation; overreaction → reversal); similar-instrument pairs with common factors; informed-trader speed/source matrix.
- Tables 12-1/12-2/12-3 (p.275-287): bluff P&L (+$1,050,000 success; −$1.2M failure) and technique legality.
- Tables 13-1..13-4 (p.294-305): dealer quotes; inventory tactics; informed-trade responses; response matrix vs buyer type with correct/mistake labels.
- Tables 14-1/14-2 (p.317, p.324): why uninformed traders lose; equilibrium-spread determinants with importance ratings.
- Tables 15-1..15-3 (p.338-349): strategies around a hanging block; motive-interpretation table (uninformed vs possibly informed stories); block-trader skills.
- Tables 17-1/17-2/17-3 (p.371-385): factor examples; GE/index-futures contingency odds; carrying-cost factors (increase: financing, borrow fees, short dividends, storage, spoilage, insurance; decrease: short-proceeds interest, lending fees, long dividends).
- Tables 19-1..19-3 (p.410-419): displayed/undisclosed liquidity types; liquidity trade-offs; who-offers-liquidity matrix (19-3 garbled).
- Table 21-1 (p.446, garbled; reconstructed from p.440-445 prose): benchmark-estimator properties — data needs, noise, split/momentum/informed/gaming biases.
- Tables 22-1..22-10 (p.462-492): benchmark index list; t-test power; years-of-data requirements; hire-vs-index decision states; optimal test design; best-of-group luck tables by size/correlation; manager/firm performance factors; handicapping analogy.
- Table 23-1 (p.504): major U.S. index products — Vanguard 500 $96B, Spiders $27B, Cubes $28B, S&P 500 futures $290B open interest, SPX options 2.0M contracts.
- Table 24-1 (p.515): specialist participation-rate levers (quote aggressively vs hide behind the book).
- Table 26-1 (p.547): buy-side order-routing vendors (Blackwood PRO, Bloomberg Tradebook, IOE, RouteNet, Lava, REDIPlus, Smart BRASS/PowerNet, RealTick).
- Table 27-1 (p.565): floor vs automated systems across speed, information exchange, exposure strategies, scalability, costs, fairness, audit trails.
- Tables 28-1/28-2 (p.592-593): regulators' perceived costs/benefits of adopting (mild vs severe) circuit breakers — adopt-mild dominates.
- Checklists: block-buyer three questions (p.34-35); block-initiator disclosure requirements (p.340); risk-manager duties (p.163); order-exposure defensive families — evasive/deceptive/offensive (p.399); four arbitrage risks — implementation, basis, model, carrying cost (p.376, p.380-382); normative-argument four parts (p.217); benchmark bias checklist (p.441).

## Figures
- Fig 2-1 (p.25) Bridge quote montage, AT&T; Fig 2-2 (p.28) Nasdaq Level II, Microsoft; Fig 2-3 (p.33) Nasdaq Level II, USLM.
- Fig 4-1 (p.86) Island limit order book, Cisco; Fig 4-2 (p.87) limit-aggressiveness ladder.
- Fig 6-1 (p.135) step-function auction supply/demand; Fig 6-2 (p.136) post-auction non-crossing schedules.
- Fig 8-1 (p.212, garbled) taxonomy-of-traders chart.
- Figs 12-1/12-2/12-3 (p.285-286): bluff profitability = buy/sell impact asymmetry; equal impacts make bluffing unprofitable.
- Fig 13-1 (p.294) inside-spread construction from five dealer quotes.
- Fig 14-1 (p.314) components of the total spread; Fig 14-2 (p.315) quotation adjustments after a buyer arrives.
- Fig 17-1 (p.379) Seagram-Vivendi collar payoff (slopes 0.8 down / 0.6221 up, flat $77.35 between cutoffs).
- Fig 28-1 (p.572) DJIA 1900-1950; 28-2 (p.573) DJIA 1980-1992; 28-3 (p.575) crash week 1987; 28-4 (p.578) 1989 Mini-Crash; 28-5 (p.579) mean absolute daily DJIA returns by month 1901-2000; 28-6 (p.581) palladium fixings 1989; 28-7 (p.582) Iomega 1994-2001; 28-8 (p.583) Nasdaq 1991-2002; 28-9 (p.584) Nikkei 1960-2000.
- Garbled figure-only pages captured as flagged entries: futures-exchange directory Tables 3-9 (pp.68-69); Table 4-4 (p.100); Table 5-8 (p.119); Table 6-10 (p.146); Fig 8-1 (p.212); Table 19-3 (p.419); Table 21-1 (p.446).
- Figure-note accounting follows chunk stats (69 total); the list above covers every named Figure object and the table families that carry the figure notes.

## Doctrine emphasis (G5 cost-feasibility gate material — playbook feedstock)
- **Minimum spread/depth conditions**: relative-spread and activity screens (p.325); USLM pre-trade diagnostics — spread % of price, displayed size, ADV multiple, session activity (p.32); depth parameter ℓ sizing Q* = 2ℓ(π−0.3) (p.249); package trades price better than parts (p.504).
- **Adverse-selection risk markers**: young/growth/hard-to-value names, event windows (earnings, harvests), high information asymmetry, large anonymous orders presumed informed, wide pre-event spreads (p.303, p.326-329); winter orange juice, freeze/news seasonality (p.329); crossing-network informed-flow patterns (p.148).
- **Limit vs market decision rules**: half-spread cost of marketability vs non-fill/chase risk (p.84, p.90); indifference-condition logic with management costs and timing options (p.318-321); "offer when expensive, take when cheap" with the value-edge override (p.394-395, p.404).
- **Execution-cost estimates**: implementation-shortfall budgeting with decision-time midpoints (p.437-439); Plexus four-component budget 12/20/53/16 bps (p.450); marginal cost from last fills (p.451); missed-trade opportunity sizing with reasonableness gates (p.434, p.449).
- **Session/venue effects**: open/close and halt effects (uniform pricing on resumption, p.142, p.585-586); tick-size regimes after decimalization (p.128, p.513); specialist cream-skimming and one-tick binds (p.513, p.517); crossing windows and midpoint pricing (p.30, p.145); internalization/preferencing shifting limit-order economics (p.527, p.533).
All items above are marked playbook material; candidate gates follow.

## Playbook candidates (candidate status; none promoted)
1. **HAR-spread-regime** (candidate): gate every venue/instrument on relative spread (spread ÷ price) plus activity proxy before trading; route only where spread sits inside the ch.14 determinant expectations (p.325, p.329, p.394).
2. **HAR-depth-min** (candidate): require displayed depth ≥ planned clip and spread ≤ threshold (USLM-style diagnostics: spread % of price, displayed size, ADV multiple, time-of-day activity) before aggressive orders; else slice or wait (p.32-33, p.307).
3. **HAR-limit-payoff** (candidate): treat standing limits as free options — place near market only when the equilibrium price improvement compensates management cost + 2× timing-option value; never leave stale limits on volatile instruments (p.88, p.320-321).
4. **HAR-mkt-vs-limit** (candidate): take liquidity when spreads are narrow and no value edge; offer when wide; override in favor of market orders when a value edge makes the "wide" side cheap (48/50 vs true 45 logic) (p.310, p.394-395).
5. **HAR-adverse-sel-markers** (candidate): flag windows/instruments with elevated 2·P·E — pre-announcement periods, hard-to-value names, young firms, freeze/harvest seasons, large anonymous flow — widen quotes, shrink size, or stand down (p.303, p.326-329, p.328).
6. **HAR-exec-cost-budget** (candidate): pre-trade implementation-shortfall budget from the decision-time midpoint; post-trade compare effective vs realized spread to detect informed venues; game-proof benchmark (p.437-439, p.445).
7. **HAR-impact-cap** (candidate): cap clips vs displayed depth and ADV (reject counterfactuals like 10% of shares outstanding / 50× ADV); slice with Time-Slicing-style pacing; estimate marginal cost from last fills (p.303, p.449, p.451).
8. **HAR-crossing-use** (candidate): route patient size to midpoint crossings (POSIT-style) accepting <10% fill rates at 1-2 cents/share; never cross instruments with live after-hours news (p.147-148).
9. **HAR-block-discipline** (candidate): for size above ~quarter ADV — two-sided quotes before intent, selective exposure sequencing, credible total-size disclosure, trusted block intermediaries; treat 80% seller-initiated asymmetry when classifying prints (p.32, p.335, p.338-340, p.345).
10. **HAR-info-event-window** (candidate): pre-event spread widening is systematic — flatten or widen limits into earnings/announcements; exploit post-event over/underreaction classifications (continuation vs reversal) only with fresh-information verification (p.244, p.328).
11. **HAR-stop-guard** (candidate): never rely on stop orders for guaranteed exits (gap risk; cotton 70 → 66.90 fill); use options where guaranteed exit prices matter; monitor stop clusters for gunning exposure (p.91, p.270-271).
12. **HAR-cost-iceberg** (candidate): budget all four cost components (12 bps commissions, 20 bps impact visible; 53 bps timing, 16 bps missed hidden) and re-balance aggressiveness when hidden categories swell (p.450).
13. **HAR-session-venue** (candidate): adjust tactics for opens/closes/halts (uniform-pricing resumptions protect limit buyers), tick regimes, and specialist/cream-skimming venues; prefer crossings for close-price exposure (p.142, p.513, p.517, p.585-586, p.145).
14. **HAR-spread-decomp-check** (candidate): estimate per-venue adverse-selection vs transaction-cost components (regression on signed flow; Roll when quotes unavailable) and prefer venues with smaller permanent components (p.316, p.428, p.447-448).
15. **HAR-uninformed-gate** (candidate): G5 meta-gate — trade only with an articulated comparative advantage (why counterparties lose); if uninformed, minimize trading and index (p.189, p.256, p.310, p.489).

## Open questions
- Equity-centric, 2001-era evidence (decimalization, specialists, upstairs blocks, POSIT): which parametrizations transfer to FX/crypto/24-hour venues where dealers, ticks, and halts differ materially (p.128, p.513, p.545)?
- Roll estimator and Lee-Ready signing validity on modern microstructure data (sub-penny pricing, odd lots, off-exchange prints) — does S = 2·sqrt(−SCov) still identify spreads (p.428, p.436, p.447)?
- Calibrating P(informed) and pricing-error E for the 2·P·E spread gate from our own venue data — what estimators exist beyond the regression decompositions Harris sketches (p.313, p.316, p.333)?
- Which spread component dominates in our instruments (adverse selection vs transaction cost), and does the p.316 generalization (adverse selection larger) hold in electronic central-limit books?
- Opportunity-cost measurement window for our strategies: decision vs abandonment anchor, 30-day horizon (p.449-450) — does it fit our holding periods?
- Order-exposure doctrine (p.393, p.400) predates modern fragmentation/dark-pool rules — how much selective-display skill survives under current disclosure regulation?
- Bluff/manipulation detection heuristics (impact-rate discipline, reversal evidence) are case-based; how to convert them into monitorable alerts without false positives (p.280, p.283-284)?

## Distilled notes location
Full per-page distilled notes (S4) live in docs/research/learned/_chunks/harris_te/chunk_1..7.md. This file is the book-level summary + accounting. Playbook candidates: docs/research/learned/synthesis/harris_te.md. Coverage verified against workspace/pages/harris_te/index.json page stats.

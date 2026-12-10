# Synthesis: Trading and Exchanges (Larry Harris)

Source: committed distillation (chunks 1-6, pdf p.1-657 = 100% accounting, 590 actionable, 1,366 entries). Native frame: market microstructure — how trading rules, dealer economics and player incentives set the cost line every strategy must beat; cites are pdf pages (book = pdf − 13). This is the doctrine's COST/MARKET-STRUCTURE source: it prices liquidity instead of predicting price.

## Book thesis (own words)
Trading is a search problem whose frictions create everyone's profits and everyone's costs. Dealers supply immediacy because three spread components pay them: order-processing costs, inventory risk, and — the deepest — adverse selection, the expected loss to informed counterparties that dealers recover from the uninformed through the spread (p.312-315). Order types are liquidity supply/demand choices: market orders buy price certainty at the cost of walking the book; limits earn the spread but carry free-option risk (p.84-88); stops and MITs are activation conditions that add pressure in the move's direction (p.92-93). Structure matters as much as behavior: precedence hierarchies, discriminatory vs uniform pricing, and call vs continuous markets decide who captures surplus on identical flow (p.130-150). Most flow is not investment-motivated (≤1.2% of volume, p.192), so the profit question is comparative advantage against adaptive counterparties — and Harris's statistical warning is that past returns cannot identify skill (2% skill needs 10 years for only 23% test power, p.469-473). The book closes at the system level: bubbles and crashes are liquidity events (portfolio insurance sold δ×drop×$100bn ≈ 10M shares per 1% drop in 1987, p.574), circuit breakers redistribute volatility rather than remove it (p.585-590), and insider trading is informed trading with legal penalties attached (p.597-604).

## Doctrine mapping (S5)
### Cost / execution
- [84] Half-spread per side is the base immediacy cost; round trip ≈ full spread (formula)
- [85] Impact dominates large orders; fills walk the book (OJ 84.25→85.15) (rule)
- [437-439] TCA ladder: quoted − effective = price improvement; effective − realized = informed losses; IS includes missed opportunity (formula)
- [442-450] Benchmark gaming + Plexus iceberg decomposition — visible 32bp vs hidden 69bp (table/warning)
- [334] Toxicity floor A − B = 2·P·E (formula)

### Market structure
- [102-109] Structure definition; quote-driven/order-driven/brokered/hybrid; call auctions (definition)
- [130-150] Precedence hierarchy; discriminatory vs uniform vs derivative pricing and who each favors (definition)
- [135-144] Clearing price maximizes matched volume; uniform pricing yields 1.6 vs 1.0 surplus (example)
- [411-413] Liquidity = immediacy/width/depth/resiliency; volume ≠ liquidity (definition/warning)
- [547-564] Fragmentation, network externalities, ICEBERG orders, latency races (analysis)

### Microstructure economics
- [312-316] Spread decomposition: transaction-cost bounce vs adverse-selection permanent component; trade-sign regression splits them (rule)
- [314-315] Quote construction and post-trade half-component shift (rule)
- [324] Spread determinants: asymmetry (great), cancel latency, volatility high; risk aversion low (table)
- [428-429] Roll estimator S = 2·sqrt(−SCov) (formula)
- [448] Glosten-Harris permanent vs transitory regression (formula)

### Players
- [235-257] Informed traders: four types; aggregation makes prices informative (analysis)
- [258-271] Order anticipators: front runners, sentiment technicians, squeezers; penny jumping (definition)
- [272-288] Bluffers defeated only by symmetric per-unit impact discipline (rule)
- [335-341] Block trades: four problems; sunshine trading (definition)
- [354-355] Value traders' outside spreads; winner's-curse shading (condition)
- [363-376] Arbitrage: pure vs speculative; four risks (LTCM case) (analysis)

### Risk / validation
- [467-476] Skill-vs-luck power table; selection option 8.6bp/yr; best-of-N benchmark (analysis/warning)
- [460-463] Geometric compounding; alpha = market/timing/selection decomposition (rule)
- [487-493] Regression to the mean; comparative advantage as the only legit profit claim (principle)
- [573-590] Portfolio insurance mechanics; Rule 80B/80A; gravitational effect near triggers (analysis)

### Regulation
- [76-79] Buttonwood 0.25%, onion futures ban, Shad-Johnson/CFMA jurisdiction (example)
- [551-557] Public services (continuity, manipulation/insider policing) undersupplied by competition (principle)
- [597-604] Insider penalties and reporting deadlines; surveillance triggers (analysis)

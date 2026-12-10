# Learned: Trading and Exchanges: Market Microstructure for Practitioners (Larry Harris)

**book_id:** harris_trading_exchanges · **author:** Larry Harris (Oxford University Press, 2003) · **source sha256:** `f222769f84db…` · **pages:** 657 (pdf) · **distilled entries:** 1,366 · **figure notes:** 96 (40 figure + 56 table) · **needs_ocr pages:** 12 (front matter, blank watermark versos, back cover — all OCR'd)

Page convention: cites below are pdf pages; running heads give a stable offset book p. = pdf p. − 13 (pdf p.16 = book p.3).

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- Six chunks cover 657 pages with full page accounting (590 actionable + 67 skipped, each skip reasoned in its chunk file); no page left unaccounted.
- Worked numeric examples (POSIT schedule, Iowa model, Roll estimator, portfolio-insurance delta) recorded with source numbers; no number silently rounded beyond the source.
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/harris_trading_exchanges/ (chunk_1..6).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-110 | 93 | 214 | 21 | 5 |
| chunk_2 | 111-220 | 110 | 242 | 18 | 0 |
| chunk_3 | 221-330 | 108 | 225 | 13 | 2 |
| chunk_4 | 331-440 | 109 | 287 | 11 | 1 |
| chunk_5 | 441-550 | 108 | 208 | 21 | 1 |
| chunk_6 | 551-657 | 62 | 190 | 12 | 3 |
| **total** | 1-657 | **590** | **1,366** | **96** | **12** |

- actionable pages (590): 590 of 657 total
- skipped (67 range entries): front matter/title/copyright (p.1-2, 7, 14-15), blank watermark versos (p.233, 289, 431, 495, 613, 631), bibliography (p.614-630), index (p.632-656), back cover (p.657) — reasons listed per chunk
- pages missing from accounting: none — actionable + skipped = pages total

## Entry kinds (S4)
| kind | count |
|---|---|
| analysis | 341 |
| definition | 295 |
| principle | 177 |
| example | 173 |
| warning | 79 |
| rule | 60 |
| table | 56 |
| condition | 51 |
| figure | 40 |
| strategy | 33 |
| parameter | 31 |
| formula | 30 |

## Doctrine areas (S5)
| area | count |
|---|---|
| market_structure | 398 |
| regulation | 167 |
| risk | 135 |
| execution | 106 |
| microstructure | 96 |
| liquidity | 81 |
| psychology | 81 |
| analysis | 69 |
| cost | 50 |
| portfolio | 41 |
| system_design | 34 |
| strategy | 30 |
| backtest | 28 |
| validation | 26 |
| macro | 17 |
| entry/exit/parameter | 7 |

## Definitions
- **Market structure** (p.102): the trading rules plus systems that decide who may trade, what, when, where, how, and who sees what information — the book's organizing variable.
- **Order flow externality** (p.20, extended p.552): offering to trade hands others free, valuable trading options; liquidity draws liquidity, driving venue consolidation and listing choices.
- **Inside spread / BBO / NBBO** (p.83): best bid to best offer across dealers; narrower than any single dealer's quote when dealers compete.
- **Standing limit orders as options** (p.88): sell limits are calls, buy limits are puts, strike = limit price — option value rises with volatility, duration, and proximity, so spreads widen in volatile markets.
- **Precedence hierarchy** (p.130): price priority first; secondary rules (time, display, public-order, size) allocate same-price queue and excess fills.
- **Trade pricing rules** (p.150): discriminatory (takers walk the book), uniform (one clearing price, favors small suppliers), derivative (crossing networks, favors informed traders and manipulators).
- **Adverse selection spread component** (p.312-313): spread part recovering dealers' informed-trading losses from uninformed traders; its price impact does not systematically reverse (permanent), unlike the transaction-cost (bounce) component.
- **Realized vs effective vs quoted spread** (p.437-439): quoted − effective = price improvement; effective − realized = dealers' losses to informed traders; realized spread can be negative (Dell example, p.293).
- **Winner's curse** (p.351/355): top bidders in common-value auctions are the biggest overestimators; shade bids more with more rivals and more value uncertainty.
- **Liquidity's four dimensions** (p.411-413): immediacy, width, depth, resiliency — volume alone is a poor market-quality proxy (p.145).
- **Comparative advantage** (p.489/493): the only legitimate reason to expect trading profits in a zero-sum game against adaptive opponents.
- **Portfolio insurance** (p.573): dynamic put replication through a Black-Scholes delta rule; behaves like stop orders — sells into declines.
- **Gravitational effect** (p.586): fear of approaching halts/price limits accelerates order submission and raises volatility near triggers.

## Key parametrized results (S6 — the critical section)
1. **Half-spread immediacy cost** (p.84): small market orders lose spread/2 per side; round trip ≈ full spread plus commissions — the base cost line for any backtest.
2. **Adverse-selection break-even spread** (p.334): A − B = 2·P·E; dealer expected profit per trade = ½(A−B) − P·E, with P = informed-counterparty probability, E = informed edge.
3. **Dealer quote adjustment** (p.314-315): conditional values V_B/V_S straddle value by the adverse-selection component; after each trade both quotes shift half a component in the initiator's direction.
4. **Roll serial-covariance spread estimator** (p.428-429): SCov(ΔP_t, ΔP_t−1) = −S²/4 → S = 2·sqrt(−SCov); Var(ΔP) = σ² + S²/2; assumes random-walk values, half buyer-initiation.
5. **Glosten-Harris decomposition** (p.448): regress ΔP on signed size and its changes to split permanent (Λ) vs transitory (a, b) impact; the operational form of bounce vs walk.
6. **TCA ladder** (p.435-439): benchmark cost = size × sign × (price − benchmark); VWAP = dollar volume ÷ volume; effective spread = 2 × signed(trade − contemporaneous mid); realized spread at +5/10/15/60 min; implementation shortfall includes missed-opportunity cost on unfilled size.
7. **Informed-size/liquidity model** (p.249): average fill P = 0.3 + Q/(4ℓ); optimal informed size Q* = 2ℓ(π−0.3); max profit ℓ(π−0.3)² — size scales with measured liquidity.
8. **Clearing-price selection** (p.135): call auction picks the price maximizing min(cumulative demand, supply); uniform pricing yields 1.6 vs 1.0 trader surplus on identical flow (p.138/144).
9. **Trader-surplus arithmetic** (p.138): surplus = (assumed value − average price) × size — the accounting unit for venue comparisons.
10. **Portfolio-insurance sell requirement** (p.574): daily sells ≈ delta × market drop % × insured dollars; 1987: δ≈0.4 on ~$100bn → ≈10M shares per 1% drop vs 160M/day total volume.
11. **Rule 80B halt schedule** (p.586): 10% DJIA → 1h halt before 2:30pm (30min after); 20% → 2h before 1pm; 30% → close; Rule 80A collar forces tick-sensitive index-arb orders after ±2% moves (p.590).
12. **Skill-power table** (p.469): 2% annual skill, monthly SD 7% → power 8/15/23% over 1/5/10 years at 95% confidence; selection option worth ≈8.6bp/yr with 10 years of data (p.473).
13. **Volume double-counting** (p.61): public-to-public trade = N; one dealer interposition = 2N; two dealers = 3N; TSV vs REV conventions decide cross-venue volume comparisons.
14. **Block economics** (p.335-341): block = >day's normal volume (practitioner floor ≈ quarter ADV); four block problems (latent demand, exposure, price discrimination, asymmetric info); sunshine trading pre-announces motive to cut spreads (p.340-341).
15. **Cross-rate cyclic arbitrage** (p.370): implied third rate from two quotes; deviations beyond round-trip costs fund three-leg cycles (worked ≈¥0.1M ≈ $1,000 on ¥/€ example).
16. **October clustering** (p.580): three random extremes among 1,200 months share one calendar month with probability 12·C(100,3)/C(1200,3) ≈ 0.68% — clustering is real, not chance.

## Playbook candidates (16, candidate status)
- TE-spread-floor (p.33, 334): skip/downsize when quoted spread exceeds threshold fraction of mid; per-instrument floor = 2·P·E from flow-toxicity estimate.
- TE-adv-cap (p.29): cap single-order participation near ~5% ADV/day; scale urgency by alpha-decay type.
- TE-urgency-class (p.29): information-driven signals execute immediately; valuation-driven signals run patient schedules.
- TE-impact-ladder (p.31, 85): model large-order cost as a book walk with size-dependent concessions, never a single price.
- TE-roundtrip-cost (p.84): charge half-spread per side (plus commissions) for small market orders in the cost model.
- TE-vol-spread-gate (p.88): tighten liquidity filters in high-volatility regimes — spreads widen with limit-order option value.
- TE-stop-disable-thin (p.92): no stop-market orders in thin/gapped instruments; stops add pressure in the move direction.
- TE-iceberg-probe (p.98): FOK sweeps at displayed price to estimate hidden reserve before sizing up.
- TE-tick-regime (p.128): split backtests at decimalization; model regime-dependent spreads and queue economics.
- TE-book-walk-fills (p.139-141): fill marketable orders sequentially across standing limits (discriminatory pricing).
- TE-auction-routing (p.135, 143-144): route large passive orders to call auctions for uniform-pricing surplus.
- TE-stale-price-guard (p.148): refuse fills priced off closes predating post-close information; haircut fixed-price crosses.
- TE-toxicity-floor (p.334): flag fills priced inside the adverse-selection-implied spread floor.
- TE-roll-spread (p.428): Roll estimator per symbol as a bounce/transitory diagnostic before reversal-style fills.
- TE-tca-ledger (p.437-439): per-fill effective/realized spread ledger + implementation-shortfall accounting incl. missed opportunity.
- TE-selection-benchmark (p.474-476): judge a screen's winner against the best-of-N zero-skill distribution over all trials including abandoned ones.

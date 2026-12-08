# Learned: Mind Over Markets: Power Trading with Market Generated Information (Updated Edition)

**book_id:** dalton_mom · **author:** James F. Dalton, Eric T. Jones, Robert B. Dalton · **source pdf sha256:** `abffd067b20a…` · **pdf pages:** 370 · **distilled entries:** 772 · **figure notes:** 173 · **needs_ocr pages:** 1

## Honesty notes
- Figure notes are inferred from captions + surrounding text; rendered PNGs were NOT visually inspected by chunk agents (sub-agent sandbox), confidence=med by construction.
- p.93 is a garbled TPO letter-grid figure (needs_ocr=1); content flagged, not reconstructed.
- Own-language distillation; no long excerpts; raw PDF never committed.
- Chunk files: docs/research/learned/_chunks/dalton_mom/ (committed; per-page accounting in each chunk md/json).

## Coverage (S2/S3)
| chunk | pdf pages | entries | figures | needs_ocr |
|---|---|---|---|---|
| chunk_1 | 1-93 | 143 | 24 | 1 |
| chunk_2 | 94-186 | 243 | 55 | 0 |
| chunk_3 | 187-279 | 191 | 65 | 0 |
| chunk_4 | 280-370 | 195 | 29 | 0 |

- actionable pages (338): 15-17, 20-51, 53-77, 79-295, 297-313, 315-353, 355-359
- skipped pages (32 pages in 14 ranges) with reasons:
- p.1-2: blank (p.1 cover image only)
- p.3-6: front matter (half title, series note, title page, copyright)
- p.7-14: table of contents
- p.18: blank
- p.19: front matter (acknowledgments)
- p.52: blank/divider page
- p.78: blank
- p.296: blank
- p.314: blank
- p.354: blank
- p.360: blank
- p.361-362: suggested readings/bibliography
- p.363-364: about-the-authors
- p.365-370: index
- pages missing from accounting: none — 100% page accounting (338 actionable + 32 skipped = 370 = 370)

## Entry kinds (S4)
| kind | count |
|---|---|
| rule | 211 |
| figure | 173 |
| principle | 121 |
| definition | 120 |
| setup | 63 |
| checklist | 30 |
| parameter | 25 |
| exception | 17 |
| table | 8 |
| quote | 3 |
| needs_ocr | 1 |

## Doctrine areas (S5)
| area | count |
|---|---|
| analysis | 584 |
| entry | 94 |
| psychology | 59 |
| exit | 16 |
| risk | 14 |
| microstructure | 3 |
| sizing | 2 |

## Book thesis
Market Profile logic from novice to expert: TPO/auction structure, the Two Big Questions, six day types, four open types, initiative vs responsive control, one- vs two-timeframe markets, balance-area rules, six special situations, and the performance equation.

## Playbook candidates (S6, candidate status — all require backtest before promotion)
- **MP-open-drive**: open-drive in prior trend direction -> join drive, stop at open extreme; extreme usually holds the whole session
- **MP-open-test-drive**: open tests beyond a reference then drives back -> enter with the drive near the tested extreme
- **MP-open-rejection-reverse**: open rejection at extremes (hold <50%) -> expect opening-range retest, fade with reversal
- **MP-open-auction-imbalance**: open-auction escaping range = imbalance -> trade toward acceptance, double-distribution trend candidate
- **MP-trend-day-ride**: one-timeframing + open at extreme -> hold with trend, never fade; trend days misread are costliest
- **MP-ddt-reentry-fade**: double-distribution trend: fade single-print re-entry into first distribution
- **MP-value-area-rule**: double TPOs inside prior value area -> auction through it (filter: distance/width/direction)
- **MP-spike-acceptance**: spike day: open beyond spike -> acceptance; within -> rejection; opposite -> rejection
- **MP-balance-breakout**: bracket edge acceptance + follow-through -> go with breakout, stop back inside balance
- **MP-gap-go**: gap = excess/invisible single prints; trade with initiative behind it, stop at gap erasure

## Open questions
- TPO/Market-Profile data construction on 24h FX and crypto sessions (IB definition for 24h markets)
- VA-rule distance/width/direction filter thresholds need quantitative backtest
- gap-fade odds on 24h sessions vs listed-session 1910-2008 examples
- p.93 TPO comparison figure garbled (needs_ocr) - visual pass pending

## Full distilled notes (S4, page-by-page)

# chunk_1 pages 1-93

## Coverage
- actionable: 75 pages (p.15-17, 20-51, 53-77, 79-93)
- skipped: 18 pages (p.1-2 blank/cover; p.3-6 front matter; p.7-14 TOC; p.18 blank; p.19 acknowledgments; p.52 blank/divider; p.78 blank)

## Distilled notes

### p.1 (skipped: blank page; book cover image only)
### p.2 (skipped: blank)
### p.3 (skipped: front matter — half title page "Mind Over Markets")
### p.4 (skipped: front matter — Wiley Trading series note)
### p.5 (skipped: front matter — title page, authors)
### p.6 (skipped: front matter — copyright/ISBN page)
### p.7 (skipped: Contents/TOC)
### p.8 (skipped: Contents/TOC)
### p.9 (skipped: Contents/TOC)
### p.10 (skipped: Contents/TOC)
### p.11 (skipped: Contents/TOC)
### p.12 (skipped: Contents/TOC)
### p.13 (skipped: Contents/TOC)
### p.14 (skipped: Contents/TOC)
### p.15 (actionable)
- [principle/analysis] Preface frames the Market Profile as a time-sensitive, evolving database that records the market's continuous two-way auction process; the author rejects analysis that treats all prices as equal and sees auction theory as the most objective way to allocate the flow of bids and offers.
- [principle/analysis] Updated-edition nuance on tails: belief in their structural significance stands, but the deeper signal is what causes a tail — or the lack of one, which suggests the market has gotten too long or too short; volume and tempo give clues about which timeframe is leading the move, and reading timeframe influence is a core skill.

### p.16 (actionable)
- [principle/analysis] Profile validity defended: it plots a constant (time) on the horizontal axis against a variable (price) on the vertical axis to form a distribution — the same organizing method scientists have used for generations; the Profile smooths aberrations such as opening-bell volume spikes and misleading overnight high/low statistical references.
- [principle/psychology] A reviewer's "too complicated" complaint explains why most traders fail; the book targets serious traders and offers no total solution; practice must be correct practice (wrong practice cements bad habits), and readers are urged to compare volume profiles vs Market Profiles side by side and ask what the ambiguity tells them.

### p.17 (actionable)
- [principle/psychology] The development goal: convert insights into instincts through experience so the trader rises above conflicting information with a holistic view — holding the big picture while still handling daily detail; most competitors stay "lost in the shallows of price and opinion."

### p.18 (skipped: blank)
### p.19 (skipped: front matter — acknowledgments, part 1)
### p.20 (actionable)
- [principle/psychology] From the acknowledgments, the book's governing equation (as printed): Market Understanding + Self-Understanding × Strategy = Results; credits Steidlmayer as originator of the underlying theories and CISCO/CQG as data sources for the illustrations.

### p.21 (actionable)
- [principle/psychology] Opening anecdote (retired rancher Jim Kelvin trading yen): all fundamental and technical sources were bullish while his own market-generated read — volume drying up as price drifted higher, no meaningful upside progress in over a week — said the up-auction was over; sets the book's theme of trusting the market's own record over consensus opinion.

### p.22 (actionable)
- [principle/psychology] Over 90 percent of futures traders aren't successful; trading with the majority caps results at the average, and the average participant loses.
- [principle/entry] Act on current, evolving market information rather than historical/opinion sources; catcher/linebacker analogies — if you wait until a market has committed itself in a direction, you are too late.
- [principle/analysis] The book is organized around the five skill-acquisition stages of Dreyfus & Dreyfus (novice → advanced beginner → competent → proficient → expert); the Market Profile is explicitly not a black-box buy/sell system but a way to observe and understand the market.

### p.23 (actionable)
- [definition/analysis] Stage definitions via the piano analogy: novice = learns objective facts and rules by rote (note-by-note); advanced beginner = repetition brings continuity and feel; competent = sees each piece as a whole with a goal but still plays the written rules — most musicians (and traders) never pass this stage.

### p.24 (actionable)
- [definition/analysis] Proficient = knows the material so well the written rules become a holistic image allowing interpretation; expert = mechanical aspects fully ingrained, no rules consulted, pure expression — few reach it in any field.
- [principle/psychology] Learning to trade takes the same time, discipline, and hard work as any profession; mechanical systems/software cannot bypass the learning curve.

### p.25 (actionable)
- [principle/psychology] Demystifies futures trading: for every success story there are millions of dedicated aspirants, and the process of getting good creates burnout potential; trading is a profession like any other.

### p.26 (actionable)
- [principle/psychology] The book deliberately goes beyond technical systems into self-understanding (self/market observation, discipline, objectivity), and its content — like the best trades — runs against accepted market-analysis opinion.

### p.27 (actionable)
- [principle/analysis] Novice-stage learning is derivative (rote) memorization of objective facts; paraphrasing Heraclitus: much learning does not teach understanding — expertise arises only through experience, practice, and application.
- [principle/analysis] Three competing information sources named explicitly: fundamental (newspapers, magazines, advice), technical (channel and moving-average models), and market-generated information — price activity recorded in relation to time in a study with a statistical curve.

### p.28 (actionable)
- [definition/analysis] Market Profile defined: a graph plotting time on one axis and price on the other, yielding a bell-curve-like view where most of the day's transactions occur in a common price range with less trading at the extremes; it organizes market activity as it unfolds — it does not predict tops, bottoms, or trend continuation.
- [figure/analysis] Figure 2.1 (inferred): "A Statistical Bell Curve; the Organization of Price over Time" — grade-curve style graphic showing heavy activity in the middle, tapering ends at extremes.

### p.29 (actionable)
- [definition/analysis] The Profile is a passive gauge (a device that only measures) reflecting market activity in the present tense; real profiles are usually skewed rather than perfectly bell-shaped, which does not reduce the method's value.
- [principle/analysis] The Auction: all markets share one auction process; cattle example — feeder cattle climbed to 86 cents while weekly sale volume fell sharply, telling the rancher price would have to auction lower to attract renewed buying.

### p.30 (actionable)
- [definition/entry] Core auction logic in futures: if the open is below value, price auctions higher searching for sellers; if the open is too high, price auctions lower searching for buyers; the market auctions up until the last buyer has bought and down until the last seller has sold.
- [definition/analysis] TPOs (Time Price Opportunity) are the Profile's building blocks: each half-hour of the trading day is assigned a letter, and every price traded in that period gets that letter printed beside it.

### p.31 (actionable)
- [parameter/analysis] Treasury bonds trade in 32nds of $1,000; one tick = $31.25 ($1,000 ÷ 32). Example day: A period traded 96 29/32 to 97 10/32; B period 96 31/32 to 97 04/32.
- [figure/analysis] Figure 2.2 (inferred): "Segmented Profile" — each half-hour segment's letters shown separately alongside the completed profile (CBOT copyright 1984).

### p.32 (actionable)
- [definition/analysis] Initial balance (IB): the price range of the first two periods (the first hour) for most commodities — slightly longer in the S&P; it is where locals try to find a range where two-sided trade can occur (example IB 96 29/32 to 97 10/32).
- [definition/microstructure] Locals provide liquidity, not direction: day-timeframe middlemen who buy from long-term sellers and sell to long-term buyers, aiming for many small profits; typically responsible for over 50 percent of the day's volume.
- [figure/analysis] Figure 2.3 (inferred): "Elements of the Market Profile" — annotated profile; M designates closing activity; note that period letters vary between quote services and exchanges.

### p.33 (actionable)
- [definition/analysis] "Other timeframe" defined as participants whose involvement spans more than one day (swing trades of several days up to several months); they enter when price is away from value; their activity — not the locals' — moves and shapes the market.
- [definition/analysis] Range extension: any price movement beyond the initial balance; here the other-timeframe seller extended the range down to 96 25/32 in D period, signaling changed conditions; the local is never responsible for major moves.

### p.34 (actionable)
- [definition/analysis] Responsive buying entry around 96 24/32 balanced the market; an hour before the close the other-timeframe seller probed again from the K print at 96 25/32 down to 96 17/32 but was met by buyers, forcing a mid-range close.
- [definition/analysis] Range = the entire height of the profile (this day 96 17/32 to 97 10/32); all activity below the IB is other-timeframe seller range extension and all activity above the IB is other-timeframe buyer range extension.

### p.35 (actionable)
- [definition/analysis] Value area: the zone where 70 percent of the day's business is conducted (roughly one standard deviation) — evidence two-sided trade occurred and price was accepted; this day's value area 96 24/32 to 97 03/32; calculable from TPOs or volume (Appendix 1).
- [definition/analysis] Single-print buying tail: single K prints at the lower extreme show the other-timeframe buyer aggressively rejecting price below value; competition moves price fast, so the longer the tail the stronger the activity; a tail must be at least two TPOs long to matter, and a last-period tail is not technically a tail because later periods cannot validate it.

### p.36 (actionable)
- [definition/analysis] Single-print selling tail (four single A prints at the top): the other-timeframe seller rejected prices above value; later probes back up into that zone (C, D periods) met strong resistance, confirming seller strength there.
- [definition/analysis] Point of control (POC): the longest line of TPOs closest to the center of the range — the price where the most activity occurred, i.e., the fairest price in the day timeframe.

### p.37 (actionable)
- [definition/exit] M period marks the closing range: the market's last sentiment indication for the day, used as a reference against the following day's open to detect whether sentiment has changed.
- [principle/analysis] The marketplace exists solely to facilitate trade, auctioning high-to-low and low-to-high until value is found; grocer analogy — price must move too high or too low before both sides know it has gone far enough; the extremes show up as the tapering ends of the bell curve.

### p.38 (actionable)
- [principle/analysis] Same facilitation process across all markets: the futures market is a constant auction balancing the two driving forces, the other-timeframe buyer and seller; game-board analogy visualizes them as two adversaries who act on price-away-from-value or significant external news.

### p.39 (actionable)
- [principle/psychology] Don't dogmatically follow analysts/majority; one reason traders adopt mechanical systems is to escape decision-making — but the Profile is not a mechanical system and its concepts should not be memorized for regurgitation.
- [principle/analysis] Updated-edition note on the IB: when floors dominated, floor-trader volume often averaged over 50 percent of day-timeframe activity and a broader IB base meant a more stable market; electronic trading now gives per-price volume transparency, and today's IB is slightly more ambiguous but still represents early-morning activity.

### p.40 (actionable)
- [definition/analysis] Day-type intro: whole profiles fall into readable day-timeframe patterns set by the degree of other-timeframe involvement; labels matter less than how the day evolves relative to the IB and the confidence of the other timeframe's entry.
- [principle/entry] Base logic: the IB is the day's base — the narrower the base, the greater the odds it gets upset and range extension occurs; a wider base supports the extremes holding for the day.
- [figure/analysis] Figure 2.4 (inferred): Normal Day profile — wide initial balance with single-print tails on both extremes, price balancing between them.

### p.41 (actionable)
- [definition/analysis] Normal Day dynamics: the label is misleading — Normal days are more exception than rule; created by swift, early other-timeframe entry that establishes a wide IB, after which both sides auction price back and forth in balanced two-sided trade.
- [principle/entry] Two book-wide principles stated verbatim: "The best trades often fly in the face of the most recent market activity, and never lose sight of the bigger picture."

### p.42 (actionable)
- [definition/analysis] Normal days are often triggered by an early news announcement that provokes a strong other-timeframe reaction, after which conviction fades and price balances all day; bond example: IB from 96 04/32 to 97 14/32 — well over a point wide — with strong single-print tails on both extremes.
- [figure/analysis] Figure 2.5 (inferred): Normal Variation of a Normal Day — moderate base with a D-period downside range extension before balance resumes.

### p.43 (actionable)
- [definition/analysis] Normal Variation dynamics: early session less dynamic than a Normal day; the other timeframe watches, then enters aggressively and substantially extends the range — its conviction is more evident than on a Normal day; after the extension, two-sided trade builds a new balance area.
- [definition/analysis] Normal Variation structure: IB narrower than a Normal day's; the base gets upset on one side, usually early; on the example day selling extension established value lower; three parties auction (other-timeframe buyer, other-timeframe seller, local) = two-timeframe trade.
- [definition/analysis] Trend Day dynamics: two types (standard Trend day and Double-Distribution Trend day); defining feature is high directional confidence with the other timeframe in control from open to close; the trend draws in new business, producing sustained unidirectional movement fueled by higher volume.

### p.44 (actionable)
- [definition/analysis] Trend-day structure: the open forms the day's upper or lower extreme in the large majority of cases because the other timeframe controls from the bell; unidirectional activity = "one-timeframe" market — each period auctions to a higher-or-equal price without trading below the previous period's low (buying version), or lower-or-equal without exceeding prior highs (selling version).
- [figure/analysis] Figure 2.6 (inferred): Trend Day profile — thin, elongated shape with O marking the open at the day's extreme; successive periods extending one direction.

### p.45 (actionable)
- [rule/entry] One-timeframe conditions are a good sign of other-timeframe control and a potential Trend day; a trend profile is thinner and more elongated than a Normal Variation, usually no more than 4-5 TPOs wide at any point; failing to recognize and accept a Trend day is one of the most costly mistakes a trader can make — days of profits can vanish in one session positioned against it.
- [definition/analysis] Double-Distribution Trend Day dynamics: quiet first hours with low conviction and a narrow base; later, changing events make the other timeframe see price as unfair, it enters aggressively, and a second balance region develops after the move; this day type lacks a true trend's steady confidence and must stop and reassure itself.

### p.46 (actionable)
- [rule/analysis] The single prints separating the two distributions become a key late-day reference: if price auctions back into the single prints in the latter periods (converting them to double prints), something has changed and the second distribution is no longer accepted as value.
- [figure/analysis] Figure 2.7 (inferred): Double-Distribution Trend Day — very small initial balance, F/G-period downside extension, then a second distribution separated by single TPO prints.

### p.47 (actionable)
- [rule/analysis] A probe into the separating single prints means either a strong other-timeframe buyer has entered or the seller conviction behind the original extension is gone.
- [definition/analysis] Nontrend Day: complete lack of directional conviction; typically occurs before a big economic number, news event, or holiday as participants balance positions awaiting the external reaction; starts narrow like a potential Trend day but the other timeframe never surfaces and there is no range extension.
- [definition/analysis] Neutral Day: other-timeframe buyer and seller hold similar views of value, so the market balances between them; both must be present (if only one were active there would be imbalance and a Trend/Normal Variation day); the two other-timeframe parties trade with the local middleman, not directly with each other.

### p.48 (actionable)
- [definition/analysis] Neutral-day structure: base width between a Trend and Normal day; the salient feature is range extension on both sides of the IB, indicating a market in balance with all timeframes involved; two subtypes — Neutral-center (close in mid-range, no confidence) and Neutral-extreme (close on the day's high or low, a hypothetical day-timeframe "victory" for one side).
- [figure/analysis] Figure 2.8 (inferred): Nontrend Day — narrow, compressed profile with no range extension.

### p.49 (actionable)
- [definition/exit] Neutral-close meaning: close on the upper extreme = the other-timeframe buyer showed higher directional conviction; close on the lows = the other-timeframe seller displayed greater confidence.
- [figure/analysis] Figure 2.9 (inferred): Neutral Day profile — range extension on both sides of the initial balance.

### p.50 (actionable)
- [figure/analysis] Figure 2.10 (inferred): Day Type Summary chart — day types on the horizontal axis vs level of directional conviction on the vertical axis, a gradually ascending line from Nontrend (lowest conviction) to Trend day (highest); page is graphic-only.

### p.51 (actionable)
- [principle/analysis] Day Type Summary usage: by monitoring a day's conviction very early in the session, a trader can quickly visualize how the day will develop; the labels are learning aids, not fixed categories; novice-stage facts must be continuously synthesized into the larger picture, not filed as isolated definitions.

### p.52 (skipped: blank/divider page between chapters)
### p.53 (actionable)
- [principle/psychology] Tunnel-vision trap: a novice who memorizes limited rules and ignores new context blames the tool ("the Profile doesn't work"); the Profile is only a passive gauge of market-generated information — what fails is the trader's ability to interpret all circumstances holistically.

### p.54 (actionable)
- [principle/analysis] The big picture comprises three information categories: market structure (tangible Profile evidence of what happened, when, and who was involved), trading logic, and time; structure is learned first via TPOs, half-hour auctions, range extension, and tails.
- [principle/analysis] Time is the market's regulator, and in the day timeframe time validates price — price × time = value; the deepest profile areas mark where the market spent the most time, establishing value; without considering time there is no way to judge value and trading becomes a 50/50 gamble.

### p.55 (actionable)
- [rule/entry] Time regulates opportunity: chances to buy below value or sell above value last only briefly because competition moves price quickly; if price stays below value for a long time, the opportunity is gone — value is being accepted lower.
- [rule/analysis] Trading-logic example: when a tail is "taken out" by a rotation back into it and TPOs build there over time, the other-timeframe buyer/seller that moved price is no longer present or is less willing to respond at those levels — something has changed.

### p.56 (actionable)
- [principle/analysis] Structure, time, and logic compared on five criteria: (1) ease of learning, (2) amount of information, (3) recognition speed, (4) trade location, (5) confidence level; structure is learned fastest but logic is hardest since it comes only from intensive live participation.
- [principle/analysis] Structure carries the greatest amount of tangible information, yet the hard part is recognizing structure while it is developing; time and logic carry little visible information but the information is in the market — traders must integrate subtle clues with building structure.

### p.57 (actionable)
- [principle/entry] Recognition speed: structure takes time to build, so fundamental market changes occur before structure reveals them; structure is the market's translator and translated information is second-hand — structure-only traders enter and exit late.
- [principle/entry] Trade location: structural confirmation arrives late (e.g., you only know other-timeframe buyers took control at the range extension, when price is at the day's high — poor location); understanding time and logic can reveal control before confirmation.
- [principle/psychology] Visible information and opportunity are inversely related: the more structural proof present, the less opportunity remains; seasoned traders act on time and logic, then use structure to add confidence to the trade.

### p.58 (actionable)
- [principle/analysis] Synthesis formula (as printed): logic creates the impetus, time generates the signal, and structure provides the confirmation; understanding time and logic matters more to a holistic market view than the Profile graphic alone.
- [rule/analysis] Control-reading illusion: a market opening exceptionally above the prior value area can see other-timeframe sellers auction price lower all day, yet finish with higher value — day structure looked weak while the longer-term market was actually strong (responsive selling couldn't overpower the strong opening buyer); day-timeframe control is not conclusive.

### p.59 (actionable)
- [rule/analysis] To evaluate other-timeframe control, examine: range extension, tails, activity in the body of the profile, and value-area placement vs the previous day — then read each through the initiative vs responsive lens (a participant acting on own initiative is usually more determined than one responding to a favorable price).
- [principle/analysis] A long-term auction is simply a series of day auctions through time; example: a food company hedges corn inventory long-term but expands/partially lifts the hedge when day-timeframe structure creates opportunity (high open with weak early structure).

### p.60 (actionable)
- [principle/entry] Fund managers also trade around core positions with day structure — selling a percentage ahead of an expected break and re-establishing later, sometimes repositioning multiple times in one volatile day.
- [definition/analysis] Tails (extremes): created when an aggressive buyer/seller enters at an extreme and quickly moves price; longer tail = greater conviction; must be at least two TPOs long to be significant; absence of a tail at an extreme is also meaningful — it signals a lack of other-timeframe conviction.
- [definition/analysis] Range extension as a control gauge: multiple-period extensions come from successively higher/lower auctions; stronger control produces more frequent and elongated extensions, i.e., a more elongated profile — a sign of good trade facilitation.

### p.61 (actionable)
- [definition/analysis] TPO defined as Time (the market's regulator) + Price (the market's advertiser) creating the Opportunity to trade; the TPO count evaluates other-timeframe activity within the developing value area — the most subtle battleground.
- [definition/microstructure] The TPO count measures imbalance between the other timeframe and the day-timeframe (local) trader: the other-timeframe buyer buys from locals and the other-timeframe seller sells to locals, so unequal flows leave locals with inventory imbalance.

### p.62 (actionable)
- [definition/microstructure] Local inventory mechanics: when too many outside sell orders arrive, locals get "too long"; their first response is dropping bids to shut off the selling flow, and if lower prices don't cut it off they may be forced to liquidate lower ("jump on the bandwagon"), accentuating the move — spotting imbalance before it self-corrects is the tradeable edge.
- [parameter/analysis] TPO count mechanics: isolate the POC (longest row nearest center), sum all TPOs above it, compare to all TPOs below it; single-print tails are excluded because their message is already clear; the POC is the fairest price (price × time = value).

### p.63 (actionable)
- [rule/analysis] TPO-count interpretation: TPOs above the POC represent other-timeframe traders willing to sell and stay short above value; TPOs below represent other-timeframe traders willing to buy and stay long below value; the ratio estimates buyer/seller imbalance in the value area.
- [figure/analysis] Figure 3.1 (inferred): annotated calculation of the TPO count around the point of control (CBOT 1984).

### p.64 (actionable)
- [parameter/analysis] Worked example: a 32/24 count = 32 selling TPOs above the POC vs 24 buying TPOs below; note the value area is never separately computed — the TPO-count methodology (excluding single-print rejections) itself implies value.
- [figure/analysis] Figure 3.2 (inferred): three developing versions of the January 29, 1988 Treasury-bond profile (A–F, through H, and final) — the day opened substantially above the prior close and sold off early.

### p.65 (actionable)
- [rule/analysis] Reading the count in real time: A–F showed 13/21 favoring other-timeframe buyers — time accumulating below the POC with no downside range extension means locals are selling to other-timeframe buyers; aggressive other-timeframe selling would have extended the range, lowered the POC, and rebalanced the count.
- [rule/analysis] Mid-day rebalance: by H period the count was back to 21/22 — locals had sold too much (too short), covered shorts, and price rotated up in G/H; final tally 30/47 favoring buyers after an L-period print at 93 21/32 and extension pulled the POC higher; end-of-day imbalance often provides momentum into the following day.
- [definition/analysis] Initiative vs responsive activity is determined by comparing the day's structure to the previous day's value area — the truest, most recent record of accepted price.

### p.66 (actionable)
- [definition/entry] Four potential activity types: initiative buying (any buying within or above the previous day's value area), initiative selling (selling within or below it), responsive buying (buying price below value), responsive selling (selling price above value); initiative activity indicates strong other-timeframe conviction.
- [rule/entry] Location vs value is what defines the label: price simply finding buyers after auctioning down is not automatically responsive — price being below value is what makes the buying responsive; a responsive buying tail can simultaneously be initiative selling range extension (the grocer's price cut was one activity viewed from both sides).

### p.67 (actionable)
- [rule/analysis] Same-price duality: a C-period responsive buying range extension is also a C-period initiative selling tail, and an E-period responsive buying tail results from harsh rejection of initiative selling extension; a last-period range extension does not make a tail — a tail is valid only when rejection is confirmed in at least one additional time period.
- [rule/analysis] Extensions and tails occurring within the previous day's value area are also initiative, since choosing to trade at recently accepted value is a proactive decision — though weaker than initiative activity outside the value area.
- [figure/analysis] Figure 3.3 (inferred): annotated profile demonstrating initiative vs responsive activity — tails and extensions labeled by their position relative to prior-day value.

### p.68 (actionable)
- [rule/analysis] Whole-value-area classification: initiative buying and responsive selling TPOs occur above the previous day's value area; responsive buying and initiative selling TPOs occur below it; TPO activity inside the previous value area counts as initiative but carries less confidence than initiative activity outside it.
- [figure/analysis] Figure 3.4 (inferred): companion initiative-vs-responsive profile example mirroring Figure 3.3 on the opposite side.

### p.69 (actionable)
- [principle/analysis] Trending vs bracketed markets (and transitions) is one of the hardest auction concepts, requiring synthesis of most Profile knowledge; dictionary definitions only seed the mental image — there is no absolute definition of a trend since it depends on the market and your trading timeframe.
- [figure/analysis] Figure 3.5 (inferred): initiative vs responsive TPOs — placement of TPO groups relative to the previous day's value area.

### p.70 (actionable)
- [definition/analysis] Working definitions: a trend is a divergence of price away from value — a series of day auctions (value areas) moving in a clear direction over a long period; a bracketed market is a series of price movements contained between two price levels that act as margins on either end of the range.
- [figure/analysis] Figure 3.6 (inferred): second initiative-vs-responsive TPO placement example.

### p.71 (actionable)
- [definition/analysis] Trend lifecycle rules: a trending market ends when price begins auctioning back and forth between two known reference points (a bracket); a new trend begins when price leaves the bracketed area and is accepted over time; the divergence eventually reaches price/value equilibrium.
- [parameter/analysis] Professional estimate: markets trend only 20 to 30 percent of the time; failing to recognize this is a main reason traders lose, since popular trend-following systems get whipsawed in brackets — strategy must change dramatically between trend and bracket regimes; colloquialism "the trend is your friend" is misleading.

### p.72 (actionable)
- [figure/analysis] Figure 3.7 (inferred): Crude Oil daily bar chart marking a long-term trend between points 1 and 2 — a sustained run of directional value areas (graphic-only page).

### p.73 (actionable)
- [figure/analysis] Figure 3.8 (inferred): S&P 500 daily bar chart — a trend between points 1 and 2 that ends and brackets between points 2 through 6 (graphic-only page).

### p.74 (actionable)
- [rule/entry] Trend continuation check via value-area placement: a series of value areas moving in a clear direction through time = new price levels being accepted (trend healthy); overlapping or counter-directional value areas = the trend is slowing and beginning to balance.
- [definition/analysis] Trend origin and exhaustion: a trend starts with initiative other-timeframe action (price perceived away from long-term value); an uptrend ends when virtually everyone is a buyer and no one remains — the responsive seller then begins the bracketing process, producing a wide buyer/seller equilibrium inside the bracket margins.

### p.75 (actionable)
- [rule/entry] Markets do not turn on a dime: an uptrend auctions higher, balances, then either continues up or begins down (mirror for downtrends); inside a bracket both other-timeframe parties act responsively at the extremes; when price is accepted above or below a known bracket extreme, the market could be coming out of balance — monitor the breakout for continuation/acceptance to catch a new trend early.

### p.76 (actionable)
- [principle/analysis] In a bracket, varied participant groups (technicians on stochastics, fundamentalists on economics, open-interest and prior high/low watchers) rotate dominance, accentuating the bracketing process; a bracket gives less obvious directional information than a trend, and the Market Profile acts as a filter that aggregates segmented opinions — helping separate short-term bracketing from sustained price movement.

### p.77 (actionable)
- [principle/analysis] The Two Big Questions unify all prior concepts: (1) "Which way is the market trying to go?" and (2) "Is it doing a good job in its attempt to go that way?" — together they express trade facilitation and become the cornerstones of the Competent chapter.

### p.78 (skipped: blank)
### p.79 (actionable)
- [principle/psychology] Chapter 4 (Competent) opens with Hume: knowledge of cause and effect arises entirely from experience — a trader must "do the trade"; effective performance combines knowledge, skill, and instinct.

### p.80 (actionable)
- [principle/psychology] Experience builds the confidence that overcomes fear, hesitancy, and inflexibility; Mike Singletary model: extensive pre-game preparation (long-term homework) followed by intuitive in-game pattern recognition that adapts to the opponent's changes rather than executing a fixed script.

### p.81 (actionable)
- [principle/entry] Day-trader workflow mirrors Singletary: start each day with expectations (long-term market direction, recent value-area placement, the opening call), then shift to an intuitive mindset keyed to the opening type, the open's relationship to prior-day value, and auction rotations.
- [definition/entry] Opening call: a floor trader's seminar question establishes that if the actual opening exceeds or fails to reach the opening call, that too counts as recordable initiative or responsive activity even though no trade occurred there.

### p.82 (actionable)
- [definition/analysis] Opening calls can arrive from two hours before to minutes before the open; the pre-opening auction — driven almost exclusively by large other-timeframe accounts with open phone lines to the floor — is often as important for judging direction as the session itself.
- [rule/analysis] Hidden tail concept: if the first call projected an open near 87_19 but the market actually opened at 87_12, that gap is a seven-tick hidden selling tail — responsive or initiative depending on its location relative to the previous day's value area, exactly like a visible tail.

### p.83 (actionable)
- [rule/entry] The first half hour establishes one of the day's extremes in the large majority of cases; activity during IB formation (often the first few minutes) helps identify which extreme has the greatest holding potential — a key input to day strategy.
- [definition/entry] Four opening types as a conviction gauge (labels are learning aids, not rigid categories): (1) Open-Drive, (2) Open-Test-Drive, (3) Open-Rejection-Reverse, (4) Open-Auction; the open often foreshadows the day's outcome.
- [definition/entry] Open-Drive: strongest, most definitive open — other-timeframe participants made decisions before the bell and price drives one way without ever trading back through the opening range; copper April 10 example: an aggressive 12-tick initiative buying tail in A period ignited a Double-Distribution Buying Trend day; in most cases the Open-Drive extreme holds all day.

### p.84 (actionable)
- [figure/analysis] Figure 4.1 (inferred): "Open-Drive in Copper, April 7 and 10, 1989" — two-day comparison showing the April 10 A-period initiative buying tail and the subsequent Double-Distribution Buying Trend day.

### p.85 (actionable)
- [rule/entry] Open-Drive tactics: it signals a Trend or Normal Variation day and lets you enter before structural confirmation; A/B-period tail or pullback entries gain better trade location than waiting for the C-period range extension; the driven extreme is a reliable all-day reference — if price later returns through the open and erases the tail, conditions have changed and trades should be exited.

### p.86 (actionable)
- [definition/entry] Open-Test-Drive: the market opens and tests beyond a known reference point (previous day's high/low, bracket top/bottom) to confirm there is no new business in that direction, then reverses and auctions swiftly back through the open; this failed test + opposite drive often establishes one of the day's extremes — the second most reliable extreme type after the Open-Drive.
- [figure/analysis] Figure 4.2 (inferred): "Open-Test-Drive in July Soybeans, April 3 to 10, 1989" — balance with narrowing, overlapping value after the April 3 break to a new long-term low at 708, then the test-and-drive session.

### p.87 (actionable)
- [rule/entry] Soybean lesson: the market opened and auctioned below the balance-area lows, stalled around 704 1/2 with no follow-through — the downside probe shut off activity instead of attracting new sellers; longs belonged on the return toward the previous day's value area (or sooner); the trade flew in the face of the most recent activity, so execution depended on self-understanding; markets sometimes need to "break to rally" and "rally to break" — participants need to know what's beyond the extremes before moving with confidence.
- [rule/entry] Open-Test-Drive strategy: like Open-Drive but the tested extreme holds with slightly lower probability; expect a Normal Variation or Trend day; place trades with the driving activity as close as possible to the tested extreme — entering early matters more than perfect location; if price returns through the opening range, conditions changed and the extreme is no longer a reliable reference.

### p.88 (actionable)
- [definition/entry] Open-Rejection-Reverse: price opens, trades one direction, the auction stalls, then opposite activity strong enough to reverse price back through the opening range establishes the initial extreme; conviction is lower than the drive opens — initial extremes generally hold less than half the time.
- [rule/entry] Swiss franc example: opened below the previous day's value area, traded lower, responsive buyers appeared below .6630, and price was returned up through the opening range in Z period; three read-outs: (1) lower conviction → two-sided balancing day, low Trend-day probability; (2) expect a Normal or Normal Variation day; (3) the Y-period extreme has a low chance of holding, so a retest of the opening range is likely.

### p.89 (actionable)
- [rule/psychology] After a Rejection-Reverse the market often auctions swiftly one way and inexperienced traders chase it; the correct posture is patience — the low conviction means waiting for the rotation back to you.
- [figure/analysis] Figure 4.3 (inferred): "Open-Rejection-Reverse in the Swiss Franc, August 29, 1987" — open below prior value, early break, responsive buying, and the Z-period reversal back through the opening range.
- [definition/entry] Open-Auction: the market opens and apparently randomly auctions above and below the opening range; its meaning depends entirely on where the open sits relative to the previous day's range/value.

### p.90 (actionable)
- [rule/entry] Open-Auction in range: an open within the previous day's range/value area means sentiment has probably not changed; early extremes are not made by aggressive other-timeframe activity and have a low probability of holding; expect Nontrend, Normal, or Neutral days; June 30 bonds example — opened inside June 29's value area and auctioned above and below the open with ease in B/C periods, so the C-period selling extension did NOT indicate strong sellers; strategy: patiently wait for extremes and value to form, then trade the value-area extremes; if a Nontrend day develops, stand aside.
- [figure/analysis] Figure 4.4 (inferred): "Open-Auction (in Range) in September Treasury Bonds, June 29 and 30, 1988" — open inside the prior value area with easy two-sided auctioning.

### p.91 (actionable)
- [rule/entry] Open-Auction out of range: an open beyond the previous day's range followed by rotation around the open means the market is out of balance; despite the nonconviction appearance, there is good potential for a dramatic move in either direction — this open type often gives rise to Double-Distribution Trend days.
- [figure/analysis] Figure 4.5 (inferred): "Open-Auction (Out of Range) in June Treasury Bonds, March 21 and 22, 1988" — open substantially above prior value/range, auctioning around the open before extension.

### p.92 (actionable)
- [rule/analysis] Continuation of the out-of-range logic: an opening beyond the previous day's range implies new other-timeframe activity pushed price to seek a higher or lower level, so directional conviction is more likely to develop than on an in-range open.
- [figure/analysis] Figure (inferred): small profile graphic accompanying the March 22 bond discussion on this page — part of the Figures 4.4/4.5 comparison spread.

### p.93 (actionable)
- [rule/entry] Payoff comparison: on March 22 the T-bond open far above prior value developed into a Selling Trend day, while June 30's in-range open produced a narrow Normal Variation day — nearly identical early structure, different context, different outcome.
- [principle/analysis] Opens summary: the four labels exist only to ease learning; two openings seldom look alike and textbook examples are rare; what matters is that market directional conviction can be evaluated very early in the session.
- [needs_ocr/analysis] Trailing block of this page is garbled OCR of the side-by-side TPO profile letters for the March 30 (Figure 4.4) vs March 22 (Figure 4.5) bond comparison — the graphic content exists but the letter-grid is not cleanly machine-readable; not reconstructed here.


# chunk_2 pages 94-186

## Coverage
- actionable: 93 pages (p.94-186 — every page in range)
- skipped: 0 pages (none; the five zero-text pages 101, 118, 127, 153, 155 are full-page figures and count as actionable)

## Distilled notes

### p.94 (actionable)
- [principle/analysis] Open analysis should never be used in isolation; it is one input into the big picture that emerges as Profile experience builds.
- [checklist/analysis] Figure 4.6 is a recap summary of the four types of opening activity; "O" marks the open.
- [figure/analysis] Fig. 4.6: one-glance reference diagram of the four opening types with the open designated O.

### p.95 (actionable)
- [principle/analysis] A day's activity normally has direct, measurable implications for the next day; only rarely, when a market is extremely out of balance, is there no correlation between consecutive days.
- [rule/analysis] Whether the new day opens within or outside the previous day's range gauges two things: (1) trade risk/opportunity and (2) the day's potential range development; the governing concept is market balance.
- [rule/risk] Maximum risk and opportunity occur when the market opens outside the previous day's range (out of balance — dynamic move possible either way); an open accepted (auctioning for at least one hour) within the previous day's value area means lower risk but less opportunity.
- [checklist/analysis] Three open/previous-day relationships, each with an acceptance and a rejection case: open within value; open outside value but within range; open outside range.
- [definition/analysis] Open within value + acceptance (overlapping TPO prints signify value) → market in balance, sentiment little changed; risk and opportunity both low; day's range usually stays inside the prior range or slightly overlaps one extreme.

### p.96 (actionable)
- [rule/analysis] When a market opens and auctions within value, the developing range will rarely exceed the previous day's range length.
- [parameter/analysis] Range estimation: once one extreme looks secure (e.g., a buying tail at the low showing other timeframe buyer presence), superimpose the previous day's range from that extreme — e.g., prior range 15 ticks → count 15 ticks up from the tail bottom for the approximate high limit; explicitly not foolproof, but a consistent aid to visualization.
- [checklist/analysis] Four range-estimation guidelines: (1) determine the open's relationship to prior value/range; (2) if acceptance holds, pick the initial extreme most likely to hold and project the prior day's range from it; (3) allow roughly 10 percent either way — an estimate, not a prediction; (4) adjust as extremes are erased/confirmed and directional conviction develops.
- [rule/analysis] Repeated auction rotations back and forth through the open (arrows, not necessarily one per period) establish acceptance inside prior value → conditions unchanged → similar range development expected (not necessarily the same high/low).

### p.97 (actionable)
- [setup/entry] If the initial extreme (e.g., an A-period selling tail) becomes the day's high, estimate the range by projecting the prior day's range length down from the top of that tail (Point C); early estimates are guidelines only and must be monitored.
- [exception/analysis] If price auctions back above the initial selling tail, recompute: the new C-period upside extreme (leaving a B-period buying tail on the low) becomes the anchor for a new estimate (Point E).
- [figure/analysis] Fig. 4.7: schematic of open-within-value acceptance — prior completed range with value bar, next-day rotations at the open (B), initial projected range (C), and re-estimated range after the upside probe (E).

### p.98 (actionable)
- [figure/analysis] Fig. 4.8: December S&P 500 profiles for Sept 22-23, 1988 — open within value, early B-period drive out of value to the downside, failure at the 22nd's low, rotation back up through the open.
- [setup/analysis] Sept 23, 1988 S&P: opened within value (overnight conditions unchanged), then price drove out of value down in B period — apparent sentiment change; genuine early seller conviction should have carried price below prior value area and the prior day's low.
- [rule/analysis] Other timeframe sellers never challenged the low of the 22nd (a key day timeframe reference point); the C-period rotation back up through the open negated the confidence shown by the early selling drive.

### p.99 (actionable)
- [rule/analysis] Time spent building multiple TPO prints inside the previous day's value area = sentiment unchanged; at best overlapping value develops; with the seller having failed and the buyer unsure of what lies below the 22nd's lows, no significant movement was likely either way.
- [setup/entry] With overlapping value visualized and a B-period buying tail formed, day timeframe longs were the visible trade: rejection of the selling probe flagged a probable day low at 270.30; adding the 22nd's range (285 points) to that extreme estimated the 23rd's high near 273.15 — exact here, though exactness is uncommon; longs placed during the slowing in D, E, and F periods had good potential.
- [definition/risk] Rejection (breakout) after an open within value: a drive out of value in the first half hour (no double TPOs signaling acceptance) may be a break out of balance; if price drives fully beyond the prior day's range, risk and opportunity are both high and range is unlimited in the direction of the initiative drive.
- [principle/psychology] Rubber-ball analogy: open accepted within value = ball on flat sidewalk (repeats its bounce); cracked sidewalk = out-of-balance open — impossible to predict bounce direction or force.

### p.100 (actionable)
- [rule/analysis] Open outside value but within range, accepted: less balanced than open-within-value but still "flat pavement" (ball over a curb) — range similar to the previous day but overlapping to one side; risk slightly higher, opportunity slightly greater.
- [rule/analysis] The same range-estimation method applies; the resulting range usually extends beyond the prior day's high or low because the open sits closer to one extreme.
- [figure/analysis] Fig. 4.9: schematic of open-within-value rejection — drive out of value, range unlimited in the initiative direction.

### p.101 (actionable)
- [figure/analysis] Full-page illustration, Figure 4.10: ball bouncing on flat versus cracked/broken sidewalk — the visual analogy for market in balance (open within value) versus out of balance (open outside value/range) referenced by the preceding text. (inferred)

### p.102 (actionable)
- [rule/analysis] Openings outside value but within range signal a market slightly out of balance and usually produce value overlapping to one side; both risk and opportunity exceed the open-within-value case.
- [rule/analysis] Range estimation works the same as for opens within value; expect the day's range to extend beyond the previous day's high or low.
- [figure/analysis] Fig. 4.11: "ball off curb" schematic for an accepted open outside value but within range.

### p.103 (actionable)
- [rule/risk] Open above/below prior value but within the prior range, followed by a break beyond the prior extremes → market coming out of balance; range potential unlimited in the breakout direction.
- [figure/analysis] Fig. 4.12: schematic of open outside value/within range rejection (breakout with unlimited range).

### p.104 (actionable)
- [definition/analysis] Open outside the previous day's range and accepted → conditions changed, market out of balance; two scenarios: continue driving in the breakout direction, or begin auctioning back and forth at the new price levels.
- [figure/analysis] Fig. 4.13: schematic showing both accepted-open-outside-range outcomes (continuation drive vs rotation at new levels).

### p.105 (actionable)
- [rule/analysis] Acceptance outside the prior range holds as long as price does not return to it; continuation is the greatest imbalance — initiative other timeframe activity moves price with speed and conviction, range is unlimited, and a Trend day usually results.
- [rule/risk] This open gives the greatest potential to traders who recognize it early and position with the breakout, and the greatest risk to those trading against the initiative auction; like a ball hitting jagged concrete, there is no estimating how far it will travel.
- [setup/exit] Rejection: an open beyond the prior range that fails and is rejected back into the range sets up a dynamic move opposite the breakout (e.g., opening too far above the prior high, no follow-through, responsive sellers returning price to value); range remains unlimited because the market opened out of balance.
- [principle/analysis] Summary: open within value = balance, awaiting new information; open outside value = imbalance with greater opportunity and risk; synthesize the open's relationship with opening type and initiative/responsive activity for an objective big picture.

### p.106 (actionable)
- [figure/analysis] Fig. 4.14: schematic of open outside range rejection — range estimation for a rejected opening breakout.
- [setup/analysis] Case-study setup April 13, 1989: Retail Sales due 7:30 pre-open plus five releases the next day (Merchandise Trade, PPI, Business Inventories, Capacity Utilization, Industrial Production), and Switzerland's surprise rate hike on the IMM — high anxiety, but opening/value relationships still produced clear opportunities across six markets.

### p.107 (actionable)
- [definition/analysis] Gap: any opening clearly above or below the previous day's range; the product of initiative other timeframe activity and proof the market is out of balance.
- [setup/analysis] Crude oil gapped well above the prior high, but the other timeframe buyer could not continue the auction; a narrow initial balance (Point A) warned of a potential Double Distribution Trend day in either direction — be ready to trade range extension on either side of the initial balance.
- [setup/entry] Crude oil resolution: selling range extension = the market opened too far out of balance and responsive sellers entered to return price to value; shorts with that extension caught a move that retraced the prior day's range and closed on its lows; range potential was unlimited both ways because of the out-of-balance open.
- [setup/analysis] S&P gapped below the 12th's range (out of balance) → either a big downside move or an outside day if price trades back up through the gap and retraces the prior range; either way potential range development was very large.

### p.108 (actionable)
- [figure/analysis] Fig. 4.15: crude oil profiles April 12-13, 1989 — gap open above the prior high, narrow initial balance (Point A), selling range extension that retraced the previous day's range and closed on the lows.

### p.109 (actionable)
- [figure/analysis] Fig. 4.16: June S&P 500 profiles April 12-13, 1989 — gap open below the prior range, failed return into the range, Double Distribution Selling Trend day.

### p.110 (actionable)
- [rule/entry] S&P: once C and D periods failed to trade back into the previous day's range, imbalance was confirmed — range expectations unlimited to the downside; optimal short location was available in the E/F/G auction rotations before the swift break developed into a Double Distribution Selling Trend day.
- [principle/psychology] Four straight days of higher highs anchored many traders, who emotionally bought the break "below value"; overweighting one or two facts causes tunnel vision, while traders reading day timeframe structure saw the out-of-range open as the short signal.
- [setup/exit] Gold: opened and drove out of prior value and range (potentially big upside), but Z period auctioned back down and built double TPO prints inside the 12th's value area — value established, day's expectations limited; Z period's failure below the open confirmed the Open-Drive structure and the Y-period buying tail.
- [parameter/entry] Gold range estimate: add the 12th's range length to the Y-period low → roughly 392.60 to 397.20, give or take 10 percent; longs from the Z-period pullback could be exited near the day's highs; the 393.00 area was known support where breakout-buying anticipation was concentrated, so range awareness prevented overpaying up the range.

### p.111 (actionable)
- [figure/analysis] Fig. 4.17: June gold profiles April 12-13, 1989 — Open-Drive out of prior value/range, Z-period return into prior value limiting the day, estimated range roughly 392.60-397.20.

### p.112 (actionable)
- [setup/entry] Yen: opened and auctioned just outside the 12th's range; the Z-period selling probe into the prior range was flatly rejected (buying tail); narrow base + open out of value + rejected probe = buyers in control; with value established in the 12th's range for only one tick, expectations were unlimited upside — longs after the Z rejection or with the A-period range extension gave excellent location.
- [setup/analysis] Soybeans: opened in balance (sentiment unchanged from the 12th); D period failed above the 12th's highs and returned through the open in E period; without knowing what lies beyond the prior highs, sellers could not be expected to auction far lower.
- [parameter/analysis] Soybeans range estimate: superimpose the 12th's range from the top of the D-period selling tail → roughly 723½ to 729½; traders who shorts with the initiative G/H-period range extensions ended up near the day's lows — poor location the estimate flagged in advance.
- [parameter/analysis] Treasury bonds: opened in range and accepted within prior value in Z period; only two ticks of double TPO prints, but the 12th's range was so narrow those two ticks equaled a third of the value area; day became a low-conviction trading day.

### p.113 (actionable)
- [figure/analysis] Fig. 4.18: June Japanese yen profiles April 12-13, 1989 — open outside range, Z-period rejected probe with buying tail, narrow base, upside trend day.

### p.114 (actionable)
- [figure/analysis] Fig. 4.19: May soybeans profiles April 12-13, 1989 — open within value, D-period failure at the prior highs, estimated range roughly 723½-729½.

### p.115 (actionable)
- [rule/analysis] Bonds accepted within a (narrow) prior value area made it apparent early that the day would resemble the 12th — best to stand aside until directional conviction developed; section close: the open study (call → open → prior-day relationship) is one pane of the clearing window.
- [figure/analysis] Fig. 4.20: June Treasury bonds profiles April 12-13, 1989 — acceptance inside a narrow prior value area, low-conviction day.

### p.116 (actionable)
- [rule/analysis] Day timeframe strategy sequence: opening calls hint at directional conviction → monitor conviction of the actual open and its relationship to prior value/range → within roughly the first hour the trader should sense the confidence behind initial activity and its continuation odds → then auction rotations reveal other timeframe control.
- [definition/analysis] One-timeframe market: one participant (usually the other timeframe buyer or seller) in control — the Trend day condition; a Nontrend day is also one-timeframe, with the local in control.
- [definition/analysis] Two-timeframe market: day and other timeframe participants share control; price oscillates like a balanced tug-of-war; typical of Normal, Normal Variation, and Neutral days and demands patience, since other timeframe control takes longer to appear (if at all).
- [principle/analysis] Consistent off-floor results come from trading with the other timeframe participant's control — which requires identifying who controls price and when that control wavers or reverses; half-hour auction rotations are the monitoring tool.

### p.117 (actionable)
- [definition/analysis] Two-timeframe market detail: successive periods rotate on top of each other (B overlaps A on the low, D overlaps C on the high) without sustained movement — neither other timeframe participant dominates.
- [rule/analysis] One-timeframe (trending) market: range extension in one direction across several periods; seller control is evidenced by the buyer failing to rotate above the previous period's auction high for two or more successive periods — successively lower rotations = repeated selling range extension.

### p.118 (actionable)
- [figure/analysis] Full-page Profile graphic, Figure 4.21: two-timeframe market — half-hour periods rotating on top of one another with no sustained directional progress. (inferred)

### p.119 (actionable)
- [figure/analysis] Fig. 4.22: thin, elongated one-timeframe (Trend day) Profile used to illustrate the half-hour auction sequence.
- [rule/analysis] Evaluate other timeframe control through two lenses — structure (TPO count, tails, range extension, initiative/responsive activity from the Advanced Beginner material) and market time.

### p.120 (actionable)
- [rule/analysis] The half-hour auctions are often the first structural feature to signal a control shift; subtle auction changes are precursors of later tails and range extension, so waiting for those by-products usually costs favorable trade location.
- [definition/analysis] Tails: aggressive other timeframe entry at prices perceived away from value; the longer the tail, the greater the conviction behind it.
- [rule/exit] No tail on an extreme is also information — lack of conviction; in a rising market with no tail on the day's low, take gains earlier than usual because reversal risk is elevated.

### p.121 (actionable)
- [rule/analysis] Multiple-period range extension (successively higher/lower auctions) marks strong other timeframe control; monitor attempted direction for continuation and always read it alongside rotations and tails.
- [principle/analysis] Time is the market's regulator: little time at a price = little acceptance; fast movement through a region = strong other timeframe presence that should act as future support/resistance (a selling tail is swift rejection of prices above value — the quicker, the stronger).
- [principle/analysis] More time at a level = greater acceptance (two-sided trade); but time cuts both ways — failure to auction one direction over time can flip control, and too much time at a level eventually gets rejected; distinguishing "enough" from "too much" time is the key to anticipating control change — time gives the signal, structure gives the confirmation.

### p.122 (actionable)
- [checklist/analysis] Four general categories of timeframe transition: (1) no transition — Trend day (one timeframe) or most Normal days (two timeframe) all session; (2) one-timeframe → two-timeframe, e.g., a probe beyond a known reference point attracts no new business and the market returns to rotation; (3) two-timeframe → one-timeframe, e.g., price breaking through a reference-supported trading range into a trend; (4) one-timeframe in one direction → one-timeframe in the opposite direction (Neutral day).
- [principle/psychology] The Profile is the off-floor trader's conduit for "listening to the floor," potentially an advantage over pit traders who see only part of total activity amid the chaos.

### p.123 (actionable)
- [figure/analysis] Fig. 4.23: segmented (running) Profile of December Swiss franc October 12, 1987 — early one-timeframe buying, mid-morning transition to one-timeframe selling, late return to one-timeframe buying.
- [definition/analysis] Running Profile: the day is split into selected periods beginning with evidence of a change in control, making timeframe transition visible and monitorable.

### p.124 (actionable)
- [rule/analysis] Y–E one-timeframe buying: successively higher (or equal) auctions with buying range extension in A, B, and D periods and a conspicuous absence of the other timeframe seller.
- [rule/analysis] E period: buyers spend better than a full period near the high without extending — too much time, the first hint control may shift.
- [definition/analysis] Auction test: a deliberate rotation against the prevailing one-timeframe move (F period pushing below the .6710 E-period auction low) to learn whether the trend has gone too far; pauses within strong price/value trends are a natural part of the auction.
- [rule/analysis] Transition confirmation: double TPO prints (two periods) against a one-timeframe auction often confirm that the one-timeframe activity has ended — FG double prints at .6702, below the .6710 E low, showed buyers had relinquished control; whether the next phase is two-timeframe trade or one-timeframe selling is structurally too early to tell.

### p.125 (actionable)
- [rule/entry] The DE double TPO print at the day's high means the high was made by time, not aggressive opposite activity — a lack of seller conviction; traders hunting shorts there should be cautious.
- [rule/analysis] Sequence completed: E–H one-timeframe selling; H-period test met by a strong buying tail (staunch rejection of lower prices = aggressive other timeframe buying); HI double prints at .6704 confirm the transition back to buying; buyers then extend easily beyond the .6716 DE high set by a non-conviction seller; the speed of transitions showed near-immediate transfer of control rather than tug-of-war.
- [definition/analysis] Follow-through = how well the market does its job auctioning in a direction; absence of follow-through (bull trend that cannot auction higher) is as significant as successful follow-through.

### p.126 (actionable)
- [rule/analysis] An auction beyond a known reference point resolves one of two ways: new initiative activity fuels continuation, or the auction fails — after failure, price is often rejected in the opposite direction with speed; magnitude scales with the reference point's significance.
- [checklist/analysis] Known reference points include daily/weekly/monthly highs and lows, break or rally points from important news, and bracket tops/bottoms; the more other timeframe participants present at the tested level, the larger the potential rejection.
- [setup/entry] Bracket-bottom failure mechanics: a failed break below a months-long bracket low pulls day, swing, and other timeframe buyers in en masse — volatility and possibly a substantial trend-direction rally; if price auctions through and is accepted, those same traders sell and fuel the initiative move; the longer the timeframe of the failure, the greater the profit potential and risk.
- [setup/analysis] Soybeans: April 3, 1989 new long-term low at 708 followed by four days of overlapping value (balance); April 10 opened in balance at 710½ then quickly drove below the 708 low — the selling auction failed to generate new selling (Figures 4.24/4.25 document it).

### p.127 (actionable)
- [figure/analysis] Full-page chart, Figure 4.24: long-term auction failure in soybeans — the April 3, 1989 low at 708 and the overlapping-value balance days that followed into April 10. (inferred)

### p.128 (actionable)
- [figure/analysis] Fig. 4.25: May soybeans April 7-11, 1989 — the April 10 session: open 710½, probe below the 708 balance-area low, failure to attract new selling, and reversal higher.

### p.129 (actionable)
- [rule/analysis] After a significant auction failure two things typically happen: the short-timeframe/locals who auctioned price lower cover and reverse, and other traders, seeing no selling below a known reference, enter with confidence (mirror logic above a reference); the April 10 soybean failure produced a Double Distribution Buying Trend day — watching balance-area lows and the 708 reference secured excellent trade location.
- [rule/analysis] Failures at shorter-timeframe references are subtler and usually smaller, but the rejection can still be swift and substantial relative to normal day structure.
- [figure/analysis] Fig. 4.26: September Treasury bonds May 15-16, 1989 — a day timeframe auction failure below the prior day's low.

### p.130 (actionable)
- [setup/entry] Bonds May 16, 1989: Y period auctioned below the prior day's low (90.22) but found no sell stops or new selling; knowing there was no new selling below the short-term lows, bonds traded higher all day and closed on highs; entering as a responsive buyer against the prevailing down activity is hard — the best trades often fly in the face of the most recent market activity.
- [principle/analysis] Excess context: the market auctions lower to find buyers and higher to attract sellers, aiming for a range both sides consider fair; the market is effective, not efficient (Steidlmayer & Koy, Markets & Market Logic), so it sometimes auctions too far and creates excess.
- [definition/analysis] Baker analogy: at 60¢ only 800 of 1,000 loaves sell, so price returns to 55¢ — the excess is the 5¢ between the 60-cent extreme and 55-cent value; the market must auction beyond value to discover where both sides perceive fair price.

### p.131 (actionable)
- [definition/analysis] Excess forms whenever price trends significantly away from value and the other timeframe aggressively enters to return price to perceived value; evidence shows up in market structure.
- [definition/analysis] Excess is identifiable only in hindsight by definition, but Profile structure speeds recognition; tails are simply day timeframe auction excess.
- [figure/analysis] Fig. 4.27: Japanese yen March 8, 1988 — day timeframe excess on both extremes: A-period downside auction met by a strong buying tail, E-period buying probe rejected into a selling tail.

### p.132 (actionable)
- [definition/analysis] Other excess varieties: the single prints separating the two distributions of a Double Distribution Trend day, and gaps ("an invisible tail") — all prices quickly rejected as away from value by the other timeframe.
- [rule/analysis] Excess levels should provide support/resistance later if conditions have not changed markedly — the same participant should react at the same prices; this reliability is why a tail can anchor range estimation.
- [definition/analysis] The Rotation Factor: a finite, objective gauge of day timeframe attempted direction built from the market's half-hour auction rotations, measured step by step (calculation follows, Figure 4.28).

### p.133 (actionable)
- [parameter/analysis] Rotation Factor scoring: current period high above the prior period's high = +1, below = −1; current low above the prior low = +1, below = −1; equal highs or lows = 0; sum every period for a day sentiment number.
- [rule/analysis] The RF answers only the first Big Question (which way the market is trying to go); concluding anything requires also judging how well the market auctions that way.
- [figure/analysis] Fig. 4.28: reference diagram showing how each period's high and low rotations receive +1/−1/0 values.

### p.134 (actionable)
- [figure/analysis] Fig. 4.29: Rotation Factor applied to a Treasury bond day — +3 summed across period highs and +3 across lows = net +6, consistent buyer attempts throughout.

### p.135 (actionable)
- [definition/analysis] POC: the longest line closest to the center of the range — the price that attracted the most time, i.e., the fairest price at which business was conducted; price advertises opportunities, time regulates all opportunities.
- [rule/analysis] Monitoring the fairest price is the best way to visualize which timeframe controls the market: little other/long timeframe influence keeps it near the range center; growing other timeframe aggression makes it migrate higher or lower.
- [rule/analysis] A rotational-looking Profile can conceal a one-timeframe takeover; control change often begins when price auctions near/beyond the day's extremes, fails to follow through, then auctions aggressively the other way — start a new (running) Profile by splitting the current period away from earlier ones to monitor the migration.
- [principle/analysis] The core skill is visualizing potential migration of the fairest price (chess champion analogy): a good day trader pictures how alternative auction paths will move the POC before they happen.

### p.136 (actionable)
- [rule/analysis] 9:30 a.m.: the POC is actually between 99-00 and 98-31 — equal-length longest lines with the range center between them; range extension to either side will change the POC.
- [figure/analysis] Fig. 4.30: bonds Profile at 9:30 a.m. with twin equal-length longest lines at 99-00 and 98-31 straddling the range center.

### p.137 (actionable)
- [parameter/analysis] After range extension occurs, take the day's total range and divide by 2 to locate the center of the range when judging the POC.
- [rule/analysis] If the market has spent too much time at a single level, range extension alone will not move the fairest price; a combination of time and range extension can.
- [figure/analysis] Fig. 4.31: bonds Profile at 10:00 a.m. (through D period).

### p.138 (actionable)
- [rule/analysis] End of D period: a single tick of buying range extension moves the POC to 99-00; a continual rise in the fairest price indicates consistent other timeframe buying.
- [rule/analysis] Context caution: identical developing structure means less inside the previous day's range than when the market is out of balance relative to the previous day's structure.
- [figure/analysis] Fig. 4.32: bonds Profile at 10:30 a.m. (E period).

### p.139 (actionable)
- [rule/analysis] 10:30 a.m.: POC moves higher within E period — inventory can be built or liquidated almost instantly, so control can shift within a single period.
- [rule/analysis] After E period, visualize branches: if F trades at the POC (99-03) and auctions lower, the fairest price declines; if F trades higher followed by G and H, the fairest price rises — longer timeframes pressing the market up.
- [principle/analysis] Noon: F/G/H auctions raise the POC; price keeps pressing higher but time restricts the advance — the POC grows more prominent than surrounding prices, whereas a healthier market would show a more elongated Profile (the Profile gives the market a readable two-dimensional structure).
- [rule/analysis] 2:00 p.m.: fairest price unchanged since noon; buying above the fairest price = buying price above value at above-average risk — trade by thinking in odds.

### p.140 (actionable)
- [definition/analysis] Selling relative to (below) the fairest price level = "selling short-in-the-hole," selling price below value.
- [rule/analysis] The Close: the close is the final indication of day timeframe sentiment, but far too much emphasis is usually placed on it; it does strongly influence overnight traders who continue in its direction (overnight inventory deferred to the "Expert" chapter).
- [figure/analysis] Fig. 4.33: bonds Profile at noon — F/G/H auctions lifting the fairest price.

### p.141 (actionable)
- [figure/analysis] Fig. 4.34: bonds Profile at 2:00 p.m. — fairest price unmoved from noon; late buying above it was above-average-risk buying of price above value.

### p.142 (actionable)
- [principle/psychology] Kasparov beating 57 of 59 schoolchildren simultaneously illustrates pattern recognition: experts speed-read known configurations and decide from experience — the same faculty traders build watching the Profile.
- [rule/analysis] Examples: an Open-Drive outside the previous day's range lets the trader immediately visualize a Trend day with sustained movement; an Open-Auction in value usually implies a balanced, trading-type day — either way the potential extremes of the day's range can be estimated early.
- [principle/analysis] Visualization chain: opening call/open activity → developing auction rotations → emerging day type → trade facilitation and attempted direction; three patterns get special treatment next: short covering rallies, long liquidation breaks, and ledges.

### p.143 (actionable)
- [definition/analysis] Short covering: nearly all rallies begin with "old business" covering shorts; absent new buying, the rally is due solely to covering — typical after a day or days of strong selling when participants get "too short."
- [checklist/analysis] Three causes of forced covering: (1) locals sell so much their inventories become too short; (2) profit-taking after an extended decline; (3) other timeframe shorts forced to exit; like a kettle whistling off steam, it is a short-term pressure release.
- [rule/entry] If the rally is pure covering (no new buying), the market usually resumes its prior course once the imbalance is neutralized; misreading it causes premature exits or wrong-way flips — properly read, short covering creates a market-generated opportunity to sell.
- [definition/analysis] P shape: a covering rally not accompanied by new buying resembles the letter P (half-completed Profile); once covering fades, price recedes and fills in the lower half; first alert = the swift, excited rally that stalls almost immediately.

### p.144 (actionable)
- [exception/analysis] Not every rally-and-stall is short covering: a bracket top can slow a strong rally, and once price breaks through the bracket the rally resumes with renewed force (Figure 4.36 scenario).
- [figure/analysis] Fig. 4.35: short covering in three markets — gold (Feb 24, 1988), Treasury bonds (Feb 19, 1988), Japanese yen (Feb 18, 1988): P-shaped half-completed Profiles.

### p.145 (actionable)
- [figure/analysis] Fig. 4.36: exception to short covering — Japanese yen March 7, 1988: rally stalls at resistance, then resumes with force through the bracket.

### p.146 (actionable)
- [rule/analysis] Diagnostic of true short covering: each successive half-hour auction does a worse job facilitating trade with the buyer — nearly every successive higher auction tops below the previous auction high; the buyer gradually loses ground rather than holding it.
- [figure/analysis] Fig. 4.37: March S&P 500 January 20, 1988 — half-completed P through E period, seller re-entry from F period closing the structure in on itself, including a switch to one-timeframe selling after the C-period high.

### p.147 (actionable)
- [definition/analysis] Long-liquidation break: the mirror of short covering — locals too long or other timeframers exiting longs after an extended uptrend sell quickly; caused by liquidating old longs, not placing new shorts; it lasts only as long as there are longs to cover unless new selling enters with follow-through; the pattern often shapes a "b" (inverse of the P).
- [rule/analysis] S&P example: Open-Drive sharply lower through C period, then no seller continuation and a transition to one-timeframe buying through H; the I-period retest near the C-period lows failing to attract new selling reaffirmed buyer strength, and buyers completed the Profile.
- [principle/analysis] The lesson of the liquidation day: minute-to-minute fixation breeds tunnel vision; visualization builds the objectivity needed for a holistic market view.

### p.148 (actionable)
- [rule/analysis] A Profile taking P or b shape does NOT by itself prove short covering or long liquidation — all facts sit within surrounding circumstances; evaluate conditions plus the pattern's requisite characteristics.
- [checklist/analysis] Four considerations before calling short covering/long liquidation: (1) recent market direction versus the formation; (2) the open — near the low for short covering, near the high for long liquidation; (3) subsequent non-continuation after the drive away from the open; (4) gradually retracing auctions as the temporary pressure releases.
- [figure/analysis] Fig. 4.38: day timeframe long liquidation in the March S&P 500 February 2, 1988 — b-shaped Profile.

### p.149 (actionable)
- [definition/analysis] Ledge: an awkward formation looking like one half of a normal distribution (as if the Profile were chopped in two); it forms when a market repeatedly attracts the responsive participant while trying to auction in a direction, stalling again and again at one level.
- [rule/analysis] The half-completed structure creates unease: the market is "expected" to spill over the ledge and fill in the Profile, but if the ledge holds, the market may move significantly the other way — the trade key is monitoring activity right at the ledge.
- [rule/analysis] Ledges commonly follow short covering or long liquidation (short-term-conviction move, then stall without follow-through); two outcomes: the failure of continuation emboldens sellers to auction below the ledge, or the ledge supports and buyers resume the trend.
- [rule/analysis] Ledge dynamics parallel long-term breakouts from balance: multiple days of overlapping value = balance; breakout = departure from balance, trade in the breakout direction; likewise a ledge is day timeframe balance, and a ledge breakout is a departure from balance.

### p.150 (actionable)
- [setup/entry] Trading rule: if price auctions more than a few ticks off the ledge, place trades in the breakout direction (unless extraneous conditions such as news intervene); example — gold dropped off the 4476 ledge in H period → shorts at 4472.
- [principle/analysis] The point of pattern recognition is not labeling structures but understanding current activity and learning to visualize future development; every opening type and day type generates its own identifiable pattern.
- [figure/analysis] Fig. 4.39: ledge pattern in June gold May 3, 1988 — repeated stalls at the 4476 ledge, then the H-period breakdown (shorts at 4472).

### p.151 (actionable)
- [definition/analysis] High-volume areas develop when the market spends a large amount of time trading within a narrow price band with both sides active — a short-term balance region the market perceives as fair.
- [rule/analysis] In the shorter timeframes, high-volume areas are the market's most recent perception of value and tend to attract price; when the market later returns, price should slow there.
- [rule/analysis] Caution: market memory is short-term — the longer price stays away, the less the old high volume matters; still, for day and swing traders a prior high-volume region should slow price long enough to enter or exit a trade.

### p.152 (actionable)
- [setup/entry] Application: swing auction up, market probes down into prior high volume → the slowing gives time to enter a responsive long and watch for the buyer's re-emergence; symmetrically, an existing long can be liquidated as price slows moving up into a high-volume area.
- [checklist/analysis] Three sources of high-volume price data: (1) the Liquidity Data Bank (LDB) — its %Vol column gives the percentage of total volume at each traded price; (2) the Market Profile graphic — the high TPO prices around the POC (the thick middle of the Profile parallels LDB high-volume prices); (3) tick volume from quote services.
- [parameter/analysis] LDB example (Figure 4.40, bonds on the 25th): the four prices 89-05 through 89-08 carried the heaviest volume — 9.7 percent of the day's trade at 89-08, 10.4 percent at 89-07, etc.; the four together = 40.3 percent of the day's trade, a zone where the next session's rotations should slow.
- [definition/analysis] Tick volume counts trades, not contracts — one tick may represent 2 or 2,000 contracts.

### p.153 (actionable)
- [figure/analysis] Full-page data display, Figure 4.40: Liquidity Data Bank printout with per-price volume and the %Vol column, highlighting the 89-05 to 89-08 high-volume band (about 40.3 percent of the day's trade) in December Treasury bonds. (inferred)

### p.154 (actionable)
- [exception/analysis] Tick-volume caveat: on low-volume days (holidays) tick volume can read high from heavy local activity while true volume is low; still, high tick-volume prices generally coincide with high TPO prices — just stay aware of the market's underlying liquidity.
- [setup/analysis] Example 1 (up auction; probe down into high volume): late October bonds inside a long-term buying auction; October 25 booked high-volume prices at 89-05 to 89-08; October 26 opened higher, responsive sellers auctioned lower in A/B periods, price slowed near the prior day's volume concentrations, and buyers returned price above the 25th's value area.
- [rule/entry] High-volume keys: (1) do not try to be perfect — execute the trade first; (2) place confidence in volume's slowing properties; never expect price to stop precisely at the high-volume levels — it is not a rigid floor or ceiling, and support/resistance may appear before or beyond the region.
- [rule/exit] If price is subsequently accepted below the high-volume area, perceptions of value have changed — exit longs immediately; October 26 itself showed upside continuation through higher value placement, and the C-period test slowed and found support at the high-volume levels.

### p.155 (actionable)
- [figure/analysis] Full-page graphic, Figure 4.41: tick-volume display showing relative tick volume by traded price for the session, used as an estimate of the high-volume prices. (inferred)

### p.156 (actionable)
- [rule/entry] Example 1 execution: day traders watched the downward testing to 89-10, placed longs against that level, and relied on volume's slowing properties if price probed lower.
- [setup/analysis] Example 2 (down auction; probe up into high volume): September 14 bonds = Normal Variation selling day with a strong responsive selling tail and late K-period selling range extension, closing in the lower half of the range; the unusually large tail flagged potential buying excess on the high; the 14th's high-volume prices ran roughly 88-20 to 88-25, carrying 53.7 percent of the day's volume.
- [figure/analysis] Fig. 4.42: December Treasury bonds October 25-26, 1988 — Profiles with the 89-05 to 89-08 high-volume area slowing the downside probe.

### p.157 (actionable)
- [rule/analysis] September 15 opened and auctioned within the 14th's high-volume concentrations; the A/B/C rotations inside that region demonstrated the time high volume offers — time to enter or exit a trade.
- [checklist/entry] Two ways to use that time, per confidence in the fresh down auction: (1) stand aside until the market breaks the morning balance (which came in H period) and short the breakout; (2) with stronger conviction in the seller, use the early time to enter shorts at good location — the C-period buying probe beyond the initial balance rejected just above the high-volume area (a form of auction failure).
- [rule/exit] Invalidation level: had price auctioned above 88-26 into the low-volume prices, conditions would have been signaled as changed; September 15 instead developed Double Distribution Selling Trend structure with overlapping-to-lower value.
- [figure/analysis] Fig. 4.43: December Treasury bonds September 14-15, 1988 — Profiles with %Vol figures showing rotations inside the 88-20 to 88-25 high-volume region.

### p.158 (actionable)
- [setup/entry] Option 2 detail: shorts entered early with the C-period rejection; alternatively the cautious path waits for the H-period balance breakout — both routes stemmed from reading rotations inside the prior day's volume.
- [definition/analysis] Low-volume areas: low volume typically represents other timeframe directional conviction, so it clusters in unbalanced, trending markets; caused by the same forces as excess and showing the same characteristics — gaps, single TPO prints, and tails (short and long term).
- [rule/entry] Strategy: use the area of price rejection as support/resistance — e.g., shorts just below the single-print separator of a Double Distribution Selling Trend day offer good location; if price auctions back up through the single prints, sentiment has changed and shorts should be exited; acceptance through prior low volume means the original conviction is gone — exit opposing trades.
- [principle/analysis] Balloon analogy: the balloon surface resists the pencil tip, but once pierced nothing stops the motion — a probe through the extreme of a low-volume region tends to run swiftly through the remainder; the area "gives" before it breaks.

### p.159 (actionable)
- [rule/analysis] Price must often trade substantially through a low-volume area before it stops providing support or resistance.
- [rule/analysis] Identification hierarchy mirrors the high-volume case: LDB %Vol column most significant, then structure (tails, single TPO prints), then tick volume; the September 15 LDB serves as the worked example (Figure 4.44).
- [figure/analysis] Fig. 4.44: December Treasury bonds September 15, 1988 — LDB display exposing the day's low-volume price bands.

### p.160 (actionable)
- [parameter/analysis] September 15 low-volume zones: 88-25 to 88-26 (rejection of the 88-26 high) and 88-12 to 88-16 (center-of-range swift continuation); those five prices total only 12.6 percent of the day's trade — future rotations there should be rejected, not slowed.
- [rule/analysis] Low-volume rejection takes one of two forms: a dramatic reversal if the area holds (rendered as a tail), or swift continuation back through it (rendered as single TPO prints).
- [setup/entry] Example 1 (low volume as resistance): September 14 carried short-term buying excess at 89-09 (circled in Figure 4.45), and September 15's late-forming Double Distribution Selling Trend day confirmed it; two selling scenarios for the 16th — (a) unchanged/lower open: good location just below the 88-12 to 88-16 region, ideally shorting near the 16th's highs after a rejected test; (b) if the market is extremely weak (Open-Drive open) there is no ideal location — position shorts early and monitor for continuation, with the low-volume area acting as excess that validates the down auction.
- [figure/analysis] Chart accompanying the low-volume example on this page: December Treasury bond excess/low-volume references around the September 14-16 down auction (circled buying excess at 89-09). (inferred)

### p.161 (actionable)
- [rule/entry] September 16 execution: the gap open below the 15th's lows proved too low — responsive buyers stepped in; the buying attempts were ultimately rejected at 88-12, the bottom of the low-volume separator; the failure to auction back into the low-volume region gave an excellent short opportunity.
- [figure/analysis] Fig. 4.45: December Treasury bond excess — reference chart with the short-term buying excess at 89-09 circled.

### p.162 (actionable)
- [rule/analysis] Outcome: day timeframe resistance formed just below the low-volume area and the prior day's single print; as with high volume, do not chase perfect location at the region itself.
- [checklist/entry] Keys to trading low-volume areas (part 1): (1) keep accurate notes of where they are; (2) know the direction in which you expect rejection and monitor for signs of it.
- [figure/analysis] Fig. 4.46: December Treasury bonds September 15-16, 1988 — Profiles with price/volume figures showing the 88-12 to 88-16 low-volume separator and the 16th's rejection.

### p.163 (actionable)
- [checklist/entry] Keys (part 2): (3) place orders ahead of time at good-location price levels to ensure execution; (4) abandon low-volume strategies if price builds acceptance beyond the region — the pencil has pierced the balloon.
- [rule/analysis] Despite obvious structural buying preference through September 16, values settled lower and buyers could not auction beyond the 15th's low-volume area — other timeframe control remained with the seller.
- [setup/analysis] Example 2 (high and low volume used together), September 19: opened 88-09 and met early rejection just below the 88-11/88-12 low-volume prices that formed the 16th's highs.
- [figure/analysis] Fig. 4.47: December Treasury bonds September 16-19, 1988 — Profiles showing the low-volume highs and the September 19 rejection below them.

### p.164 (actionable)
- [rule/entry] September 19 continuation: sellers auctioned easily through 88-03 despite its low 0.8 percent volume share — acceptance through it confirmed the area no longer supported the prior afternoon's buying and increased short confidence; the day also printed an initiative selling tail directly below the 16th's low-volume region, while the 16th's high-volume levels (around 88-06/88-07) slowed price enough to place shorts with the initiative selling.
- [checklist/analysis] High/low-volume summary: (1) both can appear on one day when a transition occurs (two-timeframe ↔ one-timeframe); (2) low volume = rejection, but acceptance beyond it with value building voids the reference; (3) both act as support/resistance, in vastly different ways; (4) place/exit trades within high-volume areas (slowing effect) but in front of low-volume areas, since the original other timeframe driver should reject auctions there.
- [principle/analysis] These are not mechanical trades — they are reference points for detecting market change, managing risk, and locating favorable trades.

### p.165 (actionable)
- [principle/psychology] Day timeframe mirage: a market opening far above the prior range and auctioning down all day looks seller-controlled, but if value still builds higher, the buyer controls the longer term; wanting a condition and seeing some of its traits breeds mirages (desert-wanderer metaphor).
- [principle/analysis] Section II framing: the day timeframe trader acts purely on evolving session information (Singletary on the field); the long-term trader must also do the "coach's" work on structural factors — Section II supplies the long-term view that keeps day timeframe mirages from misleading.

### p.166 (actionable)
- [principle/analysis] Trend strength and duration depend on the aging of original participants and the talent/conviction of new business — long-term trading demands analyzing every factor affecting the market's long-term performance; a winning record requires synthesis of day and long-term evaluation.
- [definition/analysis] Long-term analysis loops back to the two Big Questions — which way is the market trying to go, and is it doing a good job getting there; a simple Long-Term Activity Record is promised to help assemble the Big Picture.

### p.167 (actionable)
- [checklist/analysis] Four long-term attempted-direction indicators: auction rotations, range extension, long-term excess, and buying/selling composite days — all measure attempted direction only; full understanding also requires long-term directional performance.
- [rule/analysis] Rotation Factor over time: record and compare daily RF values to gauge the strength of, and changes in, long-term directional conviction, since a long-term auction is a chain of day auctions.
- [rule/analysis] Range extension: marks the other timeframe participant's arrival beyond the initial balance; persistent multi-day range extension reveals a long-term tendency — e.g., five consecutive Swiss franc days of initiative buying range extension (Figure 4.48) flagged strong other timeframe buyers fueling the bull trend.

### p.168 (actionable)
- [figure/analysis] Fig. 4.48 (part 1): Swiss franc Profiles October 22-28, 1987 — consecutive days of initiative buying range extension.

### p.169 (actionable)
- [figure/analysis] Fig. 4.48 (continued): remaining Swiss franc Profiles for the October 22-28, 1987 range-extension sequence.

### p.170 (actionable)
- [definition/analysis] Short-term excess recap: aggressive other timeframe entry as price moves away from value, printing a day timeframe tail — gold May 2, 1989: a six-tick buying tail in I period after a selling range-extension probe below value.
- [rule/analysis] Day timeframe excess often serves as the pivot point marking a long-term directional move; the strong gold buying tail supported the market through subsequent sessions.
- [figure/analysis] Fig. 4.49: June gold May 2, 1989 — the six-tick day timeframe buying tail at the low that marked long-term excess.

### p.171 (actionable)
- [definition/analysis] Long-term excess: same forces as day excess — prices deemed below long-term value draw aggressive other timeframe buying that quickly auctions price higher; three forms: island day, long-term tail, gap.
- [figure/analysis] Fig. 4.50: Japanese yen daily bar chart (winter-spring 1989) labeling excess points A through G for the discussion that follows.

### p.172 (actionable)
- [definition/analysis] Island day: initiative activity gaps price above/below the prior day's range, the session trades entirely at those new levels trying to validate price, and the next day returns to prior value, stranding an island of trade; yen January 3, 1989 (point A): opened 84 ticks above the December 30 high, auctioned higher, hit aggressive responsive sellers, closed on its lows, and was confirmed by a gap of some 50 ticks lower the next day; the most extreme excess form, often providing lasting resistance (another island April 4, point G).
- [definition/analysis] Long-term tail: on the daily bar chart it resembles a day timeframe tail at the end of a long-term trend (yen January 19, point B): open substantially below the 18th's lows, responsive buyer enters aggressively, close on the highs; the half-hour auction rotations mirror the daily rotations — the auction process is fractal across timeframes.

### p.173 (actionable)
- [figure/analysis] Fig. 4.51: close-up daily bars of the yen long-term tail — the daily auction anatomy matching the day timeframe tail.

### p.174 (actionable)
- [rule/analysis] Like a day tail needing the next period, a long-term tail is confirmed only by the following day; early clues: days that make new lows AND close near their extremes (January 13 and 18, points C and D = continuing seller presence) versus the 19th's gap-lower-open/close-on-highs rejection — overextension, at least temporarily.
- [figure/analysis] Fig. 4.52: segmented Profile of the gold May 2, 1989 excess tail, for comparison against the daily-bar version.

### p.175 (actionable)
- [rule/analysis] January 24 (point E): another long-term tail — the seller re-entered after a substantially higher open and closed the yen on its lows; so quick a reversal after the 19th's rejection reasserted the downtrend.
- [definition/analysis] Gap (third excess type): initiative other timeframe participants re-price value between close and open; rejection happens overnight — the gap is an "invisible tail," a stronger but less obvious excess than tails; island days are always confirmed by gaps (yen February 9, point F: gap above the 8th's highs igniting a buying auction out of the January 30-February 8 balance).
- [rule/exit] Excess summary: use excess levels as long-term support/resistance for trade location; if the market returns and trades through the point of excess, the opposite activity is high-confidence and should display continuation.
- [definition/analysis] Buying/selling composite days: divide the day's range into four equal parts; an open in the top or bottom fourth makes a composite day — bottom fourth = composite buying day (market spent most of the day above the open → trying to go higher), top fourth = composite selling day; an open in the center half signals low directional conviction.

### p.176 (actionable)
- [rule/analysis] Composite logic: majority of trade above the open = trying higher; below the open = trying lower; but composite analysis never answers "how good a job" — it must be paired with value-area relationships and trade facilitation (beware the gap-up, auction-down, higher-value illusion).
- [figure/analysis] Fig. 4.53: composite day schematic — range split into quarters showing composite buying (open in bottom fourth) versus composite selling (open in top fourth).

### p.177 (actionable)
- [rule/analysis] Directional measures can stack (composite buying structure + positive RF + initiative buying tails/range extension + higher value = unanimous up attempt) or conflict — conflicting measures cancel out and indicate a market less confident in its course.
- [definition/analysis] Directional performance = "is the market doing a good job getting there?" (grocer-expansion analogy: a bigger store without added volume fails); three comparative factors: volume, value-area placement, and value-area width.

### p.178 (actionable)
- [principle/analysis] Volume is the best measure both of directional performance and of trade facilitation — the greater the transaction volume, the better trade is being facilitated; a price movement that fails to generate healthy volume will not continue long.
- [rule/analysis] Judge volume change against a running record you maintain (think market share rather than absolute contracts, except when trade falls below liquid-market levels); the relevant average depends on your trading timeframe.
- [principle/analysis] Movie-theater analogy: higher admission cuts ticket sales — decreased volume indicates rejection of higher prices; on an up-attempt day, lower volume means the market is not accepting the buying attempts.

### p.179 (actionable)
- [rule/analysis] Value-area placement grades performance between sessions: clearly higher/lower value = obvious direction; overlap to one side = lesser change; inside day (value entirely within prior value) = balance, no facilitation; outside day (overlaps prior value on both extremes) = greater facilitation — like a Neutral day, a mid-range close means balance while an extreme close crowns a victor (close on the highs favors the buyer).
- [rule/analysis] Value placement can contradict day timeframe attempted direction: September 12 bonds auctioned down all day (negative RF, selling composite structure, continued selling range extension) yet maintained higher value — day structure said seller, value placement said the buyer still controlled the long timeframe.

### p.180 (actionable)
- [rule/analysis] Combined evaluation, layer by layer: attempted direction up + average-or-better volume + higher value = trade successfully facilitated at higher prices; up + lower volume = higher prices cutting off activity; up attempts that also produce lower value = the other timeframe seller still controls despite day buyer dominance, and the market must move lower to resume balanced trade.
- [figure/analysis] Fig. 4.54: value-area relationship schematic — higher, lower, overlapping, inside, and outside value-area placements.

### p.181 (actionable)
- [parameter/analysis] Table 4.1 enumerates 30 directional-performance relationships (attempted direction × volume versus prior day × value-area placement versus prior day), and Figures 4.57-4.61 add inset bar charts of the following activity; the worked examples compare volume to the previous day, not a predefined average.
- [figure/analysis] Fig. 4.55: December Treasury bonds September 9 and 12, 1988 — the down-auctioning day that still built higher value (performance contradiction).

### p.182 (actionable)
- [setup/analysis] Strong-buyer example: bonds gap open above the prior range and drive sharply higher — initiative buying tail, initiative buying range extension, positive RF, buying composite structure; substantially higher volume plus higher value confirmed strong buyer directional performance.
- [exception/analysis] Gold July 29: buying auctions built higher value but volume declined — poor directional performance and weakening underlying conditions; the inset bar chart shows the subsequent return to seller control.
- [setup/analysis] Bonds April 15 (lower open, up attempts all day): traders relying on attempted direction alone might have bought, but the upward attempts discouraged trade and failed to return value to prior-day levels — buyer performance very poor, long-term control with the other timeframe seller.

### p.183 (actionable)
- [table/analysis] Table 4.1 "Directional Performance Relationships," Up-attempt rows 1-15 (volume vs prior day / value vs prior day → label): higher volume+higher value = very strong; lower volume+higher value = slowing; unchanged volume+higher value = strong, continuing; higher volume+OL/higher value = moderately strong; lower volume+OL/higher = slowing, balancing; unchanged volume+OL/higher = moderately strong, balancing; higher volume+unchanged value = balancing; lower volume+unchanged = balancing, weakening; unchanged volume+unchanged = balancing; higher volume+lower value = unclear; lower volume+lower value = weak; unchanged volume+lower = weak, balancing; higher volume+OL/lower = weakening; lower volume+OL/lower = moderately weak; unchanged volume+OL/lower = weakening, balancing (OL = overlapping).
- [table/analysis] Table 4.1, Down-attempt rows 16-30, labels as printed: higher volume+lower value = "very weak"; lower volume+lower value = slowing; unchanged volume+lower value = "weak, continuing"; higher volume+OL/lower = "moderately weak"; lower volume+OL/lower = slowing, balancing; unchanged volume+OL/lower = "moderately weak, balancing"; higher volume+unchanged = balancing; lower volume+unchanged = balancing, strengthening; unchanged volume+unchanged = balancing; higher volume+higher value = unclear; lower volume+higher value = strong; unchanged volume+higher = strong, balancing; higher volume+OL/higher = strengthening; lower volume+OL/higher = moderately strong; unchanged volume+OL/higher = strengthening, balancing.
- [exception/analysis] Table 4.1 OCR caveat: rows 16, 18, 19, 21 print "weak"-side labels although the book's own examples treat down attempts with lower value/higher volume as strong seller performance (September 20 gold) and the rest of the table mirrors the Up side — those four cells are likely OCR garbles; the table's internal figure cross-references (4.66/4.68/4.69/4.70/4.72) also conflict with the text's "Figures 4.57 to 4.61."

### p.184 (actionable)
- [rule/analysis] April 15 bonds wrap-up: buyer's directional performance very poor → long-term control with the other timeframe seller.
- [setup/analysis] Gold September 20: opened and tested above the prior day's highs; no continuation developed and other timeframe sellers auctioned price lower all day — attempted direction down with lower value and higher volume = performance clearly favored the seller.
- [figure/analysis] Fig. 4.57: December Treasury bonds September 1-2, 1988 — the strong buyer performance day with an inset bar chart of follow-through.

### p.185 (actionable)
- [figure/analysis] Fig. 4.58: August gold July 28-29, 1988 — up attempts building higher value on declining volume; inset shows the return to seller control.
- [rule/analysis] Open-Drive selling day example: attempted direction obviously down, but selling achieved only overlapping-to-lower value on basically unchanged volume — directional performance poor despite the convincing open.

### p.186 (actionable)
- [rule/analysis] That combination (down attempt, overlapping-to-lower value, unchanged volume) indicates a market continuing but slowing into balance, or in gradual transition — watch subsequent sessions for the next directional conviction.
- [figure/analysis] Fig. 4.59: June Treasury bonds April 14-15, 1988 — the Open-Drive selling day with overlapping-to-lower value, inset bar chart of aftermath.


# chunk_3 pages 187-279

## Coverage
- actionable: 93 pages (p.187-279 — every page carries trading content; this stretch is the figure-heavy back half of the "Competent" chapter: value-area width/volume, long-term activity record, long-term auction rotations (brackets vs trends), the detailed Treasury-bond developing-market dissection, long-term short covering, corrective action, Long-Term Profiles, and the six Special Situations)
- skipped: 0 pages (none — no blank, front-matter, divider, or index pages in this range; caption-only and image-only pages are classified as figure pages)

## Distilled notes

### p.187 (actionable)
- [figure/analysis] (inferred) Figure 4.60 "Directional Performance," December Gold, September 19-20, 1988 — two-day Market Profile pair illustrating directional-performance measurement in gold.

### p.188 (actionable)
- [figure/analysis] (inferred) Figure 4.61 "Directional Performance," September S&P 500, August 3-4, 1988 — two-day profile pair used as an S&P directional-performance example.

### p.189 (actionable)
- [rule/analysis] Value-area width is a practical intraday proxy for volume (exact volume is unavailable until after the session): low-volume days produce narrow value areas and short ranges; high-volume days widen them.
- [parameter/analysis] Treasury bonds, April 17, 1989: value area only 2 ticks wide with scarce volume of ~120,000 contracts — facilitation dried up because traders balanced positions ahead of the next day's Producer Price Index release.
- [figure/analysis] (inferred) Figure 4.62 — Treasury bond profile for April 17, 1989 showing the 2-tick narrow value area.

### p.190 (actionable)
- [parameter/analysis] April 27, 1989 T-bonds (counter-example): value area 16 ticks wide, volume just short of 600,000 contracts.
- [table/analysis] Table 4.2 (T-bonds, six-month period) — average volume by value-area width: 1-5 ticks = 127,000; 6-10 = 188,000; 11-15 = 284,000; 16-20 = 310,000; 21-25 = 313,000; 26-30 = 417,000; 31-35 = 417,000 (flagged "small sample size" at the top width).
- [figure/analysis] (inferred) Figure 4.63 — Treasury bond profile for April 27, 1989 showing the 16-tick wide value area.

### p.191 (actionable)
- [principle/analysis] Wider value area = more prices facilitating trade = more participation: as price auctions farther from value, additional timeframes perceive price away from value and enter, raising facilitation and volume.
- [parameter/analysis] Limited study (T-bonds, December 14, 1988-June 22, 1989, Figure 4.64): VA width 1-5 ticks averaged ~127,000 contracts; 11-15 ticks ~284,000; 21-25 ticks ~313,000 — volume rises markedly with wider value areas.
- [principle/analysis] Summary caution: never judge direction/performance from a single method — synthesize all directional and performance elements into a holistic read; tunnel vision gives an incomplete market picture.
- [checklist/analysis] A blank Long-Term Activity Record (LTAR, Figure 4.65) is offered to organize answers to the section's two Big Questions (attempted direction; directional performance); traders are urged to build their own version.

### p.192 (actionable)
- [rule/analysis] Customize the LTAR to your own needs and trading timeframe rather than copying the book's form.
- [figure/analysis] (inferred) Figure 4.64 caption — chart of value-area width vs volume for T-bonds, December 14, 1988-June 22, 1989 (CISCO/Commodity Quote Graphics data).

### p.193 (actionable)
- [figure/analysis] (inferred) Figure 4.65 — the blank Long-Term Activity Record template (pull-out form with fields for attempted direction and directional performance).

### p.194 (actionable)
- [figure/analysis] (inferred) Figure 4.66 — July Soybeans Market Profile, May 16, 1989 (first day of the LTAR worked example, May 16-22, 1989).

### p.195 (actionable)
- [figure/analysis] (inferred) Figure 4.67 — completed Long-Term Activity Record for July Soybeans, May 16, 1989.

### p.196 (actionable)
- [figure/analysis] (inferred) Figure 4.68 — July Soybeans profiles, May 16-17, 1989 (two-day progression).

### p.197 (actionable)
- [figure/analysis] (inferred) Figure 4.69 — completed LTAR for July Soybeans, May 17, 1989.

### p.198 (actionable)
- [figure/analysis] (inferred) Figure 4.70 — July Soybeans profiles, May 16-18, 1989 (three-day progression).

### p.199 (actionable)
- [figure/analysis] (inferred) Figure 4.71 — completed LTAR for July Soybeans, May 18, 1989.

### p.200 (actionable)
- [figure/analysis] (inferred) Figure 4.72 — July Soybeans profiles, May 16-19, 1989 (four-day progression).

### p.201 (actionable)
- [figure/analysis] (inferred) Figure 4.73 — completed LTAR for July Soybeans, May 19, 1989.

### p.202 (actionable)
- [figure/analysis] (inferred) Figure 4.74 — July Soybeans profiles, May 16-20, 1989 (five-day progression closing the LTAR example).

### p.203 (actionable)
- [definition/analysis] Long-term auction rotations are the extended "footprints" of the OTF tug-of-war: a bracket is a long-term two-timeframe market; a trend is a long-term one-timeframe market.
- [parameter/analysis] Markets spend approximately 70 percent of their time bracketing; in a bracket both OTF parties are responsive — the seller reacts at the bracket top, the buyer at the lower extreme — producing volatile back-and-forth auctions without long-term conviction.
- [rule/analysis] Like the day trader must know timeframe control, the long-term trader must objectively assess whether the market is trending or bracketing before choosing technique.
- [parameter/analysis] Bracket definition is timeframe-relative: on the T-bond daily chart the whole six-month span can be one bracket (point 1) — a long-term trader might buy below 87:00 and sell above 91:00.

### p.204 (actionable)
- [parameter/analysis] A short-term swing trader's bracket on the same bond chart covers roughly a month (point 2): attempt longs around 88:00 and exit/go short above 89:16.
- [rule/analysis] There are brackets within brackets (point 5: six days of overlapping value is a bracket to a swing trader, merely part of a larger bracket to a long-term trader); no "perfect" bracket exists — the operative rule is to clearly define, for your own timeframe, the bracket you are trading.
- [rule/analysis] Literally draw in your perceived bracket extremes to visualize future auction rotations and ideal trade location; defining a bracket is itself a test of your market understanding.
- [principle/analysis] Brackets evolve — continually reevaluate the bigger picture for fundamental change; monitoring is part of the learning path to expertise.
- [figure/analysis] (inferred) Figure 4.75 "Volatility" — small diagram of the erratic, oscillating price path typical of bracketing markets.

### p.205 (actionable)
- [figure/analysis] (inferred) Figure 4.76 — Treasury bond daily bar chart showing the entire six-month period as one bracket (point 1), with buy zone below 87:00 and sell zone above 91:00.

### p.206 (actionable)
- [figure/analysis] (inferred) Figure 4.77 — the same bond chart broken into a smaller ~one-month swing bracket (point 2): longs near 88:00, shorts above 89:16.

### p.207 (actionable)
- [figure/analysis] (inferred) Figure 4.78 — bond bar chart showing multiple nested brackets ("brackets within brackets"), including the six-day overlapping-value bracket (point 5) inside the larger long-term bracket (point 4).

### p.208 (actionable)
- [principle/analysis] Once you recognize a bracketed market and have defined its extremes, explicit trade-location guidelines improve performance and manage risk.
- [figure/analysis] (inferred) Figure 4.79 — bracket extremes in T-bonds defined by recurring value-area tops and bottoms (one swing trader's method).

### p.209 (actionable)
- [rule/entry] Bracket Rule 1: all bracket trades should be placed responsively. Treat the bracket like a day's range with value in the middle: longs below the bracket value area and shorts above it are responsive; anything placed in the middle of the balance area is initiative with poor location.
- [setup/entry] Point 1 example: shorting as price approaches the bracket top gives minimal upside exposure vs downside potential; bracket-top resistance buys time to exit at minimal loss. Initiative entries mid-bracket (point 2) have symmetric risk; a long there is worse still because the medium-term auction runs down.
- [exception/exit] At point 3 longs bought with the initiative at the bracket top offer little upside; if price instead auctions above the bracket top (point 4) and is accepted, exit shorts and go with the breakout — but if the extreme rejects price back inside, shorts have excellent location. Movement off a bracket is often swift, so monitor closely.
- [figure/analysis] (inferred) Figure 4.80 — bracket extremes in T-bonds defined by price extremes/excess (the second swing trader's method).

### p.210 (actionable)
- [parameter/entry] Bracket Rule 2: markets generally test the bracket extreme more than once — over a large sample, an average of three to five tests before moving to new levels with confidence; never chase a missed bracket-top/bottom trade (chasing = poor location).
- [rule/analysis] Bracket Rule 3: price fluctuates within the balanced region (top-to-middle, middle-to-top, middle-to-bottom, etc.) rather than beelining extreme to extreme — hence swing trades from the middle of a bracket offer poor location.

### p.211 (actionable)
- [figure/analysis] (inferred) Figure 4.81 — bracket trade-location diagram with points 1-4 marking responsive short at the top (good), initiative mid-bracket shorts/longs (poor), return to the top, and the acceptance/rejection decision above the bracket.

### p.212 (actionable)
- [rule/risk] Bracket Rule 4: monitor activity near bracket extremes for acceptance/rejection. It is extremely dangerous to short a bracket low before the market shows acceptance and follow-through below the bracket — wrong there means the worst location while price likely auctions back to the upper extreme. Responsive (bracket) activity develops slowly, so there is usually time to watch for rejection or follow-through.
- [principle/analysis] Transition bracket→trend: all brackets eventually become trends and all trends end in balance — an ongoing cycle. Transition occurs when initiative participants wrest control from responsive participants; every trader detects it within his own timeframe (no universal transition rule exists).
- [definition/analysis] Long-term transition signature: formation of excess confirmed by sustained follow-through in the opposite direction; an uptrend typically begins with aggressive OTF buying that creates excess as a long-term buying tail or a buying gap.

### p.213 (actionable)
- [setup/entry] Figure 4.82 worked example: responsive buyer at point 1 inside balance, then initiative buying gaps at points 2, 3, 4 build strong long-term excess and confirm conviction — launching an uptrend that spanned about four months.
- [setup/entry] Intermediate-term transitions via balance-area breakout: S&P with three days of overlapping value (February 1-3) broke out February 7 into a Double Distribution Buying Trend day; T-bonds after eight days of overlapping value broke on April 9 with a multiple-distribution Trend day (initiative OTF seller re-entry).
- [definition/analysis] A trend is clear directional control by the OTF buyer or seller; stronger conviction shows as larger starting excess (elongated long-term tail and/or large gap — an "invisible tail"). Early trend activity is dramatic: multiple range extensions, elongated Profiles, substantial tails.
- [rule/entry] There is no good trade location in a trend's early stages — price leads value; the key is to get on board early, then monitor for continuation: follow-through improves your location, its absence marks a suspect trend and a reason to exit. Early entry means buying well above recent perceived value, which is psychologically hard.

### p.214 (actionable)
- [figure/analysis] (inferred) Figure 4.82 — daily bar chart of a four-month uptrend: responsive entry at point 1 inside balance followed by initiative buying gaps at points 2-4.

### p.215 (actionable)
- [rule/entry] After a prolonged balance area, a trader must quickly flip from responsive to initiative mode; later in a trend's life, entries should be responsive — buy temporary breaks in an uptrend (sell rallies in a downtrend).
- [rule/risk] Whatever your spot in a long-term trend, trade with the trend — the authors' rule: you will save the cost of this book ten times over simply by not trading against a trend.
- [figure/analysis] (inferred) Figure 4.83 — balance-area breakout in June S&P 500, January 31-February 7, 1989 (three days of overlapping value then trend day).

### p.216 (actionable)
- [rule/analysis] Monitoring trends for continuation: classify each session's attempted direction, then compare down-day volume vs up-day volume. A healthy uptrend shows greater facilitation (higher volume) on up days; rising volume on against-trend days signals an aging trend heading for balance/bracket.
- [figure/analysis] (inferred) Figure 4.83 (Continued) — second half of the S&P balance-area breakout chart.

### p.217 (actionable)
- [rule/analysis] Transition trend→bracket: a trend is officially over when the responsive participant exerts as much price influence as the initiator — e.g., an uptrend ends when the responsive OTF seller creates significant excess at the top. Thereafter revert to responsive bracket tactics (sell the top, buy the bottom).
- [figure/analysis] (inferred) Figure 4.84 — balance-area breakout in June Treasury Bonds, March 30-April 9, 1987.

### p.218 (actionable)
- [setup/analysis] Crude oil (Figure 4.85): the long-term uptrend from late November 1988 began balancing when the responsive seller induced a gap-lower opening on March 28, 1989 — brief excess, but enough to show the initiative buyer weakening and a range forming.
- [setup/analysis] Japanese yen (Figure 4.86): after two strong buying days (January 19-20) the market began balancing over a much shorter horizon.
- [figure/analysis] (inferred) Figure 4.84 (Continued) — second half of the bond balance-area breakout chart.

### p.219 (actionable)
- [figure/analysis] (inferred) Figure 4.85 — crude oil daily bar chart: trend from late November 1988, then the March 28, 1989 gap-lower open that signaled transition to balance.

### p.220 (actionable)
- [rule/analysis] Failure to keep establishing continually higher value reveals the responsive seller; the yen entered a short-term bracket with responsive activity visible at both extremes (circled areas on the chart).
- [figure/analysis] (inferred) Figure 4.86 — March Japanese yen, January 19-29, 1988, coming into balance after two strong buying days.

### p.221 (actionable)
- [parameter/analysis] Markets generally spend 70-80 percent of their time bracketing, so bracket trading is the norm, not the exception — and a volatile bracket is the hardest environment: it demands rapid mental gear changes and "several different states of mind" (vs a trend, where location questions are simply "Am I too late?" / "Can I buy above or sell below value?").
- [principle/analysis] In a bracket the OTF buyer and seller hold closely overlapping value perceptions and probe constantly; price action looks near-random, but the probe "footprints" often reveal short-term conviction early — the alert trader's edge. Computer-chip-industry analogy illustrates buyers/sellers testing each other as value perceptions converge.
- [principle/psychology] To trade a bracket you must first accept the absence of long-term directional conviction and become highly selective — a "hands-on strategy" plus a "minds-on" evaluation of each auction.

### p.222 (actionable)
- [rule/analysis] Selective bracket trading rests on recording a few basic reference points generated by market balance, Nontrend days, balance breakouts, and auction failures; convictionless markets cycle: short-term balance → swift breakout spurt → new balance → repeat, until sustained OTF conviction appears.
- [rule/risk] Maintain a relatively short trading timeframe in brackets; hold overnight only with substantial structural evidence in your favor. Little opportunity exists inside short-term balance regions — the opportunity is in the swift spurts between them, so recognize pre-breakout behavior and enter orders ahead of time.
- [rule/entry] The direction a market breaks out of a short-term balance area (consecutive days of overlapping value) is, in most cases, the start of at least a short-term auction; the salient concept is follow-through — monitoring breakout continuation is the key to identifying OTF control.
- [definition/analysis] In the large majority of cases a breakout begins with either a gap (after several days of overlapping value, a gap open = market out of balance, possibly breaking out in the gap direction) or an auction failure.
- [definition/analysis] Subtler breakout form: the market tests one extreme, fails to follow through, and breaks out the other way, forming an outside day — a session extending beyond both of the prior session's extremes (example: six days of overlapping value, then a failed probe below the balance lows followed by a fast upside auction).

### p.223 (actionable)
- [rule/analysis] An auction failure is the first indication of breakout potential because it forms excess and establishes a known reference point; the frequency of the pattern shows up in how many substantial day moves are also outside days.
- [quote/psychology] Execution is the hard part even with clear signals — a trader's confession: he can identify the auction failure and expect a large move, "but . . . I just can't pull the trigger. The phone gets extremely heavy." Experience must be built by actually doing the trade.
- [principle/analysis] Overlapping value regions, auction failures, breakouts, and outside days recur constantly and form the backbone of a bracketed market; through seemingly random auctions the market is actually organizing itself to facilitate trade — these structures are the road map for selective trading (points highlighted in Figures 4.87-4.90).
- [setup/entry] Region A (Figure 4.87): after a strong buying auction, T-bonds printed potential buying excess at 90:12 on November 1; the selling gap at point 1 confirmed it and launched a sustained decline. Long-term excess (here a long-term selling tail plus selling gap) should act as resistance to future buying auctions; if price trades back through the rejection area, market condition has changed (those OTF sellers are gone).

### p.224 (actionable)
- [setup/entry] Point 2: two days of overlapping value form short-term balance; a probe above the balance attracts no buying and is swiftly rejected — with buying interest proven absent, the market breaks below the balance to start a new selling auction, producing a dynamic outside day. The playbook: identify overlapping value/balance, then monitor probes beyond it for acceptance (continue with the move) or rejection (prepare to reverse your trading mindset).
- [figure/analysis] (inferred) Figure 4.87 — detailed developing-market chart, June Treasury Bonds, Region A (points 1-5).

### p.225 (actionable)
- [principle/analysis] The failed probe leaves short-term excess on the day's high — markets need to auction too high to learn they have gone high enough. Point 3 repeats the pattern (three days of overlapping value → failed auction above the prior two days' highs → another outside selling day); point 4 shows five days of narrowing overlapping value, then a sharp gap below the balance that fails to continue; point 5's aggressive responsive buying near the high signals potential selling excess at 89:06, to be confirmed only by buyer continuation out of the region.
- [setup/exit] Region B: after the point-5 selling gap, the next day opens higher, tests the 89:06 low, and OTF buyers again close it on the highs — confirming the selling excess; buyers then auction completely through the previous day's selling gap (strong conviction). At point 6 bonds open above the prior day's range (out of balance), fail to take out point-3 excess, and fall back into the prior range: unlimited downside potential — longs must exit, versatile traders may short with careful monitoring; result: another dynamic outside selling day.
- [rule/analysis] Point 7 shows why traders must switch gears fast: after the outside sell day, bonds gap higher, erase the short-term excess at points 3 and 6, and stop exactly at the point-2 excess — no coincidence, since gaps and excess are reference points; monitoring acceptance/rejection around them evaluates each directional attempt.

### p.226 (actionable)
- [setup/analysis] Point 8: bonds open higher and auction into the point-1 selling gap but cannot trade completely through it, closing near the lows — month-old gap resistance still intact; potential buying excess forms at point 8, the market quickly re-balances (two days of overlapping value), and a third-day failed test of point-8 excess (close on the low) fuels an intermediate bracketing period.
- [figure/analysis] (inferred) Figure 4.88 — detailed developing-market chart, June Treasury Bonds, Region B.

### p.227 (actionable)
- [principle/analysis] The ensuing bracket is bounded by excess at points 9-10; the point-1 selling gap gets erased, leaving the 90:12 November 1 long-term high as the only remaining upside reference. Points 11-12 repeat the template: overlapping value/balance, failed auction one way, dramatic move the other — the point-11 outside day stemmed from seller failure below the prior day's low plus the short-term selling excess at point 9.
- [rule/analysis] Region C: the point-13 buying auction erases the 90:12 high, negating any long-term top; extreme volatility follows with zero directional conviction — trade day-timeframe only until clear conviction appears (point 14's sharp gap lower is the first such signal in nearly a month).
- [exception/analysis] Nonconviction signature: points 15-16 show no excess supporting their lower extremes; a gradual buying auction from there is unlikely to travel far until high-conviction selling excess is recorded. Nonconviction markets punish stubborn participants — the disciplined choice is to stand aside until conviction resolves (argument analogy).
- [setup/analysis] Point 16: after six days of overlapping value the market opens higher (out of balance), fails to follow through, returns to value, and breaks to the downside the next day — the balance period tipped over by a failed auction, again.

### p.228 (actionable)
- [setup/entry] Point 17: after breaking below the point-16 region, the market balances just above the point-5 long-term lows; sellers cannot generate continuation below 89:06, attracting responsive buyers; the close in the upper half signals potential long-term selling excess — and once more the dynamic outside day was sparked by a failed auction.
- [setup/risk] Region D: points 18-21 pack four dynamic outside days (two buying, two selling) into a 10-day span — each could be financially devastating from the wrong side, yet all four were preceded by the two telltale clues: (1) overlapping value/balance and (2) an auction failure.
- [figure/analysis] (inferred) Figure 4.89 — detailed developing-market chart, June Treasury Bonds, Region C (points 9-17).

### p.229 (actionable)
- [figure/analysis] (inferred) Figure 4.90 — detailed developing-market chart, June Treasury Bonds, Region D (points 18-21 outside days).

### p.230 (actionable)
- [definition/analysis] Long-term auction failure: for any timeframe, a failure occurs when the market auctions above or below a known reference point and fails to follow through. The day-vs-long-term difference is magnitude — of the tested reference point and of the ensuing rejection; a failed probe below a months-old low often engages all timeframes and runs opposite for days, weeks, or longer.
- [rule/entry] Knowing where long-term reference points sit prepares you to secure good longer-term trade location when a failure occurs — experienced traders treat them as checkpoints on the market map for gauging conviction before opportunity slips away.
- [setup/entry] Figure 4.91 point 1 (February 21): after aggressive OTF selling February 9-10, six days of overlapping value form; bonds open above the intermediate bracket, fail to attract initiative buying, and show narrow initial balance (flagging a possible Double Distribution Trend day) — shorts entered on the B-period selling-range extension offered good day, swing, and intermediate-term location.

### p.231 (actionable)
- [figure/analysis] (inferred) Figure 4.91 — T-bond daily bar chart marking two auction failures: the intermediate-term February 21 failure (boxed point 1) and a long-term failure at a deeper reference low (point 2).

### p.232 (actionable)
- [figure/analysis] (inferred) Figure 4.92 — expanded daily Profiles, February 9-22: OTF selling, six days of overlapping value, the failed probe above the bracket on the 21st, and the resulting trend day.

### p.233 (actionable)
- [setup/entry] Point 2 (Figure 4.91): November 25, 1988 T-bond low at 86:09 created long-term excess; after a rally to 91:21 in late January, price returned four months later and on March 21, 1989 stopped precisely at 86:09 — the selling probe found no new business and the same responsive buyers stepped in below long-term value, and this long-term auction failure sparked a major long-term buying trend.
- [definition/analysis] Long-term short covering vs long liquidation: after a sustained downtrend, rising anxiety among extended-profit shorts can trigger multi-day covering rallies that masquerade as trend reversals. If the buying lacks continuation and elongated Profile structure, it is old business covering original-trend positions, not new initiative buyers; resulting Profiles are short and narrow, often the familiar P shape, signaling no facilitation with the OTF buyer.
- [setup/analysis] Figure 4.93: long-term short covering in soybeans ignited by a selling auction failure on January 26, 1989, after a 70-cent ($3,500 per contract) downtrend brought price near the long-term 740 lows (Figure 4.94).

### p.234 (actionable)
- [figure/analysis] (inferred) Figure 4.93 — soybean profiles, January 25-February 7, showing the short-covering rally off the 740 lows and the subsequent seven sessions.

### p.235 (actionable)
- [setup/analysis] Responsive buying at long-term reference points plus the seller's inability to extend below 740 triggered aggressive buying that developed into a Double Distribution Buying Trend day; the January 26 rally trapped sellers of all timeframes (a 60-70 cent long-term gain could shed 20 cents in hours; late sellers with a nickel profit were suddenly 15 cents underwater), and many exited to conserve gains or cap losses.
- [figure/analysis] (inferred) Figure 4.93 caption page — Long-Term Short Covering in Soybeans, January 25 to February 7.

### p.236 (actionable)
- [figure/analysis] (inferred) Figure 4.94 — soybean profile detail at the long-term 740 lows where the selling auction failure and responsive buying occurred.

### p.237 (actionable)
- [rule/analysis] Being forced out by a violent counter-move is when confidence is lowest — and when some of the greatest opportunities appear. Judge a counter-trend move not by one day's structure but by how successfully the market moves against the major auction: do subsequent days facilitate trade and show follow-through ("Is the market doing a good job in its attempts to go that way?")? If not, suspect long-term short covering (or long liquidation).
- [setup/analysis] Soybean evidence: January 27 and 30 balanced just below the January 26 upper distribution — a genuinely strong market would have balanced at/above the 768 highs. February 1-2 did auction above 768, but after a 30-cent one-day gain, four more days added only 9.5 cents; February 2 closed on its lows below the January 26 high, selling persisted through February 6, and by the 9th soybeans were back near the 740 lows.
- [definition/analysis] Viewing January 26-February 2 in isolation flatters the bulls; overlaying each day onto the previous day from the rally's start builds a Long-Term Profile (Figure 4.95) that reveals the truth. LT Profiles can be built from Liquidity Data Bank price/volume data (X count at a price = volume there relative to all other prices in the period) or just as well from TPOs.

### p.238 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence for soybeans (Liquidity Data Bank volume), first segment from January 26.

### p.239 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence, continued segment (value building during the late-January balance).

### p.240 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence, continued segment (early-February auctions above 768).

### p.241 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence, continued segment (February 1-2 value above 768 with thinning volume).

### p.242 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence, continued segment (P-shaped noncontinuation structure emerging above 768).

### p.243 (actionable)
- [figure/analysis] (inferred) Figure 4.95 — Long-Term Profile sequence, final segment including the sequential day-period Profile at the right side of the figure.

### p.244 (actionable)
- [rule/analysis] Reading Figure 4.95: the January 26-31 (four market days) segment shows greatest value (volume) building around 760, with a line drawn at 768 (January 26 high). The one salient feature for identifying short covering in any timeframe is continuation — any trade above the 26th's high indicates buyer continuation. Through February 1 value builds above 768 but continuation is low relative to the initial rally; by February 2 follow-through is gone, relative volume above 768 is declining, and a P formation is forming — long-term buying auctions stalling exactly like day-timeframe short covering (old shorts covered, no new buyers) — the first long-term structural evidence of poor buyer continuation; the buying was likely long-term short covering, not initiative buying.
- [checklist/entry] Application (re-establishing the short by February 3): 1) Risk is identified — a return above 7771/2 (7774) would mean new initiative OTF buyers, so shorts should be exited above 7771/2; 2) by February 2-3 buying auctions subside and control reverts to the OTF seller, evidenced by value returning below 768; 3) if the rally was genuine short covering, soybeans should auction back down for another look at the 740 lows.
- [definition/analysis] A sequential Profile at the right of Figure 4.95 uses one day per period (instead of half-hour periods), making day-vs-long-term short-covering parallels explicit: fast initial rally in period 1, then weak follow-through attempts.

### p.245 (actionable)
- [rule/analysis] Sequential-profile completion: buying-range extension attempts stay weak, short covering wanes, and the seller resumes control in period 8, eventually filling in the lower half of the Profile.
- [definition/analysis] Corrective action redefined: a correction is counteraction (an opposite action), not automatically lower prices. The reflexive answer — price must fall after an up auction — is incomplete: a market can open higher and sell off all day yet finish with higher prices, higher value, and a higher close, and correction is still occurring.

### p.246 (actionable)
- [definition/analysis] Mechanism: correction via counteraction happens when old buyers take profits just as new initiative buyers enter; if initiative buying is strong enough, price holds higher despite long liquidation. But when the responsive seller out-influences the initiative buyer, the up auction may be over (cross-ref Chapter 3 "Bracketed Markets").
- [rule/analysis] Corrective action serves two functions: first, it enables profit taking — vital to a healthy market and a release valve for holders' anxiety (lock in profits: sell into strength, buy into weakness); second, more importantly, it tests the strength of the buyer/seller — if value still rises during a correction to an up auction, underlying conditions are very strong.
- [setup/analysis] Figure 4.96 textbook case, September T-bonds: excess on August 25 started an up auction that then broke above the prior short-term high at 85:11. On August 30 the market opened above value and sold off most of the session (until J period), yet its value area and close were higher than the prior day — the well-disguised correction alert buyers were waiting for, proven by subsequent days' activity.
- [principle/analysis] Corrective action is important to trend health: corrective selling attempts coinciding with value being established higher marked the bond market as exceptionally strong.

### p.247 (actionable)
- [rule/entry] Consequence of misreading correction: price-only conventional traders shorted the August 30 sell-off and became losers, while old buyers liquidated at favorable prices and new buyers got longs with good day-timeframe location. The most obvious behavioral clues (like lower prices) are not always available — creative, open-minded traders saw that price did not have to go lower for correction to occur.
- [figure/analysis] (inferred) Figure 4.96 — Corrective Action in September Treasury Bonds, August 25-31, 1988 (profile inset within bar-chart window).

### p.248 (actionable)
- [principle/psychology] Summary: spotting correction without an obvious price break demands creativity — the willingness to view the same information from more than one angle; the trajectory toward proficiency/expertise is learning to consistently see the unusual and exploit moments when the market deviates from the norm.
- [quote/psychology] Section-opening epigraph from Pirsig's Zen and the Art of Motorcycle Maintenance ("The truth knocks on the door...") frames the warning: obsessing over day-to-day auctions (the trees) costs you the long-term big picture (the forest); a consistent method of recording long-term auctions is needed for objective observation.

### p.249 (actionable)
- [definition/analysis] Long-Term Profile definition: plots greater units of time against price, forming a long-term version of the day-timeframe Market Profile — a weeklong Profile is composed of five day Profiles; it develops the same structures as daily Profiles (gaps, brackets, trends, high/low volume areas, excess, tails), since auction principles hold across all timeframes. Figure 4.97 juxtaposes a day Profile, a 10-day Swing Profile, and a one-month Long-Term Profile with TPOs replaced by Xs — strikingly similar shapes.
- [rule/analysis] Using LT Profiles: their main strength is crisp bracket definition and value migration tracking, letting long-term traders act early on changing conditions. Build a Profile starting at a significant long-term change (a long-term high or low); use a running Profile from the point of change to evaluate continuation; start a new Profile when a new period of confirmed long-term change begins; archive past Profiles to track long-term reference points that may influence future auctions.
- [exception/analysis] Theoretical limit: a Long-Term Profile accumulated indefinitely would become one giant normal distribution curve of little value to anyone — hence the anchoring at significant change points.

### p.250 (actionable)
- [figure/analysis] (inferred) Figure 4.97 — Profiles across Timeframes: day-timeframe Profile, 10-day Swing Profile, and one-month Long-Term Profile displayed side by side with generic X markings.

### p.251 (actionable)
- [setup/analysis] LT Profile in Action — Japanese yen, early 1989, two regions (each with an LT Profile plus its bar chart) demonstrating trend→bracket→trend evolution. Region A (Figures 4.98/4.99): a long-term selling trend began with a breakout of a short-term bracket and slowed into balance near .7600; point 1 marks volatile, basically overlapping days in the .8000-.8100 region.
- [rule/analysis] LT Profile structure reading: the bracket appears as a well-defined high-volume area bound by long-term tails (points 1a/1b) — high volume means acceptance and attracts price, while low-volume extremes show strong responsive OTF presence at the bracket's top and bottom. During the trend (point 3) the LT Profile shows relatively low volume and elongated structure; a gap appears as single prints below the bracket (point 2), on the assumption some trade occurred in the gap area.
- [setup/analysis] A second selling gap (point 4 — less visible on the LT Profile because the yen had traded there four days earlier) leads into the second balanced area (point 5), a high-volume bracket caused by central-bank intervention slowing the US dollar's rise (yen-supportive).
- [principle/analysis] The LT Profile's time dimension (TPO counts) makes the long-term auction's success or failure easily discernible — pinpointing the same reference points traders try to squeeze out of bar charts.

### p.252 (actionable)
- [figure/analysis] (inferred) Figure 4.98/4.99 (start) — Region A Japanese yen: daily bar chart with the .8000-.8100 bracket, selling gap, and downtrend, together with the Long-Term Profile for the same period.

### p.253 (actionable)
- [rule/analysis] Inside the second bracket the long-term point of control keeps falling (Figure 4.99, points 5a, b, c) — the long-term seller remains in control, gradually establishing lower value. Strong excess caps the bracket's top (point 4's gap plus low volume), but the lower extreme lacks the aggressive rejection of a high-confidence low.
- [figure/analysis] (inferred) Figure 4.99 — Region A Long-Term Profile for the Japanese yen (Xs per price = relative TPO count vs the highest-TPO price; CISCO data).

### p.254 (actionable)
- [figure/analysis] (inferred) Figure 4.99 (Continued) — continuation page of the Region A yen Long-Term Profile.

### p.255 (actionable)
- [setup/analysis] Region B (Figures 4.100/4.101) displays the entire February 15-May 24 down auction — price intervals switched from fours to tens so the auction fits one page. Point 6: the yen gaps below the point-5 bracket, reigniting the selling auction and confirming OTF seller control; after a short-term balance (point 7) the long-term selling trend resumes (point 8), and like a Trend day the LT Profile shows... (continues next text page)
- [figure/analysis] (inferred) Figure 4.99 (Continued) — caption page closing the Region A profile sequence.

### p.256 (actionable)
- [figure/analysis] (inferred) Figure 4.100 — Region B Japanese yen daily bar chart: gap below the bracket (point 6), short balance (point 7), renewed downtrend (point 8), and acceleration gaps (points 9-10).

### p.257 (actionable)
- [figure/analysis] (inferred) Figure 4.101 — Region B Long-Term Profile for the Japanese yen (Xs per price = relative TPO count vs highest-TPO price).

### p.258 (actionable)
- [rule/analysis] Completed thought: the point-8 trend's LT Profile never showed significant volume accumulation at any lone price — the trend is obvious in the bar chart; two "acceleration" selling gaps (points 9 and 10) appear both in the bar chart and as low-volume areas of the LT Profile, showing how fast the market auctioned through time.
- [principle/analysis] Summary: the auction process is identical in all timeframes — as OTF control shifts show up in day-timeframe structure, the LT Profile exposes OTF activity big-picture through its high- and low-volume areas.
- [quote/psychology] Special Situations section opens with the "Will this be on the test?" classroom story and Heraclitus — "Much learning does not teach understanding" — against traders who want dogmatic answers instead of thinking; answers handed down are never truly understood.

### p.259 (actionable)
- [definition/analysis] Special Situations defined: unique, high-certainty occurrences revealed by market-generated information read through the Market Profile — six of them: 1) 3 to I days, 2) Neutral-Extreme days, 3) the Value-Area Rule, 4) Spikes, 5) balance-area breakouts, 6) gaps. They identify mechanical trades — "a trade that almost has to be done (under the right market conditions)" — but success still depends on understanding the conditions behind the trade; the authors' studies are limited in scope.
- [definition/entry] 3 to I day (best known): an initiative tail, initiative TPO count, and initiative range extension all pointing the same way — a 3 to I buying day shows initiative buying tail + buying TPOs + buying range extension (Figure 4.102: a 3 to I Buying Trend day in soybeans; TPOs always favor the trend).
- [rule/entry] Expectation: over a large sample, the session after a 3 to I buying day opens within value or higher, so longs placed inside the prior day's value area should get an exit chance within that same region (mirror logic for a 3 to I selling day) — allowing a highly leveraged position to be held at minimal risk. Study design: continuation measured into the first 90 minutes and through the close, scored better/within/worse than the prior day's value area.

### p.260 (actionable)
- [figure/analysis] (inferred) Figure 4.102 — 3 to I Day occurring in soybeans, May 4-8, 1989 (buying tail, buying TPO count, buying range extension).

### p.261 (actionable)
- [parameter/analysis] T-bond study June 24, 1986-May 29, 1987 (including 2I to 1R days — a responsive buying tail instead of an initiative one, Figure 4.103): in 94 percent of days after a 3 to I day, the first 90 minutes traded better than the previous day's value area (higher after buying days, lower after selling days); 71 percent after 2I to 1R days.
- [rule/risk] In every single case the market allowed time to exit without loss — though in a few cases the window was brief; findings come from one market over a limited period, and all markets change.
- [table/analysis] Next-day closes: after 3 to I days 59 percent closed better than the prior VA, only 3 percent worse — 97 percent within-or-better; after 2I to 1R days 82 percent within-or-better and 18 percent worse (full table on p.263).
- [definition/analysis] A 3 to I forms when the day's three directional indicators — tails, range extension, and TPO count — all align in unison, flagging a high-probability trade. Neutral-Extreme background: a Neutral day shows day-timeframe balance (range extension on both sides of the initial balance, an OTF tug-of-war); a close near mid-range means even control, a close on an extreme means a clear victor and the next day tends to open in that direction.

### p.262 (actionable)
- [figure/analysis] (inferred) Figure 4.103 — 2I-1R day in the June Japanese yen, May 4-8, 1989 (responsive tail variant of the 3 to I structure).

### p.263 (actionable)
- [table/analysis] Neutral-Extreme study (T-bonds, June 24, 1986-August 12, 1987), Neutral day closing on an extreme: first 90 minutes — 64% better / 28% within / 8% worse than prior VA; next-day close — 45% / 28% / 27%. In 92 percent of cases the market traded within or beyond the prior day's value area early (in the closing direction); those figures fall to 73 percent (within-or-beyond) and 45 percent at the next close.
- [table/analysis] Companion results table for the 3 to I study — next-day initial 90 minutes: 3 to I 94% better / 6% within / 0% worse; 2I to 1R 71% / 29% / 0%; next-day close: 3 to I 59% / 38% / 3%; 2I to 1R 46% / 36% / 18%.
- [rule/entry] Application: when Neutral structure is apparent and the market will close near the highs, a long placed within the value area usually carries good location into the next day; if conviction reverses, 92 percent of the time you can exit within the prior day's value area (same caveat: one market, limited period).

### p.264 (actionable)
- [rule/entry] The Value-Area Rule: volume slows price — price movement tends to slow upon re-entering previously accepted high-volume territory. The value area is where the greatest day-timeframe volume occurred; if the next day opens outside it, the OTF participants rejected yesterday's value, and the VA's near edge provides support/resistance against probes back into value (top of VA supports price above it; bottom resists auctions up from below). But if price is accepted inside the prior value area (double TPO prints), the market will probably auction completely through it — the Value-Area Rule trade.
- [rule/analysis] Rationale: entering established value tests the market's latest assessment of value; acceptance logically leads to trade being conducted throughout that region (Figure 4.104: soybeans opened below the prior VA, re-entered, traded completely through, closed on the high).
- [rule/analysis] Close-position nuance: open lower, trade up through the prior session's VA, and close on the highs = strength (the market had to trade higher to find sellers); a close on the lows below the prior VA after a higher open = weakness.

### p.265 (actionable)
- [figure/analysis] (inferred) Figure 4.104 — the Value-Area Rule in July Soybeans, May 26-30, 1989 (open below value, acceptance, auction through the value area).

### p.266 (actionable)
- [checklist/entry] The Value-Area Rule is not a blind buy at every pierce of the VA bottom — evaluate conditions first via three filters: 1) Distance from Value — the closer the open to the prior VA, the higher the odds of penetration (a near open means relative balance and unchanged value perceptions; a far open means imbalance and lower odds of returning, though a rejected breakout can snap back "sudden and forceful," auctioning straight through the VA and the prior day's range); 2) Value-Area Width — narrow value = poor facilitation/low volume, and volume slows price, so narrow VAs are traversed more easily (higher Rule probability); 3) Market Direction — a VA penetrated upward during a buying trend has much better continuation odds than during a downtrend.
- [rule/analysis] Summary: without evaluating the confluence of balance, value-area width, and market direction, a Value-Area Rule trade's odds are little better than a coin flip — the power lies in reading surrounding conditions.

### p.267 (actionable)
- [definition/analysis] A spike forms when price trends swiftly away from established value in the last few periods of the session; the spike begins with the breakout period itself — Figure 4.105: the S&P broke away in N period on May 5, so the spike spans from the top of N (311.00) down to the day's low at 308.00.
- [rule/analysis] A late-session breakout can't be judged in-session because the time element is missing (Price × Time = Value); the trader must wait for the next day's open and value-building relative to the spike to read conviction.
- [rule/entry] Acceptance vs rejection: price moving fast away from value needs time to validate; if it then slows so volume catches up and TPOs accumulate, the new levels are accepted. An open within the prior day's spike confirms it; an open beyond the spike (above a buying spike / below a selling spike) also accepts it — the probe isn't over and the market should keep auctioning that way, seeking new value. Rejection = the next session opens opposite the spike (after a buying spike, an open below the spike's base rejects the up probe).

### p.268 (actionable)
- [figure/analysis] (inferred) Figure 4.105 — Open within a Spike, definition of range: June S&P 500, May 5-8, 1989 (311.00-308.00 selling spike; May 8 open at 308.20 inside it).

### p.269 (actionable)
- [rule/entry] An open within the spike means the market is balancing — expect two-timeframe rotational trade within or near the spike's range for the day (S&P opened 308.20 inside the 308.00-311.00 spike, then balanced, confirming the prior day's probe to lower value). Example 2 (Figure 4.106): open at the bottom of the May 2 selling spike, rallies stall near the spike's highs at 311.00 — several short entries with good day-timeframe location.
- [parameter/analysis] Range-estimation variation: on a day that opens and accepts value inside a prior day's spike, treat the spike as a "new day" — use the spike's length, not the whole prior day's range, as the range estimate. Figure 4.106: the May 2 spike ran 311.30 (top of breakout period) to 309.30 = 200 points; the next day's range came in one tick short of 200 points.
- [rule/entry] Openings outside the spike = out of balance; magnitude depends on open location vs spike direction. Bullish case 1: open above a buying spike = extreme imbalance, initiative buyers in control — seek longs near the support of the spike's top (Figure 4.107: crude oil opens above the spike, B period finds resistance at the 20.15 spike top = excellent long location; but if price auctions down into the spike and negates its supportive top, price can move very quickly).
- [rule/entry] Bullish case 2: open above a selling spike — day-timeframe sentiment still bullish but for different reasons: price got ahead of the market, inviting responsive participants to auction back toward previously perceived value.

### p.270 (actionable)
- [figure/analysis] (inferred) Figure 4.106 — Open within a Spike, June S&P 500, May 2-3, 1989 (rally capped at the spike highs, 200-point range validation).

### p.271 (actionable)
- [figure/analysis] (inferred) Figure 4.107 — Open outside of a Spike, bullish (above a buying spike), Crude Oil, May 3-4, 1989 (higher value after the 20.15 spike-top test).

### p.272 (actionable)
- [setup/analysis] Case: after crude oil's May 8 selling spike (19.36-19.60), May 9 opened above it, dipped only three ticks to find strong support at the spike's top, and auctioned higher the rest of the day (Figure 4.108).
- [rule/entry] Bearish openings: an open below a selling spike is extremely bearish day-timeframe sentiment (Figure 4.109 crude oil — the prior day's spike was leading value; a selling Trend day followed, showing clear acceptance of lower prices). An open below a buying spike rejects the spike and is also bearish, but less extremely so.
- [rule/analysis] Spike reference points: the next session, the spike's extremes provide day-timeframe reference points — after a higher open, rotations get support at the spike's top; on lower opens the spike's bottom offers resistance. But they are valid only for the first probe: multiple tests within the same half-hour period mean price will probably auction through, and a later-period test creates double TPOs — value inside the spike (crude oil's 19.98 spike bottom would be negated by double TPO prints above it).
- [principle/analysis] Balance-Area Breakouts intro: a balanced market is a stone on a mountain peak — when it goes, it goes fast and far; breakouts are as financially dangerous as falling rock. What counts as a balance area depends on your timeframe (a ledge for a day trader).

### p.273 (actionable)
- [figure/analysis] (inferred) Figure 4.108 — Open outside of a Spike, bullish (above a selling spike), Crude Oil, May 8-9, 1989 (19.36-19.60 spike; three-tick test of its top).

### p.274 (actionable)
- [figure/analysis] (inferred) Figure 4.109 — Open outside of a Spike, bearish (below a selling spike), Crude Oil, May 5-8, 1989 (selling Trend day following the failed spike).

### p.275 (actionable)
- [figure/analysis] (inferred) Figure 4.110 — Spike Reference Points diagram (spike top supporting rotations after higher opens; spike bottom capping lower opens; double-TPO negation).

### p.276 (actionable)
- [rule/entry] Balance-area breakout strategy is straightforward — go with the breakout: when price is accepted outside the balance area, place trades in the direction of the new activity. Balance-area scale is timeframe-relative: five days of overlapping value for a swing trader, a major bracket for a long-term trader; when balance breaks, moves are sudden and forceful.
- [setup/entry] Figure 4.111 setup: T-bonds recorded basically eight days of overlapping value in a well-defined balance region (continues on next page).
- [figure/analysis] (inferred) Figure 4.111 — Balance Area Breakout in June Treasury Bonds, March 30-April 9, 1987.

### p.277 (actionable)
- [setup/entry] Execution detail: the balance ran 97:03 to 98:16; on April 9 a narrow initial balance forming near the short-term bracket low flagged a potential Double Distribution Trend day — when C period broke the April 3 balance-area lows at 97:32, traders should have shorted; buy (exit) stops belong a few ticks above the breakout point, since a price return into the balance area means responsive buyers rejected the breakout.
- [rule/analysis] Two-way trap: occasionally the market rocks one way then breaks the other — locals/short-term traders probe beyond a known reference point (a balance-area high or low) to test for new activity; if nothing responds, the opposite side enters with confidence and strong directional conviction.
- [figure/analysis] (inferred) Figure 4.111 (Continued) — second half of the bond balance-area breakout chart.

### p.278 (actionable)
- [setup/entry] Figure 4.112 worked example: on February 6 the S&P auctions below three days of overlapping value; per the go-with-the-breakout rule traders should be short when D period breaks 297.20; when no follow-through develops and price re-enters the balance, exit shorts at minimal loss — and armed with the knowledge that no activity existed below the lows, be ready to buy the upside breakout, which came the next day at 300.40.
- [figure/analysis] (inferred) Figure 4.112 — Balance Area Breakout in the March S&P 500, January 31-February 7, 1989 (failed downside break, then upside breakout).

### p.279 (actionable)
- [rule/entry] A balance-area breakout is a trade you "almost have to do": minimal risk, very high profit potential. It feels late after days of sideways price, but a breakout usually starts a much bigger move — trades placed with the initiator are ultimately early.
- [figure/analysis] (inferred) Figure 4.112 (Continued) — second half of the S&P breakout chart closing the Special Situations run.


# chunk_4 pages 280-370

## Coverage
- actionable: 77 pages (p.280-295, 297-313, 315-353, 355-359)
- skipped: 14 pages (p.296 blank; p.314 blank; p.354 blank; p.360 blank; p.361-362 suggested readings/bibliography; p.363-364 about-the-authors; p.365-370 index)

## Distilled notes

### p.280 (actionable)
- [definition/entry] Gap = an opening outside the previous day's range, signifying a market out of balance; created when the other timeframe perceives price away from value and enters aggressively, forming excess as an "invisible tail"; a gap that holds should offer significant support/resistance and is a reference point for day and long-term traders.
- [definition/analysis] Three gap categories: (1) Break-away — early stage of a long-term trend, fueled by new initiative other-timeframe participants with strong directional conviction; (2) Acceleration — forms within a trend and reaffirms its strength; (3) Exhaustion — can mark a trend's end: the last doubters gap the market as everyone finally agrees, then no one is left to buy.
- [rule/entry] Gap-fill behavior: most gaps eventually fill; if responsive participants are going to fill a gap, the rejection usually fills it within the first hour; the longer a gap holds, the higher the probability of continuation.
- [setup/entry] Special Situation gap rule: trade with the initiative activity that caused the gap; place stops at the point where a price rotation would completely erase the gap (trade fully through it). Ideal example: crude oil shorts taken in the first half hour with the gap-lower Open-Drive on a selling Trend day.

### p.281 (actionable)
- [figure/analysis] (inferred) Figure 4.113: crude oil chart, May 5-8, 1989, showing a selling gap below the prior session followed by a selling Trend day with Open-Drive continuation.

### p.282 (actionable)
- [exception/exit] Crude oil gap trade exit: shorts should have been exited if price filled the gap by trading back above 19.98.
- [rule/risk] The farther the market opens from the previous day's range, the greater the chance it has temporarily overextended itself; an extreme gap (June Swiss franc opened 26 ticks below the prior session's low) should alert traders to possible responsive-buyer entry that narrows the gap toward previous value.
- [setup/entry] Extreme-gap protocol: monitor activity soon after the open before trading; wait for the responsive activity to wane and two-timeframe trade to develop (downward rotation in A period), then enter with the gap direction and place buy stops at 59.87 — the gap-erasure point.
- [principle/psychology] Entering a gap trade too early risks poor location and anxiety that can force you out of a would-be winner; waiting for the initiative seller to reappear produced the same location with far less anxiety.

### p.283 (actionable)
- [figure/analysis] (inferred) Figure 4.114: June Swiss franc chart, April 28-May 1, 1989, showing the extreme 26-tick selling gap, the early responsive rally, and the A-period downward rotation that confirmed the short entry.

### p.284 (actionable)
- [exception/exit] Gaps do not always hold: June gold gapped below the prior day's range; after a quick test down, the responsive buyer drove price up through the gap into April 28's value area — all within the first half hour; gap sellers should have covered when gold auctioned above 379.60 in Y period.
- [figure/analysis] (inferred) Figure 4.115: June gold chart, April 28-May 1, 1989, showing a filled gap — responsive buying overcoming the gap in the first 30 minutes and continuing into prior value.
- [principle/analysis] Gaps are created by aggressive other-timeframe activity and stay significant reference points only while they hold; once responsive participants return price through the gap, conditions have changed and the gap no longer guides.

### p.285 (actionable)
- [principle/analysis] Special Situations summary: they are not fail-safe, and traders should extend the same directional-conviction/performance tools to find other high-leverage, low-risk circumstances; consistent success = opportunity + experience + market understanding.
- [principle/psychology] Markets to stay out of: forcing a trade without clear opportunity is like forcing an off-balance shot — the harder you have to look, the lower the trade's potential; four stand-aside situations introduced: (1) Nontrend days, (2) Nonconviction days.

### p.286 (actionable)
- [definition/analysis] Stand-aside list completed: (3) Long-term nontrend markets, (4) News-influenced markets.
- [definition/analysis] Nontrend day: market is not facilitating trade with any participant; small daily range, scarce activity, low opportunity.
- [definition/analysis] Nonconviction day: looks structurally like a Normal, Normal Variation, or Neutral day but displays none of their other-timeframe directional conviction; no recognizable reference points; the open is often Open-Auction within the previous day's value area; price rotates randomly with little confidence.
- [figure/analysis] (inferred) Figure 4.116: low-volume Nontrend day chart/profile, June Treasury bonds, May 8, 1989.

### p.287 (actionable)
- [exception/psychology] Nonconviction hindsight trap: the completed range looks full of missed opportunities, but in real time there are no reference points, so traders force trades that aren't there; on such a day, stay out entirely — any decision would rest on conjecture and random rotations.
- [figure/analysis] (inferred) Figure 4.117: June gold, May 24, 1989 — an Open-Auction day whose finished profile resembles a Normal Variation day, yet with no clear other-timeframe presence all session.
- [definition/analysis] Long-term nontrend market: long-term activity lacks directional conviction — long-term traders should hold no positions, though day timeframe opportunity may remain.

### p.288 (actionable)
- [figure/analysis] (inferred) Figure 4.118: crude oil, May 2-8, 1989 — several weeks of erratic back-and-forth auctioning with no long-term conviction (long-term nonconviction market).

### p.289 (actionable)
- [exception/analysis] In a long-term nontrend market, day timeframe traders can still harvest high-percentage trades from the resulting price spikes and gaps even though long-term traders must stand aside.
- [definition/risk] News-influenced market: the day or two before a major scheduled announcement — other-timeframe participants have already balanced positions, leaving low-volume, local-dominated trade where rumors and predictions rotate price wildly.
- [principle/psychology] Staying out is harder than it sounds: with few conviction cues traders lose objectivity and hear the subjective voice urging a trade; bad trades not only lose money but block you from entering good trades when conditions finally arise.
- [rule/risk] Major news (GNP, Merchandise Trade, PPI) triggers violent knee-jerk reactions: the initial number moves price instantly, then revisions to prior periods' figures hit, then the components of the figure — each capable of another reaction, making rational decisions or good trade location nearly impossible.

### p.290 (actionable)
- [rule/analysis] Consensus expectations are built into price before the announcement; knowing the market's preconceived view lets you judge true strength/weakness by observing the reaction to the actual number.
- [setup/analysis] PPI case (announced May 12, 1989): bonds expected +.06% to +.08% (bearish expectation, short-term down auction) while the major auction was up; the actual +.04% print was bullish — bonds rallied 16 ticks; then disclosure that oil contributed +.07% (i.e., PPI negative ex-oil, extremely bullish) sent bonds nearly two full points to 90-26.
- [checklist/analysis] Come prepared to a news day with: (1) direction of the major auction; (2) known reference points — here the May 9 high at 89-16 and the level where the market broke lower, 89-04; (3) the market's expectations for the scheduled announcement.

### p.291 (actionable)
- [figure/analysis] (inferred) Figure 4.119: Treasury bond chart preceding the May 12, 1989 PPI release, marking point 1 — the short-term down auction driven by bearish expectations — and point 2 — the direction of the major (up) auction.

### p.292 (actionable)
- [figure/analysis] (inferred) Figure 4.120: Treasury bonds on May 12, 1989 — rally through the first reference point after the bullish +.04% print, pause at the May 9 high (89-16), then the upside explosion once the oil component was disclosed.

### p.293 (actionable)
- [figure/analysis] (inferred) third chart page accompanying the PPI news example (bond market reaction after the announcement, continuing the Figure 4.120 sequence).

### p.294 (actionable)
- [table/analysis] News/sentiment table — major-auction direction × news sentiment × day-timeframe reaction: Up + bearish news + market up = very strong; Up + bearish + down = neutral/expected; Up + bullish + up = strong; Up + bullish + down = very weak; Down + bearish + up = very strong; Down + bearish + down = weak; Down + bullish + up = neutral/expected; Down + bullish + down = very weak.
- [checklist/exit] News-day protocol: (1) balance inventory — hold no position into the scheduled announcement (exception: long-term traders); (2) note expectations, recent market direction, and salient reference points; (3) after the number, monitor activity to gauge underlying sentiment; (4) monitor ensuing activity near recent reference points for confirmation or rejection of apparent conviction.

### p.295 (actionable)
- [rule/entry] News protocol step 5: if an opportunity appears, enter; place stops at previously known reference points and exit if conditions contradict the apparent market sentiment.
- [principle/psychology] Beyond Competent: a solid academic base alone doesn't pay — reaching above-average results requires self-understanding; Adam Smith's point: the market is an expensive place to find out who you are.
- [principle/psychology] Close of the Competent stage: review and solidify the concepts, observe the market, test understanding, and build experience.

### p.296 (skipped: blank)

### p.297 (actionable)
- [principle/psychology] Proficient stage (skill level 4): mechanics so assimilated (muscle memory) that they are no longer consciously processed — the performer expresses skill intuitively; the trader equivalent is reading and reacting without actively thinking through the rules.

### p.298 (actionable)
- [definition/psychology] Results Equation (credited to Steidlmayer/Koy): Market Understanding × (Self-Understanding + Strategy) = Results — structural strategies are worthless without the confidence and self-knowledge to implement them.
- [principle/psychology] A proficient trader intuitively feels when conditions are right; the hard part is learning to trust that feeling — self-understanding becomes the primary growth area, with experience and introspection as the vehicles.

### p.299 (actionable)
- [checklist/psychology] Personal characteristics that accompany futures-trading success: maturity and stability; strong self-competitiveness (vs team-competitiveness); inner strength to maintain contrary opinions; an orderly mind; the ability to decide and act with confidence.
- [principle/psychology] Career-choice analogy: match innate skills and emotional/financial needs to trading before committing; most people enter totally unprepared for the required personal skills.

### p.300 (actionable)
- [parameter/psychology] Reality-check parameters: expect at least two years to reach a moderate level of success; expect to risk most or all of initial capital; of the few who persist, less than 10% will succeed — magazine ads promising quick, easy success are misleading.
- [principle/psychology] For the best traders the greatest reward is emotional (mastery of the craft), financial reward secondary; most traders err by chasing the money while ignoring the intellectual and emotional requirements.

### p.301 (actionable)
- [checklist/psychology] Trading journal: honestly and consistently record thoughts, feelings, and surrounding circumstances before, during, and after each trade; it reveals risk propensity, intuitive skill, and the impact of outside circumstances.
- [rule/psychology] Act on journal findings: identify behavioral patterns and events that affect performance (e.g., always exiting fundamental-source trades early with low confidence → stop exposing yourself to outside opinion; trouble sleeping with overnight positions → rethink long-term trading).

### p.302 (actionable)
- [principle/psychology] Whole-brained trader: left hemisphere = analytic, sequential, verbal/math, programmable; right hemisphere = intuitive, holistic (gestalt), nonverbal, communicates via gut reactions. Technicians over-rely on the left brain, instinctive floor traders on the right; trading with one hemisphere alone produces imbalance and poor results — the most successful balance both.

### p.303 (actionable)
- [rule/psychology] Left hemisphere: precise but handles only small information loads — good for preparation and planning; during the session it cannot coordinate the market's vast conflicting information, leaving you arguing with what the market actually does.
- [rule/psychology] Right hemisphere: holistic processing of mass information; a purely emotional trade may fare even worse than a calmly calculated one — success requires a careful balance of academic knowledge and trained intuition.
- [principle/psychology] Shift gears by time of day: after the close, use predominantly left-brain analysis and preparation; while the market is running, let the fast-associating right brain lead.

### p.304 (actionable)
- [principle/psychology] Neither hemisphere should be blindly followed or ignored (Singletary example: analytic game plan between games, intuitive pattern recognition during play); recognizing your own left/right balance is step one to building a strategy around your strengths.
- [definition/analysis] Complete strategy vs trade management: individual trades are guided by structure-based rules; a complete trading strategy is a holistic game plan built on an infrastructure of market understanding, self-understanding, and structural guidelines.

### p.305 (actionable)
- [checklist/analysis] Trading is a business: tangibles (capital, risk, cash flow, taxes, expenses, records, performance measurement) plus intangibles (competition, time, dedication, daily execution, strategic planning).
- [rule/sizing] Capital golden rules: (1) start adequately capitalized, (2) conserve it; day traders need less capital than long-term traders who hold overnight, but even a day trader needs enough to "take a trade home" at minimal risk — as a 3 to I day often allows.
- [exception/psychology] Undercapitalization leads to "tick-watching": constant worry about losses destroys objectivity in interpretation and position management.

### p.306 (actionable)
- [rule/entry] Trade location ≈ business location: buy long-term near the lows with strong apparent excess to lean on, not mid-range; poor location means more risk for less than optimal reward.
- [setup/entry] Location is achieved by planning: identify regions of good location (excess, balance areas, brackets) and place orders ahead of time; best trade location looks worst when reached (best trades fly in the face of recent activity), and truly ideal prices won't stay offered long — like a chess player, play several moves ahead of the market.

### p.307 (actionable)
- [rule/entry] Timing: patiently wait for the market to demonstrate excess before acting; traders with strong bearish opinions who sold too early before the October 1987 crash were forced out (financially) long before the global selling began.

### p.308 (actionable)
- [rule/analysis] Information: base decisions on reliable, objective sources and eliminate conflicting/opinionated ones — streamlining speeds decisions; successful traders act before structure provides 100% confirmation.
- [rule/analysis] Know your competition: continually assess whether other participants are too long or too short; e.g., after a sustained up auction, a day-timeframe break that stalls into a b formation signals participants were probably too long — a long liquidation break, with the buying auction likely to continue.

### p.309 (actionable)
- [principle/psychology] Know yourself: recognize conditions that break your objectivity; keep the journal, incorporate patterns that precede successful trades, and eliminate negative influences that promote irrational thought.
- [rule/analysis] Consistent daily execution: the adage "a lot of small losses and a few big winners" is simply not true — the first goal is covering overhead daily; a proficient trader generates revenue virtually every day, and consistency breeds objectivity, cash flow, and a clear state of mind.
- [rule/analysis] Inventory: buy when no one else wants it to get the ideal price; initiate larger positions when the market appears near its long-term highs or lows.

### p.310 (actionable)
- [rule/entry] Don't pick tops/bottoms: many lose money attempting it — be alert to conditions creating extremes and place positions just after the high or low is confirmed (long-term highs form when everyone is buying; lows when everyone is selling).
- [rule/analysis] Inventory handling varies by timeframe: locals run high-volume/low-markup inventory (scalper model); long-term traders hold patiently like a jeweler; too little inventory loses opportunity, too much leaves no capital/space for new opportunities — unlike other businesses, the futures market sets your inventory's price, so monitor it and changing conditions closely.
- [rule/sizing] Risk: dedicate most time/capital to the short odds (the objective is staying in business); example: if strategy allows up to three futures at once, limit maximum (long-term position) trades to one at a time; with lower capitalization or high anxiety, take maximum trades via option spreads; evaluate risk on every new trade like a bank sets credit limits.

### p.311 (actionable)
- [checklist/analysis] Goals: write down long-term goals, keep them clear and concise, achieve them through realistic short-term checkpoints, and review them periodically for continued fit.
- [checklist/analysis] Record keeping: records must reveal more than profit/loss — where revenues come from, which market conditions and techniques are most profitable, whether daily expenses are met — to isolate problems and hone in on what you do best.
- [principle/psychology] Dedication: daily homework — maintaining charts, starting an hour early, staying an hour late — is the heartbeat of the trading business.

### p.312 (actionable)
- [checklist/analysis] Three steps to building the trading business: Step 1 — accept trading as a business; Step 2 — build strategy from 12 interacting areas: Capital, Information, Timing, Inventory, Location, Risk, Knowing Your Competition, Goals, Knowing Yourself, Record Keeping/Performance, Consistency, Dedication; Step 3 — formulate specific rules and mini-strategies (short-term disciplines) that serve the long-term strategy.
- [figure/analysis] (inferred) Figure 5.1: Trading Strategy Flow Chart — a basic set of guidelines tying the strategy building blocks together toward daily, trade-by-trade application.

### p.313 (actionable)
- [principle/psychology] Proficient chapter close: most traders become competent but few transcend the rules; proficiency = a delicate balance of derivative learning and experience, analytical discipline and intuition — a strategy built on market understanding, self-understanding, and structural guidelines (whole-brained trading).

### p.314 (skipped: blank)

### p.315 (actionable)
- [principle/psychology] Expert stage (Chapter 6): mastering academics is not enough — expert level requires complete dedication and a desire that transcends personal sacrifice; expert practitioners log extreme hours (Olympic swimmers 4-6 hours in the water daily; top salespeople 12-16-hour days).
- [principle/psychology] Self-belief: an athlete of average ability can defeat superior opponents by believing he can be champion — believing you can reach your goals is a precondition of expert trading.

### p.316 (actionable)
- [principle/psychology] Knowledge ≠ understanding (The Tao of Pooh): there is more to knowing than being correct; stumbling and frustration are part of the pursuit, and acquired skill is only the start of a lifelong process.

### p.317 (actionable)
- [principle/psychology] Chapter 7 (Experience, new in the updated edition): trading can't be reduced to a simple total solution; expecting orderly markets sets you up to see only what you're looking for — the synthesis of the five learning stages happens only in live practice where real money is won and lost.

### p.318 (actionable)
- [principle/psychology] Set aside desires and expectations; model the competitors' minds (how does being caught short feel, and how would that feeling manifest in a herd of day traders?); momentum offers invaluable insight in proper context; understand how rationalization acts as a gravitational force against your market knowledge — trading is a game of reading both your head and theirs.
- [definition/analysis] Markets in Profile (2007) framework: four timeframes — day, short-term, intermediate-term, long-term; the mantra "a buyer for every seller" is a mental block — actionable reality starts with the relationships and behavioral expectations among the timeframes.

### p.319 (actionable)
- [principle/analysis] Buyers and sellers are not evenly matched — they operate in different timeframes, so their actions carry different weight; it is imbalance between timeframes that drives the auction; the longest timeframe most often transacts with day/short-term "weaker hands," leaving their inventory out of balance → short-covering rallies and long-liquidation breaks (the market's tides).
- [principle/analysis] Information has no impact until individuals act on it; the Diffusion Model (Gladwell) orders participants: innovators → early adopters → early majority → late majority → laggards; once the laggards have transacted, the market is generally ready to auction the opposite way (rally tops draw in laggard longs plus finally-covering laggard shorts).

### p.320 (actionable)
- [parameter/psychology] Successful traders the authors have worked with report that once market understanding is gained, at least 75% of results come from self-understanding.
- [principle/analysis] Perfect practice makes perfect: study/trading time only separates winners from losers when the practice itself is correct (a bad golf swing practiced all day stays bad).
- [definition/analysis] Blinded by price: price merely advertises opportunity, time regulates all opportunities, volume validates success/failure; most traders respond to price alone — instead ask: which timeframe(s) responded to price, and how strong was the response as shown by volume?

### p.321 (actionable)
- [checklist/analysis] Further response questions: were the responders innovators, early adopters, early/late majority, or laggards? Were innovators responding opportunistically to the actions of the late majority and laggards?
- [principle/psychology] Invisible Gorilla lesson: price-focused traders miss most of the salient information in the two-way auctions (about half of viewers miss a gorilla on screen for nine full seconds); leaning on price is automatic, so the cure is preparation.
- [setup/analysis] Preparation = a tactical plan laying out choices for potential outcomes (execution still requires tracking current price action); the author's routine begins with the monthly bar chart (Figure 7.1), then weekly, then daily bars, then Profiles for detail.

### p.322 (actionable)
- [figure/analysis] (inferred) Figure 7.1: S&P indices monthly bar chart (taken December 2012) — price just below the September 2012 multiyear high, an excess low established in November, with visibly less excess at the September high than at the November low.
- [rule/analysis] Excess and balance are the two most important concepts: excess marks the end of one auction and the beginning of a new one; coming out of balance also begins a new auction; far less excess at the September high than the November low ⇒ the long-term trend remains up.
- [rule/analysis] Top-down review order: monthly → weekly → daily bars (change shows on the faster bar before the slower one), then Profiles for detail — bar charts are for speed-reading the market.
- [definition/analysis] One-timeframing higher (weekly): the next week's low does not take out the preceding week's low; if the prior week's low is taken out, one-timeframing stops and an excess high is confirmed — cessation of a one-timeframing mode represents change, and trading is about understanding and anticipating change.

### p.323 (actionable)
- [figure/analysis] (inferred) Figure 7.2: S&P weekly bar — excess low followed by four weeks of one-timeframing higher, with the latest weekly settle close to the week's low.
- [figure/analysis] (inferred) Figure 7.3: S&P daily bar — an excess high similar to the weekly chart's, with a downward one-timeframing mode in progress (contrasting the weekly upward mode; change is likely early in the week).

### p.324 (actionable)
- [principle/analysis] Weekly upward one-timeframing vs daily downward one-timeframing = an ambiguous picture; people abhor ambiguity, but real trading opportunities develop from ambiguous situations (if it weren't ambiguous, everyone would hold the same position).
- [figure/analysis] (inferred) Figure 7.4: S&P daily Profile for December 14, 2012 — an almost perfectly balanced day, POC just a single tick above the center of the range.
- [definition/analysis] POC = the fairest price at which business is conducted in the day timeframe; frame the day's questions around it: are traders selling below the fairest price (becoming short-in-the-hole) or buying above it?
- [setup/analysis] Weekend analysis conclusion: expect a balanced Monday open; any meaningful change to the weekly bar should occur outside Friday's balanced daily range.

### p.325 (actionable)
- [setup/analysis] Three scenarios to prepare when trading a balanced market: (1) remain within balance; (2) look above/below balance and fail to continue — a breakout failure, which commonly sends price to the opposite extreme of the identified balanced range; (3) look above/below and accelerate — a completed breakout, a "go with" opportunity. Preparing all three exponentially increases mental flexibility (the move may come from short-covering, long liquidation, exogenous events, earnings, or larger timeframes entering).
- [rule/analysis] Overnight inventory measurement (mechanical): measured from the prior pit-session close/settle — majority of overnight trade above it = long inventory; majority below = short; roughly equal on both sides = neutral; split Profiles between pit session and overnight.
- [exception/analysis] Overnight volume is often no more than 25% of pit-session volume and comes from shorter-timeframe weaker hands; when inventory gets too long or too short, odds are good of an inventory adjustment shortly after the pit open (occasionally later, depending on pit-session confidence).

### p.326 (actionable)
- [setup/analysis] December 3, 2012 example: open near the high of overnight trade, immediate sell-off — long overnight inventory liquidated right away to bring the market back into balance; assess overnight inventory each morning to anticipate the adjustment.
- [figure/analysis] (inferred) Figure 7.5: overnight inventory example — pit/overnight profile showing the opening liquidation of long overnight inventory.

### p.327 (actionable)
- [rule/analysis] If overnight inventory is long and the market does NOT adjust, that is an indication of a strong market (at least short term); early adjustments are common after significant one-sided inventory; misreading an adjustment (or over-reading it) can mislead you for the entire session — internalize it through daily observation.
- [checklist/analysis] Write down at least three possible scenarios before the open — auction up, down, or remaining in balance — and decide how you will assess the conviction of each.
- [figure/analysis] (inferred) Figure 7.6: gold daily bar (taken December 14, 2012) showing the price rise that had news-driven traders bullish going into the November 23, 2012 high.

### p.328 (actionable)
- [definition/analysis] A gap is a form of excess — view a gap as a series of invisible single prints.
- [setup/analysis] Gold case: the November 23, 2012 high at 1754.7 did not fill the gap extending up to 1761.3 — long-term sellers remained in control, selling to short-covering and momentum buyers at the top of the gap-defined range; an inside day followed (a form of balance), and the prepared trade was to go with the downside breakout from balance.
- [principle/analysis] The two most important references are excess and balance — not price; price-following traders were caught long and tended to buy breaks instead of selling rallies.
- [figure/analysis] (inferred) Figure 7.7: December 14, 2012 S&P — 30-minute bar chart (left) vs Market Profile (right); the bar chart lacks dimension and hides that all prices are not equal, while the Profile shows time spent at each price (wider = more time) and estimated volume via the price × time equation.

### p.329 (actionable)
- [principle/analysis] Reading structure is an edge: the multidimensional Profile structures the continuous two-way auction and helps you avoid price blindness; no two days repeat, making it a lifelong study.
- [definition/analysis] POC = the longest line reading left to right = the fairest price; selling below it = selling "short-in-the-hole" (short at poor prices); there isn't always a short-covering rally afterward, but the odds of profiting from staying short decrease and the odds of an inventory-adjusting rally increase.

### p.330 (actionable)
- [figure/analysis] (inferred) Figure 7.8: December 17, 2012 S&P capture taken 33 minutes after the opening, showing the early rally that adjusted the short inventory built up on December 14.
- [rule/risk] Think in odds, not price: on the December 14, 2012 close, going home short was against the odds even though price was falling; market structure — not price — contained the information needed to read the market.
- [principle/analysis] The POC acronym has evolved into the conceptual descriptor "fairest price" — the fairest price at which business is conducted.

### p.331 (actionable)
- [rule/analysis] Statistical/parallel thinking: simultaneously assess current direction, volume, and structure (Profile shape, daily settlement, who's buying/selling, trade location within daily/weekly/monthly bars); price-only confidence is an illusion of certainty (Taleb: "We tend to learn the precise, not the general"), and nonlinear auctions erupt when that illusion shatters.
- [principle/analysis] The Trader's Dilemma: price can keep going lower while the odds of downside continuation decrease; the market is regulated through time — if you don't adjust your position before the auction completes, the financial consequences can be severe; odds-thinking both flags asymmetric opportunities and keeps you price-focused and off the wrong side.
- [setup/analysis] DePaul Live Seminar case (early October 2011, filmed): S&P declining for several days on poor volume and structure (always evaluate volume on a relative, not absolute, basis); Jim called it a possible open-weak/close-strong day as odds built against shorts.

### p.332 (actionable)
- [rule/analysis] Structural review starts with each day's attempted direction: elongated structure in the attempted direction = positive for continuation; truncated structure in the direction of the auction = negative for continuation.
- [exception/analysis] Seminar session outcome: traders sold each small rally (adding to short inventory, "mesmerized by price"), then with less than an hour remaining the market rallied over 400 points; struggling-decline information must be "carried forward" until auction completion, which generally waits until laggard longs finish liquidating and laggard shorts finish selling.
- [rule/exit] Cover shorts when the odds are becoming overwhelming even though the auction may not yet be complete; you may deliberately be a little late going long — the extra confirmation lowers the risk of being wrong in a big way; without control and patience you get whipsawed.

### p.333 (actionable)
- [definition/analysis] Tails represent short-term excess; a lack of a buying or selling tail = an auction high/low that has not been completed — a poor low or poor high (identified as the most important omission from the 1990 first printing).
- [principle/analysis] The tail/no-tail concept remains true, but the authors have since developed a more nuanced understanding of what causes poor lows and highs (context gives the high/low its deeper meaning).

### p.334 (actionable)
- [rule/analysis] Reading poor highs/lows in context: no selling tail = market may be too long; no buying tail = market may be too short; expect volume below the relative norm of recent days, halting/slow tempo, and a more truncated Profile; once the inventory adjusts, the market often returns to take out the initial high/low to complete the original auction — not always the same day, and acting too soon is one of the most damaging trader tendencies.
- [setup/analysis] Emotional (over-elongated) market: December 13, 2012 S&P broke hard and fast as short-term traders piled onto the short side; "Traders do what works until it doesn't work anymore" — price-based sellers kept pressing, inventory became extremely short, and an overly elongated Profile usually precedes the opposite move (short-covering rally potential builds even while price auctions lower).
- [figure/analysis] (inferred) Figure 7.9: S&P 500 chart of the December 13, 2012 over-elongated break and the recovery rally that followed.

### p.335 (actionable)
- [rule/analysis] Landscape view: simple systems are highly unlikely to win over any reasonable length of time; keep a bank of monitors on potentially interconnected markets — rising bond prices can help or hurt stocks depending on the environment, a rising Dollar can be positive or negative for stocks, crude trades on its own fundamentals plus the Dollar and the economy; watch for sudden shifts in sentiment.

### p.336 (actionable)
- [principle/analysis] Auctions as price discovery: the expected auction sees volume decrease as prices rise (higher prices cut off buyers); the unexpected auction shows volume increasing as new bidders continually enter, often ending with an upward flurry as the laggards arrive.
- [definition/analysis] The Market Profile is a valid scientific way to organize data — a constant (time) on one axis and a variable (price) on the other forming a distribution; the right question is not "does the Profile work" but "is it a valid scientific way to organize data" (yes).

### p.337 (actionable)
- [rule/analysis] Hierarchy of information / ruling reason: as nuances accumulate you must judge which matter in the current context — six data points suggesting a positive bias can be outweighed by one observation pointing negative; the ruling reason drives the decision.
- [principle/psychology] Advancing past basic competence requires practicing one nuance at a time (correct practice); professionals rely on multiple mentors/coaches, though knowledgeable affordable coaching is hard to find.

### p.338 (actionable)
- [rule/analysis] Timeframe control: early in your career think "day timeframe vs all the others"; with experience, see four timeframes — day, short-term, intermediate-term, long-term.
- [checklist/analysis] When the day timeframe controls: restrained trade, lower volume, less range extension, mechanical references — (1) the opening (may guide the entire day), (2) halfback (dynamic center of the range, updating as the daily range extends), (3) unchanged/"unched" (previous day's settle); overnight high/low and previous day/week/month highs/lows also in play (weekly extremes matter to the day trader only if easily within range).
- [exception/analysis] Day-timeframe control correlates with nonexcess (poor/unsecured) highs and lows and with day-timeframe inventory swinging too short/too long amid constant counter-auctions; when the other timeframe is in control those references lose significance, and day traders who apply them are likely to get run over.

### p.339 (actionable)
- [rule/analysis] Longer timeframes always trump shorter ones — hence "gave back three weeks of profit in one day"; alert day traders who recognize who is in control pile onto the longer-timeframe auctions (shifting from rotational to momentum trading), while the less experienced fade the longer timeframe — addicted to price, they step in front of the train.
- [rule/analysis] Other-timeframe references: multi-day balance areas/trading brackets, highs and lows, weekly and monthly extremes, unfilled gaps, and common-knowledge moving averages.
- [definition/analysis] Markets are visual: use pit-session bar charts (plus separate 24-hour charts, especially for currencies) to see gaps between U.S. day sessions; a gap = an opening outside the previous day's high or low — never measured from the prior close; visual bar-chart areas become "destination trades."
- [exception/analysis] Bar charts beat long-term composite Profiles: composites contain too much information and can hide gaps and daily/weekly/monthly extremes, blending significant references into the composite.

### p.340 (actionable)
- [definition/analysis] Destination trades: once a directional auction is underway it tends to travel to a very visual reference — day trade: previous day's high/low, a three-day high/low, or the top/bottom of a gap; long-term: from a multi-month bracket high/low to the opposite extreme (may take days, weeks, or months); destinations don't have to be reached but always benchmark progress — "Put the trade on and monitor for continuation."
- [rule/analysis] Destinations resolve conflicting data across timeframes (e.g., a long-term up auction with an intermediate-term corrective down auction and a day-timeframe trend day up).
- [definition/analysis] The opening: the first recorded data point in the Profile's time-sensitive evolving database (its study = Auction Market Theory); classify as within balance (inside the previous day's range) or out of balance (outside) — a matter of degree: an open four ticks below yesterday's high is still in balance but raises odds of trading out of balance to the upside or rotating toward the previous day's low.
- [rule/entry] The more out of balance the open, the greater the opportunities and the greater the odds the other timeframe is responsible; remaining within balance limits traders to much smaller opportunities and usually signals day-timeframe domination.
- [figure/analysis] (inferred) Figure 7.10: U.S. Dollar Index chart (as of December 21, 2012) annotated with excess lows/highs, the bracket that developed after the nonlinear early-September 2012 break, and the destination trade to the range bottom.

### p.341 (actionable)
- [rule/entry] Trends: the definition of a trend depends on your own timeframe; at minimum trade with the direction of the short-term trend; counter-trend trades require good trade location and must work quickly — trade location is the best risk control available.
- [setup/analysis] Dollar Index example, points 1-2: the current bracket evolved from the nonlinear early-September 2012 break — such breaks/rallies often define the extremes of subsequent brackets (initial range validated from Excess Low 2 to Excess High 3); the excess low formed when price probed below the prior four weekly lows and found aggressive opportunistic buyers — a downside breakout failure, often a strong change signal and attractive trade location.

### p.342 (actionable)
- [rule/analysis] Dollar Index points 3-4: the short-term up auction ended at Excess High 3 (excess marks the end of one auction and the start of the next); the weekly bars one-timeframed higher until that excess — respect the one-timeframing direction and in most instances trade with it (one-timeframing occurs in all timeframes); the excess high then began a new auction to the downside (Short-Term Trend 4).
- [rule/exit] Point 5: destination = the prior excess low at the bottom of the trading range; approaching it, risk for shorts increases and the odds of remaining profitable deteriorate; momentum traders often get caught because momentum is highest at excess lows/highs — excess is mostly the result of momentum traders taking the auction to extremes and is identified only after the fact, when the innovator opportunistically fades the laggards.
- [checklist/analysis] Point 6 + pin exercise: on the daily Profile, place a green pin for each buy and a red pin for each sell; a majority of pins within the fattest portion = trading with the majority (no edge, unlikely profitable); too many green pins near the top and red pins near the bottom = laggard trading, likely whipsawed.
- [figure/analysis] (inferred) annotated U.S. Dollar Index chart continuing the Figure 7.10 trend/bracket example (excess markers, short-term trend, and destination).

### p.343 (actionable)
- [checklist/analysis] Daily perspective routine: determine the nature of existing trends, which timeframe is dominating, whether the open is in or out of balance, and the opportunity each reveals — trade location, potential visual destinations, and evolving structural cues.
- [principle/psychology] Positive cognitive dissonance: a market rising without confirming structure and volume makes the eventual downside opportunity better; the trend may be your friend, but recognizing when it is ending affords the best trade location.

### p.344 (actionable)
- [principle/analysis] Bond example, lesson 1: markets continually auction high-to-low and low-to-high; an excess high completes one auction and begins a new one — always ask whether the current auction is completed; excess is one way an auction ends, but auctions can also be temporarily suspended by inventory getting too long/short, producing short-term counter-auctions ("the market has to take care of current business first").
- [rule/analysis] Lesson 2: an excess high followed by a gap lower signals a total reorientation in thinking and in the market's perception of value; a gap is another form of excess, and the excess-high-plus-gap combination deserves respect.
- [rule/analysis] Lessons 3-4: a short-term counter-auction may mark a suspended intermediate-term auction (no certainty until after the fact — assess the odds); a clear excess low then reconfirms that excess and balance are the two most powerful trading concepts.
- [rule/analysis] Lessons 5-7: after the excess low the market begins one-timeframing higher — it is generally financially dangerous to trade counter to one-timeframing; an excess high forms, then an inside day (a form of balance) — the general trading rule is to go with any breakout from balance, which marks the start of a new auction; footnote: two similar weekly lows lacking excess = a poor/unsecured low on the daily bar chart.
- [figure/analysis] (inferred) Figure 7.11: Treasury bonds daily bar chart annotated with the numbered auction sequence — excess high, gap lower, counter-auction, excess low, one-timeframing, excess high, inside day.

### p.345 (actionable)
- [rule/analysis] A poor (unsecured) low — formed without excess, without aggressive buying — implies it will likely be revisited or repaired at some point; recording and carrying this information forward matters, and the market's best opportunities are often hidden in such subtleties of market-generated information.
- [setup/analysis] Two suspected causes of the bond rally: (1) the market had gotten extremely short after the excess high, (2) the Federal Reserve reaffirmed support for bonds by keeping rates low; each day's low formed in the initial 30-minute Y period, revealing the attempted direction was up.
- [definition/analysis] The core daily question: what was the market trying to do, and how effective was the effort?
- [figure/analysis] (inferred) Figure 7.12: daily bond chart with the prior excess high marked, showing the rally with Y-period lows and weakening structure.

### p.346 (actionable)
- [rule/analysis] Judging effort: a solid attempt higher shows value developing higher and more elongated Profiles, with most prices attracting no more than five or six TPO prints; in this example some prices drew as many as 10 letters (a lot of time) — structural weakness; session length (bonds/stocks vs shorter-session markets) affects the analysis.
- [rule/exit] On a solid day the market is more likely to settle near the higher end of the range; here the last two days' settles were well off the highs — a warning.
- [rule/analysis] Trade value, not opinion: value developed higher each day, so do not fade it regardless of your long-term view (larger auction down, temporarily suspended; rally was short-covering plus Fed/FOMC-related momentum buying).
- [setup/analysis] Price vs structure: price and value both rose, but the Profiles revealed slowing momentum — upside-continuation odds weakening, reversal odds increasing; the break starting Friday, December 7, 2012 took the market down approximately $5,000 per contract over six days to a new excess low, and the earlier suspended auction was revisited and repaired.

### p.347 (actionable)
- [principle/psychology] Imagination: if you cannot imagine what might occur, you will not recognize opportunities as they arise — the failure mode is taking small profits and fading larger opportunities, netting losses when a large profit was available.
- [figure/analysis] (inferred) chart page accompanying the bond-auction example (Figure 7.12 sequence).

### p.348 (actionable)
- [rule/analysis] False certainty: price-only confidence breeds overconfidence; nonlinear auctions strike when the illusion shatters — on Thursday evening, December 20, 2012, the S&P briefly traded limit down; the pre-market note had flagged underlying structure and "Thursday's anomalies" — an odds-based (not predictive) warning that the odds of holding long inventory were extraordinarily high.
- [definition/analysis] Anomaly = a single price or price level that lacks symmetry — an unusual structural arrangement in the Market Profile; anomalies represent structural weakness, and learning to spot them is the first step to using the information.
- [figure/analysis] (inferred) Figure 7.13: Market Profile for Thursday, December 20, 2012, showing a single-price anomaly, a price-level anomaly, and a series of poor lows.

### p.349 (actionable)
- [rule/analysis] Tail context: longer timeframes show their aggression through single-print buying/selling tails on the highs and lows; when tails are nonexistent the structural extremes lack excess — in the S&P case, no buying tails for three successive days indicated domination by short-term weaker-hands traders who impulsively liquidate and reverse at the first sign of a problem.
- [rule/risk] Risk scaling of poor extremes: a single poor low is one data point deserving limited attention; multiple poor lows represent exponential risk to holders of long positions.
- [figure/analysis] (inferred) Figure 7.14: chart of the S&P trading limit down — the exponential risk of stacked poor lows (no excess) playing out.

### p.350 (actionable)
- [principle/analysis] Market logic can supersede all other analysis: before the overnight limit-down, short-term traders afraid of missing the anticipated post-fiscal-cliff rally couldn't buy enough, then paid a severe price and whipsawed themselves reversing; also read what DIDN'T happen — a negative Monthly Jobs Report that fails to push the market down means the market will likely rally.
- [principle/analysis] The Market Profile is a valuable analytic tool but should not be employed in a vacuum.
- [rule/entry] We are all day traders on the day we enter and exit: the initial entry influences all subsequent actions; fear of missing out at the open produces impulsive trades, which seldom work out.
- [rule/entry] Opening continuum: within-balance opens = limited opportunities, wait for better trade location; the closer the open to the center of the previous day's range, the lower the odds you need to trade early; the closer to the previous day's extremes, the more likely early entry benefits you; the more out of balance relative to center, the greater the opportunities.
- [rule/analysis] Gaps: attractive opportunities usually develop around gap opens — the ultimate out-of-balance experience; the bigger the gap, the smaller the odds it fills during the current day (counterintuitive but consistent: the bigger the gap, the more likely longer-timeframe traders are caught wrong and must trade in the gap's direction to adjust inventory).

### p.351 (actionable)
- [principle/psychology] Closing charge: free yourself from attachment to desired outcomes to see the world as it really is; convert insights into instincts in the kiln of experience; holding the big picture while participating in the daily minutiae is the hallmark of a professional trader.

### p.352 (actionable)
- [definition/analysis] Value area = the region of greatest trade facilitation and value acceptance in the day timeframe — the price region where 70% of the day's volume occurred; computable from actual price/volume or approximated with TPOs when volume is unavailable.
- [rule/analysis] Volume value-area algorithm: start at the price with the greatest volume; compare the summed volume of the two prices above it vs the two below it; the larger dual-price total joins the value area; repeat (next pair up vs next pair down) until 70% is reached. Worked example: highest volume 22,168 at 96-12; two prices above totaled 34,491 vs 43,773 below — the lower total was added first.
- [figure/analysis] (inferred) Figure A1.1: volume value-area calculation table — prices with volumes and dual-price pair comparisons building the 70% area around 96-12.

### p.353 (actionable)
- [rule/analysis] TPO value-area algorithm: count total TPOs including single prints; take 70% of that number; examine the two prices above and below the longest line and add whichever pair has more TPOs; continue until 70% of TPOs are included; only the closest price is used if it alone fulfills the 70% requirement.
- [table/analysis] TPO example: total TPOs = 78 → 70% = 54.6 → 55; TPO value area 99-21 to 99-28 (73%); for comparison, the volume-based value area was 99-20 to 99-30.

### p.354 (skipped: blank)

### p.355 (actionable)
- [principle/analysis] Volume validates opportunity — constantly ask whether volume is validating the current market direction; volume profiles (distinct from Market Profiles) show exact volume (including relative volume) at each price and exact contracts for the entire session.
- [definition/analysis] The three auction components restated: price advertises all opportunities; time regulates all opportunities; volume measures the success or failure of advertised opportunities.
- [rule/analysis] What the volume profile does NOT show matters more to the author's trading than what it shows: the ambiguous combination of time + volume gives the most timely insight — a price that is not accepted over time is, in fact, rejected.

### p.356 (actionable)
- [rule/analysis] Time-pressure psychology: a stalling trade breeds serious doubt; the late pit-session liquidation or short-covering rally may reflect day traders' time running out as much as lack of volume — most likely a combination of both.
- [rule/analysis] Single-price-level volume distortions: the previous day's high/low, the overnight high/low, the opening, and halfback attract above-average absolute volume but appear more important than deserved on an absolute basis — view volume relative to time to smooth these prominent levels.
- [figure/analysis] (inferred) Figure A2.1: volume example chart showing volume-by-price with distorted high-volume readings at static reference levels.

### p.357 (actionable)
- [rule/analysis] End-of-day vs ongoing volume: a market often develops a day's direction/tone that is not volume-confirmed even as the auction continues to the close; the movement is frequently corrected the following day for lack of volume — the effect of a low-volume move is delayed, not absent.
- [definition/analysis] Anomalies (Appendix restatement): a single price/level lacking symmetry creating an unusual Profile shape = structural weakness; anomalies are created by a combination of time and price, so they may not show up on volume profiles — which instead flag false anomalies at static references like the prior day's high/low; weak points are often revisited during the current or following session.
- [rule/analysis] Market Profile volume estimation: price × time (more TPOs left-to-right = higher estimated volume); imperfect but superior insight to volume in a vacuum — use it to answer: is volume being distributed within a rotational market or as part of a trend?

### p.358 (actionable)
- [rule/analysis] Start a NEW Market Profile whenever you think a new directional auction is underway — this lets you compare new volume to old volume within the context of distinct directional movements.
- [figure/analysis] (inferred) Figure A2.2: TPO Profiles displayed next to volume profiles for the same market/same day — the two chart types diverge in ways that reveal time-based structure.

### p.359 (actionable)
- [checklist/analysis] Beyond volume, evaluate: value development (higher/lower/overlapping), which timeframe is in control (paramount), rotational trading day vs trend day, one-timeframing, short covering, long liquidation.
- [principle/analysis] Author's conclusion: favor the Market Profile's evolving multidimensional structure juxtaposing volume and time — it smooths aberrations from high volume at the opening price and static references (prior pit high/low, overnight high/low); compare volume profiles and Market Profiles side by side, record observations, and interrogate the ambiguity to identify change before the laggards turn opportunity into consensus patterns.

### p.360 (skipped: blank)

### p.361 (skipped: suggested readings/bibliography)

### p.362 (skipped: suggested readings/bibliography)

### p.363 (skipped: about-the-authors)

### p.364 (skipped: about-the-authors)

### p.365 (skipped: index)

### p.366 (skipped: index)

### p.367 (skipped: index)

### p.368 (skipped: index)

### p.369 (skipped: index)

### p.370 (skipped: index)


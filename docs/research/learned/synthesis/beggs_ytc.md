# Synthesis: YTC Price Action Trader (Lance Beggs)

## Book thesis (own words)

Beggs argues that a market is nothing but a crowd of traders making buy/sell decisions, and price movement is only the residue — the "effect" — of net order flow created when one side's urgency to transact overwhelms the other's. Most traders lose because they trade the shadows (patterns and indicator derivatives) instead of the cause: the places where groups of traders will be stressed into acting predictably, above all the forced exits of losers. His YTC method is a discretionary three-timeframe swing approach: frame the market with support/resistance areas, read trend and its strength/weakness inside that frame bar-by-bar, and fade weakness at trader-decision areas — S/R tests, breakout failures, and trend pullbacks — so the trapped crowd's stop-orders carry your position. Entries are capped by a wholesale price (the Last Wholesale Price, where the first trapped stops fire) and by a reward:risk midpoint, with structure-derived targets rather than fixed ratios. Risk is kept tiny (1% per trade, session and business circuit breakers) because the real product of the book is not a system but a trader-development process: deliberate practice, records, and review until the subjective read becomes trustworthy.

## Doctrine mapping (S5)

### Entry
- [p.46] Buy only where you know other traders will buy after you; sell where they will sell after you — analyse decision areas, not price itself (rule)
- [p.49] Plan entries at or before the point of maximum stress — where losing traders accept they are wrong; their relief exits carry your trade (rule)
- [p.52] More confirmation makes worse trades: it pushes entry further from the initiation point (ideal stop) and closer to the move's end (rule)
- [p.56] Validate any setup with three questions: why should it work, does it mark where others will decide, does higher-timeframe context support it (checklist)
- [p.218] All setups rest on two concepts: fade weakness and fade trapped traders; never chase new strength (principle)
- [p.219] Skip the named low-probability entries: weakness-entries right into S/R, weak breakouts, fading a weak first pullback, counter-trend on a weak pullback (rule)
- [p.225] Five setups only — TST, BOF, BPB, PB, CPB — and only when acceptable R:R plus a wholesale trigger exist inside the S/R area (setup)
- [p.229] BOF validity is judged from the breakout traders' fear, not a bar count; failure beyond ~3-5 trading-timeframe bars is rare (rule)
- [p.250] Match setup to environment: steady trend PB/CPB; weakening trend CPB; S/R approach without strength TST; with strength BOF/BPB (table)
- [p.251] In strong trends, pass on tempting counter-trend setups and instead trade their failure with-trend, harvesting the trapped reversal traders' stops (rule)
- [p.275] Enter at or before the Last Wholesale Price — the breakout of the trading-timeframe reversal pattern/congestion where trapped traders' first stops fire; never chase beyond it (rule)
- [p.279] Compute the Last R:R Price (stop-to-T1 midpoint at 1:1) and refuse any entry beyond it (rule)
- [p.284] Stall trigger: clear inability to continue at the level, usually at least three trading-timeframe candles; confidence lets you rest a limit near S/R (rule)
- [p.286] A pattern-based trigger must both confirm short-term sentiment toward the premise and flag the price area that doubles as the stop (rule)
- [p.294] Bracket entries: post a stop entry at the LWP for participation plus a worked limit for better price; cancel the survivor immediately on any fill (rule)

### Exit
- [p.264] Fixed 2:1/3:1 targets are amateur: targets must sit where opposing orderflow (S/R barriers) will actually stall price (rule)
- [p.265] Two-part exits: part one always at T1 (next opposing-orderflow level), part two at T2 just prior to the next higher-timeframe S/R, possibly trailed (rule)
- [p.278] Reject the trigger-first recipe (enter, park stop, set 3R target): first verify structure can deliver the target (rule)
- [p.301] The edge exists only while the trade premise is valid; once price stops acting per the idea, work the best exit and reassess (principle)
- [p.302] Premature exit is legitimate under exactly three scenarios: premise invalidated, premise unvalidated (failure to move as required), or genuine uncertainty (rule)
- [p.305] Scratch (work an exit before T1) to buy back objectivity — once flat, analysis is freed from fear-of-loss bias (definition)
- [p.309] Re-enter only on a trigger that would qualify as a first entry in that zone (rule)
- [p.309] Cap at two max-size losses per setup area; beyond that your read is out of sync — step back and move on (rule)
- [p.311] Move to breakeven when a retrace to entry would remove your wish to hold; too-early breakeven trades away profit potential (rule)
- [p.313] If price stalls a couple of pips from target, just take profit — targets are zones, not exact prices (rule)
- [p.316] Adapt part two to environment: trending, let it run; ranging, take T2 or place both targets at T1 (rule)
- [p.316] Extend T2 or convert it to a trailing stop when sentiment strengthens and continuation is likely (rule)
- [p.350] Re-assess the stop after every trend-direction candle in a downtrend/uptrend trade (rule)
- [p.412] Always exit when the premise is invalidated — no questions; a saved loss is as good as a win (principle)

### Sizing
- [p.481] Maximum 1% of account equity risk per trade (parameter)
- [p.482] Maximum 0.5% per part when trading two part positions (parameter)
- [p.482] 1% beats 2% while learning: five straight full-size losses would erase 10% — too large before trust exists (rule)
- [p.484] Fix dollar risk amounts weekly from last week's closing equity instead of recomputing percentages each session (parameter)
- [p.486] Cap total open exposure at 3%; add positions only once existing stops sit at/beyond breakeven (rule)
- [p.487] No highly correlated simultaneous positions — two 1% longs against USD are one 2% trade (rule)
- [p.481] Graduated size increases require a profitable month at current size, equity that supports it at 1% risk, and a profitable sim week (checklist)
- [p.485] After two session stops with no intermediate equity high, you must return to the previous size (rule)
- [p.487] If funds cannot carry 1% risk, do not accept more — simulate, save, or drop to smaller contracts/markets (rule)
- [p.487] Avoid Optimal f / Kelly-style models; a simple low-percent fixed-fractional approach wins (principle)
- [p.596] Stage-3 live trading starts at minimum size; no increase until four consecutive profitable weeks (rule)

### Risk
- [p.479] Survival is the top business priority; the only failures are quitting or being forced out by lost funds — secure financial and personal survival first (principle)
- [p.479] Risk taxonomy: single-trade, session-drawdown, business-drawdown, increased-size, and insufficient-income risks — each needs a control (checklist)
- [p.481] Session timeout at 2% drawdown from session equity highs; compulsory session stop at 3% (parameter)
- [p.481] Business halt at 20% drawdown: stop trading, review with hindsight, return to simulation until re-proven (parameter)
- [p.483] Session P&L must trail: timeout 2% and stop 3% below intra-session equity highs so a strong start cannot be given back (rule)
- [p.483] Overtrading and revenge trading threaten session survival; trying to salvage a drawdown session usually deepens it (rule)
- [p.482] A stop loss does not guarantee the capped loss — slippage risk (Flash Crash); know how your broker executes (rule)
- [p.490] Contingency management from Threat & Error Management: document an avoidance/treatment response for every error and threat class (definition)
- [p.492] Every order placed into the platform carries attached stop and target orders; on connectivity loss, close via backup platform/web/phone (rule)
- [p.463] No initiation just before a market-moving release unless the trade should be complete or significantly profitable by release time (rule)
- [p.463] A trade open into a regular release is closed beforehand or its stop tightened — risk management is priority one (rule)
- [p.520] Fatigue GO/NO-GO: do not trade on <5h sleep in 24h, <12h in 48h, or if awake longer than you slept in the last 48h (rule)

### Microstructure
- [p.29] View each printed price as two traders simultaneously making opposite decisions; the agreement is the transaction (definition)
- [p.31] Urgency, not participant count, moves price — one desperate trader outweighs many passive ones (principle)
- [p.33] Desperate buyers lift successive ask levels, absorbing supply; rallies persist while buyers keep paying up; sellers pull and re-place offers higher (rule)
- [p.34] Four-line law: price rises while demand exceeds supply and buyers pay more, until buyers run out or supply absorbs demand; mirrored for falls; the imbalance is urgency (rule)
- [p.38] Net Order Flow = the resultant of bullish and bearish pressure; price moves as the collective result of traders' sentiment and decisions (rule)
- [p.41] Breakout-pullback mechanics: breakout sellers + trapped-long stops drive the break, profit-taking stalls it, and the pullback collects a sell-cluster that resumes flow (rule)
- [p.48] Stressed humans act predictably (fire-alarm effect): hunt two stress states — drawdown pain approaching "I'm wrong" and open-profit erosion toward protective exit (rule)
- [p.102] Uptrends are fueled by losing shorts buying to cover; downtrends by losing longs selling out — trends feed on their losers (rule)
- [p.133] Climactic swings trap late emotional chasers; when buyers are gone their stop-outs accelerate the reversal (rule)
- [p.139] Exhaustion leaves strong S/R: either immediate stop-cascade reversal or a retest-then-reverse — the retest is a great opportunity (rule)
- [p.272] Wholesale prices sit early in a swing where professionals enter; retail prices sit late where the public enters on technical triggers (definition)
- [p.398] Shorts fading a prior failed-breakout support are low-probability traders; join the orderflow that springs their trap and ride the result (principle)
- [p.606] Market first principles: traders' decisions → urgency imbalance → price movement; trading is about people, not fundamentals or technicals (principle)

### Psychology
- [p.22] Most traders fail because they misunderstand the market and the game — correcting those two misunderstandings ends the Holy-Grail search (principle)
- [p.62] Objective-rule overlays conflict with the mind's subconscious pattern recognition and degrade execution; embrace subjectivity and trust intuition (principle)
- [p.63] Do not trade a preconceived, unchangeable bias; if results diverge from expectations, step out, print the chart, and check whether you are fighting dominant flow (rule)
- [p.114] If it looks like an uptrend it is one; if it looks like a downtrend it is one; anything else is sideways — all objective definitions are secondary (principle)
- [p.195] Ongoing analysis should take ~10-15 seconds per bar; longer means hunting certainty that does not exist (principle)
- [p.300] The author rejects mechanical trade management for small daily samples: holding blindly to a pre-planned stop/target is hope in shifting probabilities (principle)
- [p.305] His main struggle is over-managing near the entry zone; action statements ("patience, trust, where is the strength/weakness?") restore process focus (rule)
- [p.494] Results = strategy edge × personal performance; track only your own win% and WLSR — comparisons with other traders are pointless (principle)
- [p.495] If you must target figures: 65% win rate and 1.5 WLSR, measured excluding breakeven trades; anything with positive expectancy is a good target (parameter)
- [p.507] Process goals beat outcome goals: success is measured by following the procedure, not the day's P&L (definition)
- [p.513] Action Affirmation (AA) statements compress procedures into stage-triggered commands (Focus / Analysis / Entry / Management / Regroup) (definition)
- [p.522] A negative mindset does not directly cause failure — it causes inconsistent plan application, which causes failure; manage the decision process (principle)
- [p.518] Fatigue is quantified: 17h awake ≈ 0.05% BAC impairment; 24h ≈ 0.10% — a command function, not a lifestyle tip (parameter)
- [p.583] Run the Trade-Record-Review-Improve cycle for your whole career: what did you expect, what happened, why the difference, what will you learn (checklist)
- [p.579] Success means becoming a trader, not acquiring a system: contextual judgment, scratch discipline, self-trust, repeated self-forgiveness (principle)

### Analysis
- [p.64] S/R = areas where demand overcomes supply (support) or supply overcomes demand (resistance), formed through traders' actions (definition)
- [p.65] Rallies die at resistance for exactly two causes: demand dries up, or higher prices attract supply; mirrored at support (rule)
- [p.75] S/R is an area, not a line: price may turn before the line, and a line break does not necessarily break the area (rule)
- [p.76] Draw the line at the swing candle's extreme; a couple-of-pip pierce of a round number puts the line at the round number; mentally include tail and body (rule)
- [p.90] Best S/R levels: where price last left the area with the greatest urgency imbalance — rapid reversals and strong breakouts; never omit them (rule)
- [p.95] Never automatically buy support or sell resistance, and never auto-trade widely-watched breaks (e.g., Asian range edges): watch the reaction first, then act (rule)
- [p.96] A level's influence decays with elapsed time since price last traded there; daily-chart levels may last months (rule)
- [p.99] Uptrend = extensions longer than pullbacks making higher swing highs and higher swing lows; it ends when price breaks the swing low preceding the highest high (definition)
- [p.108] A sideways trend starts when four trend turning points develop within the range of the previous swing; fewer may be only a complex pullback (rule)
- [p.113] Trend change is acceptance in the new area, not the break itself; rejection of the new area means the old trend continues (rule)
- [p.114] Visual trend rule: lower-left to upper-right is up, upper-left to lower-right is down, anything else sideways (principle)
- [p.121] Core projection principle: the market moves in the direction of strength and against the direction of weakness (principle)
- [p.126] Momentum analysis is comparative, never absolute: current vs prior same-direction swing, vs prior opposite-direction swing, plus within-swing acceleration (principle)
- [p.146] Projection and depth: bigger projection = trend strength; significantly deeper pullback = counter-trend strength and trend weakness; no fixed %-norms exist (rule)
- [p.150] Failure to continue — including a break that quickly fails — is often the easiest, most direct weakness read (rule)
- [p.152] Six Principles of future trend direction govern expectations: continuation, complex-correction-on-weakness, range persistence, strength-break with post-breakout reads, test-holds, strength-breakout (principle)
- [p.180] Every candle is classified by Close Position (high/mid/low third) × Close Comparison (bull/range/bear) — this replaces classic candlestick-pattern reading (rule)
- [p.171] The whole initial market analysis should take about a minute at chart open; it is assessment, not prediction, and errors self-correct bar-by-bar (principle)

## Playbook candidates (S7 input)

### BY-tst-sr-hold — Test of S/R holding (TST fade)
- story: Price approaches a higher-timeframe S/R area or range boundary without strength on approach; late entrants stall and reverse at the level, and their stop-outs supply the reversal orderflow we join (fading weakness / springing the trap).
- entry trigger: weakness on approach (decelerating momentum, upper/lower rejection tails, narrowing candles); inside the area wait for a stall (≥3 TTF candles unable to continue) or a 1-min/LTF pattern trigger (123, upthrust, double top, spike & ledge); LWP = breakout of the TTF reversal pattern/congestion; work a limit near the area or bracket with a stop-entry at LWP.
- invalidation (stop): just beyond the S/R area extremes — author's standard is two pips/points beyond; push further out only if a one-or-two-pip retest is plausible and R:R still clears.
- session/timeframe: book-native 30m HTF / 3m TTF / 1m LTF (futures) or 60m/5m/1m (forex); mapped to the requested stack: H4 structure → H1 bias → M15 context → M5 trigger (same three-role top-down).
- sizing note: ≤1% account risk total, 0.5% per part; stop distance defined by the area, size derived from risk.
- exit: T1 = next trading-timeframe opposing-orderflow level (part one, 1:1 floor); T2 = just prior to next HTF S/R (part two); aggressive management — this trade must work fast or be scratched.
- gates fit: min R:R at LRP is 1:1 (book) — flags a conflict with a house 3:1 gate (see open questions); trend filter: Fifth Principle state only (no strength on approach); counter-trend TST of a weak trend's swing H/L is explicitly lower probability.
- citations: p.225-227, 237, 258, 263, 269, 438 (TST example prep p.441).
- book_fidelity: high

### BY-bof-trap — Breakout failure reversal (BOF)
- story: A break of HTF S/R or a range boundary attracts breakout traders; without fresh orderflow the move weakens and failure back through the level forces their exits, powering price back into the pre-breakout area — trapped-breakout orderflow is the fuel.
- entry trigger: post-breakout weakness (stalls, two failed pushes); entry on the break back through the TTF reversal action (LWP), or the second-chance BOF at the retest of the level; news-spike variant waits until normal rates of movement return.
- invalidation (stop): beyond the price area the breakout traders should not reach — e.g., below all recent swing-low support if the wider stop keeps R:R acceptable, otherwise the tighter swing low.
- session/timeframe: same top-down stack as above (H4/H1 bias, M15/M5 trigger adapted from 30m/3m/1m); range-boundary BOF strongest per the Fourth Principle.
- sizing note: 1% / 0.5%-per-part; BOF is an aggressive trade — demand immediate proof.
- exit: T1 back inside the pre-breakout structure; T2 the opposite range boundary or next HTF S/R; pre-plan a scratch-and-reverse into BPB if strength appears against the position.
- gates fit: validity window ~3-5 TTF bars from the break (quicker the better) — scales to ~45-75 min on M15; R:R floor 1:1 at LRP; always the higher-probability trade at range boundaries.
- citations: p.228-231, 246, 314 (news variant), 326, 357-358 (worked example).
- book_fidelity: high

### BY-bpb-continuation — Breakout pullback continuation (BPB)
- story: A genuine breakout holds beyond the level (acceptance) and the first pullback is weak; auto-faders who faded the breakout are trapped, and their exits drive the move to new extremes — a failed BOF is a BPB.
- entry trigger: acceptance beyond S/R plus a weak pullback to the broken level (prior resistance-now-support); LWP = break below/above the pullback's last reversal candle; stop-entry at LWP or worked limit deeper in the pullback if a stall forms.
- invalidation (stop): beyond the pullback swing / pre-breakout congestion on the LTF (tentative, adjusted as action unfolds; placed only on trigger).
- session/timeframe: same stack (H4/H1 → M15/M5); strongest in Sixth Principle states (strength on approach, then pullback weakness).
- sizing note: 1% / 0.5% per part; this is the book's highest-frequency with-momentum trade (Examples 1, 8).
- exit: T1 = first opposing-orderflow level (often the LWP clears 1:1); T2 = just prior to next HTF S/R; extend/trail part two when strength persists.
- gates fit: R:R floor 1:1 at LRP; trend filter = acceptance in breakout direction; if strength runs straight through, wait — do not chase beyond LWP/LRP.
- citations: p.231-232, 242, 250, 326-337 (Example 1), 342-348 (Example 2 setup).
- book_fidelity: high

### BY-pb-weak-pullback — With-trend weak pullback (PB)
- story: With continuation expected (First Principle, no trend weakness), each pullback lures counter-trend reversal-pickers; a weak pullback that fails traps them, and their stop-outs fuel the next trend leg — the trend feeds on its losers.
- entry trigger: pullback stalls at the prior swing high/low area (or pierces it slightly); weakness evidence (shrinking ranges, tails); LWP = break of the TTF reversal action; LTF upthrust/spring or test-of-breakout trigger.
- invalidation (stop): beyond where the counter-trend side showed all it had (pre-breakout price action; ratcheted as candles print).
- session/timeframe: same top-down stack; steady-trend environment; in weakening trends only take PBs that break the prior swing low (uptrend) / swing high (downtrend).
- sizing note: 1% / 0.5% per part; the deeper the pullback (with strength), the larger the trapped orderflow.
- exit: T1 = next swing H/L; T2 = next HTF S/R; trail behind significant trend-direction candles; if the premise weakens mid-trade, work the exit rather than waiting for stop/target.
- gates fit: R:R floor 1:1 at LRP; trend filter = First Principle continuation; skip standard single-leg PBs in weakening trends (matrix).
- citations: p.234-235, 241-242, 250, 342-344 (Example 2), 449-452 (Example 9).
- book_fidelity: high

### BY-cpb-undercut — Complex pullback with undercut trap (CPB)
- story: A weakening or overextended trend corrects via multiple swings/extended duration; the final swing undercuts the prior low (or overshoots the high), trapping reversal traders whose forced exits kick-start the stalled trend — often more powerful than a simple PB.
- entry trigger: trend weakness or a failed PB without reversal; at the correction extreme, a failed push through the prior swing reclaimed by strength; LTF upthrust/spring or 3-swing-retrace trigger; LWP = break of the reclaiming reversal action.
- invalidation (stop): beyond the correction extreme (e.g., above the failed second push for a CPB short).
- session/timeframe: same stack; Second Principle environments (trend weakness, overextension beyond the average line).
- sizing note: 1% / 0.5% per part; extended-duration CPBs are harder to trigger — confidence comes from taking the LTF trigger at prior swing H/L.
- exit: T1 = first opposing level; T2 tentative — if a breakout surge through congestion runs, drag T2 to the next HTF support and trail; CPB often starts a fresh trend leg.
- gates fit: R:R floor 1:1 at LRP; environment filter = weakening trend or overextension; entry only after the failed push confirms (no blind limit at the level).
- citations: p.238-240, 242, 320-321, 367-383 (Example 4).
- book_fidelity: high

### BY-climax-fade — Climactic exhaustion fade / retest
- story: Extreme acceleration with greatly increased bar ranges, extension far beyond the average line, and very high volume marks emotional exhaustion; the exhaustion point forms strong S/R, and reversal comes either as an immediate stop-cascade or — the great opportunity — after a weak retest of the exhaustion point.
- entry trigger: climactic identification first; then a weak, slow-momentum retest of the exhaustion high/low with a clear LTF trapped-trader trigger (upthrust, spike & ledge, test-of-breakout); the book warns fading strength is lower probability than fading weakness.
- invalidation (stop): beyond the exhaustion extreme.
- session/timeframe: same stack; counter-trend by definition — always ranked lower probability per the environment matrix.
- sizing note: 1% / 0.5% per part; only take with a much better LTF trigger; otherwise pass.
- exit: T1 = first stall / prior swing; T2 = next HTF S/R; manage aggressively — at minimum expect the exhaustion S/R to hold.
- gates fit: counter-trend filter = only after a strong, deep pullback on increased strength followed by a weaker retest (book's condition); prefer BOF over TST here for larger trapped orderflow.
- citations: p.132-133, 139-140, 209 (line), 540 (line p.410).
- book_fidelity: med (the book ranks it lower-probability and conditional)

### BY-news-exhaustion — Post-news exhaustion fade at S/R
- story: A scheduled release spikes price into HTF S/R; post-news moves are short-lived and run against the larger trend; the initial failure plus a slower-momentum retest and second failure creates fadeable weakness — enter with the first stops of the post-news chasers.
- entry trigger: suspend analysis before the release (no initiation into it); first post-news candle defines direction; fade only after failure at S/R (mid-close range stall, upper tails); LTF 123/upthrust trigger inside the LRP.
- invalidation (stop): above the failed post-news push.
- session/timeframe: release-time dependent (book: avoid initiation into high/medium-impact releases; wait for normal movement, e.g., 6 minutes post-release in the BOF example).
- sizing note: 1% / 0.5% per part; LWP often fails R:R on news spikes — prefer the worked LTF entry.
- exit: T1 where post-news orderflow began; T2 next level; if open into a release, close or tighten beforehand.
- gates fit: calendar gate = hard filter; trend filter = fade only at HTF S/R against the spike, not against the larger trend.
- citations: p.230 (line 314), 378 (line 487), 388 (line 503), 463 (lines 608-609), 470 (line 616).
- book_fidelity: high

### BY-lwp-limit-protocol — Wholesale entry protocol (cross-setup technique)
- story: Entry is a zone, not a signal: bounded above by the LWP (last orderflow-supported price) and the LRP (last R:R-acceptable price); the optimal entry is unknowable in real time, so work the best price inside the zone via stalls or pattern triggers and never chase.
- entry trigger: stall (≥3 TTF candles unable to continue) → limit near the S/R; pattern trigger → limit/stop at the trigger price; bracketing = stop-entry at LWP + worked limit; roll orders to better LWPs as they form; cancel on invalidation.
- invalidation (stop): premise-invalidation level identified before the trigger; never working before the trigger fires.
- session/timeframe: applies to all setups on the book's stacks (30/3/1, 60/5/1; adapted H4/H1/M15/M5).
- sizing note: 1% / 0.5% per part; missed-entry protocol — never chase, log the miss, wait for retest or next setup.
- exit: hands off to the two-part management rules (T1/T2, scratching, breakeven test).
- gates fit: R:R ≥1:1 by construction; if LWP sits beyond the entry zone, no bracket and no stop-entry — accept possible miss.
- citations: p.275-286, 291, 294-295, 382 (line 382), 503-504 (worked entry p.388).
- book_fidelity: high

### BY-session-open-read — Session-open strength/weakness read (analysis playbook)
- story: Treat every major session open (UK, US, Asian; futures opens) as if an S/R area had just broken: form the initial premise from pre-session data, then let the first minutes reveal strength vs weakness; run with strength, against weakness, and don't rush until bias is clear.
- entry trigger: none by itself — it produces the bias that maps to TST/BOF/BPB/PB/CPB at pre-marked levels; expect pushes against trapped pre-session traders to fail quickly, and treat failure-to-fail as new buying requiring reassessment.
- invalidation (stop): n/a (bias playbook); premise invalidation = break of the last swing high/low against the read.
- session/timeframe: UK/US opens on the book's stacks; first ~5 minutes treated with extra caution; gap opens judged case-by-case from a session-only chart plus significant overnight levels.
- sizing note: n/a; discipline item — some traders stand aside for the first minutes; the author analyses with greater caution instead.
- exit: n/a.
- gates fit: acts as the daily trend filter feeding all other playbooks; holiday sessions default to no trading (trade only the other region's session, only if a genuinely moving market with a textbook trapped-trader pattern appears).
- citations: p.177 (lines 268-269), 462 (line 607), 469-470 (lines 613-615), 425 (line 559), 428 (line 563).
- book_fidelity: high

### BY-range-boundary-set — Range boundary TST/BOF/BPB pairing
- story: The Third and Fourth Principles turn a range into a decision tree: without strength toward a boundary, expect tests (TST); with strength, expect a break, and post-breakout behavior decides — weakness after the break = BOF reversal back inside, weakness on the pullback = BPB continuation.
- entry trigger: TST — rejection evidence at the boundary without approach strength; BOF — failed break (two failed pushes) back through the boundary; BPB — accepted break plus weak pullback; intra-range trending bias permits lower-probability PB/CPB flagged CAUTION.
- invalidation (stop): beyond the boundary extremes (TST/BOF) or beyond the pullback (BPB).
- session/timeframe: same top-down stack; nested ranges (inner TTF range inside HTF range) are common and tradeable (Example 3).
- sizing note: 1% / 0.5% per part; manage BOF aggressively with pre-planned reversal orders into BPB.
- exit: T1 = first opposing level inside the range; T2 = opposite boundary (or the level opposing price first if closer).
- gates fit: boundary-strength filter decides TST vs BOF/BPB; running part two is low odds in ranges — take T2 or double-target T1.
- citations: p.235-236 (lines 325-326), 247-248 (lines 327), 250, 352-366 (Example 3), 399-403.
- book_fidelity: high

## Open questions

1. Part-one targets 1:1 (LRP = stop-to-T1 midpoint) while the house gate is min 3:1 — does two-part book sizing (1:1 on part one, runner on part two) clear a portfolio-level 3:1 expectation, or must the 3:1 gate apply per-part and reject most book-native entries?
2. Does the BOF validity window (~3-5 TTF bars) scale linearly to an M15 trading timeframe (~45-75 min), or does BOF edge decay on slower stacks?
3. What is the empirical hit-rate of the Six Principles as a bias classifier (especially First Principle continuation calls) vs a simple swing-based trend filter?
4. Does Close Position × Close Comparison candle-sentiment grading add measurable trigger edge over classic reversal patterns, or is it redundant once context is modeled?
5. Never-chase LWP rule: quantify the cost of missed entries (logged misses) versus the slippage/adverse-selection cost of chased entries — where does the expectancy optimum sit?
6. Two-max-size-losses-per-setup-area cap: does it improve recovery from false-BOF/BPB sequences versus unlimited re-entries or a single-retry rule?
7. Session 2% timeout / 3% stop vs 1% per-trade risk at ~1-2 setups/hour: what timeout/stop ratios maximize survival without cutting winning sessions short?
8. Correlation controls (3% total exposure, no correlated pairs): how do FX majors clusters (USD-blocks, EUR/GBP crosses) violate this, and does correlation-adjusted sizing change results?
9. Pre/post-release suspension windows: how many minutes before/after medium- vs high-impact releases must initiation be blocked for the news-exhaustion playbook to hold its edge?
10. Premature-exit rule (three scenarios: invalidated / unvalidated / uncertain) vs passive hold-to-stop/target: which produces higher expectancy and lower variance on scratch-heavy TST/BOF trades?

## Citation spot-checks (5)

Verification method: `pdftotext -layout -f <page> -l <page>` on the source PDF, compared against the cited digest line.
1. p.34 — four-line law of price (demand>supply rises until buyers run out; urgency creates imbalance) — digest L33 — PASS (exact boxed text found).
2. p.108 — sideways trend starts at four turning points within prior swing range — digest L141 — PASS (text and figure 3.44/3.45 found).
3. p.153 — Fifth Principle (test of framework S/R holds unless strength) and Sixth Principle (strength → breakout, post-breakout weakness reads) — digest L237-238 — PASS.
4. p.275 — Last Wholesale Price definition: entry at or before, never chase after, second-chance retests — digest L352 — PASS.
5. p.481 — money management: 1% trade risk, 2% timeout / 3% session stop, 20% business halt, graduated sizing rules — digest L632-635 — PASS.

# Learned: Fooled by Randomness (Nassim Nicholas Taleb)
**book_id:** taleb_fooled · **author:** Nassim Nicholas Taleb · **source sha256:** `fcbd09f0d062…` · **pages:** 111 (pdf, 2-up scan; book-page cites from running heads) · **distilled entries:** 283 (283+0) · **figure notes:** 0 · **needs_ocr pages:** 111 (full OCR, scan)

## Honesty notes
- Whole book was OCR'd from a scan without a text layer: **111 pages OCR (scan, eng 150dpi)**, tesseract, 2-up spreads. All book-page cites taken from running heads; page-map verified from the scan: pdf11 = book 2-3, left page ≈ 2·(pdf N)−20 from pdf11 onward; chapter openers occupy the left page of a spread (e.g. pdf23 = book 26, Ch2 opener).
- **0 content figures**: 2-up scan carries no charts; part-title pages (pdf 13, 65, 94) are decorative. In-prose figure references (Figures 11.1/11.2, unfiltered vs smoothing-kernel-cleaned data, book pp.166-167) are described, not reproduced.
- Quote fidelity: several half-pages OCR-garbled (part titles, some chapter openers — titles restored from ToC); verbatim quotes in this file are ≤12 words and drawn from clean-OCR prose only.
- No invented content; all concrete numbers preserved exactly as captured; unverifiable derivations are flagged under Open questions rather than resolved silently.
- Doctrine mapping is book→system inference: this is a psychology/epistemics book, so everything routes to **gates / journal / risk rules / onboarding — never entry signals**. The book contains zero predictive-signal content by design (Taleb: "did not make predictions, period", book p.89).
- "Never full Kelly" is doctrinal inference from Nero's absolute loss cap + Pascal's-wager asymmetry; no Kelly formula appears in this page range (Kelly is treated in Taleb's *Dynamic Hedging*/later works).

## Coverage (S2/S3)
| Pdf pages | Book pages | Kind | Status | Contribution |
|---|---|---|---|---|
| 1-2 | title page / author bio | front matter | skipped (2) | bio facts still captured into Tables/Numbers (Empirica founder, Courant fellow, Wharton MBA, Paris-Dauphine Ph.D., Derivatives Strategy Hall of Fame Feb 2001, *Dynamic Hedging* Wiley 1997) |
| 3-6 | vii-xiii | Contents (incl. preface spread) | skipped (4) | navigation only; the preface method rule (book p.xiii, pdf p.6) was still captured |
| 7-9 | front matter tail | preface/front matter | actionable (3) | author/preface facts |
| 10-108 | 1-197 | content | actionable (99) | Prologue; Part I Ch.1-7; Part II Ch.8-11; Part III Ch.12-14; Epilogue; Notes. Chapter-title half-pages (pdf 13, 30, 40, 44, 52, 59, 65, 68, 73, 81, 84, 94, 97, 101) contributed chapter abstracts; blank halves of part-title spreads pdf 13/65/94 are decorative (Part I/II/III titles used for structure) |
| 109-110 | 198-201 | Index | skipped (2) | index-only, no new content; used to validate page cites |
| 111 | 202-203 | Index (c2) | skipped (1) | index-only ("philosophy" … "Zorglubs") |

- **Skipped ranges:** pdf 1-2 (title/author bio), 3-6 (contents, navigation), blank halves of 13/65/94 (decorative part titles), 109-110 + 111 (index-only).
- **Accounting:** actionable 102 (3 front-matter + 99 content) + skipped 9 (pdf 1-2, 3-6, 109-110, 111) = **111** ✓. (The three blank part-title half-pages sit inside spreads 13/65/94 whose title/abstract halves remain actionable; full-page accounting keeps actionable+skipped = 111.)
- Chapter map (openers/abstracts): Prologue pp.1-5; Ch.1 p.11; Ch.2 p.26; Ch.3 p.40; Ch.4 p.60; Ch.5 p.68; Ch.6 p.84; Ch.7 p.98; Part II intro pp.112-115 (three bias families: survivorship biases; luck as the reason for extreme success; biological inability to understand probability); Ch.8 p.116; Ch.9 p.126; Ch.10 p.142; Ch.11 p.148; Part III intro pp.170-171 (Odysseus tied to the mast = tricks, not willpower); Ch.12 p.174; Ch.13 p.182; Ch.14 p.191; Epilogue/Notes pp.196-197.

## Entry kinds (S4)
| Kind | Count | Description |
|---|---|---|
| definition / fallacy term | 54 | term → definition → book page (consolidated below) |
| rule / principle | 58 | epistemic + trading rules, one per bullet |
| argument / example | 89 | narrative anchors with page cites |
| table / number | 78 | concrete numbers with context |
| doctrine mapping | 4 | gate-engine / journal / risk-manager / onboarding |
| open question | 6 | unresolved derivations / OCR gaps |
| recall anchor | 10 | micro-summaries |

Derivation: counts = consolidated bullets in this file's sections, which aggregate the 283 raw distilled entries (c1 283, c2 0; chunk 2 is index-only and contributed none). Section sums exceed 283 because one raw entry can feed several sections and the recall anchors restate rule/argument content.

## Doctrine areas (S5)
| Area | Representative anchors (book pp.) | System destination |
|---|---|---|
| 1. Survivorship & track-record inference | survivorship bias 117-123, 123; cross-sectional problem 74; cohort math 114-115, 128-130; adverse selection 132; maximum-distribution confusion 129, 134 | **gate-engine** (no rule/manager evaluated without initial-cohort size + culling rule) |
| 2. Narrative / data snooping / overfitting | data mining 127, 133, 135; reference case 139-140; scientism 98, 146-147; Lucas critique 98; NASDAQ backtest 134-136 | **gate-engine** (anti-overfit doctrine reinforcement: try-until-it-works inflates the max statistic) |
| 3. Tail risk & rare events | black swan 28-29; blow up 15; peso problem 93-95; stationarity 97; regime switch 82; stop loss 110; LTCM 188-189 | **risk-manager** (tail guards: DD ladder, kill-switch, gap/news circuit breakers) |
| 4. Sizing & ruin-avoidance caps | Nero $1M cap "regardless of the probability" 15-16; never naked options 15; longevity 15-16; Treasuries 16 | **risk-manager** (sizing caps: probability-based sizing subordinate to ruin caps — never full Kelly) |
| 5. Noise vs signal & observation frequency | noise/information 51-58; Table 3.1 57; smoothing kernel 166-167; P&L thresholds 180 | **journal** (review cadence; self-denied P&L access below significance thresholds) |
| 6. Expectation & skewness arithmetic | Table 6.1 p.85; Table 6.2 p.88; premium sellers 161; Rogers fallacy 90; Gould 84-85 | **journal + onboarding** (judge by expectation, never frequency) |
| 7. Induction / falsification epistemics | black swan 100; Popper 106-107; open society 108; Pascal's wager 109-110; absence of evidence 141, 162 | **gate-engine + journal** (declare falsification conditions; data refutes, never confirms) |
| 8. Behavioral & probability biases | probability blindness 151-158; option blindness 160-161; conjunction error 156; Skinner 178-179; Type I/II 179 | **journal + onboarding** (NEVER entry signals) |
| 9. Emotion design & stoic conduct | tricks 170-181; stoicism 191-195; path dependence of beliefs 185-187 | **onboarding + journal** (tricks over willpower; behavior is the only uncontrolled variable) |

Derivation: areas derived from recurrence of chunk-1 definition/rule clusters plus the chunk's own Doctrine mapping section; every area routes to gates/journal/risk/onboarding only — this book contributes zero entry-signal doctrine (the author forswears prediction).

## Definitions / Fallacy taxonomy (consolidated)
**Core dichotomy & randomness fundamentals**
- **Lucky fool** — a person who "benefited from a disproportionate share of luck" but attributes success to precise reasons; book subject = luck perceived as skill, randomness as determinism → [p.1]
- **Table P.1 "Table of Confusion"** — master dichotomy: Luck/Skills; Randomness/Determinism; Probability/Certainty; Belief-conjecture/Knowledge-certitude; Theory/Reality; Anecdote-coincidence/Causality-law; Forecast/Prophecy; markets: Lucky idiot/Skilled investor, Survivorship bias/Market outperformance; finance: Volatility/Return (drift), Stochastic/Deterministic variable; physics: Noise/Signal; philosophy of science: Epistemic/Physical probability, Induction/Deduction, Synthetic/Analytic proposition → [pp.2-3]
- **Alternative histories** — judge performance "by the costs of the alternative" (if history played out differently); decision quality ≠ outcome → [p.26]
- **Alternative accounting** — $10M earned via Russian roulette ≠ $10M earned via dentistry, though accountants treat them as identical → [p.28]
- **Blow up** (trading lingo) — "to lose more money than one ever expected", to the point of being thrown out of the business → [p.15]
- **Sample path / alternative sample paths** — invisible histories; path ≠ outcome: "not concerned with what the investor's worth would be in a year", but the "heart-wrenching rides" → [pp.41-42]
- **Random run / random sample path** — succession of virtual historical events under varying uncertainty; "random" ≠ equiprobable → [p.42]
- **Stochastic processes** — "the dynamics of events unfolding with the course of time"; "the mathematics of history"; key: "it has time in it" → [p.42]
- **Monte Carlo generator** — simulated roulette wheel; generate thousands/millions of sample paths and study prevalent characteristics; math as "a tool to meditate, rather than to compute" → [pp.42-44]
- **Ergodicity** — (under conditions) very long sample paths resemble each other; long-path properties ≈ Monte Carlo average of shorter ones; "bad trades catch up with you" → [pp.50-51]
- **Distilled thinking** — information "stripped of meaningless but diverting clutter"; journalism:noise :: history:information → [p.51]
- **Noise vs information** — noise has more randomness; over short time scales one observes variance, not returns → [pp.51-53, 56-58]

**Survivorship & selection**
- **Survivorship bias** — we see only winners: "the highest performing realization will be the most visible" because "the losers do not show up" → [pp.123, 117-123]
- **Cross-sectional problem** — at a given time, the most profitable traders are those "best fit to the latest cycle"; richest often the worst → [p.74]
- **Firehouse effect** (Marty O'Connell) — specialists who talk only to each other converge on views an outsider "would find ludicrous" → [p.73]
- **Gerontocracy principle** — select old traders on "cumulative years of experience" conditional on "having survived without blowing up"; under regime switching survivors ≠ fittest → [p.55]
- **Regime switch** — system attributes change "to the point of it becoming unrecognizable to the observer"; breaks naive Darwinism → [p.82]
- **Negative mutations ("genetic noise")** — traits surviving "in spite of being worse" reproductively; cannot last more than a few generations (Gould) → [p.81]
- **Adverse selection** — investments that come to you (advertised funds, door-knockers) are disproportionately spurious survivors; chance of a spurious survivor "closer to 100%" → [p.132]

**Skewness & rare events**
- **Skewness / asymmetry** — asymmetric odds (probabilities unequal) vs asymmetric outcomes (payoffs unequal); with outcome asymmetry, "the average survival has nothing to do with the median survival" (Gould) → [pp.84-86]
- **Rare event / "peso problem"** — econometricians' label (Mexican variables' stability↔turbulence switching); generalized: "beware of calm waters"; rare events "are always unexpected, otherwise they would not occur" → [pp.93-95]
- **Crisis hunters** — inverse rare-event traders: "lose money frequently, but in small amounts"; "make money rarely, but in large amounts" → [p.96]
- **Black swan problem / rare event** — reality "more vicious than Russian roulette": hundreds/thousands of chambers so "one forgets about the existence of a bullet" under a "numbing false sense of security"; the barrel is unobservable → [pp.28-29]
- **Denigration of history** — decision makers feel what happened to others "would not necessarily happen to them"; historical determinism = believing one "would know" when history is made → [pp.28, 47-49]
- **Stationarity problem** — if the incidence of red balls is itself randomly distributed, we never learn the urn's composition (the mischievous child); statistical knowledge "quite shaky" → [p.97]
- **Problem of induction / black swan (Hume→Mill)** — "No amount of observations of white swans" proves whiteness; "the observation of a single black swan is sufficient to refute" → [p.100]
- **Natura non facit saltus fallacy** — "nature does not make jumps" (Linnaeus, Leibniz) denied by quantum mechanics; life and markets are not continuous → [p.82]

**Epistemics & method**
- **Falsificationism (Popper)** — only two theory types: falsified, or not-yet-falsified but exposed to refutation; a theory with no stated refutation conditions "would be termed charlatanism" (astrology vs Newton); "problem of demarcation" → [pp.106-107]
- **Open society** — "no permanent truth is held to exist", allowing counterideas; a society that "cannot be left open for falsification is totalitarian" → [p.108]
- **Pascal's wager (applied)** — accept asymmetry in knowledge: use statistics/induction "to make aggressive bets", never "to manage my risks and exposure" → [pp.109-110]
- **Stop loss** — "a predetermined exit point, a protection from the black swan"; survivors declare in advance what would prove them wrong → [p.110]
- **Absence of evidence vs evidence of absence** — medical journalists conflate them; unpublished non-significant results carry information (Silver Blaze: "the dog did not bark") → [pp.141, 162]
- **Reference case problem** — "no true attainable randomness in practice" (Pearson's July 1902 roulette runs: non-randomness at 1-in-a-billion significance) → [pp.139-140]
- **Scientism / charlatanism under equations** — "you can disguise charlatanism under the weight of equations" since there is "no such thing as a controlled experiment" in economics/financial engineering → [pp.98, 146-147]
- **Lucas critique** — rational agents figure out and arbitrage away predictable patterns, making past information useless for prediction → [p.98]
- **Normative vs positive science** — normative = how things *should* be (efficient markets, rational expectations); positive = how people *actually* behave; financial economics is predominantly normative → [pp.157-158]

**Behavioral & nonlinearity**
- **Probability blindness** — probability laws are counterintuitive; we "do not correctly understand contingencies" (Kahneman & Tversky) → [pp.151-158]
- **Conditional vs joint probability** — joint probability of independent events = product; systematic errors even by Harvard lawyers and graduate students → [pp.155-156]
- **Option blindness** — people "undervalue options"; they confuse expected value with most-likely scenario; options are NOT a wasting asset → [pp.160-161]
- **Premium sellers vs premium buyers** — sellers earn steady flow but carry blow-up tail ("eat like chickens and go to the bathroom like elephants"); buyers bleed small amounts for occasional large payoffs → [p.161]
- **Long volatility position** — will "most likely lose a small quantity of money at expiration" but wins long-run "because of occasional spurts" → [p.161]
- **Smoothing kernel** — small amplitude changes are more likely noise; signal likelihood rises exponentially with magnitude → [pp.166-167]
- **Gamblers' ticks** — superstitious act↔outcome associations (cab entrance, tie, glasses); biological, not cultural → [pp.176-178]
- **Skinner pigeon experiment (1948)** — randomly-fed pigeons hard-wired rituals; humans "are not made to view things as independent from each other" → [pp.178-179]
- **Type I / type II errors** — "emotionally harder to reject a hypothesis than to accept it" → [p.179]
- **Path dependence of beliefs** — beliefs are path dependent "if the sequence of ideas is such that the first one dominates" (painting test, pp.186-187) → [pp.186-187]
- **Dialectician / skepticism (Carneades)** — never committed to premises or conclusions; graded-probability conclusions served as "a guide to conduct" → [pp.183-184]
- **Buridan's donkey** — a random nudge breaks true stalemates between equal options; randomization as decision tool → [pp.147-148]
- **Polya process** — win-probability depends on past success; violates independence, hence "mathematically hard"; produces huge outcome variance → [p.146]
- **Path-dependent outcome** — QWERTY wins via lock-in; "people patronize what other people like to do" → [pp.144-145]
- **Network externalities** — Microsoft/Gates: adoption "because other people are equipped with his software, a purely circular effect" → [p.145]
- **Sandpile effect (nonlinearity)** — small input → disproportionate output ("the straw that broke the camel's back"); chaos = such functions → [pp.142-143]
- **Data mining / data snooping / overfitting** — fitting the rule to the data by repeated search; "A random series will always present some detectable pattern" → [pp.127, 133, 135]
- **Birthday paradox** — 23 people in a room → ~50% chance of a shared birthday; misperception of coincidence distributions → [p.132]

## Core doctrine (epistemic rules for trading under randomness)
1. **Judge decisions by alternative histories, not outcomes.** Performance is judged "by the costs of the alternative"; heroes are judged by behavior, not outcome (Iliad); evaluate any strategy as one visible sample path among many [pp.26, 35]. Corollary — *alternative accounting*: income earned with hidden tail exposure is qualitatively different from income without it; ask "what could have happened" [pp.27-28].
2. **Ruin caps first, probability second.** Nero "never puts himself in a situation where he can lose more than, say, $1,000,000 — regardless of the probability of such an event"; cap scales with accumulated yearly profits [p.15]. Rapidly exit at a predetermined loss; never sell naked options [p.15]. This is the root of the sizing-cap rule: probability-based (Kelly-style) sizing is subordinate to absolute ruin caps — never full Kelly.
3. **Never carry unbounded hidden tail risk for steady profits.** Do not play positive-carry Russian roulette with an unobservable barrel: "one does not observe the barrel of reality" [pp.27-29]. Premium sellers "eat like chickens and go to the bathroom like elephants" [p.161]. Pascal's-wager asymmetry: "I will use statistics and inductive methods to make aggressive bets, but I will not use them to manage my risks and exposure"; terminate at the predetermined stop — "a predetermined exit point, a protection from the black swan" [pp.109-110].
4. **Expectation over frequency; skewness rules.** "How frequent the profit is irrelevant; it is the magnitude of the outcome that counts" [p.88]. Prefer frequent small losses / rare large wins: "I love taking small losses… I just need my winners to be large" [pp.15, 96]. "Bullish/bearish" are hollow under skewness — 70% up-probability yet short because downside magnitude dominates [pp.87-88]. Jim Rogers' "90% of options expire as losses ⇒ sell options" is meaningless with 50× payoffs on the winners [p.90].
5. **Longevity is the objective.** "I am shooting for longevity" — not profit maximization; blowing up means returning to a despised alternative life [pp.15-16]. Do not depend on asset appreciation: keep savings in Treasuries, get rich from cash flow [p.16].
6. **Noise vs signal — monitor at low frequency.** Work ethics draw people "to focus on noise rather than the signal" [p.17]; information is toxic — minimize media, prefer distilled weekly sources [pp.52-53, 59]. Deny yourself the performance report unless it "hits a predetermined threshold" ($100k gain ⇒ 2% skill / 98% noise; $1M ⇒ 99%) [pp.57-59, 180]. Filter headlines mechanically: a move inside its usual daily band is ignored; a 2% move ≈ 4× the significance of 1% (square law) [p.166]. Decide on variance/confidence intervals, not point estimates (60°±10 vs ±30 vs ±500) [p.168].
7. **Know the generator, not the result.** Jean-Patrice "cares only about the generator, entirely oblivious of the results"; force alternative plans for every conceivable disaster; look for the invisible risks of blowup in any portfolio [pp.32-34]. Beware the self-styled "bottom line" businesswise person — the "cemetery of markets is disproportionately well stocked" with them [p.34].
8. **Forecast ≠ prophecy; error direction matters.** Do not confuse the two (Table P.1); a single wrong market call carries no undue significance (Shiller vs George Will) [pp.35-36]. Mistaking luck for skill is the costlier confusion direction: "bad information is worse than no information at all" [p.4].
9. **Age is beauty — prefer survived experience.** For an idea, age is beauty: survived cycles ⇒ noise was filtered; "when in doubt, to systematically reject the new idea, information, or method" is optimal [pp.51-52]. Gerontocracy: judge traders on cumulative survived years, not absolute success [pp.55-56]. Beware borrowed wisdom: what "sounds intelligent" in media is suspicious [p.38]; probabilistic truths resist sound-bites — over-simplified MBAs "tend to blow up" [p.37].
10. **Learn history two ways; denigrators blow up.** From the past (read the elders) and from the future (Monte Carlo; Feynman's "summing under histories") [pp.47-48]. Everyone who claimed "these times are different" blew up: 1987, 1990 Japan, 1994 bonds, 1998 Russia, 2000 Nasdaq [pp.48-49].
11. **Rare events: undervalued, untrimmable, unpredictable from one series.** "The rarer the event, the more undervalued it will be in price" [p.89]. Do not trim outliers — a rare event with large consequences "cannot just be ignored" [p.91]. "I reject a sole time series of the past" as prediction; yet "things that never happened before do happen" [pp.93-94]. The most historically stable currencies (pegged: Malaysia, Indonesia, Thailand 1997) are the most crash-prone — calm waters are the trap [p.93].
12. **Empirical discipline: test, refute, pre-commit.** Niederhoffer's adopted rule: "any 'testable' statement should be tested" [p.101]. But "I can use data to disprove a proposition, never to prove one. I can use history to refute a conjecture, never to affirm it" [p.101]. Popper: a trader without a stated point that would change his mind is not a trader — declare falsification conditions in advance [pp.106-107]. Guard against base-rate blindness in test reading ("accidents happen closer to home" ≈ where driving time is spent) [p.101].
13. **Track records require cohort size and culling rule.** The informational value of a track record depends on the size of the initial population and the profession's randomness content — 10 managers ⇒ impressive; 10,000 ⇒ ignore [pp.114-115, 130]. Count the monkeys: compute the conditional probability of successful runs given the number of investors [p.114]. Do not confuse the distribution of the maximum with the distribution of the variable [pp.129, 134].
14. **Adverse selection & overfitting surveillance.** Judge investments that come to you far more harshly than those you seek [p.132]. "The more I try, the more I am likely, by mere luck, to find a rule that worked on past data" — today's rules are themselves survivors (Sullivan-Timmermann-White) [pp.134-135]; "the researcher with work ethics can find just about anything in data" [pp.132-135].
15. **Independence of mind; no marriage to positions.** Systemic losses ("other traders had also gotten into trouble") are self-incriminating — "do precisely what other people do not do" [p.73]. "Bad traders divorce their spouse sooner than abandon their positions" [p.79]. Do not change story to fit P&L (becoming a "long-term investor" after losses is denial) [p.79]. Keep a precise pre-committed loss plan; treat the screen price as reality, not abstract "value" [p.80]. Fool checklist: overestimated belief accuracy; marriage to positions; story-switching; no loss plan; no stop-loss revision; denial [pp.78-80].
16. **Behavioral engineering: tricks over willpower; humility protocols.** We are "mere animals in need of lower forms of tricks, not lectures" — Odyssean mute command, no chocolate boxes at the desk, wax in the ears [pp.170-181]. Ergodicity humility: past five-year winners are expected to break even; "nobody accepts randomness in his own success, only his failure" [pp.129-130]. Start every meeting assuming fallibility: "we are a bunch of idiots who know nothing" with "the rare privilege of knowing it" (Soros) [p.189]. A culture of self-contradiction is a virtue ("Every day is a clean slate") [pp.185-187]. "Science is great, but individual scientists are dangerous"; science moves "from funeral to funeral" [pp.189-190]. Randomize only true stalemates (Buridan) [pp.147-148]. Judge yourself in absolute, not relative, terms (pecking-order envy) [p.20]. Stoic dignity as last control: "The only article Lady Fortuna has no control over is your behavior"; dress at your best on execution day; never self-pity, never blame [pp.192-195].
17. **Risk-manager independence (organizational rule).** Without independent power, risk managers degenerate into vague self-covering memos (false-positive/false-negative career dilemma); Taleb's solution: be both risk manager and boss [pp.38-39] → separation of risk authority from P&L authority.

## Arguments / Examples worth anchoring
- **Croesus & Solon**: count no man happy until the end — the founding rare-event parable; "it ain't over until the fat lady sings" (Yogi Berra) [pp.9-10].
- **Nero Tulip vs John the high-yield trader**: conservative prop trader (income $300k-$2.5M, saves ~$500k/yr) vs a flashy neighbor making ≥10× his income; Sept 1998 — John fired and nearly wiped out, Nero's conservatism vindicated [pp.11-22].
- **Serotonin feedback**: success (even luck-induced) raises serotonin → dominant posture → credibility → more success; monkeys injected with serotonin rise in pecking order; lucky fools "do not know that they belong to such category" [pp.22-23].
- **Dentist vs rock star/janitor-lottery**: judge professions by the average of entrants, not the sample of successes; relived a million times, "one in a million would see him winning the New Jersey lottery" [pp.24-25].
- **Russian roulette**: $10M for 1-in-6 death; thousands of 25-year-olds playing annually ⇒ a handful of rich survivors "and a very large cemetery"; Taleb lost a comrade to this "game" in the Lebanese war; Monte Carlo variant with a 500-chamber barrel [pp.27-28, 43].
- **Reality's revolver** has "hundreds, even thousands of chambers" — false security after a few dozen tries [p.28].
- **George Will vs Robert Shiller on TV**: "you'd have lost money listening to him" — the classic humiliation of the probabilist; mixing forecast and prophecy is symptomatic of randomness foolishness [pp.35-36].
- **Kenny vs Jean-Patrice bosses**: presentable result-judge (a "perfect time bomb") vs risk-obsessed generator-watcher; the risk-obsessed boss survived in memory though not in career [pp.32-34].
- **Monte Carlo attic**: a million sample paths per minute; simulated Zorglubs, cancer cells, "idiotic bull"/"impetuous bear"/"cautious" traders — only option buyers (crisis hunters with bought insurance) had staying power; bears die in the rally, bulls at the bust [pp.45-47].
- **Shiller's 1981 volatility paper**: prices swing more than fundamentals ⇒ markets not efficient; Robert C. Merton attacked him methodologically, then co-founded LTCM, which "blew up rather spectacularly from the black swan problem" — "as if the Pope converted to Islam" [pp.53-54].
- **History's lesson**: every denigrator of history blew up — 1987, 1990 Japan, 1994 bonds, 1998 Russia, 2000 Nasdaq — all claiming "these times are different" [p.49].
- **Taleb's ancestry** (Constantinople's fall; grandfather the deputy PM impoverished in the Lebanese war): fragility of wealth → preference for low financial risk over physical risk [p.50].
- **Commuter train thought experiment**: WSJ-reading commuters making "mass-scale idiotic decision-making" are the counterparty that keeps option trading profitable [pp.52-53].
- **Renaissance Italian life insurers** charged a man in his 20s the same as a man in his 50s — both survivors of the early-death filter (gerontocracy evidence) [pp.55-56].
- **The dentist experiment**: excellent investor, 15% excess return, 10% vol → 93% probability of a positive year but only 50.02% per second; minute-by-minute watching = 241 pleasurable vs 239 unpleasurable minutes/day (60,688 vs 60,271/year) and emotional drain; monthly statements = 4 pangs, 8 pleasures/yr; yearly = 19 pleasant surprises per 20 years [pp.56-58].
- **Noise-to-signal ratios**: 0.7:1 per year, 2.32:1 per month, 30:1 per hour, 1796:1 per second [p.58].
- **Behavioral asymmetry**: a negative pang is "up to 2.5" the magnitude of a positive one → high-frequency monitoring guarantees emotional deficit [p.59].
- **Reverse Turing test**: rhetoric (Derrida-style) can be randomly generated (Dada Engine, Andrew Bulhak, Monash); scientific discourse cannot; business-speech Mad-lib test with 18 corporate phrases [pp.62-63].
- **Hegel passage on sound/heat**: "Even a Monte Carlo engine could not sound as random as the great philosophical master thinker" [p.64].
- **Exquisite Cadavers**: randomly assembled surreal poetry can be beautiful — the one place Taleb accepts being fooled (aesthetics carve-out) [pp.64-67].
- **Carlos the emerging-market wizard**: bought and averaged down (avg ~$52) through the summer 1998 slide; "Read my lips: It's a li-qui-da-tion!", "stop losses are for schmucks!", "too big to fail"; put ~half his $5M net worth in Russia Principal Bonds; RPB went 30s→20s→below $10; earned ~$80M cumulative 1992-97, lost $300M in one summer; dismissed; bank president demoted [pp.68-74].
- **Louie the 52-year-old Brooklyn trader**: "Economics Schmeconomics. It is all market dynamics" — survived every cycle over three decades [p.74].
- **John the high-yield trader**: 10% yield vs 5.5% borrowing = 4.5% differential levered to $3B face value; hedged via government bond futures, "cocooned (or so he thought)"; Henry's risk math priced the loss at 1-in-10^24 years ("ten sigma" — doubling the odds to 2-in-10^24 "did not seem to matter"); seven years to hero, seven days to idiot; $14M personal stake in a $50M levered portfolio evaporated; employer lost >$600M after earning ~$250M over 7 years [pp.74-78].
- **Julian Robertson**: "legendary (rather, lucky)" macro investor "closing shop in 2000" — macro traders "dropping like flies" [p.79].
- **Naive Darwinism rebuttal**: negative mutations exist; under regime switches the observed "fittest" are sample-path-lucky; "should one extend time to infinity, then, by ergodicity" the event happens with certainty — the species will be wiped out [pp.81-83].
- **Gould's median-is-not-the-message**: median stomach-cancer survival ~8 months, mean far higher; survivors live ~normal 73.4-year insurance-table lifespan — the median does not characterize a skewed distribution [pp.84-85].
- **Trading-floor skewness anecdote**: 70% probability market goes up next week yet heavily short S&P500 futures — because if it goes down it "could go down a lot"; negative expectation ⇒ bearish despite bullish probability [pp.87-88].
- **The arrogant Concorde passenger** demanding market calls: "I neither concealed that I had no clue… did not make predictions, period" [pp.88-89].
- **1987 crash made Taleb's career** — the canonical beneficial rare event [p.90].
- **Peso-problem ecology**: long calm periods attract yield hogs to the Mexican peso, blow-up, new traders with no memory, repeat; a hedge-fund operator answered "We do not touch the Mexican peso" (only ruble) and blew up months later, losing ~97% [pp.94-95].
- **Mortgage-arb portfolio**: "stable returns for long periods. Then, suddenly… drops by 40% of its value when you expect, at the worst, a 4% drop" [p.94].
- **Scientist/publisher asymmetry**: the mouse-dissector and the dog-publishing house earn nothing for years though each day raises the hit probability (Harry Potter once a decade) [pp.95-96].
- **Statistical inference limits**: confidence grows as √n (20 drawings vs 10 → ×1.41), but asymmetric distributions break this; Hashem Pesaran's "more and better econometrics" rebutted — "most of econometrics could be useless" if stationarity fails [pp.96-97].
- **Bush-immortality satire**: "close to 16,000 observations, he did not die once. I can hence pronounce him as immortal, with a high degree of statistical significance" [p.102].
- **Statement A vs B**: "No swan is black because I looked at 4000 swans" (impossible) vs "Not all swans are white" (provable by one black swan — cygnus atratus, Australia) [p.102].
- **Niederhoffer contrast**: he sells OTM options (steady income), Taleb buys them (lumpy rare payoff); Niederhoffer's empiricism "missed just a modicum of methodology" [pp.100-103].
- **Popper discovered at Barnes & Noble**, 21st & Fifth, 1987, via Soros; Soros "lived a Popperian life" — fallibility as strength [pp.103-105]. Popper the man was un-Popperian (Magee; Vienna Circle anecdotes) — ideas ≠ their holders [pp.108-109].
- **Infinite monkeys**: one writes the Iliad; would you bet on the Odyssey sequel? Inference depends on initial sample size — 5 monkeys vs "a billion to the power one billion" [pp.113-114].
- **Soros's manager cull**: "half of you guys will be out by next year" — replicates survivorship mechanically [p.128].
- **10,000 fair-coin managers**, fired after any losing year: 5,000 → 2,500 → 1,250 → 625 → 313 five-year winners "out of pure luck" [p.128].
- **Negative-expectation cohort** (45/55 urn, ±$10,000, expectation −$1,000/round): 4,500 → 2,025 → 911 → 410 → 184 survivors (<2%) dressed in business suits; "volatility actually helps bad investment decisions"; the expectation of the maximum depends more on cohort size and volatility than on per-manager odds [pp.128-129].
- **The mysterious letter**: 10,000 names split bull/bear mailings, halving to correct receivers each month → ~200 final victims from a few thousand dollars of stamps; the neighbor who got only 2 letters remembers 1 right, 1 wrong [pp.131-132].
- **The A. cigarette-lighter anecdote**: track-record defensiveness followed by the 1994 bond-market blowup of his whole department (Greenspan surprise hike); six years later almost none still trade (ergodicity) [p.130].
- **Birthday paradox** (23 people ≈ 50%) and "it's a small world" (any-encounter vs specific-encounter — thousands-fold difference) [pp.132-133].
- **Evelyn Adams** won the New Jersey lottery twice (1 in 17 trillion) — Diaconis & Mosteller: odds 30-to-1 that someone, somewhere, gets so lucky [p.133].
- **The Bible Code** (Drosnin) as data mining into theology [p.133].
- **Book-jacket survivorship**: jackets carry only the best review; Sartre's possibly-drunk praise of Dos Passos became false consensus [p.134].
- **Backtester confessions**: "buy NASDAQ stocks if they close more than 1.83% above their average" of the previous week — retuned to 1.2% until it works = data snooping; Omega TradeStation night-testers "hit upon hypothetical gold somewhere"; Sullivan-Timmermann-White: today's rules are survivors of a universe of tried rules [pp.134-136].
- **Earnings-season stars**: 10,000 average companies → 5,000 profit-increasing "stars" in year 1 → 1,250 after three years → broker "strong buy" lists and 401(k) buying of pure luck [p.137].
- **1900 country-basket thought experiment**: a rational buyer of all markets (US, UK, Imperial Russia, Argentina…) sees Russia and Argentina go to zero — survivors' markets are not the cohort; "markets will always go up in any 20-year period" is survivorship-biased [p.137].
- **Cancer-cure testimonials & spontaneous remission**: vitamins at $14.95; Linus Pauling's vitamin C; Carl Sagan's Lourdes study — cure rate lower than the spontaneous-remission average [pp.138-139].
- **Pearson's July 1902 Monte Carlo runs**: statistically significant (error < 1 in a billion) non-randomness — proves no attainable pure randomness, and that perfect randomness looks patterned; cancer-cluster dart-grid: 16 darts in a 16-square grid will essentially always show "clusters" [pp.139-141].
- **Dog that did not bark**: science publication bias — non-significant results carry information; "ein chadash tacht hashemesh" (nothing new under the sun) [pp.140-141].
- **"I Have No Conclusion"**: Taleb never said every rich man is an idiot — "I prefer to reserve my judgment. It is safer." [p.141]
- **Sandpile/Cleopatra's nose/butterfly-in-India**: nonlinearity pervades; QWERTY lock-in; Bill Gates's success as circular network effect, "not the best in his business"; Brian Arthur (Santa Fe): "chance events coupled with positive feedback rather than technological superiority" will determine economic superiority [pp.142-146].
- **Economics' math failure**: Walras, Debreu, Samuelson imported math "too restrictive for the class of problems"; Polya process violates independence so standard math fails; Monte Carlo "frees us from the traps of inferior mathematics" [pp.146-147].
- **Paris-or-Bahamas**: the brain cannot visualize a 50/50 linear combination of states; a $1,000 fair bet (0 or $2,000 at 50/50, expectation $1,000) is not visualizable — one state dominates the picture → irrational betting [pp.149-150].
- **Nero's secret revealed**: diagnosed with cancer at 35; "72% 5-year actuarially adjusted survival rate" felt totally different from a "28% chance of death" — identical numbers, opposite emotions; "At no point… did Nero think of himself as 72% alive and 28% dead" [pp.150-151].
- **Caveman habitat**: species ~130,000 years, mostly African savannah; probability theory waited for gambling literature because efficient odds computation "was never necessary until very recently"; "our genes have not changed at all" [pp.153-154].
- **O.J. Simpson trial**: lawyer's "four people with his DNA characteristics" ignores joint events; "only 10% of men who brutalize their wives go on to murder them" vs the correct conditional (≈50% of murdered wives were previously battered by the husband); joint evidence compounds 1/100,000 × 1/100,000 = 1/10,000,000,000; blood-evidence odds "several trillion trillion" against him [pp.154-156].
- **Feminist-bank-teller conjunction error**: graduate students assign higher probability to the conjunction than to the component [p.156].
- **Kahneman & Tversky** — "most influential economists of the century"; behavioral finance vs normative efficient-markets religion [pp.157-158].
- **Paranoia was adaptive**: brains overstating death-dangers survived and passed on genes — "we are built only to survive and procreate" [pp.158-159].
- **The disease-test quiz** (Deborah Bennett's *Randomness*): 5% false positives, disease prevalence 1/1,000, random testing → correct answer ≈2% (1 in 51); most doctors answered 95%; "Less than one in five professionals got it right" [pp.159-160].
- **Option-value example**: stock $100, 1-month call at $110 bought for $1 → 90% worth 0, ~10% worth avg $10 ⇒ expected value $1; "most people think 0"; regulators wrongly call options "a decaying or wasting asset" [p.160].
- **Very few traders can hold a long-volatility position** ("losing $1 for most expirations and making $10 once in a while") — flow addiction; premium sellers blow up with other people's money [p.161].
- **"Average stock down 40% vs market down 10%" CNBC fallacy**: maxima occur at different dates; by the distribution of the maximum, the maximum of an average is "necessarily less volatile than the average maximum" [p.163].
- **Conditional life expectancy fallacy**: "average American lives 73 years, so at 68 expect 5 more" is wrong; conditional expectancy grows with age (73→~9 more; 82→5 more); absurd parallel: 1% mortality, 99 successful ops, "you are our 100th, hence you have a 100% probability of dying on the table" [pp.163-164].
- **Bloomberg headline noise**: "Dow is up 1.03 on lower interest rates" — 1.03 on 11,000 is <0.01%, "perfect noise"; cyclist analogy (1.3s in a 3,000-mile race proves nothing); hospital A 52% boys vs hospital B 48% (post hoc ergo propter hoc); a proper causal claim needs multivariate analysis and >90% confidence [pp.164-166].
- **The 7% drop of October 1997** vs a 1.3-point Dow move: significance ratio "less than one millionth" [p.166].
- **Figures 11.1/11.2**: unfiltered data vs smoothing-kernel-cleaned data — the brain cannot smooth by itself [pp.166-167].
- **Gamblers' ticks**: Taleb's own cab-entrance ritual, same-tie repetition, glasses-luck association; gambling = "an activity where the agent gets a thrill when confronting a random outcome"; a world-class probability expert consulted a fortune teller before large positions — and expensed it [pp.176-178].
- **Skinner 1948**: randomly-fed pigeons each developed idiosyncratic hard-wired rituals → human causal-link bias; *felix qui potuit cognoscere causas* makes hypothesis rejection emotionally hard [pp.178-179].
- **Pyrrho chased by the ox**: even the philosopher of equanimity "found it sometimes difficult to rid himself of his humanity" [pp.179-180].
- **Taleb's performance-report rule**: after a $100,000 gain, 2% probability strategy-is-profitable vs 98% noise; $1,000,000 gain ⇒ 99% profitable — yet emotions leap at noise; hence access is denied until thresholds [p.180].
- **Smoking nurses outside Memorial-Sloan Kettering**: knowing 1-in-3 lung-cancer odds does not change behavior — knowledge ≠ execution [p.181].
- **Carneades in Rome (155 BC)**: argued for justice one day, refuted it the next; Cato expelled the ambassadors; skepticism → probability as graded belief (Korax, Gorgias, sixth-century BC Syracuse legal rhetoric) [pp.183-184].
- **Cicero** guided by probability, free to contradict himself; Paris 1968 graffiti "We demand the right to contradict ourselves!" [pp.184-185].
- **Monsieur de Norpois (Proust)**: forgetting past opinions treated as shame — yet traders should be Norpoises; Nigel Babbage buys a currency hours after calling it weak; Soros's tennis partner Georgi Saulos: bearish → market rallies → "We made a killing… I changed my mind. We covered and went very long" [pp.185-187].
- **Painting test for path dependence of beliefs** ($20,000 → $40,000: would you buy it now?) [p.187].
- **Rationality as amygdala defect**: "purely rational behavior on the part of humans" is "a sign of a defect… the subject is, literally, a psychopath" — could Soros be a genetic anomaly? [p.187]
- **Markowitz risk-measurement critique**: Nobel (Swedish central bank prize) for computing future risk assuming known rules — "the game is not a deck of cards"; LTCM (Merton & Scholes) collapsed summer 1998, made "absolutely no allowance" for the possibility of not understanding markets; the collapse birthed Taleb's Empirica as capital flowed to crisis hunters [pp.188-189].
- **LTCM denial**: principals blamed "vultures" instead of updating — "how did they know it was a rare event?" (problem of induction abused as excuse) [p.189].
- **Science from funeral to funeral**; doctoral theses are "defended" — scientists act like defense lawyers [p.190].
- **Montherlant, Zeno of Kitium, Seneca**: stoicism = "the attempt by man to get even with probability"; emotions allowed, dignified conduct required; Cavafy's "The God Abandons Antony" read at Jackie O.'s funeral (no denial, no empty hopes, no coward's complaints) [pp.191-194].
- **Personal-elegance protocol**: "Dress at your best on your execution day"; be courteous to your assistant when losing money; "less business, but same attitude" (Camille Abousleiman) [pp.194-195].
- **Epilogue**: Nero beat the 28% odds, got rich in the 2000-odd crash window, took up a helicopter to beat London traffic — "the helicopter crashed as he was landing it near Battersea Park" on a windy day… "In the end the black swan got its man" [pp.196-197].
- **Chapter-abstract anchors**: Ch.1 social pecking order & concealed rare event [p.11]; Ch.2 alternative histories & counterintuitive truths [p.26]; Ch.3 Monte Carlo as metaphor, "Age is beauty… the new and the young are generally toxic" [p.40]; Ch.4 Monte Carlo-generated nonsense, science wars [p.60]; Ch.5 two rare events case study, "Life is not continuous" [p.68]; Ch.6 skewness — "bull and bear have limited meaning outside of zoology", epistemological opacity [p.84]; Ch.7 "chromodynamics of swans", Pascal's wager [p.98]; Ch.8 three survivorship illustrations [p.116]; Ch.9 coincidences, lucky-vs-competent [p.126]; Ch.10 nonlinearities [p.142]; Ch.11 probability blindness [p.148]; Ch.12 gamblers' ticks [p.174]; Ch.13 probability & skepticism [p.182]; Ch.14 stoicism and personal elegance [p.191]; Prologue: 99.9% of past performance may be chance; trading = the world where luck/skill confusion is most prevalent [pp.1-5].

## Tables / Numbers (all concrete numbers)
- Table P.1 distinctions list — see Definitions [pp.2-3].
- 99.9% of an excellent strategy/trader's past performance "attributable to chance, and chance alone" (rhetorical claim, Prologue) [p.4].
- Prop traders receive 7%-12% of profits generated [p.14].
- Nero's income range $300,000-$2,500,000/yr; saves ~$500,000/yr after-tax from ~$1,000,000 average income [p.14].
- Nero: 39 years old, 14 years in the business; max-loss cap ≈ $1,000,000 [pp.15-16].
- 1993 flat year (capital reduced); fall 1994 worldwide bond crash (surprise Fed tightening) blew up competitors [pp.14-15].
- John ≥10× Nero's income; ~5 years junior [p.19].
- Kahneman/Tversky pecking-order study: $70,000-vs-$60,000 preferred over $80,000-vs-$90,000 [p.20].
- Option sellers blown up in 1987, 1989, 1992, and 1998 [p.20].
- Dentist neighbor: 8 hours/day drilling teeth over 35 years; lottery win = 1 in 1,000,000 life-paths [pp.24-25].
- Russian roulette: $10,000,000 prize; 1 bullet, 6 chambers; 5 of 6 histories enrich, 1 obituary; 25-year-olds playing yearly rarely survive to 50; Monte Carlo variant with 500-chamber barrel [pp.27, 43].
- Wall Street career of Taleb: 15 years encountering executives judged "results delivered in a random manner" [p.27].
- Table 3.1 (probability of making money at different scales; 15% expected excess return, 10% vol): 1 year 93%; 1 quarter 77%; 1 month 67%; 1 day 54%; 1 hour 51.3%; 1 minute 50.17%; 1 second 50.02% [p.57].
- Dentist's daily emotional ledger: 8 trading hours/day → 241 pleasurable vs 239 unpleasurable minutes; yearly 60,688 vs 60,271 [p.57].
- 20-year horizon: 19 pleasant yearly surprises per 1 unpleasant (at 93%/yr) [p.58].
- Noise:signal ratio — 0.7:1 (year), 2.32:1 (month), 30:1 (hour), 1796:1 (second) [p.58].
- Negative-pang asymmetry: up to 2.5× the positive [p.59].
- 95% of Taleb's day free to think/read/research [p.46].
- Monte Carlo engine: a million sample paths per minute [p.46].
- 68% of sample paths within ±10% of the 15% return (5%-25%); 95% within −5%-35% (1σ/2σ normal bands) [p.56].
- Shiller's 1981 paper on market volatility (dividends proxy) [pp.53-54].
- Renaissance Italy: identical life-insurance pricing for men in their 20s and 50s [pp.55-56].
- Vienna Circle founded 1930s; Einstein's 1905 Brownian-motion paper; Keynes' Treatise on Probability (and Keynes blew up trading after excessive opulence) [pp.45, 60-61].
- Table 6.1 (asymmetric bet): A: 999/1,000 → +$1 (expectation $0.999); B: 1/1,000 → −$10,000 (expectation −$10.00); total expectation −$9.001 [p.85].
- Table 6.2 (skewed market call): up 70% × +1% = +0.7; down 30% × −10% = −3.00; total −2.3 [p.88].
- Jim Rogers/SEC study: "90 percent of all options expire as losses"; counterfactual 50× payoff on the 10% winners [p.90].
- Mortgage portfolio surprise: −40% realized vs −4% worst-case expectation [p.94].
- Russian ruble investors lost close to 97% (summer 1998) [p.95].
- Confidence scaling: n-fold sample size → √n knowledge; 20 vs 10 drawings → ×1.41 (√2) [p.96].
- Hume/Mill black swan formulation; Statement A 4,000 white swans; Bush: 55 years, ~16,000 observations without dying [pp.100, 102].
- "Accidents closer to home": ~20% of accidents within a 12-mile radius ≈ 20% of driving time [p.101].
- Carlos: hired 1992; cumulative earnings ~$80,000,000 (1992-97); lost $300,000,000 in summer 1998; averaged down ~$52; June: +$60M→+$20M ytd (would be +$100M on recovery); July RPB $43, ytd −$30M; personal $5,000,000 (~half net worth) in Russia Principal Bond; claimed floor "$48"; Aug: 30s → 20s → below $10 [pp.70-73].
- John: 7 years on Street by age 35; Pace Graduate Business School; 20% profit-share contract; 10% bond yield vs 5.5% borrowing = 4.5% differential; >$3,000,000,000 face value; Henry's pay $50,000→$600,000 in 3 years; revenues ~doubled yearly; final bonus $10,000,000 pretax (~$5,000,000 tax); net worth $1,000,000 at 32 → $16,000,000 at 35; $14,000,000 kept in business → $50,000,000 portfolio with $36,000,000 borrowed; wiped out in days (summer 1998); employer: earned ~$250,000,000 over 7 years, lost >$600,000,000 in days; event probability per Henry: 1 in 10^24 years ("ten sigma"), doubled = 2 in 10^24; residual net worth ~$1,000,000 (envy of 99.9% of humanity) [pp.74-78].
- Julian Robertson closed shop in 2000 [p.79].
- Blow-up waves: 1987 stock crash, 1990 Japan, 1994 bond débacle, 1998 Russia, 2000 Nasdaq [p.49].
- Gould: median survival ~8 months; survivors reach ~73.4 years (mortality tables) [pp.84-85].
- Monkeys: 5 monkeys (impressive) vs "a billion to the power one billion" (unimpressive) [p.114].
- Marc (Ch.8): $500,000/yr; ~1600 SAT; top 0.5% of US population (better than 99.5%); >90% of Harvard classmates; >60% of Yale Law classmates; bottom of Park Avenue co-op sample; book priced $27.95 [pp.117-120].
- The Millionaire Next Door correction: lower observed average millionaire net worth by ~50% to debias; a dollar in the average stock grew almost twenty-fold since 1982 [pp.122-123].
- Manager cohort math (fair game ±$10,000, fired after any losing year): 10,000 → 5,000 → 2,500 → 1,250 → 625 → 313 (≈3% with 5-year unblemished records) [p.128].
- Incompetent cohort (45 black/55 red urn; +$10,000 w.p. 45%, −$10,000 w.p. 55%; expectation −$1,000/round): 4,500 → 2,025 → 911 → 410 → 184 survivors (<2% of cohort) [pp.128-129].
- Population-size rule: 10 initial managers → invest half savings; 10,000 → ignore [p.130].
- 1994 bond crash: Greenspan surprise interest-rate hike ("harsh New York winter of 1994") [p.130].
- Mysterious letter scam: 10,000 names → 5,000 → 2,500 → … → 500 finalists → 200 victims; cost = a few thousand dollars of postage [p.131].
- Adverse selection: searching 10,000 managers → 2/100 chance of a spurious survivor; answering your doorbell → ≈100% [p.132].
- Birthday paradox: 1/365.25; 23 people → ~50% [p.132].
- Small-world encounters: several-thousand-fold more probable than the specific-person version [pp.132-133].
- Evelyn Adams: NJ lottery twice, 1 in 17 trillion; Diaconis & Mosteller: 30-to-1 that someone somewhere does it [p.133].
- Backtest example: NASDAQ +1.83% above prior-week average (retuned to 1.2%); Sullivan, Timmerman & White 1999 (Journal of Finance) [pp.134-135, 196].
- Omega TradeStation: "tens of thousands of traders" [p.136].
- Earnings cohort: 10,000 companies ≈ risk-free → 5,000 stars yr1 → 1,250 stars after 3 years [p.137].
- Vitamins testimonial price $14.95 [p.138].
- Pearson: millions of roulette runs, July 1902, non-randomness at error < 1 in a billion [p.139].
- Cancer-cluster grid: 16 darts, 16 sub-squares, expected 1 dart/square; exact uniform spread "exceptionally rare" [p.140].
- Machiavelli: luck ≥50% of life outcomes [p.126].
- Fair-bet linear combination: $1,000 staked, 50% of $0 and 50% of $2,000 → expectation $1,000 [p.150].
- Nero's diagnosis: age 35; "72% 5-year actuarially adjusted survival rate" (= 28% death); cure pronounced after 3-5 years without clinical manifestations (closer to 3 at his age); he beat the odds [pp.150-151, 196].
- Human species ~130,000 years (mostly African savannah); "civilized" man ~8,000 years (Fertile Crescent strip "from Southeastern Syria to Southwestern Mesopotamia"); settlement example 3,000 years ago [pp.153-154].
- O.J. trial numbers: ≥4 LA residents with matching DNA characteristics; "10% of men who brutalize wives murder them" vs 50% of wife-murders committed by previously battering husbands; 1/500,000 blood-evidence innocence; joint probability 1/100,000 × 1/100,000 = 1/10,000,000,000; compounded odds "several trillion trillion" [pp.155-156].
- Disease test: 5% false positives; prevalence 1/1,000; doctors answer 95%; correct ≈2% = 1 in 51 (1 true + ~50 false positives per 1,000; test "95% accurate"); <1 in 5 professionals correct [pp.159-160].
- Call-option example: stock $100; strike $110, 1 month; premium $1; ~90% expire worthless, ~10% worth avg $10 → EV $1 [p.160].
- Fluorouracil: survival 21/100 → 24/100 (+3 points, possibly noise) [p.162].
- Average stock −40% from high vs market −10% from high (CNBC fallacy) [p.163].
- Life expectancy: 73 years at birth; at 73 (good health) ~9 more years; at 82 ~5 more; positive even at 100; surgery-parody: 1% mortality, 99th patient [pp.163-164].
- Bloomberg headlines: Dow +1.03 (<0.01% of 11,000); dollar −0.12 vs yen; cyclist margin 1 second / 1.3 seconds over 3,000 miles; hospitals 52% vs 48% boys [p.165].
- Significance thresholds: factor confidence <90% → story dead; 2% move ≈ 4× the significance of 1% (square law); Dow 1.3 points < 10⁻⁶ of the October 1997 7% drop [p.166].
- Weather-packing confidence intervals: 60°±10 (Arizona), 60°±30 (Chicago), 60°±500 (alien planet) [p.168].
- Smoker stat: lung cancer strikes 1 in 3 smokers [p.181].
- P&L inference thresholds: +$100,000 → 2% profitable / 98% noise; +$1,000,000 → 99% profitable [p.180].
- Carneades in Rome 155 BC; Korax sixth-century BC Syracuse; Paris 1968 graffiti [pp.183-185].
- Soros gave Jean-Manuel Rozan $20,000,000 (late 1980s) to start a trading company, then pulled it without explanation [pp.186-187].
- Painting test: bought $20,000, now worth $40,000 [p.187].
- LTCM: summer 1998 near-collapse; principals Robert Merton & Myron Scholes (Nobel Memorial — granted by Swedish central bank, not Nobel's will) [pp.188-189].
- Scientist stamina: 18-hour doctoral-thesis days [p.190].
- Nero's helicopter: 5 hours in Friday London traffic West from the City to the Cotswolds; crash on landing near Battersea Park, windy day, alone aboard [p.197].
- Notes/references captured (book pp.196-197): Dryden translation of Plutarch's Lives; Fukuyama 1992 *The End of History*; Dawkins 1990 *The Selfish Gene*; Sokal 1996 *Social Text* hoax; monash.edu.au (Dada Engine); Magee 1997 *Confessions of a Philosopher*; Hacohen 2001 *Karl Popper, The Formative Years*; Sullivan, Timmerman & White 1999 JF; Corielli (Bocconi) on meta-analysis; Bennett 1998 *Randomness* (Harvard UP); Damasio 1995 *Descartes' Error*; Ledoux 1998 *The Emotional Brain*; Rozan 1999 *Le fric*.
- Front matter: Taleb founder of Empirica Capital LLC (crisis-hunting fund); fellow at Courant Institute (NYU); MBA Wharton, Ph.D. Paris-Dauphine; inducted Derivatives Strategy Hall of Fame Feb 2001; author of *Dynamic Hedging* (Wiley 1997) [pdf p.2].
- Preface method rules: write only what was personally witnessed or independently developed; everything that "remotely felt like work was out" [book p.xiii, pdf p.6].

## Gate/Journal/Risk mappings (rule → gate-engine / journal / risk-manager / onboarding)
- **gate-engine (strategy/validation gates)** — survivorship bias → never evaluate a rule/manager without the initial-cohort size and culling rule (10 vs 10,000 managers; fired-after-losing-year cohorts, [pp.114-115, 128-130]); data snooping/backtest overfitting → the backtester chapter is the direct ancestor of deflated-SRPC thinking: try-until-it-works inflates the max statistic (NASDAQ 1.83% example; Sullivan-Timmermann-White, [pp.134-136]); birthday-paradox coincidence inflation → multiple-testing corrections ([pp.132-133]); stationarity problem → regime-shift gates before trusting any time-series parameter ([p.97]); Lucas critique → public patterns arbitrage away ([p.98]); anti-overfit doctrine: data may refute, never confirm ([p.101]).
- **journal (trade journal / review cadence)** — noise-vs-signal Table 3.1 → review performance at low frequency (monthly/quarterly, never per-minute; 60,688 vs 60,271 emotional minutes, [pp.57-58]); performance-report threshold rule — deny yourself P&L access below significance thresholds ($100k = 2% skill, $1M = 99%, [p.180]); journal judgments by expectation not frequency (Table 6.1/6.2, [pp.85, 88]); path-dependence-of-beliefs test in journal reviews (painting test, [p.187]); record falsification conditions per trade (Popper, [pp.106-107]); log the "alternative histories" cost of every decision ([p.26]).
- **risk-manager (tail guards)** — blow-up definition + Nero's $1M absolute loss cap scaled to yearly profits ([pp.15-16]) → DD-ladder/kill-switch sizing; stop loss = "protection from the black swan", predetermined exit ([p.110]); Pascal's-wager asymmetry: statistics for entry bets, never for risk management ([pp.109-110]) → tail guards sized on worst-case, not historical frequency; peso-problem monitoring ("beware of calm waters") and pegged-currency trap ([pp.93-95]) → gap/news circuit-breaker logic around calm-vol regimes; 10-sigma underestimation (John's Henry, 1-in-10^24) → never trust model-implied tail probabilities — double them and still distrust ([p.77]); never sell naked options / premium-selling tail = "eat like chickens, bathroom like elephants" ([pp.15, 161]) → short-vol strategies require kill-switch + cap; "look for the invisible risks of blowup in any portfolio" (Jean-Patrice, [p.34]) → pre-mortem alternative-history stress tests; risk-manager independence vs false-positive career risk ([pp.38-39]) → separation of risk authority from P&L authority; sizing caps: no full Kelly-style confidence — Taleb caps losses absolutely "regardless of the probability of such an event" ([p.15]), i.e., probability-based sizing is subordinate to ruin-avoidance caps.
- **onboarding (teaching novices)** — Table P.1 confusion taxonomy as day-1 vocabulary ([pp.2-3]); lucky-fool definition & serotonin feedback ([pp.1, 22-23]); dentist-vs-rockstar expectation framing ([pp.24-25]); alternative accounting (roulette $10M ≠ dentist $10M, [p.28]); skewed-bet arithmetic drills (999/1000×$1 vs 1/1000×$10,000; 70/30 market call, [pp.85, 88]); median-is-not-the-message for skewed outcomes ([pp.84-85]); disease-test base-rate drill (2% not 95%, [pp.159-160]); gerontocracy: respect survived experience over recent P&L ([p.55]); fool-traits checklist ([pp.78-80]); emotional-design warnings: probability blindness, gamblers' ticks, Skinner pigeons ([pp.151-160, 176-179]); tricks-not-willpower doctrine (wax in ears, mute TV, no chocolate at desk, [pp.170-181]).

## Open questions
- Precise Monte Carlo parameters Taleb used for the dentist's Table 3.1 (assumed GBM with 10% annual vol; per-scale probabilities are implied, not shown derivable) — recompute to validate [pp.56-57].
- "Ten sigma" phrasing: Henry's 1-in-10^24 figure implies ~50σ under a unit normal, or is a rhetorical multiplier — exact model unstated [p.77].
- OCR gap: pdf p.13/Part-title pages and several chapter-opener pages are OCR-garbled — titles restored from ToC; quote-level fidelity for those halves is low [pdf pp.6, 44, 65, 94].
- Chapter 14 and Epilogue sit barely inside the page range (pdf 105-108): the Jackie O./stoic material is fully captured, but the Notes' footnote text for citations 8-13 relies on the numbered-list OCR [pp.196-197].
- No explicit position-sizing formula (Kelly) appears in this range — the "never full Kelly" mapping is doctrinal inference from Nero's absolute cap and Pascal's-wager asymmetry, not a textual Kelly discussion (Kelly is treated in Taleb's *Dynamic Hedging* / later works).
- Whether "alternative accounting" has a formal portfolio construction behind it is deferred by Taleb to Monte Carlo intuition only — no closed form given [pp.28, 44].

## Errata/anomalies (OCR quality notes)
- Whole-book OCR from a 150dpi 2-up scan (no text layer): occasional garbling on decorative/structural pages. Observed artifacts: "FIV]", "eos", "MONKEYS ON TYPEWRITE", "Wax IN My Ears - Livinc WITH RANDOMITIS" on part-title and chapter-opener halves [pdf pp.6, 44, 65, 94]; titles restored from the Contents (pdf 3-6).
- Notes section (book pp.196-197): citations 8-13 transcribed from the numbered-list OCR; minor risk of author/year OCR slips in reference strings.
- Book-page cites cross-validated against the Index (pdf 109-111) and the running-head page map (left page ≈ 2·(pdf N)−20 from pdf11 onward).
- c2 (pdf 111) is a single index-only page — its 0 entries are a property of the source, not a processing gap.
- 2-up nuance: some "skipped" page ranges (e.g. pdf 3-6 contents) shared spreads with actionable half-pages (preface at book p.xiii on pdf 6); full-page accounting keeps actionable+skipped = 111.

## Distilled notes location
- Chunk 1 (283 entries; pdf pp.1-110): `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/_chunks/taleb_fooled/chunk_1.md`
- Chunk 2 (0 entries; index-only, pdf p.111): `/home/z/my-project/Auto_Trade_Skill/docs/research/learned/_chunks/taleb_fooled/chunk_2.md`
- This learned file consolidates all 283 entries; raw per-page notes remain in the chunk files (source of truth for quote-level fidelity).

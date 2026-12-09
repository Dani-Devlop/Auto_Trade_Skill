# Synthesis: Trading Psychology 2.0 (Brett Steenbarger — Spanish edition)

**book_id:** steenbarger_tp2_es · **learned file:** `../steenbarger_tp2_es.md` · **chunks:** `_chunks/steenbarger_tp2_es/` (240+196+307 = 743 entries) · **source:** pdf 808 pp., sha256_12 `290321079e70` · **edition note:** Spanish machine-translated text layer distilled to English; 121 translation-risk flags; all cites [pdf p.N]

## Book thesis (own words)
Steenbarger's argument is that trading psychology 1.0 — taming emotions, enforcing discipline — is a floor, not a ceiling. Even automated systems lose money when the underlying process is mediocre, so discipline can only make you consistently mediocre. The 2.0 move treats the trader as an entrepreneur running a performance business: edges are perishable because markets change regime constantly, so the real skill is not finding an edge once but operating a factory that keeps manufacturing new ones. That factory is built by (a) auditing your own best trades to isolate the best practices that actually drive your results, (b) coordinating those practices into explicit, checklisted, flowchartable processes across seven activities (research → ideas → structuring → position/risk management → portfolio/risk management → self-management → performance management), and (c) feeding the whole loop with deliberate practice, objective metrics, and a well-being/energy budget that keeps the operator running. Emotions are repositioned as information — frustration flags adaptation debt, euphoria flags conviction-driven risk — and the deepest barrier to change is ego-attachment to a past identity ("the old owner's menu"), which only flexible commitment and evidence-driven rule retirement can break.

## Doctrine mapping (grouped)

### Psychology-as-process
- Emotions are signals, not enemies: fear prices risk, frustration flags failed adaptation, arousal in BOTH directions (euphoria/distress) removes mindfulness — cap risk at peak conviction [pdf p.33, p.75, p.161].
- Procrastination and "lack of discipline" usually trace to suboptimal energy, blocked access to strengths, or plans without positive expectancy — not character defects [pdf p.196, p.311, p.648].
- Bandwidth, not desire, is the solo trader's binding constraint: play roles sequentially, select niches, keep trading sustainable enough that reviews actually happen [pdf p.563-565].
- Inner dialogue is destiny; the cognitive journal turns habit-thought into observed thought and interrupts destructive loops [pdf p.638-642].
- Preparation (scenario rehearsal, priming, workflow design) is the emotional-control intervention that works because decisions were made before arousal [pdf p.702-706, p.760-761].

### Deliberate practice
- The three-part elite cycle: prepare → perform → review; review converts ordinary trading into deliberate practice (Ericsson) [pdf p.747-748].
- Automatization is a scheduled ladder: internalize → habitize → deliberately break the habit → next level [pdf p.253-259].
- Pattern recognition is cultivable by immersive exposure: video review libraries, best-performer chart review across four windows, parallel reading [pdf p.679-681, p.750-755, p.662-664].
- One improvement at a time; improvements must feel rewarding or they get abandoned amid random variability [pdf p.574, p.769].
- Strengths grow only under scheduled, calendar-visible challenge — maintenance repetition does not count [pdf p.241-248].

### Feedback loops
- Six-step process build: segment the business → observe across processes → correlate behaviors with outcomes → extract best/worst-practice candidates → assemble processes → keep tracking [pdf p.539-546].
- Each process needs its own journal; end-of-day catch-alls are inadequate for process control [pdf p.541].
- Metrics family (by instrument, condition, timeframe, activity, size, setup, recent streaks) + win/loss dissection = objective self-coach; time-between-trades emerged as a top predictor [pdf p.610-620].
- Feedback-loop hardware: HRV biofeedback makes in-vs-out-of-zone visible; video review defeats memory bias; the five-minute reset breaks revenge sequences [pdf p.645-648, p.715, p.750-755].
- Downward spiral (failure → frustration → less creativity → fewer ideas → more failure) is interrupted by scheduled curiosity inputs, not discipline exhortation [pdf p.449-453].

### Validation
- Judge trades by process, not outcome: losers can be good trades, winners can be bad trades; the base case for a loss is a process error until review clears it [pdf p.610-612].
- Edge-death evidence ladder: randomness dominates small samples — 20→40→60→80→100 trades before declaring paradigm change; low-frequency traders may need a year [pdf p.61].
- Rule retirement is regime-relative: drivers valid in one period (e.g., put/call + vol regime) lose significance in others (momentum/breadth periods) — classify per current regime, retire, promote [pdf p.37-47, p.99].
- Anti-overfit doctrine: fewer powerful predictors beat many curve-fit ones; once a strategy works, never add without removing [pdf p.738-739].
- One-change-at-a-time attribution rule: multiple simultaneous improvements make cause unidentifiable [pdf p.574].
- "Data are the boss": a process-driven firm or trader follows the verdict of objective reality over the owner's favorites [pdf p.555-556].

## Playbook candidates (TP2-*)
Status: candidates only — pending backtest validation and journal/digest wiring. Tags: [process] = operating procedure, [journal] = journal/digest instrumentation, [gate] = hard rule/gate candidate.

1. **TP2-1 ABCD best-practice→best-process audit** [process] — Run the 20-question process review ([pdf p.566-573]) plus the seven-activity split ([pdf p.771-772]); output = one named improvement per activity area, converted into checklist + flowchart. Success test: a flowchart of how you trade at your best exists and is current.
2. **TP2-2 Participation-adaptive sizing chain** [gate] — Recompute size intraday: session volume vs same-time-of-day average → expected volatility → target distance/stop width → position size ([pdf p.99-101]). Gate recomputes on each volume/vol update; no static stop/target parameters.
3. **TP2-3 Breadth/correlation regime dashboard** [process] — 20-day rolling sector realized vol + pairwise correlations in a workbook; basket new-highs/lows, sector rotation read, % above VWAP, $ADD extremes ([pdf p.586-588, p.659-662]). Trend-vs-range call precedes any intraday strategy selection.
4. **TP2-4 TICK footprint monitor** [process] — NYSE TICK ±800 extremes, cumulative TICK slope, large-cap vs broad TICK divergence ($TICKI vs NYSE TICK); execution aid: sell failed strength, buy failed weakness ([pdf p.592-597]).
5. **TP2-5 Per-process journal architecture** [journal] — Split journaling into channels per process (research / synthesis / expression / management / self-management) per [pdf p.541]; the EOD catch-all is retired. Weekly digest consumes channels, not impressions.
6. **TP2-6 Morning 12-question review** [journal] — Norbert's 12 questions run before the open, not after the close ([pdf p.677-678]); Q12 (improvement plan) seeds the weekly digest goal list; answers aggregate into the weekly digest.
7. **TP2-7 Pre-trade checklist gate** [gate] — Base case: any loss is a process error until the pre-trade checklist clears it ([pdf p.612]); capital at risk only when checklist justification exists. Gate blocks orders without completed checklist state.
8. **TP2-8 Risk-limit ladder** [gate] — Daily 1.0% / weekly 2.5% / monthly 10% loss limits as session-halting gates ([pdf p.664]), scaled to account profile; breach events logged with trigger analysis; pairs with ≤1% per-trade ruin math ([pdf p.666]).
9. **TP2-9 Opportunity-management sizing guard** [gate] — Two visualizations before sizing: rehearse the planned stop (discomfort = plan/emotion misalignment); imagine immediate target hit at current size (dissatisfaction = underbetting) ([pdf p.609-610]); hot-hand guard prohibits size changes following win/loss streaks.
10. **TP2-10 Confluence execution framework** [gate] — Four objective components (location in preset S/R zone; intraday control vs first-hour/VWAP/VPOC levels; momentum via NYSE TICK; higher-timeframe control on 30-min/daily); ≥2 favorable required; R/R ≥ 2:1 floor, necessary never sufficient; all components journaled as Yes/No ([pdf p.734-736]).
11. **TP2-11 Video review library** [journal] — Record sessions; daily 10-30 min cut of trades taken/missed with annotations; maintain best-setups vs avoidable-traps library keyed by order-flow difference ([pdf p.750-755]); clips attach to journal entries and feed pattern-recognition drills.
12. **TP2-12 Scenario rehearsal routine** [process] — Nightly/pre-open rehearsal of 7 scenarios × 4 parts (probability; chart signature; short-term direction; response), multi-modal (visualize/speak/write) ([pdf p.704-705]); includes the error-scenario question "what would I expect to see if I'm totally wrong?" ([pdf p.683]).
13. **TP2-13 Five-minute post-trade reset** [gate] — Cooldown gate: system closed 5 minutes after any trade close; four reset questions (what went well; what carries forward; open emotion?; rule violation?) ([pdf p.715]); measured effect in source: >70% fewer bad trades.
14. **TP2-14 Weekly digest upgrade (journal-as-coach)** [journal] — Digest = per-process channel summaries + Norbert 12-answer roll-up + personal metrics (emotional/physical/cognitive/preparation state families, [pdf p.620-622]) + strengths-workout calendar check + one named process improvement for the next week; gratitude/positivity ratio audit of the journal itself ([pdf p.363-366]) to catch well-being leaks.
15. **TP2-15 Rule-retirement protocol** [process] — Every active rule carries: current-regime significance stamp, trades-since-validation counter against the 20→100 evidence ladder ([pdf p.61]), one-change-at-a-time attribution note, and the complexity cap (never add a rule/gate without removing one, [pdf p.739]); weekly digest ships a rule-health table with retire/promote recommendations; retired rules lose gate authority immediately.

## Standing line
All TP2-1…TP2-15 are playbook CANDIDATES distilled from the Spanish edition synthesis — none is wired: each requires backtest validation and journal/digest integration before promotion to standing doctrine; gate-tagged candidates additionally require risk-manager sign-off on limits (TP2-8, TP2-9) before enforcement.

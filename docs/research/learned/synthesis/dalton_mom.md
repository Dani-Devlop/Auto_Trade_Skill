# Synthesis: Mind Over Markets (Dalton, Jones, Dalton)

Source: committed distillation only (`/home/z/my-project/workspace/digests/dalton_mom_digest.txt`, 772 entries, PDF p.1-370 = 100% page accounting, 338 actionable + 32 skipped with reasons). Page ids are PDF pages. Native operating frame: TPO/Market Profile sessions with lettered 30-minute periods, IB = first two periods, VA ≈ 70% of TPOs around the POC.

## Book thesis (own words)

Dalton et al. teach reading auction structure rather than predicting price: the day type (Normal, Normal Variation, Trend, Double-Distribution Trend, Nontrend, Neutral), the open type (Drive, Test-Drive, Rejection-Reverse, Auction), and the location of price relative to prior-day value together reveal which timeframe controls the market. The trader's questions are directional ("which way is the market trying to go?") and qualitative ("is it doing a good job getting there?"), answered by one-timeframing, TPO counts, initiative vs responsive behavior, volume at price, and excess (tails, single prints, gaps) at extremes. Because markets bracket ~70-80% of the time, the highest-expectancy trades are responsive fades at balance extremes and go-with breakouts only after acceptance; six special situations (3-I days, Neutral-Extremes, the Value-Area Rule, Spikes, balance-area breakouts, gaps) are treated as near-mechanical because their statistics are unusually stable. The performance equation makes self-understanding ≥75% of results, and the appendices provide executable VA algorithms (TPO vs volume) with their disagreements.

## Doctrine mapping (S5)

### Entry
- [p.85-93] Open-Drive: join the drive in trend direction, stop at the open extreme; the extreme usually holds the whole session (setup)
- [p.85-93] Open-Test-Drive: enter with the drive near the tested extreme — early beats perfect location (setup)
- [p.85-93] Open-Rejection-Reverse: extremes hold <50% → expect opening-range retest, fade with the reversal (setup)
- [p.85-93] Open-Auction out of range = imbalance; trade toward acceptance; Double-Distribution Trend candidate (setup)
- [p.240-260] Value-Area Rule: two TPOs inside prior VA → auction through it (filter by distance/width/direction) (rule)
- [p.230-280] Balance-area breakout: go with acceptance + follow-through, stop back inside balance (setup)
- [p.280-295] Gap: trade with the initiative behind it; responsive fills usually occur in the first hour (rule)
- [p.187-210] Bracket trade location: longs below bracket value, shorts above; middle = poor (rule)

### Exit
- [p.30-40] Trend days: hold via one-timeframing; cessation = exit signal (rule)
- [p.120-135] Excess at extreme (tail/single prints/spike) ends the auction → exit/reverse (rule)
- [p.280-295] Gap trades: stop at gap-erasure point (rule)
- [p.135-141] POC migration against position → reduce (rule)
- [p.320-335] Overnight inventory unadjusted into the open = strength — do not exit against it early (rule)

### Sizing
- [p.355-359] VA algorithms per appendix; sizing not formulaic in book — tie to location quality (balance extremes vs middle) (principle)
- [p.20-45] Day-type conviction scales position: trend/3-I conviction > neutral days (principle)

### Risk
- [p.187-210] Never short a bracket low before acceptance/follow-through (rule)
- [p.30-40] Misreading a trend day is the costliest error — never fade one-timeframing (rule)
- [p.240-280] Balance-breakout failure → opposite extreme scenario pre-defined (checklist)

### Microstructure
- [p.15-20] IB/range-extension mechanics; tails ≥2 TPOs + next-period validation (definition)
- [p.151-164] High-volume areas attract/slow; low-volume rejects — execute inside HV, exit before LV (rule)

### Psychology
- [p.300-330] Results equation: (Market Understanding × Self-Understanding) × Strategy; ≥75% from self (principle)
- [p.330-345] Whole-brained trading: left = prep/planning, right = live intuition (principle)

## Playbook candidates (10, candidate status — all require backtest before promotion)

MP-open-drive; MP-open-test-drive; MP-open-rejection-reverse; MP-open-auction-imbalance; MP-trend-day-ride; MP-ddt-reentry-fade; MP-value-area-rule; MP-spike-acceptance; MP-balance-breakout; MP-gap-go.

## Open questions

TPO construction on 24h FX/crypto sessions (IB definition); VA-rule distance/width/direction thresholds; gap-fade odds on 24h sessions; p.93 TPO figure garbled (needs_ocr) — visual pass pending.

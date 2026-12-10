# Learned: Van Tharp's Definitive Guide to Position Sizing (Van K. Tharp)

**book_id:** tharp_position_sizing · **author:** Van K. Tharp · **source sha256:** `6264df4a1bb1…` · **pages:** 399 (pdf; book page ≈ pdf page − 19 — e.g., pdf p.201 = book p.182; all cites below are PDF pages) · **distilled entries:** 821 · **figure notes:** 59 · **needs_ocr pages:** 70

## Honesty notes
- Source is an OCR scan; appendix (pdf 318-393) is largely simulator screenshots whose numeric cells OCR'd poorly — those pages carry (ocr?) flags and garbled-cell warnings in the chunks.
- Own-language distillation; no long excerpts (verbatim <=12 words); raw PDF never committed.
- (ocr?) marks mirror chunk-level OCR flags; text-vs-table mismatches in the source are listed under Errata rather than silently reconciled.
- Figure notes inferred from captions + surrounding text; no PNGs visually inspected (sub-agent sandbox).
- Per-page notes live in committed chunk files: docs/research/learned/_chunks/tharp_position_sizing/ (chunk_1..4).
- 100% page accounting below (actionable + skipped = pages total); skipped pages listed with ranges + reasons.
- Figure-note accounting: chunk JSONs sum to 59 figure notes; tagged [figure/*] entries number 58 because one chunk_3 entry ("Figures 17-2/17-3") covers two figures.
- needs_ocr total is the sum of chunk JSON arrays: 2 + 9 + 7 + 52 = 70 (the assembly brief said 62; committed stats govern).

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-100 | 75 | 173 | 10 | 2 (pdf 54-55 OCR-blank: likely Figures 3-1/3-2/3-3) |
| chunk_2 | 101-200 | 96 | 256 | 7 | 9 (garbled table cells: 108, 133, 164, 166, 195, 196, 197, 199, 200) |
| chunk_3 | 201-300 | 93 | 241 | 15 | 7 (208, 209, 211, 213, 229, 247, 251) |
| chunk_4 | 301-399 | 88 | 151 | 27 | 52 (appendix screenshot pages 321-332, 335-348, 351-364, 367-378) |
| **total** | 1-399 | **352** | **821** | **59** | **70** |

- actionable pages (352): 352 of 399 total
- skipped (47 range entries): chunk_1 pp.1-12 front matter (title/copyright/dedication/TOC), 16-21 acknowledgements + part divider (nuggets kept: Seykota "60% psychology, 30% position sizing, 10% systems"; favor simulation over backtesting; optimal bet size ≈ closest to bankruptcy), 23/59/96/99 chapter-part dividers; chunk_2 p.111 endnotes, 150-153 Part III divider pages; chunk_3 pp.219-223 Part IV divider blanks, 278-279 blank; chunk_4 p.319 OCR-garbage spacer, 333/349/365/379 section dividers, 394-399 index
- pages missing from accounting: none — actionable + skipped = pages total

## Entry kinds (S4)
| kind | count |
|---|---|
| table | 148 |
| analysis | 101 |
| rule | 84 |
| example | 72 |
| warning | 67 |
| definition | 59 |
| figure | 58 |
| parameter | 57 |
| principle | 55 |
| checklist | 40 |
| formula | 35 |
| process | 21 |
| condition | 14 |
| setup | 7 |
| exception | 3 |

## Doctrine areas (S5)
| area | count |
|---|---|
| sizing | 287 |
| backtest | 179 |
| risk | 93 |
| system_design | 72 |
| analysis | 63 |
| psychology | 58 |
| portfolio | 33 |
| validation | 20 |
| exit | 11 |
| entry | 4 |
| microstructure | 1 |

## Definitions (with cites)
- **Initial risk R** — how much you lose per unit (share/contract/minimum unit) if wrong about the position; controllable, unlike volatility-based "risk" (p.30-31). R is per-unit, never total position risk (p.31).
- **R-multiple** — any result expressed as a multiple of initial risk; a system is fully characterized by its R-multiple distribution (p.27, 33, 389).
- **Position sizing** — the "how much" system component: units per position and risk taken; coined in Trade Your Way (p.104, 388). Purpose: meet objectives (p.13).
- **Expectancy** — mean R-multiple of the distribution; corrected formula below (p.28, 37-38, 384).
- **Expectunity** — expectancy × number of trades (opportunity); expected monthly gain in R (p.45, 384).
- **SQN (System Quality Number)** — (E/SD)×√N, a t-score testing expectancy > 0 (p.13, 47, 52, 391).
- **Low-risk idea** — positive expectancy traded at a risk level that survives the short-term worst case (p.101, 386).
- **Portfolio heat / open risk** — total open risk across the portfolio; the glossary treats them as synonyms (p.133, 179, 387).
- **Group risk** — heat per correlated cluster (sector/commodity group) (p.133, 385).
- **CPR** — C = total cash risk allowed; R = risk per unit; P = position size = C ÷ R (p.114, 291).
- **Equity models** — core equity (allocations subtracted), total equity (cash + open positions), reduced total equity (core + stop-locked profit) (p.116-117, 384).
- **Market's money** — core equity sized conservatively while profits are sized aggressively (p.171, 386).
- **Scaling in/out** — add size on preset criteria up to a max / cut size when open risk or volatility exceeds a preset level (p.175, 213, 390).
- **Six market types** — {up, sideways, down} × {quiet, volatile} per product per timeframe (p.53, 68, 392).
- **Optimal target risk %** — optimal portfolio heat ÷ likely concurrent trades (p.170, 388).
- **Ruin** — the drawdown level at which you stop trading; defined before trading (p.28, 390).
- **Anti-martingale / martingale** — increase size when winning / when losing (p.382, 386).

## Rules & methods (parametrized)
- **Golden Rules (10)** (p.27-29): (1) never open without knowing initial risk R; (2) express all profits/losses as R-multiples; (3) losses ≤ 1R — moving stops creates 4R+ losses; (4) average profit must exceed 1R (one 10R win vs nine 1R losses = +1R at 10% win rate); (5) know the system as mean + SD of its R-distribution; (6) define objectives — profit goal + ruin level; (7) proper position sizing = percent of equity (more as you win, less as you lose); (8) compute SQN and simulate ≥100 times (50-100 runs); (9) know the big picture, keep 3-4 systems satisfying rules 1-8; (10) follow the ten tasks / master yourself.
- **R bookkeeping** (p.31-34): exit AT the stop; total-risk method (P&L incl. costs ÷ intended risk) when per-unit tracking is complex; round R-multiples to one decimal; costs subtracted from profits / added to losses.
- **Expectancy variants** (p.36-38): (a) corrected E = {(AvgProfit×Pwin) − (AvgLoss×Plose)} ÷ AvgRiskAmount ($ per $ risked) — the traditional denominator-free form is the author's own 1st-edition error, widely copied; (b) avg-loss proxy when initial risk unknown (valid only if per-trade risk varies; 10-trade sample: 0.811 vs true 0.966); (c) mean R-multiple — always preferred. 1% equity risk/trade makes expectancy-in-R ≈ % gain per trade (p.38).
- **SQN machinery** (p.47, 50-52, 57-58): SQN = (E/SD)×√N; rating scale at N=100: <1.0 hard to trade; 1.01-2.00 average (≈1.7 = statistically significant); 2.01-3.00 good; 3.01-5.00 excellent; 5.01-7.00 superb; ≥7.01 Holy Grail. N-cap fix: <100 trades → use trades-per-year as N; >100 trades → SQN' = (E/SD)×10 (pretend N=100), deliberately conservative. Small-sample floors to call a system "good": 10 trades → ≥3.50; 20 → ≥3.00; 30 → ≈2.50. Do not trade a system until SQN ≥ 2.5 (shortcut E/SD ≥ 0.25). Adding ONE huge R-multiple raises SD more than expectancy (two 30R winners cut SQN >20%); add smaller winners instead (p.57). Frequency matters: 100 trades/week ≫ same trades over 3 years (p.51).
- **Six evaluation methods** (p.44-49): win rate (naive — crowns a negative-expectancy system), expectancy, expectunity, R-drawdown ranking (10,000× 100-trade sims), SQN(trades/month), SQN(100 trades) — method choice flips the "best system".
- **Monte Carlo validation** (p.60-67): backtests give ONE sample; six post-backtest questions; ≥30 trades to start, 100 better, 500 better still; representativeness = ≥30 trades per market type (≥180 trades); simulate 100 samples of 30 trades — 95% profitable ≈ significant; simulator draws WITH replacement; record % profitable samples, average/worst R-drawdown, streaks, break-even probabilities, 95% DD duration; break-detection compares live streaks against the simulated outer boundary (p.66 case: 8-loss streak in 84 trades vs 11-loss historical worst → not broken).
- **Regime statistics** (p.69-73): S&P 500 weekly (high−low)/close mean 3.3%, SD 1.85% (Jan 1995-Dec 2005, 580 weeks); 13-week quiet/volatile rule (≥7 weeks below mean = quiet; ≥8 above = volatile); nine-type thresholds volatile >5.15% / quiet <1.45% (p.71); per-regime SQN workflow — System X: up-quiet 4.32 / down-quiet 4.45 vs sideways-volatile −1.13 → filter to quiet trending regimes (p.73).
- **CPR model** (p.114-115): C = equity × risk% (1% of $50,000 = $500); R = (entry − stop) × multiplier; P = C ÷ R, always round DOWN; substitute volatility, leverage, or margin for the R component (p.98). Rejection case: soybeans R $1,000 > C $500 → 0.5 contract → trade not taken (p.115).
- **Equity models** (p.116-117): core equity most conservative, reduced total equity middle, total equity riskiest; book defaults to total equity.
- **Model 1 — units per fixed $** (p.118-120): one contract per $X equity; Table 8-1: $50k/contract → 32.3% annual, 61.04% maxDD; $20k → −$1.69M, 112% DD, 402 rejected; ≥$70k/contract to stay under 50% DD. Flaws: units not alike (bond vs corn), slow exposure growth.
- **Model 2 — equal units/equal leverage** (p.121-122): split capital into 5-10 equal units; track controlled value + leverage; rebalancing back to equal weight limits letting profits run.
- **Model 3 — percent margin** (p.123): cap margin per trade (5% of equity) + total account margin (30%); first model letting small accounts grow exposure; exchange margins change daily and are arbitrary.
- **Model 4 — percent volatility** (p.124-126): units = (equity × vol%) ÷ dollar volatility per unit (ATR-based); total portfolio volatility cap 5-10% of equity; 0.5-1.0% per position fits most objectives on the benchmark system.
- **Model 5 — percent risk (fixed fractional)** (p.126-129): size = (equity × risk%) ÷ worst-case per-unit loss from the INITIAL stop; guidelines: other people's money <1%; own money ≤3% if SQN supports it (over 3% = gunslinger); tight stops (< daily range) → about half those values; >50% reliability with reward:risk ≥3 permits somewhat more; always cross-check dollar cost vs margin; 5% risk with 21-day-extreme stops ≈ 1% risk with 20-day-ATR stops — the denominator drives everything (p.128).
- **Model 6 — group control** (p.132-133): cap exposure per correlated group; example 1% per position with 3% group cap → max 3 positions per group; groups rarely independent (analyst downgrades, commodity clusters).
- **Model 7 — portfolio heat** (p.133-135): heat < 100% ÷ largest negative R-multiple (−5R worst case → heat <20%); Table 9-3 max heat by SQN: ≥5.0 → 25% (20% leveraged); 4.0-4.99 → 20% (15%); 3.0-3.99 → 15%; 2.5-2.99 → 12%; 1.7-2.49 → 8%; 1.3-1.69 → 4%; <1.3 → 1%. Per-position risk = heat ÷ max concurrent positions (SQN 1.7-2.49, 10 positions → ≤0.8%).
- **Model 8 — long vs short** (p.135-136): one long + one short at target size = one unit of group risk; Turtles: 10% per side (20% heat) yet nearly ruined Oct 1987; netting requires exposure-equalizing models.
- **Model 9 — equity crossover** (p.136-137): add size when the equity curve crosses above its MA; reduce/stop below; increment 30/50/100%, decrement 20/50/100%; martingale-direction variant only if dependency analysis is significant.
- **Model 10 — asset allocation** (p.137-139): allocation% = max tolerable portfolio loss ÷ max probable vehicle loss (10% ÷ 20% = 50%); bear-market fund system: 25% + 25% on two signals.
- **Model 11 — active weight (fund managers)** (p.139-140): active weight = portfolio weight − benchmark weight; ±3% bands at stock/sector level; stops applied to active bets.
- **Model 12 — unknown equity base** (p.140-141): bank traders get a dedicated growable account; size off the loss that would cost your job; "go for the moon" sizing only on profits.
- **Model 13 — optimal target risk** (p.169-170): heat from Table 9-3 ÷ likely concurrent positions (SQN ≥5, 10 positions → 2.5% each); verify heat < 100% ÷ largest negative R.
- **Model 14 — market's money** (p.170-174): conservative risk on starting equity, optimal target risk on profits; formula: Risk = 1% × BASE + 10% × MM, or 4% × TOTAL, whichever is LESS (BASE/TOTAL/MM/MAX/MIN knobs; BASE = (TOTAL_now − TOTAL_4_trades_ago) ÷ 4 in the worked example); five reset methods (percentage gain, calendar, monetary goal, after X trades, formula).
- **Model 15 — scaling in** (p.175-179): initial risk 2% of reduced total equity; add 2% per 1V (ATR) gain; per-position ceiling 4%; up to 5 concurrent positions; corn walk-through: open risk grows ($3,375 → $13,150) even while original-equity risk stays capped; triggers: fraction-of-stop moves, technical signals, stop-to-breakeven events, fixed $/% gains; safeguards: cap adds at 3-4, cap open risk, scale out beyond it, consider put/call hedge (p.178-179).
- **Model 16 — FRPS checklist** (p.202-204): (1) do not use FRPS unless SQN ≥ 2.5 ("your potential risk of ruin is just too high"); (2) simulate 100 trades several hundred times, use the PEAK maximum drawdown (not the average); (3) INC = capital you are willing to lose ÷ max drawdown (cannot use FRPS if max DD exceeds it); (4) delta = half the max simulated drawdown; (5) circuit breaker: stop real trading at half the max simulated DD, paper trade until paper equity recovers by the max-DD amount; 100% dampening until familiar; beginners cap units at 0.5% risk; divide the SQN heat target across max simultaneous positions; revert to percent risk when it bets larger. FRPS never beat percent risk on a great system once the initial bet was MaxDD-based — the real lesson is simulating maximum drawdown (p.202).
- **Models 17-22 — ruin-limiting set** (p.207-218): Model 17 SQN-based heat tables (below); Model 18 two-tier (0.4% base → 1.2% at +40% for System 13-2); Model 19 multiple-tier (+0.2% per +5% gain, cap 1.2%, dampening 100/50/25%); Model 20 R-drawdown sizing (below); Model 21 scaling out on open risk/volatility (below); Model 22 Basso-Schwager monthly rebalancing across ≥5 uncorrelated systems, SQN-weighted allocations (SQN 2.7/4.1/5.7 → 10%/30%/60%) (p.217).
- **Portfolio-heat tables 14-1/14-2 (summary)** (p.208-209): heat (%) with <1% chance (Table 14-1) / <10% chance (Table 14-2) of reaching the ruin drawdown, by SQN 1-7 and ruin DD 5%-50%. Key rows: SQN4 @ 25% DD → 2.4% (<1%) / 4.8% (<10%) — narrative text says 3%/6.2%, table rows say 2.4%/4.8% (mismatch flagged, ocr?); SQN1 @ 25% DD → 0.2% / 0.4%; SQN7 @ 50% DD → 9.8% / 19.6%. Usage: heat ÷ max concurrent positions; 10 correlated positions at SQN4 → ≤0.62% each and ruin odds remain ~10% if correlated. Heat ceilings by worst-case loss: 5R → ~20%; 2R → conceivably 50% (p.209).
- **R-drawdown sizing rule (Model 20)** (p.212-213): risk% = tolerated peak-to-trough DD% ÷ max R-drawdown at the accepted probability. Table 14-5 (System 13-2, 10,000 sims): median max DD 38R; 10% chance ≥60R; 1% chance ≥93R → 25%/60R = 0.4% (10% chance of a 25% DD); 25%/93R ≈ 0.27% (1% chance). Five-step procedure includes converting the result to portfolio heat under concurrent positions.
- **Avoid-list Models 23-31** (p.224-237): Model 23 size up when probability "out of line" — flaws: unknown true base rate, condition-dependence, gambler's fallacy (p.226); Model 24 one-up-back-one — a 30% system reaches 41 units in 100 trades, "a sure road to bankruptcy" unless reset at new equity highs (p.227); Model 25 v2 (add after 3 straight losses) — streak study: a 40% system sees 12+ loss streaks almost certainly within 5 years (p.228-229); Model 26 regression-to-mean — trigger at cumulative −20R, then ≥10% of remaining equity capped at 5% of start (p.230); Model 27 intuitive — confidence is not predictive (slight negative correlation), journal protocol only (p.231-232); Model 28 Joe Ross (max size, sell 60% at costs-covered, stop to breakeven) — equals cutting profits short; viable only for short-term hit-and-run traders (p.232-233); Model 29 win%-based F = p − (1−p) — assumes 1:1 payoffs; 60% win → 20% risk → quick ruin (p.233); Model 30 Kelly: Kelly% = W − [(1−W)/R] with R = avg win ÷ avg loss; W=0.5, R=2 → 25%; the old "80% of Kelly ÷ positions" practice is withdrawn — skewed R-distributions (99×−1R + one 1,000R) make it ruinous; avoid entirely (two-outcome bet assumption) (p.233-234); Model 31 optimal f (Vince): HPR_i = 1 + f × (return_i ÷ worst losing trade), TWR = Π HPR_i, scan f 0.01-1.00 for max TWR; worked example peaks at f=0.15 (TWR 1.0214) but simulation shows ~15% risk → 42.5% ruin on a system Tharp would avoid (p.234-237). Avoid all of 23-26 except Basso-Schwager rebalancing, and 27-31 except Ross-for-short-term-experts (p.237).
- **2.5% + 5%-of-profits rule** (Q34, p.307): risk 2.5% of starting equity plus 5% of profits (equity above start); below the start point, 2.5% of equity only. Tharp: evaluable only with the full R-distribution; a 16-loss streak planning number (~0.028%, ocr?) actually occurs in ~1% of 100-trade runs; expect ~half of backtest efficiency live.
- **Williams formula** (Q36, p.308): contracts = (Account balance × multiplier) ÷ largest loss; multiplier 0.15 default, 0.06 conservative, 0.08-0.12 aggressive. Equivalent to risking 8-15% of account ÷ largest loss; "basically a simple version of optimal f"; ignores correlated positions; only fits a max-gain objective (avoid-list overlap).

## Worked numbers (key tables' key rows)
- **Table 2-2 sample** (p.35): 10 trades, risk $8,900 (avg $890), P&L $9,751, total 9.66R, expectancy 0.966R, SD 2.66 (p.39).
- **Table 6-1 recovery math** (p.102): 25% DD → +33%; 50% → +100%; 75% → +300%; 90% → +900% (gain = DD ÷ (1−DD)).
- **Table 6-3 losing streaks** (p.109, 20,000 sims): 50% system — avg max streak 6, 1%-probability 12, max seen 19; 40% system — 7 / 8 / 11-12 / 15-16 / 25; 80% system — 2 / 3 / 4 / 5-6 / 7.
- **Table 8-1 (Model 1)** (p.119): $50k/contract → $19.3M, 32.3%/yr, 61.04% DD; $20k → −$1.69M, 112% DD, 402 rejected.
- **Table 8-2 (Model 4)** (p.125): 0.5% → $6.33M, 20.3%/30.6%; 1.0% → $36.3M, 40.0%/49.5%; 2.5% → $796.9M, 86.1%/85.5%; 7.5% → −$2.6M, 119.8% DD.
- **Table 8-3 (Model 5)** (p.128): 2.5% → $5.62M, 19.2%/29.1%; 5% → $31.6M, 38.3%/46.7%; 20% → $1.12B, 92.1%/84.4%; 35% → −$2.8M, 70 margin calls.
- **Table 10-2 (random-entry study)** (p.149): one unit $0.38M/4.72% DD; 1 per $100k $23.76M/39.3%; 2.5% risk $75.74M/44.9%; +Basso scale-out $78.65M/44.3%; 2.5% volatility $154M/77.8%; 2.5% risk + scale-ins $640M/82.2% — same signals, ~1,700× final-equity spread.
- **Table 11-4/11-5 (System 11-1)** (p.159-160): ruin −25% → Max Return 30% (99.8% ruin), Max Median 4.2%, Opt Retire 2.4%, <1% Ruin 1.0%; ruin −50% → Median 7.0%, Retire 3.4%, <1% Ruin 2.6% — loosening the ruin definition raises every optimal.
- **Table 11-15 (same expectancy 0.35, six systems)** (p.162-166): median-optimal risk 1.4% (SQN 0.67) → 19.4% (System 11-7, all losses 1R, SQN 2.94); zero loss-variability more than doubles safe risk.
- **Table 13-14 (MaxDD-derived starting bets)** (p.192): 25% tolerated equity DD ÷ simulated MaxDD in R → 13-4 (89R) $2,800; 13-6 (94.1R) $266; 13-1 (49.1R) $510.
- **Table 15-6 (optimal f)** (p.236): TWR peaks at f=0.15 → 1.0214 (f=0.20 → 1.0171; f=0.30 → 0.99).
- **Appendix SQN ladder summaries** (p.343-347): SQN5 (E 1.41, SD 2.83, 84% win) — prob BE 100%, 95% DD duration 0.9 months, gain/DD 19.7; SQN6 — yearly 710.2R, gain/DD 40.5; SQN7 (E 3.42) — gain/DD 73.8, 0.2-month DD duration.

## Playbook candidates
1. **TPS-R-BOOK** (candidate) [p.27, 30-34]: every position carries a predefined initial risk R before entry; all results logged as R-multiples via the total-risk method (costs included, one-decimal rounding). Gate for any other sizing rule.
2. **TPS-SQN-GATE** (candidate) [p.50, 52, 58]: trade live only when SQN ≥ 2.5 on the N=100 basis (E/SD ≥ 0.25 shortcut), with the N-cap fix applied (N>100 → (E/SD)×10; N<100 → trades/year as N) and small-sample floors (10→3.5, 20→3.0, 30→2.5).
3. **TPS-REGIME-SQN** (candidate) [p.53, 61, 72-73]: accumulate ≥30 trades per market type, compute per-regime SQN, and filter trading to regimes where SQN > 4; reject samples that come from a single regime (1998-99 tech case).
4. **TPS-MC-VALIDATION** (candidate) [p.62-67]: before sizing, run ≥100 (book: 10,000) with-replacement sims of the R-distribution; record % profitable samples, avg/worst R-drawdown, streak profile, 95% DD duration; size only after questions 1-2 (representativeness, validity) pass.
5. **TPS-CPR** (candidate) [p.114-115]: P = (equity × risk%) ÷ per-unit R, rounded down; reject the trade when R > C; substitute ATR/volatility for R to equalize exposure.
6. **TPS-PCTRISK-CAPS** (candidate) [p.126-129]: percent-risk core model with caps — OPM <1%/position, own money ≤3% (SQN-dependent), tight stops ≈ half; always cross-check marginable cost; prefer ATR-multiple stops so risk and volatility are both equalized.
7. **TPS-HEAT-GOVERNANCE** (candidate) [p.133-135, 208-209]: portfolio heat < 100% ÷ largest negative R; heat cap by SQN (Table 9-3: 1%…25%); per-position = heat ÷ max concurrent; correlated-group caps (e.g., 1%/position, 3%/group); Tables 14-1/14-2 give heat for a stated ruin-DD tolerance.
8. **TPS-VOL-EXPOSURE** (candidate) [p.124-126, 292]: percent-volatility sizing ((equity × vol%) ÷ ATR$) with total portfolio vol cap 5-10%; with volatility-based stops the risk and volatility models coincide.
9. **TPS-MM-SPLIT** (candidate) [p.171-174]: market's-money split — Risk = min(1%×BASE + 10%×MM, 4%×TOTAL); choose BASE lookback and reset method (five listed) before trading; impractical for OPM without reset discipline.
10. **TPS-TWOTIER** (candidate) [p.210-212, 253]: two-tier switch — no-ruin-level risk until equity is up by the switch threshold (System 13-2: 0.4% → 1.2% at +40%; Anderson: 0.6% → 4% at +15%); gate the switch on the simulator's average DD so a post-switch DD stays above the ruin line.
11. **TPS-RDD-SIZING** (candidate) [p.212-213]: risk% = tolerated DD% ÷ max R-drawdown at the accepted probability level (25%/60R = 0.4% at 10% prob; 25%/93R ≈ 0.27% at 1% prob); under concurrent positions this is a heat, so divide across positions.
12. **TPS-SCALE-OUT-MONITOR** (candidate) [p.146, 213-215, 305]: periodic (daily/weekly) exposure monitor — trim any position whose open risk exceeds the cap (Basso 6% per position; book example 3% total) or volatility exceeds ~2% of equity; sell contracts rather than move stops; never re-add after a temporary decrease.
13. **TPS-REBALANCE-SQN** (candidate) [p.216-217]: trade ≥5 uncorrelated systems; rebalance monthly toward SQN-weighted allocations (SQN 2.7/4.1/5.7 → 10%/30%/60%); Schwager: low-correlation groups gain most from rebalancing (5-CTA risk cut 38.6%).
14. **TPS-FRPS-MAXDD** (candidate, restricted) [p.190-193, 202-204]: fixed-ratio only if SQN ≥ 2.5, delta = 50% of peak simulated MaxDD, initial bet = tolerable loss ÷ MaxDD, paper-trade below one delta, mandatory switch to percent risk when it bets larger; otherwise prefer market's money.
15. **TPS-AVOID-LIST** (candidate, guardrail) [p.224-237, 306, 308]: never size up while behind (Models 23-26), no Kelly% = W − [(1−W)/R], no optimal f (largest-loss basis), no win%-only sizing F = p − (1−p), no sell-half-at-costs-covered (Q33), no Williams multiplier ÷ largest loss — unless the objective is explicitly max-gain-regardless-of-drawdown.

## Open questions
- All book simulations are one-trade-at-a-time with independence assumed; correlation is handled heuristically (group caps, heat division). How do Tables 14-1/14-2 heat values map to our correlated multi-position portfolio? (p.165, 167, 212, 218)
- Objectives elicitation: the book's dialogue converges to "goal + ruin probability" (≤25% chance of 25% DD, ≤10% of 50% DD in one example) — how do we formalize per-strategy? (p.157-158)
- Table 14-1/14-2 text-vs-table mismatches (3%/2.4% and 6.2%/4.8%) need re-OCR of pdf 208-209 to resolve.
- p.135 vs p.170 internal inconsistency (≤0.8% vs ≤1% per position for SQN 1.7-2.49 with 10 positions) unresolved in source.
- Appendix optimizer tables (pdf 321-378) are mostly OCR-garbled; re-OCR would recover per-system optimal-risk curves.
- Do the 2006-era backtests (Tables 8-1/8-2/8-3) transfer to current instrument vol/cost structure, or only the structural relationships?

## Errata / anomalies found
- **Table 14-1 vs narrative** (p.208): text "we can risk 3% just before there is a 1% chance" (SQN 4, 25% DD) vs table row 2.4% — flagged (ocr?) in chunk.
- **Table 14-2 vs narrative** (p.208-209): text 6.2% vs table row 4.8% for the same SQN4/25% cell — flagged (ocr?).
- **Table 4-4** (p.73): overall SQN printed 1.94; arithmetic gives 1.97 (ocr?).
- **Model count** (p.98): "3 equity × 32 models" vs TOC Models 1-31; 3×31 = 93 matches the stated "93 possible models".
- **Table 6-2** (p.108): row 29 risk prints "ATA%" (ocr?) — text implies ≈47.2%.
- **Table 8-3** (p.128): 0.10% row "$327,410 (ocr?)"; 25% row DD "83.38% (ocr?)".
- **Table 9-1** (p.132): "+11R (ocr? 'WR')".
- **Table 11-15** (p.166): System 11-7 >0%-ruin cell printed "44" (ocr?) → 4.4%.
- **Table 14-5** (p.213): "-7TIR" (ocr?) → −71R at 5% probability.
- **Table 15-1/15-3** (p.225, 229): bet-size streak index garbled; streak-16 row missing in print/OCR.
- **Table 16-1** (p.247): "-$150/$40 = -3R" as printed; arithmetic implies −3.75R (ocr?).
- **Coefficient of variation** (p.251): formula garbled in print (ocr?); example computes STDEV×100÷Expectancy.
- **Internal inconsistency** (p.135 vs p.170): SQN 1.7-2.49 with 10 positions → ≤0.8% (p.135) vs ≤1% (p.170).
- **df anomaly** (p.380-381): worked example reads SQN 1.85 (100 trades) against the df=60 row while the footnote states df = N−1 = 99 — the thresholds differ (1.671/1.980 vs ~1.66/1.98); conservative but unexplained.
- **pdf 54-55 OCR-blank**: Figures 3-1/3-2/3-3 (Systems SQN1-3) lost; partial recovery from Table 3-13 (SQN1 E 0.76R/22% win; SQN2 0.32R/72%; SQN3 0.45R/64%).
- **Acknowledged source bias** (p.142): the Ch10 random-entry signals were selected AFTER finding an exceptionally profitable run, then reused for all sizing studies — the ~1,700× spread is internally valid but the base system is itself a selected sample.
- **CPR ex.5** (p.115): 121 QQQQ put contracts flagged "illustrative; huge risk" — a worked example, not an endorsement.
- **Switch-point table** (p.200): appears truncated after the 600% column (ocr?); optional-switch row is flat 222.9 (p.201 confirms).

## Distilled notes location
Full per-page distilled notes (S4) are in docs/research/learned/_chunks/tharp_position_sizing/chunk_1..4.md; per-chunk closed-book recall audits (S8): docs/research/learned/audits/tharp_position_sizing.md. This file is the book-level summary + accounting. Playbook candidates: docs/research/learned/synthesis/tharp_position_sizing.md.

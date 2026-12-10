# Synthesis: Van Tharp's Definitive Guide to Position Sizing (Van K. Tharp)

Source: committed distillation (chunks 1-4, pdf p.1-399 = 100% accounting, 352 actionable; book page ≈ pdf page − 19). Native frame: position sizing as the objective-meeting system component — this book is THE sizing source in the doctrine; it presupposes an R-multiple bookkeeping layer and a validated system, and it feeds gate and exit candidates downstream.

## Book thesis (own words)
Sizing is the part of the system that answers "how much," and its sole purpose is hitting objectives you defined before trading — a profit goal and a ruin line. Express every trade as a multiple of initial risk (R), quantify system quality with SQN = (E/SD)×√N, simulate worst cases instead of trusting one backtest path, then choose the sizing model whose simulated goal/ruin profile matches your objectives. On identical random-entry signals the book's six sizing variants spanned ~1,700× in final equity — model choice, not entries, dominates outcomes. Safe size scales with system quality, with how tightly losses cluster near 1R, and inversely with the number of simultaneous positions; any method that sizes up when behind (Martingales, Kelly, optimal f, sell-half rules) optimizes the mean at near-certain ruin and belongs on the avoid list. You have not yet seen your worst loss; size so the worst case, including correlated adverse moves, is survivable.

## Doctrine mapping (S5 buckets; [chunk-page] cites)
### Sizing (primary — the book's core)
- [1-28] 1%-equity-risk bridge: expectancy-in-R ≈ % gain per trade (principle)
- [2-114] CPR: P = C ÷ R, C = equity × risk%, R = per-unit stop risk; round down, reject if R > C (formula)
- [2-126] percent-risk core: size = (equity × risk%) ÷ initial-stop loss (formula)
- [2-124] percent-volatility: units = (equity × vol%) ÷ ATR$; portfolio vol cap 5-10% (formula)
- [2-116] three equity bases: core < reduced-total < total in conservatism (definition)
- [2-135] max heat by SQN: 1% (SQN<1.3) → 25% (SQN≥5); heat < 100% ÷ largest negative R (table)
- [2-171] market's money: Risk = min(1%×BASE + 10%×MM, 4%×TOTAL); five reset methods (formula)
- [2-181] FRPS ladder: +1 unit per (units × delta) of gains; peak ~10% risk mid-curve (table)
- [3-213] R-drawdown sizing: risk% = DD% ÷ max R-DD at accepted probability (25%/60R = 0.4%) (rule)
- [3-210] two-tier: no-ruin level on core, aggressive tier on profits, switch at pre-simulated threshold (rule)
- [4-307] 2.5% of starting equity + 5% of profits; 2.5%-only below start (formula)
- [4-308] Williams: contracts = account × multiplier (0.15/0.06) ÷ largest loss — avoid-list (formula)
### Risk
- [1-41] 10% risk on the 0.966R sample system → five losses strip 54.8% of equity (table)
- [2-102] recovery table: 50% DD needs +100%, 90% needs +900%; gain = DD ÷ (1−DD) (table)
- [2-133] group risk: correlated clusters move together; cap per group (1%/position, 3%/group) (rule)
- [3-209] heat ceilings by worst-case loss: 5R → ~20% heat; 2R → conceivably 50% (parameter)
- [4-295] ruin cliff: doubling size can move from survival to certain ruin on the 5R loss; degradation is steeper than improvement (warning)
- [3-218] correlated positions at high risk "could easily produce financial ruin" even with a good system (warning)
### System design
- [1-13] sizing is a separate system overlaid on the trading system, built for objectives (principle)
- [1-74] 9-point system-knowledge summary (R, R-multiples, mean/SD, SQN, six market types, simulation, worst-case sizing) (checklist)
- [2-118] benchmark system: Donchian 55/21 breakout, $1M, 1981-1991 — the sizing-test vehicle (setup)
- [4-391] complete system = setup + entry + worst-case stop + profit exit + position sizing (definition)
- [3-252] multiple uncorrelated systems raise frequency and hedge single-bag failures (rule)
### Validation
- [1-47] SQN = (E/SD)×√N is a t-score; scale: <1 hard … ≥7 Holy Grail (formula)
- [1-52] N-cap fix: >100 trades → (E/SD)×10; <100 → trades/year as N (rule)
- [1-61] representativeness: ≥30 trades per each of six market types (≥180) before trusting stats (checklist)
- [1-62] Monte Carlo: 100+ with-replacement resamples; % profitable samples ≈ reliability (process)
- [1-66] break-detection: judge live streaks/drawdowns against simulated outer boundaries, not intuition (example)
- [1-73] per-regime SQN: System X flips from 1.94 overall to >4 in quiet trending regimes (table)
- [3-244] optimize sizing across the full simulated path set, never one backtest path (principle)
- [3-249] treat the simulated DD probability (e.g., 10.5% ≥ 14.8R) as next year's budget (example)
### Psychology
- [1-76] ten biases (lotto, need-to-be-right, percent-gain, consensus, authority, prediction, facts, small numbers, belief persistence, representation) block sizing math (analysis)
- [1-81] need-to-be-right R-distribution: 70% winners → −8.5R vs golden-rule +3R (table)
- [2-105] gambler's fallacy distorts sizing more than any other bias (warning)
- [2-100] Vince's 40 PhDs: 2 of 40 made money at 60%/1:1 odds — oversizing + streak beliefs (example)
- [3-231] confidence is not predictive of trade success; journal before sizing on conviction (warning)
- [4-307] expect ~half of backtest efficiency live; verify you can stomach the formula's drawdowns (warning)
### Entry
- [1-62] market-type filters as entry gates (bear-fund: red-light model + weekly −2.5% + 5-week-lower) (rule)
- [1-78, 87] entry/stock-picking is the smallest lever; exits and sizing make the money (analysis)
- [3-246] go-live rule: after sizing, NOT trading a small amount should seem unwise; scale only on real-money proof (rule)
- [4-288] never enter before the abort point (initial stop) is set (rule)
### Exit
- [1-25] 25% trailing stop as canonical exit; stop ratchets up, never down (rule)
- [2-142] benchmark exits: 3× volatility trailing stop recalculated daily (setup)
- [3-214] scale-out exits: trim contracts to restore open-risk caps; never move stops to keep size (rule)
- [3-215] no buy-backs after temporary open-risk decreases (Basso practice) (rule)
- [4-289] stops come from the system ("where you are wrong"), never from sizing (rule)

## Playbook candidates (parametrized gates)
- **TPS-R-BOOK** [1-27,30-34]: adopt R bookkeeping before any sizing rule — predefined stop per position, results as R-multiples (total-risk method, 1-decimal).
- **TPS-SQN-GATE** [1-50,52,58]: promotion gate — SQN ≥ 2.5 (N=100 basis) with N-cap fix and floors (10 trades→3.5, 20→3.0, 30→2.5); feeds our validation gate.
- **TPS-REGIME-SQN** [1-61,72-73]: ≥30 trades per market type; per-regime SQN; trade only regimes with SQN > 4; feeds entry-filter candidates.
- **TPS-MC-VALIDATION** [1-62-67, 3-244,249]: 10,000× with-replacement sims; % profitable samples, avg/worst R-DD, streak boundaries, 95% DD duration recorded per system; feeds break-detection.
- **TPS-CPR** [2-114-115]: P = C ÷ R with rejection when R > C; ATR-substituted variant for exposure equalization.
- **TPS-PCTRISK-CAPS** [2-126-129]: percent-risk core with OPM <1% / own ≤3% (SQN-gated) / tight-stop half-cap; margin cost cross-check; ATR-multiple stops preferred.
- **TPS-VOL-EXPOSURE** [2-124-126, 4-292]: percent-volatility sizing with 5-10% portfolio vol cap; coincides with percent risk under vol-based stops.
- **TPS-HEAT-GOVERNANCE** [2-133-135, 3-208-209]: heat < 100%/largest negative R; SQN-scaled heat caps (Tables 9-3, 14-1, 14-2); per-position = heat ÷ concurrent; group caps per correlated cluster; feeds portfolio-level risk gate.
- **TPS-MM-SPLIT** [2-171-174]: Risk = min(1%×BASE + 10%×MM, 4%×TOTAL) with pre-chosen reset; conservative BASE + aggressive profits.
- **TPS-TWOTIER** [3-210-212, 3-253]: base at <1%-ruin level, switch to aggressive tier only after gain ≥ simulator's average DD (13-2: 0.4%→1.2% at +40%; Anderson 0.6%→4% at +15%).
- **TPS-RDD-SIZING** [3-212-213]: risk% = tolerated DD% ÷ max R-DD at accepted probability; becomes heat under concurrent positions — divide across them.
- **TPS-SCALE-OUT-MONITOR** [2-146, 3-213-215, 4-305]: periodic open-risk (≤3% total / Basso 6% per position) and open-volatility (≤2%) monitor; trim by selling, never by loosening stops; no re-entry after temporary dips; feeds exit candidates directly.
- **TPS-REBALANCE-SQN** [3-216-217]: ≥5 uncorrelated systems, monthly rebalance toward SQN-weighted targets; levered rebalancing matched static DD at higher return (1.211× → 15.28%).
- **TPS-FRPS-MAXDD** [2-190-193, 3-202-204]: fixed-ratio only with SQN ≥ 2.5, delta = ½ peak simulated MaxDD, initial bet = tolerable loss ÷ MaxDD, paper-trade below one delta, switch to percent risk when larger; else prefer TPS-MM-SPLIT.
- **TPS-AVOID-LIST** [3-224-237, 4-306,308]: no size-up-when-behind (Models 23-26), no Kelly% = W − [(1−W)/R], no optimal f, no F = p − (1−p), no sell-half-at-costs-covered, no Williams ÷ largest-loss — guardrail flag for any candidate proposing these.

## Cross-links to doctrine areas
- **This book is THE sizing source**: 287 sizing-tagged entries dwarf every other area; all 15 candidates above are sizing-first. Candidate status: all "candidate" — none promoted; each needs our own R-distribution + objectives to parameterize.
- **Feeds gate candidates**: TPS-SQN-GATE (validation gate on system quality), TPS-HEAT-GOVERNANCE (portfolio risk gate), TPS-REGIME-SQN (entry/regime gate), TPS-MC-VALIDATION (promotion evidence), TPS-AVOID-LIST (negative gate — blocks sizing-up-when-behind proposals).
- **Feeds exit candidates**: TPS-SCALE-OUT-MONITOR is an exit-adjacent rule (trim by selling at exposure caps, keep stops fixed); the 25% trailing stop [1-25] and 3×-vol trailing stop [2-142] are exit templates; "stops come from the system, not sizing" [4-289] defines the boundary between our exit doctrine and sizing; R-drawdown sizing depends on exit width — stop placement defines R, so exit doctrine changes every sizing number.
- **Dependency chain**: exits define R → R-distribution defines SQN → SQN + objectives define heat and model choice → heat divides across concurrent positions → scale-out monitor keeps realized heat near target.

## Open questions
- One-trade-at-a-time simulations: how to adapt Tables 14-1/14-2 heat values to correlated portfolios (the book's own division heuristic may understate joint-tail risk) [3-165,167,209,218].
- Objectives formalization: book's dialogue yields "goal + ruin probability"; what fixed (goal, ruin-DD, ruin-prob) triple should our pipeline default to? [2-157-158]
- 2006-era benchmark backtests: structural lessons (denominator dominance, heat/SQN scaling) vs stale absolute numbers.
- Text-vs-table mismatches in Tables 14-1/14-2 (3%/2.4%, 6.2%/4.8%) await re-OCR of pdf 208-209 before gating on exact heat numbers — use the conservative table values meanwhile.
- FRPS and GRPS: only one known practitioner (Chris Anderson); treat TPS-FRPS-MAXDD as research-only unless we simulate our own MaxDD floor [3-204, 4-293].

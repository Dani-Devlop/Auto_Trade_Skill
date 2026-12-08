# chunk_1 pages 1-196

## Coverage
- actionable: 138 pages (30-46, 50-67, 70-82, 86-99, 102-115, 120-128, 130-137, 140-154, 156-162, 168-175, 178-184, 188-194, 196)
- skipped: 58 pages (1 no-text-layer; 2-4 front matter praise blurbs; 5 no-text-layer; 6-13 front matter title/copyright/dedication/epigraph, 11+13 no-text-layer; 14-24 front matter TOC; 25 no-text-layer; 26-29 front matter about-author/preamble divider, 27+29 no-text-layer; 47-49 references only + part divider/no-text-layer; 68-69 exercises+references only; 83-85 bibliography only + no-text-layer; 100-101 exercises/references + no-text-layer; 116-119 exercises/references + part divider/no-text-layer; 129 exercises/references only; 138-139 exercises/bibliography + no-text-layer; 155 references only; 163-165 exercises/references + no-text-layer; 166-167 part divider/no-text-layer; 176-177 exercises/references + no-text-layer; 185-187 exercises/references/bibliography; 195 exercises/references only)

## Distilled notes

### p.1 (skipped: no text layer)

### p.2-4 (skipped: front matter — praise blurbs)

### p.5 (skipped: no text layer)

### p.6-13 (skipped: front matter — title page, copyright, dedication, Arbuthnot epigraph; pp.11,13 no text layer)

### p.14-24 (skipped: front matter — table of contents)

### p.25 (skipped: no text layer)

### p.26-29 (skipped: front matter — About the Author, Preamble divider; pp.27,29 no text layer)

### p.30 (actionable)
- [principle/analysis] Finance books fail in two ways: elegant math describing a nonexistent world, or practice without theory that overfits and fails; LdP's goal is practitioner experience formalized rigorously, bridging academia and industry.
- [principle/analysis] Firms importing off-the-shelf ML from academia/Silicon Valley will lose money: beating the wisdom of crowds is harder than recognizing faces; backtest overfitting is the signature difficulty that makes financial ML its own subject.

### p.31 (actionable)
- [exception/operations] Sisyphus paradigm: funding 50 siloed PhDs to each deliver a strategy in six months always backfires — each settles for (1) a false positive that looks great in an overfit backtest or (2) crowded low-Sharpe factor investing; the board cancels the project.
- [condition/money] Even if 5 of the 50 find a true discovery, the profits cannot cover 50 salaries, so the successful quants relocate for proper reward.

### p.32 (actionable)
- [principle/operations] Meta-strategy paradigm: every successful quant firm runs research as a factory — each quant specializes in one station of an assembly line while keeping a holistic view, producing discoveries at a predictable rate (the Berkeley Lab model that added 16 elements to the periodic table).
- [analysis/psychology] Discretionary PMs rationalize every bet with a story and cannot work as a team (50 salaries eventually buy the work of one); applying that silo formula to quant projects is the core failure mode.

### p.33 (actionable)
- [principle/money] Macroscopic alpha (simple econometric tools) is nearly extinct; only microscopic alpha remains and requires capital-intensive industrial ML — yet total profits are larger (modern miners extract 2,500 t of gold/yr vs the conquistadors' 1.54 t average).
- [process/operations] Book structure by production chain: Part 1 data analysis, Part 2 modelling/research, Part 3 backtesting/discovery evaluation, Part 4 informative features, Part 5 HPC recipes.

### p.34 (actionable)
- [definition/operations] Data curators collect, clean, index, adjust and deliver data; they must know context (cancel-with/without-replacement, bond recalls, splits, futures rolls, decentralized FX) — specialization beyond the book's scope.
- [definition/analysis] Feature analysts transform raw data into informative signals and catalogue libraries of findings, NOT strategies; e.g., sell-off probability spikes when offers are cancelled-replaced with market sells while bids are replaced deeper in the book.
- [definition/entry] Strategists formulate a general theory that explains collections of features and names the economic mechanism that makes an agent lose money to us (behavioral bias, asymmetric information, regulatory constraints); features may come from a black box but the strategy is built in a white box — gluing features together is not a theory.

### p.35 (actionable)
- [definition/validation] Backtesters assess profitability under alternative scenarios (history is one random path, not necessarily the likeliest) and must incorporate meta-information — the number of trials — to estimate the probability of backtest overfitting; results go to management only, never reused by other stations.
- [definition/operations] Deployment team guarantees production code is logically identical to the prototype and optimizes latency (process schedulers, Jenkins, vectorization, multithreading, GPU, Hadoop, Slurm).

### p.36 (actionable)
- [process/operations] Strategy lifecycle (cursus honorum): (1) embargo on post-backtest data, (2) paper trading on a live feed until evidence accumulates, (3) graduation to a real position with precise risk/return/cost attribution, (4) re-allocation as a concave function (small initial allocation, grows if performing, shrinks as performance decays), (5) decommission when the theory loses empirical support.
- [process/operations] Release new strategy variations in parallel with old versions; older versions keep smaller allocations as diversification weighted by track-record confidence.

### p.37 (actionable)
- [table/operations] Table 1.1 maps every chapter to six challenge columns (financial data, software, hardware, math, meta-strategy, overfitting); chapters 11-16 carry the math+overfitting load.
- [principle/money] Data problem is garbage-in-garbage-out: work with unique, hard-to-manipulate data — if you are its only user, whatever its value is all yours; software: develop your own classes, since popular libraries mean competitors tapping the same well.

### p.38 (actionable)
- [principle/operations] Hardware: ML involves some of the most computationally intensive tasks in mathematics — structure every library so functions can be called in parallel; math: solve intractable problems by experiment rather than proof (Bailey-Borwein-Plouffe spigot algorithm for pi found without proof).

### p.39 (actionable)
- [principle/operations] Meta-strategy credo: "The money is not in making a car, it is in making a car factory" — professionals mass-produce strategies methodically (Ernest Lawrence's lab philosophy), not by inspiration.
- [principle/risk] Overfitting is unethical — it promises what cannot be delivered, and done knowingly it is scientific fraud; ML's flexibility plus finance's low signal-to-noise ensures careless users generate false discoveries at ever-greater speed.

### p.40 (actionable)
- [table/analysis] Table 1.2 pitfall→solution map: chronological sampling→volume clock (Ch2); integer differentiation→fractional (Ch5); fixed-time-horizon labels→triple-barrier (Ch3); learning side+size together→meta-labeling (Ch3); non-IID weighting→uniqueness weights + sequential bootstrap (Ch4); CV leakage→purging+embargo (Ch7,9); walk-forward backtests→combinatorial purged CV (Ch11,12); backtest overfitting→synthetic data + deflated Sharpe ratio (Ch10-16).
- [definition/operations] Audience/requisites: experienced Python developers using sklearn, pandas, numpy, scipy, multiprocessing, matplotlib (conventional prefixes pd/np/mpl).

### p.41 (actionable)
- [analysis/psychology] The next automation wave is judgment calls (loans, ratings, earnings forecasts), not rule-following: machines decide on facts without conflicts of interest and always comply with programmed law, leaving auditable logs; NYSE once closed Wednesdays in 1968 just so back offices could catch up.
- [analysis/analysis] ML sees subtle patterns in 100-dimensional, fast-changing worlds as easily as humans navigate 3-D; human ape brains are fine-tuned for a static world and learn slowly, while algorithms improve daily.

### p.42 (actionable)
- [principle/psychology] Quantamental optimum: no human beats a computer at chess, and no computer beats a human+computer team — meta-labeling (Ch3) is the concrete technique letting an ML layer ride on top of discretionary calls.
- [principle/analysis] Financial ML vs econometrics: econometrics is multivariate linear regression (18th-century technology, mastered by Gauss before 1794) whose models do not learn; ML finds patterns first, then theory is built and tested on independent data — "Where is our Kepler?" (finance lacks its Principia because it never considered non-linear functions).

### p.43 (actionable)
- [exception/psychology] The black-box objection is prejudice rooted in ignorance: to practitioners ML is a transparent, well-defined pattern-recognition function (a white box); the Socratic remedy is education.
- [analysis/operations] The book is algorithm-agnostic (CNN, AdaBoost, RF, SVM all fine): the non-trivial shared problems are data structuring, labeling, weighting, stationarity, CV, feature selection/importance, overfitting and backtesting.

### p.44 (actionable)
- [principle/validation] Backtest overfitting is "arguably the most important open problem in all of mathematical finance" — its P-versus-NP: solved, a backtest would be almost as good as cash instead of a sales pitch.
- [condition/risk] Finance makes overfitting worse than other fields: shorter datasets, lower signal-to-noise ratio, and no laboratory where experiments control environmental variables.

### p.45 (actionable)
- [analysis/operations] U.S. National Labs practiced ML for decades before it was cool, achieving breakthroughs through interdisciplinary teams with division of labor — the production-chain model that inspired the meta-strategy paradigm; Chapter 22 contributed by Horst Simon and Kesheng Wu (Berkeley Lab/NERSC).

### p.46 (actionable)
- [analysis/money] Exercise facts: only ~17% of hedge-fund assets (~$500B total, June 2017, up from $386B a year earlier) are managed quantitatively while quant firms dominate profitability — a massive reallocation is underway; reproducing a published annualized Sharpe>2 backtest (95% confidence) on the authors' own data still likely yields a false discovery because of undisclosed multiple testing.

### p.47-49 (skipped: references/bibliography only; Part 1 divider p.48; p.49 no text layer)

### p.50 (actionable)
- [principle/analysis] Start from unstructured raw data you process yourself — consuming someone else's processed dataset means you will discover what they already know or soon will.
- [definition/analysis] Four essential types of financial data, ordered by increasing diversity: fundamental, market, analytics, alternative.
- [parameter/analysis] Fundamental data is reported with a lapse: Bloomberg indexes values by the report's last date, which precedes release (often ~1.5 months) — a classic misalignment that makes many factor-investing findings non-reproducible.

### p.51 (actionable)
- [table/analysis] Table 2.1: fundamental (assets, liabilities, sales, macro), market (price/vol/implied vol, quotes/cancellations, aggressor side), analytics (ratings, earnings expectations, news sentiment), alternative (satellite/CCTV, searches, chats, metadata).
- [definition/analysis] Backfilling assigns values unknown at the time; reinstated values amend an initial release — a quarterly GDP print typically has three values (original + two revisions); assigning final values to first-release dates is a common backtesting error (revisited Ch11).
- [analysis/analysis] Fundamental data is extremely regularized, low-frequency and accessible → little exploitable value remains; useful mainly in combination with other types.

### p.52 (actionable)
- [analysis/microstructure] Market data: reconstruct the full trading book from raw FIX messages; every participant leaves a characteristic footprint — TWAP algorithms get front-run on their end-of-day hedging, human GUI traders trade round lots; >10 TB/day makes it a prime research dataset.
- [definition/analysis] Analytics = derivative data processed for you (banks, research firms, sentiment vendors): signal pre-extracted, but costly, methodology possibly biased/opaque, and you are never the sole consumer.

### p.53 (actionable)
- [definition/analysis] Alternative data is primary information not yet reflected elsewhere — tanker/pipeline traffic moves months before Exxon's earnings or analysts' commentary; produced by individuals, business processes, sensors; costs and privacy are the problems.
- [principle/money] Data that is hard to store, manipulate and operate is always the most promising — if a dataset annoys your infrastructure team, competitors likely gave up midway or processed it wrong.
- [definition/analysis] Bars: ML needs a regularized table, so parse unstructured feeds into rows ("bars") — standard bar methods vs advanced information-driven methods.

### p.54 (actionable)
- [rule/analysis] Avoid time bars: markets do not process information at constant time intervals, so they oversample low activity and undersample high activity; time-sampled returns show serial correlation, heteroscedasticity and non-normality (GARCH partly exists to patch this wrong sampling).
- [definition/analysis] Tick bars sample every pre-set number of transactions (e.g., 1,000) — Mandelbrot & Taylor 1967: price changes over a fixed number of transactions may be Gaussian while fixed-time changes follow stable Paretian laws with infinite variance; Ané & Geman 2000 confirm trading-activity clocks move returns closer to IID Normal.
- [exception/microstructure] Tick-bar outliers: opening/closing auctions accumulate the book then publish one outsized clearing trade worth thousands of ticks reported as one tick.
- [definition/analysis] Volume bars fix tick fragmentation (1 buy vs 10 orders of size 1, or artificial partial fills) by sampling per pre-set units exchanged; Clark 1973 showed volume-clock sampling beats tick bars statistically and suits price-volume microstructure theories.

### p.55 (actionable)
- [principle/money] Dollar bars sample per pre-set market value exchanged: shares traded scale with price (after +100% appreciation, $1,000 needs half the shares), so dollar bar counts per day are far more stable across years than tick or volume bar counts.
- [exception/analysis] Corporate actions (new issuance, buybacks since 2008) distort tick/volume counts even after split adjustment; dollar bars are robust, and bar size can be adjusted dynamically with free-float market cap (stocks) or outstanding debt (fixed income).
- [figure/analysis] Fig 2.1 (p.55): average daily frequency of tick, volume and dollar bars — exponentially weighted bar counts fluctuate wildly for tick/volume bars but far less for dollar bars at fixed size.

### p.56 (actionable)
- [definition/microstructure] Information-driven bars sample more frequently when new information arrives, in the microstructural sense that persistent imbalanced signed volume signals informed traders — the goal is to act before prices reach the new equilibrium.
- [definition/microstructure] Tick rule: b_t = sign(Δp_t), carrying b_{t-1} forward when Δp_t = 0, with boundary b_0 set to the previous bar's terminal b_T.
- [definition/microstructure] Tick imbalance bars (TIB): θ_T = Σ b_t; expected imbalance E0[θ_T] = E0[T](2P[b=1]−1) with both terms estimated as EWMAs of prior bars; a TIB closes at the smallest T with |θ_T| ≥ E0[T]·|2P[b=1]−1|.

### p.57 (actionable)
- [analysis/microstructure] TIBs are produced more frequently under informed one-sided trading and can be read as buckets of trades containing equal amounts of information, regardless of volumes, prices or tick counts.
- [definition/microstructure] Volume/dollar imbalance bars (VIB/DIB): θ_T = Σ b_t·v_t with v_t = securities (VIB) or dollars (DIB); E0[θ_T] = E0[T](v+−v−) = E0[T](2v+−E0[v_t]) where v± = P[b=±1]E0[v_t|b=±1]; bar closes at argmin{|θ_T| ≥ E0[T]·|2v+−E0[v_t]|}.

### p.58 (actionable)
- [analysis/microstructure] VIB/DIB are the information-based analogue of volume/dollar bars: they fix tick fragmentation and auction outliers and, because no constant bar size is used, survive corporate actions via dynamic thresholds.
- [definition/microstructure] Tick runs bars (TRB): θ_T = max{Σ_{buys} b_t, −Σ_{sells} b_t} — counts each side without offsetting (sequence breaks allowed), a more useful definition than longest-streak length; E0[θ_T] = E0[T]·max{P[b=1], 1−P[b=1]}; large traders sweeping the book with iceberg/child orders leave such runs.

### p.59 (actionable)
- [definition/microstructure] Volume/dollar runs bars (VRB/DRB): θ_T = max{Σ_{buys} b_t·v_t, −Σ_{sells} b_t·v_t}; E0[θ_T] = E0[T]·max{P[b=1]E0[v_t|b=1], (1−P[b=1])E0[v_t|b=−1]}; sample when one side's traded volume exceeds its expectation.
- [process/analysis] Multi-product series (changing-weight spreads, reinvested baskets, index reconstitutions, contract rolls) alter the series' nature and must be handled properly or structural breaks will mislead the research (link to Ch17).

### p.60 (actionable)
- [definition/money] ETF trick: convert any complex multi-product dataset into a single $1-investment series resembling a total-return ETF, so code only ever assumes cashlike non-expiring instruments; otherwise changing spread weights fake PnL convergence and spreads can price negative.
- [definition/analysis] Input bar columns: o_{i,t} raw open, p_{i,t} raw close, φ_{i,t} USD value of one point (includes FX), v_{i,t} volume, d_{i,t} carry/dividend/coupon (also chargeable margin/funding cost); all instruments must be tradeable at each bar boundary.

### p.61 (actionable)
- [rule/money] ETF trick recursion: holdings h_{i,t} scale allocations ω (de-levered by Σ|ω_{i,t}|), δ_{i,t} is the bar-over-bar market-value change, and K_t = K_{t-1} + Σ h_{i,t-1}·φ_{i,t}·(δ_{i,t}+d_{i,t}) with K_0 = 1; PnL reinvested at rebalance/roll bars B prevents negative prices; use o_{i,t+1} when the new contract's close is unknown at a roll.
- [parameter/money] Three extra series per bar: rebalance cost c_t = Σ(|h_{t-1}|p_t + |h_t|o_{t+1})·φ·τ (treat as a negative dividend, NOT embedded in K_t or shorting the spread fakes profits), bid-ask cost c̃_t = Σ|h_{t-1}|p_t·φ·τ charged per unit traded, and tradable volume v_t = min_i v_{i,t}·|h_{i,t-1}| (least active member); τ = cost per $1 traded (e.g., 1E-4); non-linear costs can be simulated on top.

### p.62 (actionable)
- [rule/risk] PCA weights: with VW = WΛ (eigenvalues descending), risk attributed to component n is R_n = [W'ω]_n²·Λ_{n,n}/σ² (the R_n sum to 1); to hit a target risk distribution R, set β_n = sqrt(R_n/Λ_{n,n})·σ and convert back ω = Wβ; rescaling ω only rescales σ.
- [figure/risk] Fig 2.2 (p.62): contribution to risk per principal component — inverse-variance allocation spreads risk over nearly all PCs while the PCA portfolio concentrates all risk in the lowest-variance component.
- [figure/analysis] Snippet 2.1 (p.62): pcaWeights(cov, riskDist=None, riskTarget=1.) — eigh decomposition sorted descending; riskDist=None puts all risk on the smallest-eigenvalue PC (last eigenvector rescaled to riskTarget).

### p.63 (actionable)
- [rule/money] Single-future roll: build a cumulative roll-gaps series (next open minus previous close at each contract change, per FUT_CUR_GEN_TICKER) and subtract it from prices; matchEnd=True rolls backward (end of rolled series = end of raw), False rolls forward.
- [figure/analysis] Snippet 2.2 (p.63): rollGaps + getRolledSeries — HDF5 Bloomberg tick bars, gaps computed between prior close and roll-date open, cumsum, deducted from Close/VWAP.

### p.64 (actionable)
- [rule/risk] Rolled prices are for simulating PnL and mark-to-market; raw prices must still size positions and determine capital consumption — rolled prices can go negative in contracts that sold off while in contango (try Cotton #2 or Natural Gas).
- [rule/money] Non-negative rolled series: compute r = rolled price change over previous RAW price, then form prices as (1+r).cumprod() (Snippet 2.3).

### p.65 (actionable)
- [rule/analysis] Downsampling (linspace/uniform) is arbitrary and ignores predictive relevance; event-based sampling instead defines significant events (structural breaks, signals, microstructure phenomena, macro releases, volatility spikes, spread dislocations) and lets ML learn whether a prediction function exists there.
- [process/entry] If no accurate prediction exists under an event definition, redefine the event or try alternative features — sampling is an iterative research loop, not a fixed choice.

### p.66 (actionable)
- [rule/entry] CUSUM filter: S_t = max{0, S_{t-1} + y_t − E_{t-1}[y_t]}, S_0 = 0; a bar is sampled when S_t ≥ h (filter size), then S_t resets; the zero floor skips deviations that would push S_t negative — it detects upside runs from any reset level; symmetric variant tracks S+ (run-ups) and S− (run-downs).
- [figure/entry] Snippet 2.4 (p.66): getTEvents(gRaw, h) — symmetric CUSUM on first differences with E_{t-1}[y_t] = y_{t-1}; unlike Lam-Yam/Fama-Blume filter trading, it samples bars rather than generating alternating buy-sell signals.

### p.67 (actionable)
- [rule/entry] CUSUM's practical edge over Bollinger bands: hovering around a threshold does not fire multiple events — a full run of length h is required; S_t can be built from any feature (structural-break statistics like SADF, entropy, microstructure measures).
- [figure/entry] Fig 2.3 (p.67): CUSUM sampling of a price series — event bars only where cumulative moves exceed h from each reset level.
- [checklist/analysis] Ch2 exercises: compare tick/volume/dollar bars on weekly counts, serial correlation, variance-of-variances, Jarque-Bera; CUSUM with h = std of daily returns (2.4) vs of absolute returns (2.5) to see which sample is least heteroscedastic.

### p.68-69 (skipped: exercises tail + references only)

### p.70 (actionable)
- [definition/exit] Fixed-time horizon labels: y_i ∈ {−1,0,1} by comparing the h-bar return r_{ti0,ti0+h} = p_{ti0+h}/p_{ti0} − 1 against a fixed threshold τ — the near-universal labeling in the ML finance literature, and flawed.

### p.71 (actionable)
- [exception/exit] Fixed-horizon flaws: built on time bars with bad statistics; a constant τ ignores volatility (σ ranges 1E-4 night to 1E-2 around the open, so most labels become 0 even when returns are predictable); worst, it ignores the path — every strategy faces stop-loss/margin limits, so labels ignoring stop-outs are unrealistic ("virtually no publication accounts for that").
- [rule/risk] Fixes: set τ dynamically as σ_{ti,0} from a rolling exponentially weighted std of returns (Snippet 3.1 getDailyVol, span0=100), and use volume/dollar bars whose volatility is closer to homoscedastic.

### p.72 (actionable)
- [definition/exit] Triple-barrier method: label by the FIRST barrier touched of three — profit-taking and stop-loss horizontal barriers set as multiples of estimated volatility (realized or implied), plus a vertical barrier at expiration (bars elapsed); upper first → 1, lower first → −1, vertical first → sign of return (author's preference) or 0; path-dependent via t_{i,1} ≤ t_{i,0}+h with return r_{ti0,ti1}; horizontal barriers need not be symmetric.
- [figure/exit] Snippet 3.2 (p.72): applyPtSlOnT1(close, events, ptSl, molecule) — events carries t1 (vertical barrier, NaN = none) and trgt (unit barrier width); ptSl[0]/ptSl[1] multiply trgt for upper/lower barriers, 0 disables; molecule is the per-thread subset for multiprocessing.

### p.73 (actionable)
- [checklist/exit] Eight barrier configurations [pt,sl,t1]: useful [1,1,1] (standard profit/stop/expiry), [0,1,1] (time exit unless stopped out), [1,1,0] (profit-take unless stopped, hold indefinitely otherwise — unrealistic); less realistic [0,0,1] (equivalent to fixed-horizon, still useful on volume/dollar/info bars when forecasts update within the horizon), [1,0,1] (hold through unrealized losses), [1,0,0] (hold until profit — could lock for years); illogical [0,1,0] (aimless stop-only) and [0,0,0] (no barriers, no label).

### p.74 (actionable)
- [figure/exit] Fig 3.1 (p.74): two triple-barrier configurations — (a) [1,1,0] where the lower horizontal barrier is touched first; (b) [1,1,1] where the vertical barrier is touched first.

### p.75 (actionable)
- [setup/exit] Learning side when no primary model exists: profit-take vs stop-loss cannot be distinguished, so horizontal barriers must be symmetric (or absent); Snippet 3.3 getEvents(close, tEvents, ptSl, trgt, minRet, numThreads, t1) filters targets > minRet and applies barriers in parallel.

### p.76 (actionable)
- [setup/operations] Barrier search is embarrassingly parallel: I = 1E6 events with h = 1E3 bars means up to one billion conditions on one instrument — mpPandasObj (Ch20) runs applyPtSlOnT1 across threads; with side unknown, ptSl=[ptSl,ptSl] and side fixed to long (symmetric barriers make side irrelevant to first-touch time).
- [rule/exit] Vertical barrier construction (Snippet 3.4): for each event index, the next price bar at or immediately after numDays (searchsorted on tEvents + Timedelta), passed as optional t1.

### p.77 (actionable)
- [definition/exit] getBins (Snippet 3.5): ret = price at first-touch barrier / entry price − 1, bin = sign(ret) ∈ {−1,0,1}; trivially adjustable to return 0 when the vertical barrier is touched first.
- [definition/sizing] Meta-labeling: build a secondary ML model that learns how to use a primary exogenous model — given the side decided upstream, learn the size including zero (no bet); with side known, horizontal barriers can be asymmetric (Snippet 3.6 extends getEvents with a side argument).

### p.78 (actionable)
- [rule/sizing] Meta-labeling bins (Snippet 3.7): ret is multiplied by side; bin = sign(ret) but set to 0 when ret ≤ 0 → labels {0,1}: a purely binary take-or-pass decision; when the secondary model predicts 1, its predicted probability sizes the bet while the primary model owns the side.

### p.79 (actionable)
- [figure/validation] Fig 3.2 (p.79): confusion matrix — precision = TP / predicted-positive area; recall (true positive rate) = TP / actual positives, the classification analogue of power; accuracy = (TP+TN)/all; F1-score = harmonic average of precision and recall; raising TPR generally costs FPR.

### p.80 (actionable)
- [rule/validation] Meta-labeling workflow: build a primary model with high recall even at low precision, then apply meta-labeling to its positives to filter out false positives — the secondary model decides whether to act or pass, it does not originate opportunities.
- [checklist/sizing] Four meta-labeling advantages: (1) builds ML on a white-box fundamental model (quantamental); (2) overfitting effects are limited because ML never picks the side; (3) decoupling side from size enables separate long-only and short-only strategies (rally features ≠ sell-off features); (4) high accuracy on small bets with low accuracy on large bets ruins you, so sizing deserves its own model.

### p.81 (actionable)
- [process/sizing] Quantamental recipe: (1) generate meta-labels from primary forecasts (asymmetric barriers allowed), (2) refit the model on meta-labels, (3) combine sides (model 1) with sizes (model 2); the primary can be any model — econometric, technical, fundamental, or pure human intuition, with features from market data to biometrics (structural breaks make PM calls better; fatigue/sleep loss makes them worse).
- [rule/sizing] Drop under-populated labels (Snippet 3.8): dropLabels recursively removes classes rarer than minPct=0.05 unless only two classes remain — some classifiers degrade with imbalanced classes.

### p.82 (actionable)
- [exception/operations] sklearn bug #8566 (standard numpy arrays instead of structured arrays/pandas objects) makes class imbalance handling fragile and is unlikely to be fixed soon; circumvent by dropping rare labels and building your own classes that extend sklearn.

### p.83-85 (skipped: bibliography only; p.85 no text layer)

### p.86 (actionable)
- [principle/validation] Labels are not IID: when t_{i,1} > t_{j,0} (i<j) both labels depend on the common return r_{tj0, min(ti1,tj1)}; most ML literature assumes IID, a key reason applications fail on financial series.

### p.87 (actionable)
- [analysis/validation] Blood-spillage analogy: overlapping financial labels are like spilled blood samples contaminating neighboring tubes, with a non-deterministic unknown spill pattern — finance is not plug-and-play for ML.
- [rule/validation] Restricting horizons so t_{i,1} ≤ t_{i+1,0} to eliminate overlap is a terrible solution: it subordinates sampling frequency to outcome horizon (monthly outcomes force monthly features) and to first-barrier touch; allow overlap and correct with sampling/weighting schemes instead.
- [definition/validation] Concurrent labels: indicator 1_{t,i} = 1 iff [t_{i,0},t_{i,1}] overlaps [t−1,t]; concurrency c_t = Σ_i 1_{t,i}; Snippet 4.1 mpNumCoEvents counts spans per bar — unclosed events (NaN t1) still impact weights, so they are closed at the last bar for counting.

### p.88 (actionable)
- [definition/validation] Average uniqueness: u_{t,i} = 1_{t,i}/c_t; ū_i = Σ_t u_{t,i} / Σ_t 1_{t,i} — the reciprocal of the harmonic average of concurrency over the label's lifespan; a uniqueness score in [0,1] per feature.
- [figure/validation] Fig 4.1 (p.88): histogram of uniqueness values derived from a t1 object — overlaps push most uniqueness mass well below 1.
- [figure/analysis] Snippet 4.2 (p.88): mpSampleTW computes ū_i as the mean of 1/numCoEvents over each label's lifespan (parallelized via mpPandasObj).

### p.89 (actionable)
- [rule/validation] No information leakage: ū_i requires future t1 values but is used only on the training set in combination with label information, never for forecasting.
- [analysis/validation] Bootstrap math: probability an item is never drawn in I draws with replacement is (1−1/I)^I → e^{-1}, so ~1−e^{-1} ≈ 2/3 of draws are unique; with only K ≤ I non-overlapping outcomes, expected uniqueness is 1−e^{−K/I} ≤ 1−e^{−1} — assuming IID draws oversamples redundant observations.

### p.90 (actionable)
- [rule/validation] Redundant draws wreck bagging: in-bag observations become near-copies (RF trees become copies of one overfit tree) and out-of-bag examples resemble in-bag ones, grossly inflating OOB accuracy (CV fix deferred to Ch7).
- [rule/validation] Two remedies: (1) drop overlapping outcomes — extreme information loss, not advised; (2) set sklearn BaggingClassifier max_samples = out['tW'].mean() (or a small multiple) so in-bag frequency matches uniqueness; random forests lack max_samples, so bag many trees instead.
- [definition/validation] Sequential bootstrap (Rao et al. 1997 inspiration): first draw uniform δ_i = 1/I; thereafter the probability of drawing j is recomputed from the average uniqueness that j would add to the existing draw sequence φ — overlaps (even exact repeats) stay possible but become decreasingly likely.

### p.91 (actionable)
- [rule/validation] Sequential bootstrap probabilities: δ_j^{(k)} = ū_j^{(k)} / Σ_k ū_k^{(k)}, where ū_j^{(k)} averages 1_{t,j}/(1+Σ_{k∈φ} 1_{t,k}) over j's lifespan; the resulting sample is much closer to IID than standard bootstrap (verify by measuring the increase in mean uniqueness).
- [figure/analysis] Snippet 4.3 (p.91): getIndMatrix(barIx, t1) — binary indicator matrix marking which price bars influence each label's outcome.

### p.92 (actionable)
- [figure/analysis] Snippet 4.4 (p.92): getAvgUniqueness — concurrency = column sums of indM, uniqueness = indM/c, average uniqueness = mean of nonzero uniqueness per label.
- [figure/analysis] Snippet 4.5 (p.92): seqBootstrap(indM, sLength=None) — at each draw, recompute each candidate's average uniqueness given φ, normalize to probabilities, and draw via np.random.choice.

### p.93 (actionable)
- [analysis/validation] Numerical example: labels y1 (r0,3), y2 (r2,4), y3 (r4,6) overlap; after drawing 2 first, recomputed uniquenesses give the already-drawn label the LOWEST second-draw probability and the non-overlapping label the HIGHEST — the mechanism that de-clusters bootstrap samples.
- [figure/analysis] Snippet 4.6 (p.93): example runner comparing standard vs sequential bootstrap uniqueness on the 3-label indicator matrix; Snippet 4.7 getRndT1(numObs, numBars, maxH) generates random t1 series for Monte Carlo.

### p.94 (actionable)
- [figure/analysis] Snippet 4.8 (p.94): auxMC returns {'stdU','seqU'} for one random t1 draw; Snippet 4.9 mainMC runs 1E6 iterations over 24 threads (~6 hours vs ~6 days serial).

### p.95 (actionable)
- [figure/validation] Fig 4.2 (p.95): Monte Carlo histograms — median average uniqueness 0.60 for standard bootstrap vs 0.70 for sequential; ANOVA on the difference gives a vanishingly small p-value, so sequential bootstrap wins at any reasonable confidence level.

### p.96 (actionable)
- [rule/sizing] Return-attribution weights: w̃_i = |Σ_{t∈[ti0,ti1]} r_{t-1,t}/c_t| — absolute log-returns uniquely attributed to label i (log returns so they are additive), then w_i = w̃_i·I/Σ_j w̃_j so weights sum to I (sklearn assumes default weight 1).
- [exception/sizing] Return attribution breaks for a "neutral" class (returns below threshold): there low returns should get HIGHER weights, not lower — another reason to drop neutral labels and let a low-confidence ±1 prediction imply neutrality; Snippet 4.10 mpSampleW implements the weights.

### p.97 (actionable)
- [rule/sizing] Time decay: piecewise-linear factors d[x] = max{0, a+bx} over x = cumulative uniqueness (NOT chronological time — chronological decay over-penalizes during redundancy-heavy stretches); newest observation gets weight 1 and others scale relative to it; c ∈ (−1,1] sets the slope via boundary conditions d at Σū = 1 and d(0 or −cΣū) = c; Snippet 4.11 getTimeDecay(tW, clfLastW=1).

### p.98 (actionable)
- [figure/sizing] Fig 4.3 (p.98): piecewise-linear decay factors for c ∈ {1, .75, .5, 0, −.25, −.5} — steeper erasure of old weights as c falls.
- [parameter/sizing] Decay cases: c=1 no decay; 0<c<1 linear decay but every observation keeps strictly positive weight; c=0 weights converge linearly to zero with age; c<0 the oldest fraction cT of observations is erased from memory; c>1 (allowed, if impractical) makes older observations weigh more — markets are adaptive (Lo 2017), so old examples matter less.
- [rule/sizing] Class weights correct under-represented labels: predicting liquidity crises (e.g., the May 6, 2010 flash crash) fails without up-weighting rare classes, since accuracy otherwise maximizes on the common labels and treats crashes as outliers.

### p.99 (actionable)
- [parameter/validation] sklearn class_weight='balanced' re-weights to simulate equal class frequencies (good default for {−1,1} labels where neutrality is implied by low-confidence predictions); 'balanced_subsample' applies balancing to in-bag bootstrapped samples; class weights not summing to J act like changing the regularization; beware bug #4324.

### p.100-101 (skipped: exercises/references; p.101 no text layer)

### p.102 (actionable)
- [principle/analysis] Standard stationarity transformations (integer differentiation) erase the memory that carries predictive power; complex techniques applied to memory-erased series likely produce false discoveries — the goal is a transformation ensuring stationarity while preserving maximum memory.

### p.103 (actionable)
- [principle/analysis] The stationarity-vs-memory dilemma: returns are stationary but memory-less; prices have memory but are non-stationary; find the minimum differentiation d that achieves stationarity while keeping memory — returns are just one (usually suboptimal) transformation, and zero differentiation (cointegration's special case) is as arbitrary as d=1.
- [rule/analysis] Supervised learners need stationary features (a new observation must map onto labeled examples), but stationarity is necessary-not-sufficient: over-differentiating defeats the forecasting purpose.
- [analysis/analysis] Literature: Hosking 1981 generalized ARIMA to fractional d, gaining long-term persistence/antipersistence; since then only ~8 journal papers by 9 authors, mostly about fast algorithms.

### p.104 (actionable)
- [definition/analysis] Method: (1−B)^d = Σ_{k=0}^{∞} C(d,k)(−B)^k with binet coefficient product Π_{i=0}^{k-1}(d−i)/k!; the fractionally differentiated series is the dot product X̃_t = Σ_{k=0}^{∞} ω_k·X_{t-k} with weights ω = {1, −d, d(d−1)/2!, −d(d−1)(d−2)/3!, ...}.

### p.105 (actionable)
- [definition/analysis] Integer d kills memory beyond k>d (d=1 gives ω = {1,−1,0,0,...}, i.e., returns); weights are generated iteratively: ω_k = −ω_{k−1}·(d−k+1)/k.
- [figure/analysis] Fig 5.1 (p.105): weights ω_k as k increases for d ∈ [0,1] — for 0<d<1 all weights after ω_0 are negative with |ω_k| < 1.

### p.106 (actionable)
- [figure/analysis] Fig 5.2 (p.106): weights for d ∈ [1,2] — ω_1 < −1 and ω_k > 0 for k ≥ 2, the over-differentiation regime.
- [figure/analysis] Snippet 5.1 (p.106): getWeights(d, size) implements the ω recursion (weights reversed for dot products); plotWeights sweeps d ∈ [0,1] and [1,2].

### p.107 (actionable)
- [condition/analysis] Convergence: for k>d, |ω_k/ω_{k−1}| = |(d−k+1)/k| < 1 so weights converge to zero (from the left if int[d] even, right if odd); for d ∈ (0,1), −1 < ω_k < 0 ∀k>0 — sign alternation is what makes X̃_t stationary as memory wanes.
- [parameter/analysis] Expanding-window fracdiff: relative weight-loss λ_l = Σ_{j=T−l}^{T−1}|ω_j| / Σ_{i=0}^{T−1}|ω_i|; drop the first l* values where λ > τ (e.g., τ=1E-2); as d→0+ more initial points must be dropped.
- [figure/analysis] Fig 5.3 top (p.107): expanding-window fracdiff (d=.4) of ES futures without weight-loss control — an extreme negative drift dominates because growing negative weights keep attaching to the initial observations.

### p.108 (actionable)
- [figure/analysis] Fig 5.3 bottom (p.108): same expanding-window fracdiff after controlling weight loss (τ=1E-2) — the drift is moderated yet still substantial, since early estimates mix different memory depths.
- [analysis/analysis] Expanding-window points {X̃_t} are computed on windows of different length, so the series starts biased; a fixed-width window is the correction.

### p.109 (actionable)
- [figure/analysis] Snippet 5.2 (p.109): fracDiff(series, d, thres=.01) — expanding-window implementation that skips initial points beyond the weight-loss tolerance.
- [definition/analysis] Fixed-width window fracdiff (FFD): truncate the weight sequence once |ω_{l*+1}| ≤ τ, then apply the SAME weight vector to every estimate — removes the expanding window's drift entirely.

### p.110 (actionable)
- [figure/analysis] Fig 5.4 (p.110): FFD(d=.4, τ=1E-5) on ES futures — a driftless blend of level plus noise; distribution no longer Gaussian (skewness and excess kurtosis come with memory) yet stationary.

### p.111 (actionable)
- [figure/analysis] Snippet 5.3 (p.110-111): fracDiff_FFD(series, d, thres=1e-5) — constant-width window, d may be any positive fractional.
- [definition/analysis] d* = minimum differentiation coefficient achieving stationarity: d*=0 if already stationary; d*<1 for unit-root series; d*>1 for explosive (bubble) behavior; the interesting regime is 0 < d* ≪ 1 — "mildly non-stationary" series where integer differentiation destroys excessive memory.

### p.112 (actionable)
- [analysis/analysis] ES futures evidence: original log-price ADF = −0.3387, returns ADF = −46.9114, 95% critical value −2.8623; ADF crosses the threshold near d = 0.35 where correlation with the original series is still 0.995 (returns correlate only 0.03) — stationarity achieved while keeping memory; virtually all finance papers over-differentiate at d=1 ≫ 0.35.
- [figure/analysis] Fig 5.5 (p.111): ADF statistic (right axis) and correlation with original series (left axis) vs d; Snippet 5.4 (p.112): plotMinFFD grid-searches d ∈ [0,1] and reports adfStat/pVal/lags/nObs/95% conf/corr.

### p.113 (actionable)
- [table/analysis] Table 5.1: ADF statistics of FFD(d) for 87 of the most liquid futures worldwide on a d grid from 0 to 1 (rows AD1...L1 shown through p.114).

### p.114 (actionable)
- [analysis/analysis] Table 5.1 conclusion: every one of the 87 futures achieves stationarity with d < 0.6, the great majority at d < 0.3 (95% critical value −2.8623); orange juice (JO1) and live cattle (LC1) need no differentiation at all — integer d=1 is over-differentiation across the board.

### p.115 (actionable)
- [process/analysis] Two legacy paradigms vs FFD: Box-Jenkins (returns: stationary, memory-less) and Engle-Granger (log-prices: memory but non-stationary, cointegration trick with unstable vectors) vs FFD (stationarity without renouncing memory; no cointegration trick needed for ML forecasting).
- [checklist/analysis] Practical recipe: (1) cumsum the feature series (guarantees some differentiation is needed), (2) compute FFD(d) for d ∈ [0,1] grid, (3) find minimum d where ADF p-value < 5%, (4) use FFD(d) as the predictive feature.

### p.116-119 (skipped: exercises/references; Part 2 divider p.118; p.119 no text layer)

### p.120 (actionable)
- [definition/analysis] Three sources of ML error: bias (unrealistic assumptions → underfit), variance (sensitivity to training-set changes → overfit, mistaking noise for signal), noise (irreducible σε²); MSE = bias² + variance + noise; ensembles combine weak learners of one algorithm into a stronger learner, cutting bias and/or variance.

### p.121 (actionable)
- [definition/analysis] Bagging: draw N bootstrap training sets, fit N estimators independently (parallel), average forecasts / majority-vote classes / mean probabilities; sklearn bug #8933 affects out-of-bag accuracy — workaround: rename labels in integer sequential order.
- [rule/analysis] Bagging variance reduction: V[(1/N)Σφ_i] = σ̄²·ρ̄ + σ̄²·(1−ρ̄)/N — averaging only helps while average correlation ρ̄ < 1; as ρ̄→1 variance stays σ̄² regardless of N.

### p.122 (actionable)
- [figure/analysis] Fig 6.1 (p.122): standard deviation of the bagged prediction as a function of N ∈ [5,30] and ρ̄ ∈ [0,1] (σ̄=1) — variance floor is set by ρ̄, not N.
- [principle/validation] One purpose of sequential bootstrapping (Ch4) is producing samples as independent as possible, lowering ρ̄ and hence bagged variance.

### p.123 (actionable)
- [rule/analysis] Bagging accuracy: with N independent classifiers of per-classifier accuracy p voting over k classes, P[X > N/k] follows a binomial tail; for N > p(p−1/k)^{-2}, bagged accuracy exceeds the individual accuracy whenever p > 1/k — but bagging cannot rescue poor classifiers (p ≪ 1/k): majority voting stays poor, only with lower variance.
- [figure/analysis] Fig 6.2 (p.124): accuracy of a bagging classifier vs individual accuracy P, number of estimators N (k=2); Snippet 6.1 computes the binomial probability.
- [analysis/analysis] Since achieving ρ̄ ≪ 1 is easier than p > 1/k, bagging is more likely to succeed at reducing variance than bias; Condorcet's Jury Theorem is the political-science analogue.

### p.124 (actionable)
- [rule/validation] Observation redundancy hurts bagging twice: near-identical draws push ρ̄≈1 (no variance reduction regardless of N — e.g., labeling over 100 bars warrants sampling ≤1% of observations per estimator) and OOB accuracy is inflated because OOB samples resemble in-bag ones; validate instead with StratifiedKFold(shuffle=False), prefer low k, and ignore OOB.
- [definition/analysis] Random forest adds a second randomness layer: each node split optimizes over a random subsample (without replacement) of attributes, decorrelating trees; RF gives variance reduction, feature importance (Ch8) and OOB accuracy (inflated in finance), but not lower bias than individual trees.

### p.125 (actionable)
- [checklist/validation] Five RF anti-overfitting setups: (1) lower max_features to force tree discrepancy; (2) early stopping via min_weight_fraction_leaf (e.g., 5%) until OOB accuracy converges to k-fold accuracy; (3) BaggingClassifier on DecisionTreeClassifier(entropy, max_features='auto', class_weight='balanced') with max_samples=avgU; (4) BaggingClassifier on RandomForestClassifier(n_estimators=1, bootstrap=False, class_weight='balanced_subsample') with max_samples=avgU; (5) replace standard bootstrap with sequential bootstrap.
- [figure/analysis] Snippet 6.2 (p.125): three alternative RF constructions in sklearn (clf0 plain RF, clf1 bagged single trees, clf2 bagged one-tree forests), all with max_samples=avgU.

### p.126 (actionable)
- [rule/analysis] Fit RF on a PCA of the features: rotating the feature space to align with axes reduces tree depth, speeding calculations and reducing overfitting; class_weight='balanced_subsample' protects minority classes.
- [definition/analysis] Boosting (Schapire 1990, after Kearns-Valiant 1989): resample by weights (uniform at first), fit one estimator, keep it only if accuracy exceeds an acceptance threshold (e.g., 50% binary), up-weight misclassified observations, repeat to N estimators, forecast as the accuracy-weighted average.

### p.127 (actionable)
- [figure/analysis] Fig 6.3 (p.127): AdaBoost decision flow — iterative reweighting and weighted ensemble of kept estimators.
- [rule/analysis] Boosting vs bagging: boosting fits sequentially, dismisses poor classifiers, reweights observations each iteration and averages with accuracy weights; it reduces BOTH variance and bias, but bias correction buys overfitting risk.

### p.128 (actionable)
- [principle/analysis] In finance bagging is generally preferable to boosting: bagging fights overfitting while boosting fights underfitting, and overfitting is the greater danger at finance's low signal-to-noise; bagging also parallelizes while boosting is inherently sequential.
- [rule/operations] Bagging for scalability: make the base estimator a poor-scaling algorithm (e.g., SVM) with tight early stopping — max_iter=1E5 (default -1) or tol raised above 1E-3; equivalents: max_depth in RF, min_weight_fraction_leaf; the per-estimator variance increase is offset by adding more independent base estimators.

### p.129 (skipped: exercises/references only)

### p.130 (actionable)
- [principle/validation] CV exists to estimate generalization error and prevent overfitting, yet standard CV fails in finance and even contributes to overfitting through hyper-parameter tuning; train/test partitions must not leak.
- [definition/validation] K-fold CV: partition into k subsets, train on k−1 and test on the held-out one per fold, yielding k performance metrics; a binary classifier "learned something" if CV accuracy > 1/2 (coin-flip level).

### p.131 (actionable)
- [figure/validation] Fig 7.1 (p.131): train/test splits in a 5-fold CV scheme.
- [rule/validation] CV's two finance uses: model development (hyper-parameter tuning) and backtesting; k-fold fails in finance because (1) observations are not IID and (2) the testing set is used repeatedly → multiple testing and selection bias.

### p.132 (actionable)
- [rule/validation] Leakage: serially correlated X (Xt ≈ Xt+1) plus overlapping labels (Yt ≈ Yt+1) means putting t and t+1 in different sets lets a classifier "predict" E[Y_{t+1}|X_{t+1}] even for irrelevant features — leakage inflates false discoveries most.
- [checklist/validation] Two leakage remedies: (1) drop training observations whose labels share information with test labels (no overlapping spans); (2) avoid overfitting the classifier — early stopping, bagging with max_samples = average uniqueness, or sequential bootstrap.
- [condition/validation] Leakage requires (Xi,Yi) ≈ (Xj,Yj) jointly — overlapping features alone or overlapping labels alone do not suffice.

### p.133 (actionable)
- [rule/validation] Purging: remove training observations whose label information set intersects the test label's; overlap iff train start ∈ test span, train end ∈ test span, or train span envelops the test span; Snippet 7.1 getTrainTimes implements it (test span collapsible to one item when contiguous).
- [analysis/validation] Diagnostic: with leakage, performance improves monotonically as k→T (more overlapping train obs per split); after purging, performance improves with k only up to some k* (recalibration benefit), and beyond it stalls — evidence leaks are closed.
- [figure/validation] Fig 7.2 (p.134): one k-fold partition with the test set flanked by two train sets — the two overlap regions that purging must remove.

### p.134 (actionable)
- [rule/validation] Embargo: purge cannot stop serial-correlation leakage forward in time, so additionally drop training labels immediately AFTER each test set (train labels ending before the test began are fine — that information predates the test); implement by extending each test label's span to t_{j,1}+h before purging; h ≈ 0.01T usually suffices.

### p.135 (actionable)
- [figure/validation] Fig 7.3 (p.135): embargo of post-test train observations — the strip immediately after each test block that is withheld from training.
- [figure/validation] Snippet 7.2 (p.135): getEmbargoTimes(times, pctEmbargo) shifts the bar index by step = int(T·pctEmbargo); testTimes is built including the embargo span BEFORE purging.

### p.136 (actionable)
- [figure/validation] Snippet 7.3 (p.136): PurgedKFold(_BaseKFold) — extends sklearn KFold with t1 label-end dates and pctEmbargo; assumes contiguous test sets (shuffle=False), purges overlapping train labels and embargo-strips post-test train observations.

### p.137 (actionable)
- [exception/operations] sklearn CV bugs: #6231 scoring functions cannot see classes_ (numpy-array internals); #9144 cross_val_score passes sample weights to fit() but not to log_loss — read all the code you run.
- [figure/validation] Snippet 7.4 (p.137): cvScore(clf, X, y, sample_weight, scoring='neg_log_loss'|'accuracy', t1, cv, pctEmbargo) — purged K-fold scoring with weights handled correctly; avoid cross_val_score until the bugs are fixed.

### p.138-139 (skipped: exercises/bibliography; p.139 no text layer)

### p.140 (actionable)
- [principle/validation] The run-ML-backtest-repeat loop is pseudo-discovery — repeating tests on the same data until a nice backtest appears is scientific fraud per ASA ethical guidelines; ~20 iterations typically suffice to surface a "strategy" at the 5% false-positive rate; feature importance must be analyzed BEFORE any backtest.

### p.141 (actionable)
- [quote/validation] Snippet 8.1 — Marcos' First Law of Backtesting: "Backtesting is not a research tool. Feature importance is." (Advances in Financial Machine Learning, 2018).
- [principle/analysis] Feature importance opens the black box: once important features are known, ask whether they matter all the time or in specific environments, what triggers regime switches, whether they generalize across instruments and asset classes, and which subset has the highest rank correlation across the universe.
- [definition/analysis] Substitution effects (the ML analogue of multicollinearity) reduce one feature's estimated importance because related features exist; PCA-orthogonalization of raw features is a partial fix.

### p.142 (actionable)
- [definition/validation] MDI (mean decrease impurity): fast, in-sample, tree-only importance averaging each feature's impurity reduction across a forest's nodes.
- [checklist/validation] MDI cautions: masking effects → set max_features=int(1) so every feature gets chances at random levels (replace zero importances with np.nan, since 0 only means "never randomly chosen"); importance is always nonzero (in-sample); not generalizable to non-tree classifiers; importances sum to 1 with each in [0,1]; identical features have their importance halved; Strobl 2007 shows bias toward predictors with many categories.
- [figure/validation] Snippet 8.2 (p.142): featImpMDI(fit, featNames) — collects per-tree feature_importances_, replaces zeros with NaN, reports mean and std of the mean, normalized to sum 1.

### p.143 (actionable)
- [definition/validation] MDA (mean decrease accuracy): slow, out-of-sample — fit, score OOS, permute ONE feature column at a time, importance = performance loss from permutation; works on any classifier and any score (F1 preferred for meta-labeling; "permutation importance" would be a better name; use as ranking only when the score is not a metric).
- [checklist/validation] MDA cautions: identical features both look outright irrelevant; it can conclude ALL features are unimportant (OOS-based); the CV must be purged and embargoed; improvement can be negative — the feature actually hurts forecasting.
- [figure/validation] Snippet 8.3 (p.143): featImpMDA — purged CV loop, per-column np.random.shuffle on the test block, importance normalized by max possible score (neg log-loss 0 or accuracy 1).

### p.144 (actionable)
- [definition/validation] SFI (single feature importance): OOS performance score of each feature in isolation — any classifier, any score, and NO substitution effects; like MDA it may find all features unimportant.
- [exception/validation] SFI limitation: joint and hierarchical effects are lost — B may matter only combined with A or by explaining A's splits; computing all subsets is intractable, so SFI complements rather than replaces MDI/MDA.

### p.145 (actionable)
- [figure/validation] Snippet 8.4 (p.145): auxFeatImpSFI — loops features, scores each alone via cvScore, reports mean and std.
- [rule/analysis] Orthogonal features: standardize to Z_{t,n} = σ_n^{-1}(X_{t,n}−μ_n); eigendecompose Z'Z = WΛW' (Λ descending); orthogonal features P = ZW with P'P = Λ; centering orients PC1 along the data (like a regression intercept) and rescaling makes PCA explain correlations, not variances.

### p.146 (actionable)
- [figure/analysis] Snippet 8.5 (p.146): get_eVec + orthoFeats — keep the smallest set of PCs explaining ≥95% of variance; orthogonalization doubles as dimensionality reduction that speeds ML convergence.
- [principle/validation] Cross-check that fights overfitting: PCA ranks features WITHOUT labels (unsupervised); when MDI/MDA/SFI (label-informed) select the same features PCA ranked principal, that is confirmatory evidence the pattern is not purely overfit — random features would show no rank correspondence.

### p.147 (actionable)
- [figure/validation] Fig 8.1 (p.147): eigenvalue vs MDI scatter (log-log) — Pearson correlation 0.8491 (p < 1E-150), evidencing PCA identified and ranked informative features without overfitting.
- [parameter/validation] Weighted Kendall tau between feature importances and inverse PCA rank: 0.8206 (hyperbolic weighting prioritizes concordance among the most important features; compute on pcRank**-1 because weightedtau favors larger values).

### p.148 (actionable)
- [definition/analysis] Two FI research designs: parallelized (per-instrument datasets, importance λ_{i,j,k} aggregated to Λ_{j,k}; fast, but substitution effects swap ranks across instruments, inflating variance) vs stacked features (standardize each instrument on a rolling window and stack into ONE dataset; bigger training set, no averaging dampening, more general, less outlier-biased).
- [rule/analysis] Author prefers stacking for feature importance and prediction generally — it reduces overfitting to a particular instrument — at the cost of memory/HPC demands (Ch20-22).

### p.149 (actionable)
- [setup/validation] Synthetic-data experiment design: 40 features = 10 informative (determine the label) + 10 redundant (random linear combinations → substitution effects) + 20 noise, on 10,000 observations (Snippet 8.7 getTestData via sklearn make_classification).

### p.150 (actionable)
- [figure/analysis] Snippet 8.8 (p.150): featImportance — bagged decision trees (entropy, max_features=1 to prevent masking, class_weight='balanced') with MDI/MDA/SFI branches and purged-CV OOS scoring; Snippet 8.9 testFunc drives data generation through analysis to stats.csv.

### p.151 (actionable)
- [figure/analysis] Snippet 8.10 (p.151): plotFeatImportance — horizontal bars with std error bars; the dotted vertical line marks the uniform-importance threshold 1/N features.

### p.152 (actionable)
- [figure/validation] Fig 8.2 (p.152): MDI on synthetic data — all informative and redundant features rank above the 1/40 uniform line except R_5 (near miss); substitution effects shuffle ranks within groups, as expected.
- [figure/validation] Fig 8.3 (p.152-153): MDA result — consistent with MDI (all informed/redundant above noise except R_6), but with higher std of means; fixable by raising purged-CV folds from 10 to 100 at 10x compute.

### p.153 (actionable)
- [figure/validation] Fig 8.3 (p.153): MDA feature importance on the synthetic dataset; Fig 8.4 (p.153): SFI feature importance on the same dataset.

### p.154 (actionable)
- [exception/validation] SFI on synthetic data: decent overall, but several informative features (I_6, I_2, I_9, I_1, I_3, R_5) rank below noise because labels depend on feature COMBINATIONS — joint effects; SFI remains valuable precisely because its failure modes differ from MDI/MDA's.

### p.155 (skipped: references only)

### p.156 (actionable)
- [principle/validation] Hyper-parameter tuning tuned without purged CV overfits and live performance disappoints; GridSearchCV exhaustively searches the parameter grid maximizing a user-defined CV score — pass PurgedKFold as the cv generator to stop grid search learning leaked information.

### p.157 (actionable)
- [figure/validation] Snippet 9.1 (p.157): clfHyperFit(feat, lbl, t1, pipe_clf, param_grid, cv=3, bagging=[0,None,1.], ...) — purged GridSearchCV, then optionally bags the tuned estimator.
- [rule/validation] Scoring choice: scoring='f1' when labels are {0,1} (meta-labeling) — a classifier predicting all-negative achieves high accuracy/neg_log_loss with zero recall and undefined precision, and f1 corrects that inflation; otherwise 'accuracy' or 'neg_log_loss' is fine because relabeling does not affect them.
- [exception/operations] sklearn Pipeline.fit does not accept sample_weight directly (reported bug) — workaround: MyPipeline subclass forwarding sample_weight as "<last_step>__sample_weight".

### p.158 (actionable)
- [figure/operations] Snippet 9.2 (p.158): MyPipeline(Pipeline) — overrides fit to inject sample_weight into fit_params, then defers to the parent class.
- [definition/validation] Randomized search CV: sample each parameter from a distribution (Bergstra et al. 2011, 2012) — fixes a computational budget regardless of dimensionality, and irrelevant parameters stop inflating search time as they would in grid search.

### p.159 (actionable)
- [figure/validation] Snippet 9.3 (p.159): clfHyperFit with rndSearchIter — switches between GridSearchCV and RandomizedSearchCV on the same purged inner CV.
- [definition/validation] Log-uniform distribution: x on [a,b] follows it iff log[x] ~ U[log a, log b]; CDF F[x] = (log x − log a)/log(b/a), PDF f[x] = 1/(x·log(b/a)); base-of-log invariant; right for non-negative hyper-parameters that respond multiplicatively (SVC's C, RBF gamma — as responsive 0.01→1 as 1→100).

### p.160 (actionable)
- [figure/validation] Fig 9.1 (p.160): log-uniform samples over [1E-3, 1E3] — uniform in log-scale, heavy in linear scale.
- [figure/analysis] Snippet 9.4 (p.160): logUniform_gen(rv_continuous) with _cdf = log(x/a)/log(b/a); validated by a KS test of log(vals) against uniform.

### p.161 (actionable)
- [rule/validation] Tune hyper-parameters with neg_log_loss, not accuracy: strategies profit from confident correct predictions — gains from low-confidence hits cannot offset losses from high-confidence misses, yet accuracy scores both errors equally and can offset a high-probability miss with a low-probability hit.
- [definition/validation] Log loss (cross-entropy): L[Y,P] = −N^{-1} Σ_{n,k} y_{n,k}·log p_{n,k} — the log-likelihood of the classifier given true labels, using prediction probabilities.

### p.162 (actionable)
- [figure/validation] Fig 9.2 (p.162): cross-entropy loss vs predicted probabilities for a 50%-accurate pair of predictions — misses at high probability blow up the loss even as accuracy stays 50%.
- [principle/validation] Second reason for log loss: sample-weighted cross-entropy mirrors a PnL calculation — correct label = side, probability = position size, sample weight = return/outcome — making it the right financial tuning metric; "neg_log_loss" is a cosmetic sign flip; remember sklearn bug #9144 and use cvScore.

### p.163-165 (skipped: exercises/references; p.165 no text layer)

### p.166-167 (skipped: Part 3 divider; p.167 no text layer)

### p.168 (actionable)
- [principle/sizing] Bet sizing decides profitability independently of accuracy: two strategies with correct 25% forecasts but sequences m=[.5,1,0] vs [1,.5,0] on prices [1,.5,1.25] earned +0.5 vs −0.125; Texas Hold'em is the training ground for sizing.
- [rule/sizing] Reserve cash for the possibility the signal strengthens before it weakens — size positions so a full position is not reached before the last concurrent signal triggers.

### p.169 (actionable)
- [rule/sizing] Approach 1 — concurrency mixture: c_t = c_{t,l} − c_{t,s} (concurrent long minus short bets, computed like Ch4 label concurrency); fit a mixture of two Gaussians (EF3M method) on {c_t}; bet size m_t = (F[c_t]−F[0])/(1−F[0]) if c_t ≥ 0 else (F[c_t]−F[0])/F[0], F = mixture CDF — the stronger the signal, the smaller the probability it strengthens further, the bigger the bet.
- [rule/sizing] Approach 2 — budgeting: m_t = c_{t,l}/max_i{c_{i,l}} − c_{t,s}/max_i{c_{i,s}} using maximum concurrent bets per side; Approach 3 — meta-labeling: fit SVC/RF for misclassification probability, translate probability directly to size, with the sizing model independent of the primary model (can ingest false-positive-predictive features).

### p.170 (actionable)
- [rule/sizing] Sizing from probabilities: test H0: p[x=1] = 1/2 with z = (p−1/2)/√(p(1−p)); bet size m = 2Z[z]−1 ∈ [−1,1] (Z = standard normal CDF); multiclass one-vs-rest: p̃ = max_i{p_i}, test H0: p̃ = 1/||X||, z = (p̃−1/||X||)/√(p̃(1−p̃)), m = x·(2Z[z]−1) where label x carries the side.
- [figure/sizing] Fig 10.1 (p.170): bet size as a function of the test statistic z; Snippet 10.1 (p.170): getSignal — signal0 = (prob−1/numClasses)/√(prob(1−prob)), times pred (side×size) and side for meta-labeling, then averaged and discretized.

### p.171 (actionable)
- [rule/sizing] Average active bets: rather than overriding old bets (excessive turnover), average signal sizes across all bets still active at each time point (issued at or before t AND t before the bet's t1, or t1 unknown/NaT); Snippet 10.2 avgActiveSignals / mpAvgActiveSignals.

### p.172 (actionable)
- [rule/sizing] Size discretization: m* = round(m/d)·d with d ∈ (0,1] caps jitter from small prediction changes and prevents overtrading; Snippet 10.3 discreteSignal rounds, then caps at ±1.
- [figure/sizing] Fig 10.2 (p.172): discretization of the bet size with d = 0.2 — a staircase replacing the continuous signal.
- [definition/sizing] Dynamic bet sizes: with forecast price f (implied by barrier settings), current price p, max position Q, target position q̂ = int[m[ω, f−p]·Q] using the sigmoid m[ω,x] = x/√(ω+x²); as p→f, q̂→0 — the algorithm takes profit into the forecast.

### p.173 (actionable)
- [rule/sizing] Limit prices: breakeven limit p̄ = (1/|q̂−q|)·Σ_j L[f,ω, j/Q] over the units traded, where L[f,ω,m] = f − m·√(ω/(1−m²)) is the sigmoid's inverse in price; monotonicity guarantees no losses can be realized as p→f; calibrate ω = x²·(m*^{-2}−1) from a user pair (x, m*) — e.g., m*=.95 at divergence 10, Q=100, f=115, p=100 gives q̂=97 and limit price 112.3657.
- [figure/sizing] Snippet 10.4 (p.174): betSize/getTPos/invPrice/limitPrice/getW — full implementation of dynamic position sizing and limit-price computation.

### p.174 (actionable)
- [definition/sizing] Power-function alternative: m̃[ω,x] = sgn[x]·|x|^ω with ω ≥ 0 — hits ±1 exactly at x = ±1, curvature directly controllable via ω, and for ω > 1 the curve is concave-to-convex and nearly flat around the inflexion (sigmoid is the opposite).

### p.175 (actionable)
- [figure/sizing] Fig 10.3 (p.175): bet size vs price divergence for f[x] = sgn[x]|x|² (power) vs f[x] = x(.1+x²)^{-.5} (sigmoid).
- [checklist/sizing] Exercises: plot m vs p̃ for ||X|| = 2..10; average active bets on synthetic t1; budget vs mixture-Gaussian sizing compared; discretize with stepSize ∈ {.01,.05,.1}; derive power-function sizing equations.

### p.176-177 (skipped: exercises/references; p.177 no text layer)

### p.178 (actionable)
- [principle/validation] A backtest is a historical simulation — a hypothetical, not an experiment; it proves nothing and guarantees nothing (even replaying history would not earn the backtest's Sharpe ratio, because random draws would differ); "researching and backtesting is like drinking and driving."

### p.179 (actionable)
- [checklist/risk] Backtest's real purpose: a sanity check on bet sizing, turnover, resilience to costs, behavior under scenarios; Luo et al. 2014 "Seven Sins of Quantitative Investing": survivorship bias, look-ahead bias (timestamp every datapoint: release dates, distribution delays, backfills), storytelling, data mining/data snooping, transaction costs, outliers, shorting costs.
- [checklist/risk] More routine errors: non-standard performance computation, hidden risks, returns-only focus, correlation≠causation, unrepresentative periods, ignoring stop-out limits/margin calls, ignoring funding costs, forgetting practical aspects.

### p.180 (actionable)
- [analysis/validation] Even a flawless backtest is probably wrong: only experts who have run tens of thousands of backtests can produce flawless ones, so by construction it is not your first test on that data — multiple testing makes a false discovery likely; the better you get at backtesting, the more false positives pop up.
- [principle/validation] Backtest purpose is to DISCARD bad models, not improve them; adjusting a model from backtest results is dangerous — never backtest until the model is fully specified, and if it fails, start over; feature importance is the true research tool because it is derived ex-ante.

### p.181 (actionable)
- [definition/risk] Backtest overfitting = selection bias on multiple backtests: a strategy monetizing random historical patterns that will not repeat; every backtested strategy is overfit to some extent because only winning backtests get shared.
- [checklist/risk] Six anti-overfitting steps: (1) develop models for whole asset classes/universes, not single securities (mistake X found only on security Y is likely false); (2) apply bagging — if bagging hurts the strategy, it was probably overfit to few observations/outliers; (3) do not backtest until research is complete; (4) record EVERY backtest on a dataset so PBO can be estimated and the Sharpe ratio deflated by the number of trials; (5) simulate scenarios rather than history; (6) if the backtest fails, start from scratch.
- [quote/validation] Snippet 11.1 — Marcos' Second Law of Backtesting: "Backtesting while researching is like drinking and driving. Do not research under the influence of a backtest."

### p.182 (actionable)
- [rule/validation] Strategy selection needs truly-OOS validation; sklearn's walk-forward timefolds tests forward in time but still offers a single repeatable path — randomization is needed without leaking correlated examples into the test set.
- [definition/validation] PBO via CSCV (Bailey et al. 2017a): assemble N trials' PnL series into matrix M (T×N, synchronous rows, common index after downsampling), split rows into an even number S of equal submatrices, and form all C(S, S/2) combinations (S=16 → C(16,8) = 12,870 combinations; digest OCR prints 12,780).

### p.183 (actionable)
- [process/validation] CSCV per combination: training set J = S/2 submatrices, test set J̄ = complement; R = IS performance vector; n* = argmax R; ω̄_c = relative OOS rank of trial n* within J̄'s statistics (0,1); logit λ_c = log[ω̄_c/(1−ω̄_c)] — λ_c = 0 when the IS-optimal strategy ranks at the OOS median; high logits mean IS/OOS consistency and low overfitting.
- [definition/validation] PBO = ∫_0^∞ f(λ)dλ — the probability that the IS-optimal strategy underperforms the OOS median; sampling happens on relatively uncorrelated row-subsets, preserving time order within subsets.

### p.184 (actionable)
- [figure/validation] Fig 11.1 (p.184): best IS Sharpe vs OOS Sharpe shows persistent decay — fitted [SR_OOS] = 0.87 − 0.75·[SR_IS] (adjR² = 0.17), Prob[SR_OOS < 0] = 0.74.
- [figure/validation] Fig 11.2 (p.184): histogram of rank logits — probability of backtest overfitting = 0.74 for this strategy-selection process.

### p.185-187 (skipped: exercises/references/bibliography)

### p.188 (actionable)
- [definition/validation] Backtesting through CV: narrow sense = walk-forward historical simulation; broad sense = simulating scenarios that never happened; WF advantages: clear historical interpretation reconcilable with paper trading, and trailing data is OOS (a filtration) provided purging was done.
- [exception/validation] Classic WF leakage: t1.index falls inside the training set while t1.values fall inside the testing set; embargo is unnecessary in WF because training always predates testing.

### p.189 (actionable)
- [checklist/validation] WF's three pitfalls: (1) a single scenario — the historical path — is easily overfit; (2) not representative of the future: sequence bias (a model that outperforms walk-forward often underperforms walk-BACKWARD on the reversed data — both are overfit; e.g., an equity strategy trained through the 2008-09 crash turns market-neutral, then long-biased after the post-2009 rally); (3) early decisions are made on small samples — half the decisions use on average only (3/4)T + (1/4)t0 observations of a T-sample with warm-up t0, and lengthening warm-up shortens the backtest.

### p.190 (actionable)
- [definition/validation] CV backtesting answers stress questions: train on everything except a target period (e.g., train 2009-2017, test 2008) — historically inaccurate by design, because the goal is to subject a strategy ignorant of 2008 to a 2008-like scenario and infer future performance from OOS scenarios.
- [checklist/validation] CV-backtest advantages: k alternative scenarios (only one is the historical sequence), every decision made on equal-size sets, no warm-up subset (longest possible OOS); disadvantages: still a single path (one forecast per observation), no historical interpretation, and leakage risk requiring purging + embargoing.

### p.191 (actionable)
- [definition/validation] CPCV (combinatorial purged cross-validation): partition T observations into N groups without shuffling (first N−1 groups of size floor(T/N)); testing on k groups per split gives C(N, N−k) splits and φ[N,k] = (k/N)·C(N, N−k) backtest paths, with tested groups uniformly distributed across all N.
- [figure/validation] Fig 12.1 (p.191): train/test composition for φ[6,2] = 5 — 15 splits S1..S15, each group tested 5 times; Fig 12.2 (p.191): assignment of tested groups to the 5 paths.

### p.192 (actionable)
- [parameter/validation] CPCV trade-offs: training portion θ = 1−k/N rises with N→T and falls with k→N/2; paths φ[N,k] rise with both; limit case N=T, k=T/2 maximizes paths at θ=1/2.
- [process/validation] CPCV algorithm: (1) partition into N groups; (2) form all splits with N−k train groups and k test groups; (3) apply PurgedKFold to purge any training label spanning a test label's period, embargoing where test predates train; (4) fit on the N−k training sets, forecast on the k test sets; (5) combine forecasts into φ[N,k] paths and compute one Sharpe ratio per path — an empirical Sharpe DISTRIBUTION rather than a single number.

### p.193 (actionable)
- [rule/validation] Special cases: k=1 reproduces CV (φ=1 path); k=2 yields N−1 paths while training on θ = 1−2/N — rule of thumb: N = φ+1 groups for a target φ paths (in the limit φ[T,2] = T−1 paths).
- [analysis/risk] Why trials matter: the expected maximum of I iid standard normals ≈ (1−γ)Z^{-1}[1−1/I] + γZ^{-1}[1−e^{-1}] ≤ √(2 log I) (γ = Euler-Mascheroni ≈ 0.5772) — even on a martingale with true Sharpe 0, backtesting I strategies surfaces one with Sharpe ≈ E[max]·σ[y].

### p.194 (actionable)
- [rule/validation] WF's high variance (few observations carry many decisions; warm-ups shorten the test) manufactures false discoveries when researchers select max estimated Sharpe; without the number of trials I, no FWER/FDR/PBO assessment is possible.
- [analysis/validation] CPCV's variance advantage: σ²[μ_i] = φ^{-1}·σ_i²·(1+(φ−1)·ρ̄_i), so with ρ̄_i < 1 the mean's variance sits between φ^{-1}σ_i² and σ_i², shrinking to zero as paths decorrelate and φ grows (bounded by φ ≤ φ[T, T/2]) — the selected strategy approaches the one with the highest TRUE Sharpe; journals can mandate CPCV with prescribed N,k to defeat undisclosed overfitting.

### p.195 (skipped: exercises/references only)

### p.196 (actionable)
- [definition/validation] Backtesting on synthetic data: use history to estimate statistical characteristics, then generate many unseen synthetic testing sets — the strategy cannot be fit to a particular set of datapoints; chapter focuses on trading rules.
- [definition/entry] Trading rules vs strategies: a strategy postulates a market inefficiency (e.g., intermediaries selling off-the-run bonds two days before auctions); trading rules are the relatively homogeneous entry/exit tactics implementing the heterogeneous strategies.

## Recall audit
Closed-book summaries written FROM MEMORY before re-checking the digest; each followed by a diff against the source and fixes applied to the notes above.

1. **Triple-barrier** (p.72-74): labels by first of three touched barriers — profit-take and stop-loss horizontal barriers scaled by estimated volatility plus a vertical expiration barrier; vertical-first labels = sign of return by default; 8 [pt,sl,t1] configurations, of which [1,1,1]/[0,1,1]/[1,1,0] useful and [0,1,0]/[0,0,0] illogical. Diff: confirmed verbatim; no fix.
2. **Meta-labeling** (p.77-81): secondary model decides take-or-pass ({0,1} bins) on a primary model's side, converting predicted probability to size; raises F1 by filtering the primary's false positives, limits overfitting (ML never picks side), enables separate long/short models — the quantamental bridge. Diff: confirmed; no fix.
3. **Uniqueness + sequential bootstrap** (p.87-95): concurrency c_t = Σ 1_{t,i}, average uniqueness ū_i = Σu/Σ1 with u_{t,i} = 1/c_t; sequential bootstrap redraws with probability proportional to the average uniqueness each candidate would add to φ; Monte Carlo medians 0.60 (standard) vs 0.70 (sequential). Diff: confirmed medians and ANOVA note; no fix.
4. **Return-attribution weights + time decay** (p.96-98): w̃_i = |Σ_{lifespan} r/c_t| scaled so Σw = I; piecewise-linear decay over CUMULATIVE UNIQUENESS (not chronology), c=1 none, c=0 →0, c<0 erases oldest. Diff: initially drafted chronological decay; digest p.97 explicitly warns chronological decay under-weights during redundancy — fixed.
5. **Fractional differentiation / FFD** (p.102-114): ω_k = −ω_{k−1}(d−k+1)/k; FFD truncates at |ω|<τ with a constant window (no drift); ES futures ADF −0.3387 → crossing −2.8623 near d≈0.35 with corr 0.995 (returns corr 0.03); all 87 futures stationary at d<0.6. Diff: confirmed all numbers; no fix.
6. **Purged K-fold + embargo** (p.133-136): purge 3 overlap conditions (train start in test / train end in test / train envelops test); embargo ≈0.01T of POST-test training bars only; PurgedKFold extends KFold with shuffle=False. Diff: initially unsure whether pre-test bars are also embargoed — digest p.134 states pre-test train labels are fine (information predates test); fixed to post-test only.
7. **MDI/MDA/SFI** (p.141-145): MDI in-sample impurity, sums to 1, max_features=1 + NaN zeros, halved on identical features; MDA OOS permutation importance, can be negative, identical features both look irrelevant, purged CV required; SFI single-feature OOS, no substitution effects but blind to joint effects. Diff: confirmed; no fix.
8. **CPCV** (p.190-194): N groups, k test groups per split, φ[N,k] = (k/N)·C(N,N−k) paths (k=2 → N−1 paths; rule of thumb N = φ+1); purge+embargo every split; output = Sharpe-ratio distribution with Var[μ] = φ^{-1}σ²(1+(φ−1)ρ̄). Diff: initially wrote "S=16 → 12,870 combos" from memory of the math; digest OCR prints 12,780 — kept C(16,8)=12,870 and flagged the OCR slip in the note.
9. **Bet sizing** (p.168-174): z = (p−1/2)/√(p(1−p)) → m = 2Z[z]−1; multiclass one-vs-rest with p̃ = max p_i; average active bets; discretize m* = round(m/d)·d; sigmoid target position q̂ = int[m[ω,f−p]Q] with breakeven limit price from the sigmoid inverse. Diff: initially drafted denominator √(2p(1−p)); Snippet 10.1 uses (prob−1/numClasses)/√(prob(1−prob)) — fixed to match the code.
10. **Bar types** (p.53-59): time bars bad (oversample quiet periods, serial correlation/heteroscedasticity/non-normality); tick/volume/dollar standard (dollar most stable vs corporate actions); imbalance bars TIB/VIB/DIB close at argmin{|θ_T| ≥ E0[T]·|expected imbalance|}; runs bars TRB/VRB/DRB count each side WITHOUT offsetting (sequence breaks allowed). Diff: initially wrote runs bars as longest-streak; digest p.58 explicitly allows sequence breaks — fixed.

End: drift=0 after 5 corrections over 10 summaries (items 4, 6, 8, 9, 10); items 1-3, 5, 7 verified without change.

# Recall audit S8: chan_machine

Book: *Machine Trading: Deploying Computer Algorithms to Conquer the Markets* (Ernest P. Chan). Method: per-chunk closed-book summaries (drafted from memory, then diffed against the committed digest slice); sections below are the committed per-chunk audits.

### chunk_1.md
## Recall audit
1. Recall (Kelly & metrics): Kelly optimal leverage = mean/variance of excess returns; backtest at leverage 1 with returns = P&L/gross MV; Kelly too high in practice (SPY mean 0.05%, sd 1% -> leverage 5, but a -20% Black Monday day wipes out); Calmar = CAGR/|maxDD last 3 years|, MAR uses full history; trade Calmar >= 1. Cites p.28-30.
   - Diff vs digest: all confirmed — leverage-1 rule, 0.5% example, -20%/Black Monday, 3-year window, Calmar>=1 (p.28-30). No correction.
2. Recall (portfolio optimization): compound growth mu = F'M - F'CF/2; F* = C^-1M is both Kelly and max-Sharpe tangency; max growth = S*^2; quadprog ETF example tangency (0.45, 0.26, 0, 0, 0, 0.29), min-variance (0.38, 0, 0.60, 0, 0.01, 0). Cites p.32-36.
   - Diff vs digest: confirmed including weights and H=2C quadprog mapping (p.33-35). No correction.
3. Recall (Fama-French): Mkt-RF/SMB/HML predict SPX next-day returns; CRSP mid-quotes 2007-2013, first-half trainset, top/bottom 50; IS CAGR 242% Sharpe 3.7, OOS negative. Cites p.47-48.
   - Diff vs digest: confirmed (p.47-48); also fitlm auto-constant. No correction.
4. Recall (ROE/BM): ROE = 1 + net income/prior-quarter book; OOS two-factor CAGR 9.3% SR 1.0, ROE-only 20.2% SR 1.3; SPY-hedged ~0; quintile rank -9.2%; small caps >5%. Cites p.54-57.
   - Diff vs digest: confirmed; added detail that quintile version needs >=5 stocks with prior-day earnings announcements. No correction.
5. Recall (options factors): Implied moments Vol/Skew/Kurt from 30-day tenor, deltas ±0.5/±0.25, triple top-30% sort monthly, 9.68% unlevered 1999-2012 but ~0 on SPX; put-call parity deviation VS quintile weekly 12.4% decaying to 3.7%; smirk 16bp/week -> 4.2% weekly short-high. Cites p.58-63.
   - Diff vs digest: my recalled Kurt expression dropped PIV(-0.5) — fixed to CIV(0.25)+PIV(-0.25)-CIV(0.5)-PIV(-0.5) (p.58). 1 correction.
6. Recall (short interest & liquidity): SIR long-low/short-high loses (reverse 2.2%); DTC = shorted/20-day avg volume -> 5.8% CAGR SR 1.1, sign reversal since 2012; Ibbotson liquidity 7.27% 1972-2013 annual rebalance; Chan's daily SPX variant flips sign, long liquid 8.4%. Cites p.64-65.
   - Diff vs digest: confirmed all numbers (p.64-65). No correction.
7. Recall (statistical factors): PCA on 252-day covariance, numFactors=5, first PC all-positive = market; predictive regression per stock, long/short $1 top/bottom 50; CAGR 15.6% SR 1.4 on SPX. Cites p.66-69.
   - Diff vs digest: confirmed; look-ahead guard regresses only through second-to-last trainset day (p.68). No correction.
8. Recall (AR/ARMA): AUD.USD 1-min midprice AR(1) phi=0.99997; BIC search -> p=10; forecast>price signal, 158% OOS needing midprice execution; ARMA(2,5) phi1=0.649 but OOS drops to 60%; ARIMA(p,1,q) on log prices = ARMA on log returns, never fewer lags (p=1,q=9). Cites p.76-82.
   - Diff vs digest: confirmed all values (p.76-82). No correction.
9. Recall (Kalman pairs): EWC-EWA state = [hedge ratio, offset] random walk, C(t)=[EWA,1]; estimated noise covariance [[0.00055,-0.011],[-0.011,0.27]], D^2=0.0059; entry when forecast error exceeds one forecast std; OOS flattening blamed on regime change or B overfitting; diagonal-B variant reproduces Chan 2013 CAGR 26.2% SR 2.4. Cites p.92-97.
   - Diff vs digest: confirmed; Kalman MA hardware strategy also overfits OOS (p.90-91). No correction.
10. Recall (AI chapter): benchmark 4-predictor regression OOS 0.4%/0.1; stepwise keeps ret2 -> OOS 10.6%/0.7, negative coefficient = mean reversion; all-leaves tree OOS -7.2%; bagging K=5 OOS 7.2%/0.5; linear SVM OOS 13.3%/0.8; NN usable only at 1 neuron/1 layer; pooled SPX normalized CV tree 2.3%/0.9 vs -0.7% unnormalized; stepwise fundamentals select 7 factors, OOS 4%/1.1; "in trading, complexity doesn't pay". Cites p.102-131.
   - Diff vs digest: recalled bagging K as 10 initially — digest uses K=5 bags matching the CV fold count (p.110-111); recalled SVM test CAGR as ~13% — exact 13.3%. 2 corrections.

drift=0 after 3 corrections over 10 summaries.

### chunk_2.md
## Recall audit
Closed-book summaries written FROM MEMORY with recalled cites, then diffed against the digest:
1. GARCH(1,2) picked by BIC predicts next-day |SPY return| sign with 69% test accuracy (72% train); realized-vol changes anticorrelate with VXX changes (same direction ~35% of days), so the tradeable RV(t+1)-RV(t) strategy SHORTS VXX when vol is predicted up: CAGR 81%, Calmar 1.9. Cited pp. 143-146. VERIFIED.
2. Shorting the front VX future (rolled 7 days pre-expiry) at Kelly leverage -0.88 beats 2.15x long SPY: CAGR 17.8% vs 7.2%, Calmar 0.19 vs 0.084; adding ES at 0.3906:1 on backwardation/contango roll returns lifts Calmar to 0.55; a Kalman-filtered XIV-SPY hedge ratio lifts it to 0.97. Cited pp. 137-141. VERIFIED.
3. VX settles 16:15 ET vs ES 16:00 ET (CME moved equity-index settlement to 16:00 on Nov 18, 2012), so the VX roll-return signal must be lagged one day. Cited pp. 139-140. VERIFIED.
4. Scheduled-release straddle trades lose money long AND short because of wide options spreads (CL ATM 2-week up to 1.2%); the profitable variants short volatility BETWEEN releases: straddle +$13,270/yr (MDD $4,050), 5%-OTM strangle +$10,640 (MDD $3,410), API-exit variant +$9,750 (MDD $2,950). Cited pp. 149-151. VERIFIED.
5. Gamma scalping = mean reversion on the underlying (short vol) plus a long straddle/strangle hedge (long vol); profit is path-dependent and comes from the MR leg; on CL, Thursday 9am-Friday 2:30pm window, the 5%-OTM strangle version earns $6,370/yr (MDD $9,400) with max CL loss capped ~4% (~$4,000). Cited pp. 153-155. VERIFIED.
6. Dispersion: long the 50 highest-theta component straddles (tenor >= 28 days, |delta| <= 0.25) against a vega-neutral short index straddle: CAGR 19%, Calmar 0.4, MDD 51% (2007-2013); index options are overpriced by hedging demand; tail dependence makes it a short-correlation trade with short-VXX-like risk. Cited pp. 158-160. VERIFIED.
7. Cross-sectional IV MR: long the 50 lowest-IV calls, short the 50 highest-IV puts, 1-day hold -> reported 1.1% daily return is inflated by OTM embedded leverage (delta x underlying / option price) and midprice-fill optimism; the book stays short vega even after delta-hedging. Cited pp. 169-171. VERIFIED.
8. Microstructure: hide-and-light and ISO orders exploit the ~0.5 ms SIP lag for queue priority; ISOs cause 71.49% of mini flash crashes (>= 10 downticks in 1.5 s, -0.8%); dark pools fill at NBBO mid pro-rata and generate no order flow; IEX added a 350-microsecond delay; IOC modifiers immunize against adverse selection. Cited pp. 180-190. VERIFIED.
9. FX last look harms momentum strategies (market/marketable-IOC orders) but not resting limit orders — the mirror of equities where adverse selection hits passive orders; measurable as P&L(unfilled) - P&L(filled) over 1 s-30 min. Cited pp. 190-193. VERIFIED.
10. Order flow (signed volume) predicts midprice: aggressor-tag ES strategy +$300/day crossing the spread (BVC version -$3,975/day); book imbalance rho = (V_B-V_S)/(V_B+V_S) correlates with price up to 200 s; bitcoin's 1-min prices are strongly mean-reverting (AR(16), phi_1=0.685, ADF -3 vs -2.9) but the AR(16) CAGR ~40,000 is a midprice-fill fantasy; BitStamp order-flow strategy grossed $0.097/trade. Cited pp. 202-212, 219-226. VERIFIED.

Diff fixes applied during the audit: (a) summary 1 initially recalled the realized-vol/VXX same-direction rate as ~43% — the digest gives 35% for all days, with 43% only on down-index days (p.145); corrected. (b) summary 8 initially recalled IEX's delay as 300 microseconds — digest says 350 microseconds (p.189); corrected. All other numbers, dates, and cites matched the digest on first diff.
drift=0 after 2 corrections over 10 summaries.

**Book-level audit result: 20 closed-book summaries total, drift=0 after 5 corrections.**

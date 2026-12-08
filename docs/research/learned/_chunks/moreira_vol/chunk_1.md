# chunk_1 pages 1-55

## Coverage
- actionable: 50 pages (1-37, 43-55)
- skipped: 5 pages (38-42: references/bibliography only, no actionable content)

## Distilled notes

### p.1 (actionable)
- [principle/analysis] Core thesis: portfolios that take LESS risk when volatility is high produce large alphas, raise Sharpe ratios, and give big utility gains to mean-variance investors; documented for the market, value (HML), momentum, profitability (RMW), return on equity (ROE), investment (CMA/IA), betting-against-beta, and the FX carry trade. Mechanism: changes in volatility are NOT offset by proportional changes in expected returns.
- [principle/risk] The strategy runs against conventional wisdom: it takes relatively less risk in recessions, which rules out typical risk-based explanations and is a direct challenge to structural models of time-varying expected returns.

### p.2 (actionable)
- [rule/sizing] Construction: scale each month's excess return by the inverse of the PREVIOUS month's realized variance (de-risk after high variance, re-risk after low). Logic: a mean-variance investor adjusts allocation to the trade-off mu_t/sigma_t^2; variance is highly forecastable at short horizons while vol forecasts are only weakly related to future returns.
- [parameter/sizing] Market headline numbers: annualized alpha 4.9%, appraisal ratio 0.33, and an overall ~25% increase in the buy-and-hold Sharpe ratio.
- [figure/analysis] Fig 1 (p.49, discussed p.2): time-series quintile sorts on lagged realized vol -- average next-month returns are roughly flat across vol buckets while next-month vol rises strongly with the bucket, so the mean-variance trade-off E[R]/Var(R) weakens in high-vol states; a rational mean-variance investor should therefore time volatility.

### p.3 (actionable)
- [principle/psychology] Vol-timing prescription: take MORE risk when the trade-off is attractive (vol low), LESS risk when it is unattractive (vol high). General-equilibrium puzzle: the data imply investors' willingness to hold stock-market risk is HIGHER when vol is high -- counter to nearly all theory, since vol spikes in recessions/crises when models say risk aversion should rise.
- [process/exit] Live behavior in the fall 2008 crash: the strategy cashed out almost completely after the price collapse, then returned to the market only as the volatility spike receded -- the opposite of the popular "buy the once-in-a-generation dip" advice (Vanguard Aug-2015 "do nothing" footnote; Cochrane/Buffett buy calls).

### p.4 (actionable)
- [analysis/risk] Works through the big crisis episodes: Great Depression, 1987 crash, Great Recession; overall it takes substantially less risk in NBER recessions even though expected returns are countercyclically high (Fama-French 1989, Muir 2016).
- [analysis/risk] VAR evidence: after a one-sd shock to market variance, conditional variance jumps far more than expected return, so the optimal exposure cut is ~50% on impact; because vol shocks are LESS persistent than expected-return movements, the strategy re-raises exposure gradually as the vol shock fades -- this reconciles countercyclical risk premia with the profitability of de-risking in high vol.
- [parameter/analysis] Alphas slowly decline as the rebalancing horizon grows because lagged vol is a weaker forecast of future vol at longer horizons.

### p.5 (actionable)
- [checklist/validation] Robustness battery: survives realistic transaction costs and tight leverage constraints; works equally well when implemented with options providing embedded leverage (so leverage constraints cannot explain the alphas); conceptually distinct from cross-sectional low-risk strategies (risk parity, BAB), though a vol-managed BAB also earns alpha.
- [checklist/validation] Internet Appendix results: works for a credit-risk factor (excess corporate bond returns) and international equity indices; improves with more sophisticated variance-forecast models; does NOT create fatter left tails or option-like payoffs; is LESS exposed to volatility shocks than the original factors (kills the variance-risk-premium explanation); not explained by downside risk, disaster risk, or jump risk; wins also on manipulation-proof performance measures (Goetzmann et al. 2007).

### p.6 (actionable)
- [parameter/money] Mean-variance utility gains from vol timing are ~65% of lifetime utility for the market -- nearly twice the ~35% gain from timing EXPECTED returns (Campbell-Thompson 2008).
- [rule/analysis] Key identity: alpha is proportional to -cov(mu_t/sigma_t^2, sigma_t^2). Positive vol-managed alphas across all factors mean factor prices of risk fall when factor variances rise; when factors span the conditional frontier this recovers the dynamics of the stochastic discount factor, and the alphas can be used to build an SDF that prices dynamic strategies with much lower pricing errors.
- [analysis/analysis] Leading structural models (rational, behavioral, intermediary) all imply a weakly POSITIVE correlation between mu_t/sigma_t^2 and variance, hence zero or negative vol-managed alphas; the alpha test is a statistically sharper challenge than standard risk-return regressions (GJR 1993, Whitelaw 1994, Lundblad 2007 results are mixed/weak).

### p.7 (actionable)
- [analysis/validation] Simulation test: calibrated structural models easily produce risk-return regression slopes consistent with the data but very rarely produce return histories matching the vol-managed alphas -- a sharper model rejection.
- [definition/analysis] Positioning vs prior vol work: Fleming-Kirby-Ostdiek (2001, 2003) do daily cross-asset allocation (stocks/bonds/gold) via covariance estimation; Barroso-Santa-Clara (2015) and Daniel-Moskowitz (2016) vol-time momentum crashes; this paper instead vol-times the TIME SERIES of many aggregate priced factors, which gives the returns economic (SDF/price-of-risk) content.

### p.8 (actionable)
- [setup/operations] Data: daily and monthly Ken French factors Mkt, SMB, HML, Mom, RMW, CMA; Hou-Xue-Zhang (2014) investment (IA) and return-on-equity (ROE) factors; Frazzini-Pedersen (2014) betting-against-beta (BAB); monthly high-minus-low FX carry factor from Lustig-Roussanov-Verdelhan (2011), with vol built from DAILY exchange-rate changes of the high and low carry portfolios.

### p.9 (actionable)
- [rule/sizing] Managed portfolio formula: f_sigma_{t+1} = (c / sigma_hat^2_t(f)) * f_{t+1}, where sigma_hat^2_t proxies conditional variance and constant c sets average exposure; c is chosen so the managed portfolio matches the buy-and-hold unconditional standard deviation (footnote: c has no effect on the strategy's Sharpe ratio, so full-sample calibration of c is harmless).
- [parameter/sizing] Vol forecast spec (main results): sigma_hat^2_t = RV^2_t = equal-weighted variance of the factor's DAILY returns over the previous 22 trading days (demeaned daily returns). Real-time implementable, no parameter estimation; motivated by w* proportional to E[f]/sigma^2 and the facts that vol is persistent, variable, and does not predict returns.

### p.10 (actionable)
- [setup/validation] Evaluation regression: f_sigma_{t+1} = alpha + beta*f_{t+1} + e_{t+1}. A positive intercept means vol timing raises the Sharpe ratio vs the original factor; for systematic factors that price the cross-section, a positive alpha means the strategy EXPANDS the mean-variance frontier.
- [figure/risk] Fig 2 (p.50, discussed p.10): plots monthly realized vol for each factor over the whole sample; sophisticated variance forecasts (GARCH-type) only improve results in the Internet Appendix.

### p.11 (actionable)
- [parameter/sizing] Table I single-factor results: scaled market has annualized alpha 4.86% with beta only 0.6 on the market; alphas positive and significant for most factors; MOMENTUM has the largest alpha (consistent with Barroso-Santa-Clara 2015 momentum-crash timing); results roughly unchanged when the FF3 factors are added as controls. Single-factor alphas have economic meaning when factors span the opportunity set or are mutually low-correlated.
- [note/operations] Practicality: the vol-managed MARKET portfolio was easily tradable in real time by an average investor (momentum, by contrast, is hard to trade directly).

### p.12 (actionable)
- [figure/money] Fig 3 (p.51, discussed p.12): $1 invested in 1926 grows to ~$20,000 under the vol-managed market strategy vs ~$4,000 buy-and-hold by 2015 (log scale), with visibly steadier gains.
- [analysis/risk] When does the strategy lose? Its worst periods are LOW-vol times (e.g., the 1960s) when it runs the largest exposure, while market crashes occur in HIGH-vol times (Great Depression, 2008) that the strategy avoids -- so its losing stretches barely overlap the worst crashes, proving profits come from shifting WHEN market risk is taken, not from option-like crash loading.

### p.13 (actionable)
- [definition/validation] Appraisal ratio = alpha / RMSE of the spanning regression; SR_new = sqrt(SR_old^2 + (alpha/RMSE)^2); monthly appraisal ratios are annualized by multiplying by sqrt(12) (returns x12 but vol also scales, so Sharpe stays monthly).
- [parameter/sizing] Annualized appraisal ratios: Mkt 0.34, Mom 0.875 (alpha 12.5, RMSE ~50), HML 0.20, RMW (profitability) 0.41, Carry 0.44, ROE 0.80, CMA (investment) 0.32, BAB 0.66.
- [rule/money] Utility-gain formula for a mean-variance investor: Delta_U_MV(%) = (SR_new^2 - SR_old^2)/SR_old^2. A market-only MV investor raises lifetime utility ~65% by vol timing vs 35% for return-timing (Campbell-Thompson 2008) -- and vol timing works across many factors, not just the market.

### p.14 (actionable)
- [setup/sizing] Multifactor (MVE) construction: f_MVE_{t+1} = b'F_{t+1} with static weights b maximizing the in-sample Sharpe ratio of the chosen factor set; the vol-managed version multiplies the WHOLE MVE portfolio by c/sigma_hat^2_t(MVE), keeping relative factor weights constant -- so it isolates pure time-series vol timing (no cross-sectional rebalancing).
- [parameter/sizing] Table II: vol-timed MVE portfolios earn positive alpha vs the original MVE for every factor combination (Mkt; FF3; FF3+Mom; FF5; FF5+Mom; HXZ; HXZ+Mom), with appraisal ratios 0.33-0.91. Caveat that flatters the result: in-sample MVE weights overstate the original Sharpe, so reported Sharpe gains are if anything understated.

### p.15 (actionable)
- [condition/validation] Subsample stability (three 30-year windows, Table II Panel B): alphas are strongest in 1926-1955 and 1986-2015, weakest (smaller t-stats) in 1956-1985 -- but point estimates are positive for every portfolio in every window. Requires vol VARIATION to work: if vol were constant the strategy collapses to buy-and-hold with zero alpha; vol varied least in 1956-1986. Rolling-window results in the IA.

### p.16 (actionable)
- [rule/risk] Recession-beta test (Table III): regress each managed factor on its original factor plus an NBER-recession interaction; ALL factors show lower beta in recessions. Market: non-recession beta 0.83, recession interaction -0.51, so recession beta = 0.32 -- the strategy systematically de-risks exactly in bad times, killing business-cycle-risk explanations.
- [figure/risk] Fig 2 cross-check (p.50): realized vol of every factor visibly rises in NBER recessions (shaded bars), so inverse-variance scaling mechanically cuts recession exposure.

### p.17 (actionable)
- [checklist/operations] Transaction-cost design (Table IV): cheaper variants that reduce trading = scale by 1/volatility instead of 1/variance, use expected variance from an AR(1) on log variance, or cap leverage at 1 / 1.5. Cost scenarios: 1bp (Fleming-Kirby-Ostdiek 2003), 10bps (Frazzini-Israel-Moskowitz 2015, trader ~1% of daily volume), and 14bps adding 4bps for costs rising in high vol (using FIM's slope of costs on VIX for a VIX move 20%->40%, the 98th percentile); final column back-outs the break-even bps that zero out alpha.
- [parameter/money] Verdict: the market vol-timing strategy survives all cost scenarios (alpha shrinks only modestly), even at the 98th-percentile VIX cost assumption; the low-turnover variants are far less cost-sensitive. Costs for the other factors not reported (no reliable cost data for trading the factors themselves).

### p.18 (actionable)
- [parameter/sizing] Baseline weight distribution (Table V Panel A, market): median ~0.93 (near 1), P75 1.59, P90 2.64, P99 6.39 -- modest leverage normally, extreme leverage only when realized variance is very low.
- [rule/sizing] De-levered variants keep performance: 1/RV (vol not variance) drops P99 to 3.36; AR(1) expected variance drops P99 to 4.58; both keep roughly the same Sharpe; hard caps at 1 (no leverage) or 1.5 (standard margin) leave Sharpe unchanged (~0.52-0.53) with lower but still statistically significant alphas.

### p.19 (actionable)
- [rule/money] Utility with leverage limits (Fig 4): buy-and-hold weight w = (1/gamma)*mu/sigma^2 vs vol-timed weight w_t = (1/gamma)*mu_t/sigma_t^2. Unconstrained gain ~60% regardless of risk aversion (percentage gains are gamma-invariant when leverage is free); a risk-neutral investor (infinite target exposure) does zero vol timing since the constraint always binds.
- [parameter/money] Constrained magnitudes: investor targeting 100% stocks (gamma ~ 2.2) under a 50% margin cap still gains ~45%; a 60/40 stock/T-bill investor under a no-leverage cap gains ~50% -- vol timing pays even with tight constraints.

### p.20 (actionable)
- [process/operations] Options implementation for low risk aversion: use Constantinides-Jackwerth-Savov (2013) S&P 500 option portfolios (in-the-money calls, 60- and 90-day maturities, market beta ~7) whenever the strategy wants leverage; Panel B of Table V shows option-implemented alphas are very similar to the leveraged version -- so results are not a leverage-constraint artifact.
- [checklist/operations] Supporting fact: Frazzini-Pedersen (2012) shows S&P option strategies with embedded leverage up to ~10 earn the same average returns as levering the cash index. Combined with the cost results, the strategy is realistically implementable in real time.

### p.21 (actionable)
- [definition/sizing] Risk parity (Asness-Frazzini-Pedersen 2012): RP_{t+1} = b_t' f_{t+1} with b_{i,t} = (1/sigma~_i,t) / sum_j(1/sigma~_j,t), sigma~ = rolling 3-year vol -- it shifts WEIGHTS ACROSS factors from high-vol to low-vol ones and ignores expected returns. This paper instead keeps relative factor weights fixed and scales TOTAL exposure by total variance -- conceptually different phenomena.

### p.22 (actionable)
- [parameter/validation] Table VI: adding the AFP risk-parity factor as a control leaves vol-managed alphas basically unchanged (Mkt 4.86, FF3 5.00, FF3+Mom 4.09, FF5 1.32, FF5+Mom 1.97, HXZ 2.03, HXZ+Mom 2.38) -- distinct from cross-sectional low-risk investing.
- [rule/sizing] BAB contrast and combination: BAB's alpha is about CROSS-SECTIONAL beta mispricing; vol management is about TIME-SERIES variance mispricing. A vol-managed BAB still earns a large alpha vs buy-and-hold BAB (5.67), so one can vol-time a low-risk anomaly; and adding BAB as a control (IA) does not dent the paper's alphas. The two can be stacked.

### p.23 (actionable)
- [process/exception] Common-volatility timing: normalize every factor by the FIRST PRINCIPAL COMPONENT of realized variance across factors instead of its own RV (Table VII). Results slightly weaker but similar for most factors (e.g., Mkt 4.22, Mom 11.00, HML 3.09, ROE 4.21) -- EXCEPT carry, whose alpha disappears (-1.28) because carry vol does not co-move with (mostly equity) factor vol. Equal-weighted average of factor vols, or market vol alone, gives similar results.
- [analysis/sizing] The strong co-movement of factor vols also validates the constant-weight MVE construction of Table II (scaling a fixed blend by total vol works because factor vols move together).

### p.24 (actionable)
- [setup/analysis] VAR for horizons: monthly VAR with (log) realized variance, realized returns, and CAPE (Shiller), variance ordered first so a variance shock can move returns and CAPE contemporaneously (text says one lag; Fig 5 caption says two lags).
- [analysis/risk] Impulse response to a 1-sd variance shock: expected variance spikes on impact then mean-reverts fast; expected returns rise much less but stay elevated for a long time; the optimal portfolio share drops ~50% on impact and stays below normal for roughly 12 months.

### p.25 (actionable)
- [figure/risk] Fig 5 (p.53): IRFs with bootstrapped 95% bands, x-axis in years -- E[Var] panel, E[R] panel, and a portfolio-weight panel in percentage deviations from average risk exposure (weight proportional to E[R]/var), showing the initial de-risking and gradual re-risking as the vol shock decays.

### p.26 (actionable)
- [parameter/validation] Low-frequency test: hold each position T months (non-overlapping), scaled by lagged monthly RV, then run the alpha regression at the T-month frequency (eq. 6). Alphas stay statistically significant (10% level) up to 18-month holding periods for the market and for the FF3 and FF3+Mom MVE portfolios, though magnitudes decay with horizon.
- [analysis/validation] The VAR understates vol persistence at long horizons (implies near-zero 12-month vol autocorrelation vs >0.2 nonparametric), so alphas decay more slowly than the VAR suggests; the long-horizon alphas confirm a NEGATIVE variance/price-of-risk relation even at quarterly-annual frequencies relevant for macro-finance models.

### p.27 (actionable)
- [definition/analysis] Continuous-time framework: dR_t = (r_t + mu_t)dt + sigma_t dB_t; the managed version is dR_sigma_t = r_t dt + (c/sigma_t^2)(dR_t - r_t dt); regression alpha defined as alpha = E[dR_sigma - r dt]/dt - beta*E[dR - r dt]/dt.

### p.28 (actionable)
- [rule/analysis] Central identity (eq. 8): alpha = -(c/E[sigma^2]) * cov(mu_t/sigma_t^2, sigma_t^2) -- alpha directly measures the comovement of the price of risk with variance.
- [condition/analysis] Two polar cases: if mu_t = gamma*sigma_t^2 (price of risk constant, expected returns track vol), alpha = 0 -- avoiding high-vol periods saves risk but sacrifices exactly offsetting expected return; if mu_t is constant/independent of vol, alpha = c*(E[mu]/E[sigma^2])*J_sigma where J_sigma = E[sigma^2]E[1/sigma^2] - 1 > 0 is a Jensen term increasing in vol-of-vol, so alpha RISES with vol-of-vol and with unconditional risk compensation.
- [definition/analysis] Interpretation via Jagannathan-Wang (1996): a strategy with zero CONDITIONAL alpha tested in an UNCONDITIONAL model -- positive unconditional alpha reveals the conditional risk-return link.

### p.29 (actionable)
- [condition/analysis] Scope condition: vol timing of a return is informative about the AGGREGATE price of risk only if the return is systematic; idiosyncratic-risk timing says nothing about the economy-wide price of risk.
- [setup/analysis] Assumption 1: factors dF span the unconditional mean-variance frontier for static portfolios AND (with a dynamic price-of-risk process) the conditional frontier for dynamic portfolios; SDF defined by dPi_t(gamma_t)/Pi_t = -r_t dt - gamma_t'(dF_t - E[dF_t]).

### p.30 (actionable)
- [rule/analysis] Implication 1 (diagonal factor covariance, a good approximation since factors are nearly orthogonal by construction): vol-implied price of risk gamma^sigma_i,t = gamma^u_i + (alpha_i/c_i)*J_sigma,i^{-1}*(E[sigma^2_i]/sigma^2_i,t - 1), where gamma^u_i = E[mu_i]/E[sigma^2_i]; the SDF Pi(gamma^sigma) prices all vol-managed (sigma-adapted, self-financing) strategies.
- [parameter/analysis] Recovered structure: decompose mu_t = b*Sigma_t + zeta_t (zeta = non-vol expected-return signal); the alpha-scaled term is the volatility-driven component of the price of risk.

### p.31 (actionable)
- [definition/analysis] Two-term price of risk: gamma^u (the constant term standard cross-sectional tests recover) plus a volatility term that RAISES compensation when vol is LOW, with sensitivity proportional to the vol-managed alpha -- alphas quantify how much the price of risk moves with vol, moving closer to the true gamma*_t and the unconditional MV frontier.
- [process/operations] Practical SDF use: add the vol-managed portfolios as pricing factors to implement the risk adjustment (IA); note Boguth et al. (2011): many mutual-fund strategies are implicitly volatility timers, so Pi(gamma^sigma) is the right risk-adjustment tool for them.

### p.32 (actionable)
- [definition/analysis] Model-distance measures (Hansen-Jagannathan logic, D = Var of SDF difference = upper bound on pricing-error Sharpe): D_{u-sigma} = (alpha/c)^2 * E[sigma^2] * J_sigma^{-1} (this equals the vol-managed appraisal ratio SQUARED -- the frontier expansion from vol timing); D_{u-zeta} = Var(zeta_t)/E[sigma^2] (expected-return signal only); D_{u-*} = (alpha/c)^2 E[sigma^2] J^{-1} + (Var(zeta)/E[sigma^2])(J_sigma + 1) (both).

### p.33 (actionable)
- [parameter/analysis] Market magnitudes: D_{u-sigma} = 0.33^2 = 0.11; D_{u-zeta} = 0.06 (using Campbell-Thompson R^2 ~ 0.06; ~13% is the yearly upper bound, Kelly-Pruitt 2013); D_{u-*} = 0.11 + 0.06*3.2 = 0.29.
- [analysis/money] Accounting for vol-driven price-of-risk variation cuts squared pricing-error Sharpe by ~38% (0.11/0.29) vs only ~21% (0.06/0.29) for expected-return variation -- vol information in the SDF is at least as important as return-predictability information.

### p.34 (actionable)
- [setup/analysis] Model-simulation design: four leading equilibrium models -- habits (Campbell-Cochrane 1999), long-run risk (Bansal-Kiku-Yaron 2012 / Bansal-Yaron 2004), time-varying rare disasters (Wachter 2013), intermediary-based (He-Krishnamurthy 2013) -- each calibrated to its original paper, simulated in 100-year samples matched to the historical length; also runs the standard risk-return regression R_{mkt,t+1} - Rf_{t+1} = a + gamma*sigma^2_{mkt,t} + e (eq. 14).
- [figure/analysis] Fig 7 (p.55, discussed p.34): histograms of the simulated regression slope gamma plus the data point estimate (dashed line).

### p.35 (actionable)
- [analysis/validation] Result: ALL four models frequently generate histories consistent with the weak risk-return regression in the data, but NONE comes close to the vol-managed alpha/appraisal ratio -- Bansal-Yaron (2004) matches the data alpha in only 0.2% of simulated samples; the other three models do even worse. Model alphas are near zero or negative on average.
- [rule/analysis] Diagnosis: model alphas <= 0 is equivalent to cov(gamma_t, sigma^2_t) >= 0 with gamma_t = E[R_{t+1}]/sigma^2_t the market's effective risk aversion -- these models make risk aversion rise (or stay flat) when vol rises; the data's positive alphas imply this covariance is NEGATIVE.

### p.36 (actionable)
- [checklist/psychology] Candidate explanations reviewed: (1) investors simply less risk-averse in high vol (least plausible); (2) nontraded wealth less volatile when market vol high (unappealing -- vol is high in recessions when macro uncertainty is high); (3) volatility from LEARNING about structural parameters priced differently from risk vol (Veronesi 2000); (4) slow-trading investors -- expected returns rise slowly after a vol spike, consistent with Nagel et al. (2016) tax-data evidence that richer/sophisticated households sold faster in the 2008 crash.
- [condition/risk] Shock-composition caveat (companion paper Moreira-Muir 2016): if vol rises because DISCOUNT-RATE volatility rises (persistent shocks that mean-revert wealth paths only slowly), long-horizon investors benefit less from vol timing -- but since discount-rate shocks are very persistent, even in the extreme all-discount-rate-vol case plausible-horizon investors still benefit somewhat; reduces but does not solve the puzzle, and no equilibrium mechanism yet links discount-rate vol to discount-rate levels.

### p.37 (actionable)
- [principle/analysis] Conclusion: vol-managed portfolios deliver large risk-adjusted returns and are easy to implement in real time; because vol does not strongly forecast returns, cutting exposure in high vol and raising it in low vol improves Sharpe ratios, taking less risk in recessions/crises yet earning high average returns; utility gains ~65% dwarf return-timing gains, and performance measures the dynamics of effective risk aversion. (Timeline: submitted Apr 6, 2016; accepted Aug 30, 2016.)

### p.43 (actionable)
- [parameter/sizing] Table I Panel A (univariate, managed on original factor; monthly data x12 for annualized %; het-robust SEs; samples: Mkt/SMB/HML 1926-2015 N=1065, Mom 1926-2015 N=1060, RMW/CMA 1963-2015 N=621, ROE/IA 1967-2015 N=575, FX 1983-2015 N=360, BAB 1929-2012 N=996): betas Mkt 0.61(.05), SMB 0.62(.08), HML 0.57(.07), Mom 0.47(.07), RMW 0.62(.08), CMA 0.68(.05), Carry 0.71(.08), ROE 0.63(.07), IA 0.68(.05), BAB 0.57(.05).
- [parameter/sizing] Table I Panel A alphas (annualized %): Mkt 4.86(1.56), SMB -0.58(0.91), HML 1.97(1.02), Mom 12.51(1.71), RMW 2.44(0.83), CMA 0.38(0.67), FX 2.78(1.49), ROE 5.48(0.97), IA 1.55(0.67), BAB 5.67(0.98); R^2 0.22-0.47; RMSE 51.39/30.44/34.92/50.37/20.16/17.55/25.34/23.69/16.58/29.73.
- [parameter/sizing] Table I Panel B (alphas controlling for FF3): Mkt 5.45, SMB -0.33, HML 2.66, Mom 10.52, RMW 3.18, CMA -0.01, FX 2.54, ROE 5.76, IA 1.14, BAB 5.63 -- adding FF3 controls barely changes (slightly raises most) alphas.

### p.44 (actionable)
- [parameter/sizing] Table II Panel A (MVE combos, full sample): alphas Mkt 4.86(1.56), FF3 4.99(1.00), FF3+Mom 4.04(0.57), FF5 1.34(0.32), FF5+Mom 2.01(0.39), HXZ 2.32(0.38), HXZ+Mom 2.51(0.44); original Sharpe 0.42/0.52/0.98/1.19/1.34/1.57/1.57 vs vol-managed Sharpe 0.51/0.69/1.09/1.20/1.42/1.69/1.73; appraisal ratios 0.33/0.50/0.69/0.56/0.77/0.91/0.91.
- [parameter/sizing] Table II Panel B (30-year subsample alphas): 1926-55: Mkt 8.11(3.09), FF3 1.94(0.92), FF3+Mom 2.45(0.74); 1956-85: Mkt 2.06(2.82), FF3 0.99(1.43), FF3+Mom 2.54(1.16), FF5 0.13(0.43), FF5+Mom 0.71(0.67), HXZ 0.77(0.39), HXZ+Mom 1.00(0.51); 1986-2015: Mkt 4.22(1.66), FF3 5.66(1.74), FF3+Mom 4.98(0.95), FF5 1.88(0.41), FF5+Mom 2.65(0.47), HXZ 3.03(0.50), HXZ+Mom 3.24(0.57).

### p.45 (actionable)
- [parameter/risk] Table III recession-betas (managed factor on original + NBER interaction): non-recession betas Mkt 0.83(.08), HML 0.73(.06), Mom 0.74(.06), RMW 0.63(.10), CMA 0.77(.06), Carry 0.73(.09), ROE 0.74(.08), IA 0.77(.07); recession interactions all NEGATIVE: Mkt -0.51(.10), HML -0.43(.11), Mom -0.53(.08), RMW -0.08(.13), CMA -0.41(.07), Carry -0.26(.15), ROE -0.42(.11), IA -0.39(.08) -- systematic de-risking in recessions across every factor (RMW weakest).

### p.46 (actionable)
- [parameter/operations] Table IV transaction costs (market strategy; alpha after 1bp/10bp/14bp costs and break-even bps): 1/RV^2 realized variance: |dw| 0.73, E[R] 9.47%, alpha 4.86% -> 4.77/3.98/3.63, break-even 56bps; 1/RV realized vol: |dw| 0.38, E[R] 9.84%, alpha 3.85% -> 3.80/3.39/3.21, break-even 84bps; 1/E[RV^2] AR(1) expected variance: |dw| 0.37, E[R] 9.47%, alpha 3.30% -> 3.26/2.86/2.68, break-even 74bps.
- [parameter/operations] Table IV capped variants: min(c/RV^2, 1) no leverage: |dw| 0.16, E[R] 5.61%, alpha 2.12% -> 2.10/1.93/1.85, break-even 110bps; min(c/RV^2, 1.5) 50% leverage: |dw| 0.16, E[R] 7.18%, alpha 3.10% -> 3.08/2.91/2.83, break-even 161bps -- alpha survives costs an order of magnitude above realistic levels.

### p.47 (actionable)
- [parameter/sizing] Table V Panel A (market, weight percentiles + performance): realized variance: alpha 4.86(1.56), Sharpe 0.52, AR 0.34, P50 0.93 / P75 1.59 / P90 2.64 / P99 6.39; realized volatility: alpha 3.30(1.02), Sharpe 0.53, AR 0.33, P50 1.23 / P99 3.36; expected variance AR(1): alpha 3.85(1.36), Sharpe 0.51, AR 0.30, P50 1.11 / P99 4.58; no-leverage cap: alpha 2.12(0.71), Sharpe 0.52; 50%-leverage cap: alpha 3.10(0.98), Sharpe 0.53.
- [parameter/operations] Table V Panel B (embedded leverage via options, Apr 1986-Jan 2012, Constantinides-Jackwerth-Savov data): buy-and-hold Sharpe 0.39; vol timing (leverage) Sharpe 0.59, alpha 4.03(1.81), beta 0.53, AR 0.44; with 6 ITM CALLS (60/90-day maturities, moneyness 90/92.5/95, portfolio beta ~7) Sharpe 0.54, alpha 5.90(3.01), beta 0.59, AR 0.39; with CALLS + sold ITM PUTS Sharpe 0.60, alpha 6.67(2.86), beta 0.59, AR 0.46 -- options match or beat the leveraged implementation.

### p.48 (actionable)
- [parameter/validation] Table VI (alphas with risk-parity factor control, RP weights b_i proportional to 1/rolling-3y-vol): Mkt 4.86, FF3 5.00, FF3+Mom 4.09, FF5 1.32, FF5+Mom 1.97, HXZ 2.03, HXZ+Mom 2.38, BAB^sigma 5.67 -- essentially identical to Table II, so vol timing is not risk parity in disguise; vol-managed BAB confirms the two anomalies stack.
- [parameter/validation] Table VII (normalize every factor by the first principal component of realized variance): alphas Mkt 4.22(1.49), SMB 0.24(0.83), HML 3.09(0.96), Mom 11.00(1.70), RMW 1.16(0.81), CMA -0.22(0.66), FX -1.28(1.21), ROE 4.21(1.00), IA 1.24(0.61) -- a single common vol factor works for equity factors but NOT for carry (different asset class, non-co-moving vol).

### p.49 (actionable)
- [figure/analysis] Fig 1 (sorts on previous month's realized vol, five time-series buckets from "low vol" to "high vol"): average next-month return is roughly flat across buckets while next-month standard deviation climbs steeply (~10 to ~30-40 range), so E[R]/Var(R) -- the mean-variance investor's optimal exposure and the GE "effective risk aversion" gamma_t satisfying E[R]=gamma*sigma^2 -- falls sharply from low-vol to high-vol buckets.
- [figure/risk] Fig 1 fourth panel: probability of an NBER recession rises monotonically with the vol bucket, reaching ~0.4-0.5 in the highest-vol quintile -- high-vol months ARE recession-heavy months, yet returns do not compensate.

### p.50 (actionable)
- [figure/risk] Fig 2 (time series of monthly realized vol by factor, Mkt/HML/SMB/Mom/RMW/CMA/Carry, ~1926-2015): strong common co-movement of factor vols and a clear business-cycle pattern -- vol spikes in every NBER recession (light shaded bars), for all factors including carry.

### p.51 (actionable)
- [figure/money] Fig 3 top panel (cumulative performance 1926-2015, log scale, both strategies normalized to the same unconditional monthly std): vol timing compounds to ~10^4.3 (about $20k) vs ~10^3.6 (about $4k) for buy-and-hold.
- [figure/risk] Fig 3 lower panels: rolling one-year returns (vol timing steadier, avoids the worst down years) and drawdowns -- vol-timing drawdowns are far shallower than buy-and-hold's through the Depression, 1937-38, WWII, 1973-74, 1987, 2000-02, 2008.

### p.52 (actionable)
- [figure/money] Fig 4 (percentage utility gain from vol timing vs target buy-and-hold weight w = (1/gamma)*mu/sigma^2 on the x-axis; U = E[w_t R] - 0.5*gamma*var(w_t R)): the UNRESTRICTED line is flat at ~60% for every risk-aversion level; the leverage<=1.5 and leverage<=1 lines sag progressively as the target weight (lower risk aversion) rises toward the cap.
- [parameter/money] Read-off magnitudes from Fig 4: gain stays near ~60-70% until the target weight approaches the constraint; at target weight 1.0 with no leverage the gain is ~50%; at 100% stock target with the 1.5 cap it is ~45% -- constraints bite only for aggressive (low gamma) investors.

### p.53 (actionable)
- [figure/analysis] Fig 5 (IRFs, x-axis in years, VAR on realized variance/returns/CAPE with two lags, bootstrapped 95% bands): normalized E[Var] jumps to ~1 on impact and decays within about a year; E[R] rises only ~0.05-0.1 but persists beyond a year.
- [figure/sizing] Fig 5 bottom panel (portfolio-weight deviation from average exposure for an investor weighting E[R]/var): drops about -0.5 to -1 on impact and stays negative for roughly 12 months, then mean-reverts back above zero as the vol shock fades -- the picture version of "cut ~50% immediately, re-risk gradually".

### p.54 (actionable)
- [figure/validation] Fig 6 (alphas and appraisal ratios by rebalancing period, 0.5 to 2.5 years, annualized, 90% confidence bands, non-overlapping holds scaled by lagged monthly RV): for the market, FF3 MVE, and FF3+Mom MVE, alphas stay positive and significant (10%) out to ~1.5 years (18 months) and decline gradually toward zero beyond.
- [analysis/validation] Economic reading of Fig 6: even at multi-quarter/annual rebalancing the negative variance/price-of-risk relation survives -- the effect is not a monthly-frequency artifact, though it weakens as vol's forecasting power of future vol decays with horizon.

### p.55 (actionable)
- [figure/analysis] Fig 7 (1,000 simulations of 100-year samples per model, rows = habits / rare disasters / long-run risk / intermediaries; columns = vol-managed alpha, appraisal ratio, risk-return regression slope; dashed line = historical estimate): the DATA alpha sits far in the right tail (models cluster between -0.06 and +0.06; data near/above the top), appraisal ratios similar story (-0.4 to 0.4 range), while the risk-return SLOPE distributions DO cover the data estimate -- proving the alpha test discriminates among models where the classic Merton regression cannot.

## Recall audit
- 20 closed-book summaries written FROM MEMORY first, one line each with recalled page cites:
  1. Scaling rule f_sigma_{t+1} = c/sigma_hat^2_t * f_{t+1}; c set so managed vol equals buy-and-hold vol; c does not affect Sharpe (p.9). -- VERIFIED (lines 414-428, 460-462).
  2. Vol proxy = previous month's realized variance: equal-weighted variance of daily returns over past 22 trading days; no estimation, real-time (p.9). -- VERIFIED (eq. 2, lines 447-459).
  3. Market headline: annualized alpha 4.86%, beta ~0.6, appraisal ratio 0.33 (p.2) / 0.34 annualized (p.13), ~25% Sharpe increase (p.2, p.11). -- VERIFIED (lines 81-84, 553-556, 633).
  4. Momentum largest alpha 12.51 annualized, beta 0.47 (p.11, p.43). -- VERIFIED (lines 555, 2203-2204, 2217).
  5. Utility gain formula Delta_U = (SR_new^2-SR_old^2)/SR_old^2; market +65% lifetime utility vs 35% for return timing (Campbell-Thompson) (p.13). -- VERIFIED (lines 641-666, 252).
  6. Annualized appraisal ratios: Mkt 0.34, Mom 0.875, HML 0.20, RMW 0.41, Carry 0.44, ROE 0.80, CMA 0.32, BAB 0.66 (p.13). -- VERIFIED (lines 633-639).
  7. MVE = static max-in-sample-Sharpe weights b'F; vol-managed version scales total exposure only, relative weights fixed (p.14). -- VERIFIED (lines 700-727).
  8. MVE appraisal ratios 0.33-0.91 across all combos; subsample alphas weakest 1956-1985, all point estimates positive (p.14-15, p.44). -- VERIFIED (lines 735-737, 750-771, 2256-2278).
  9. Recession betas: Mkt 0.83 non-recession, interaction -0.51 -> 0.32 in recession; all factors lower beta in recessions (p.16, p.45). -- VERIFIED (lines 812-820, 2297-2332).
  10. Transaction-cost design: 1/RV variant, AR(1) expected variance, caps 1 and 1.5; costs 1bp/10bp/10+4bps high-VIX; baseline break-even 56bps (p.17, p.46). -- VERIFIED (lines 841-883, 2365-2384).
  11. Baseline weight distribution P50 0.93, P75 1.59, P90 2.64, P99 6.39; inverse-vol variant P99 3.36; expected-variance P99 4.58 (p.18, p.47). -- VERIFIED (lines 912-938, 2423-2433). CORRECTION: my memory first said P75/P90 = "1.6/2.6"; table precision is 1.59/2.64 -- fixed.
  12. Utility under constraints: ~60% unconstrained regardless of gamma; gamma~2.2 (100% stock target) with 1.5 cap -> ~45%; 60/40 investor with no-leverage cap -> ~50%; risk-neutral investor does zero vol timing (p.19-20, p.52). -- VERIFIED (lines 956-1017, 2694-2711). CORRECTION: initially wrote "risk-neutral does zero timing" at p.18; it is p.19 -- fixed.
  13. Options: Constantinides-Jackwerth-Savov ITM calls, 60/90-day, beta ~7; Panel B sample Apr 1986-Jan 2012; calls alpha 5.90, calls+puts 6.67, vol-timing 4.03, buy-and-hold Sharpe 0.39 (p.20, p.47). -- VERIFIED (lines 1023-1044, 2401-2443).
  14. Risk parity weights b_i proportional to 1/rolling-3-year-vol; RP control leaves alphas basically unchanged (Mkt 4.86, FF3 5.00, FF3Mom 4.09, FF5 1.32, FF5Mom 1.97, HXZ 2.03, HXZMom 2.38) (p.21-22, p.48). -- VERIFIED (lines 1090-1125, 2449-2480).
  15. Vol-managed BAB alpha 5.67 vs buy-and-hold BAB; BAB control does not dent alphas; anomalies stack (p.22, p.48). -- VERIFIED (lines 1133-1159, 2461-2476).
  16. Common-vol normalization by first PC of realized variance: slightly weaker, carry alpha disappears (-1.28); EW average of vols or market vol alone similar (p.23, p.48). -- VERIFIED (lines 1170-1203, 2484-2498).
  17. VAR on log RV, returns, CAPE; 1-sd variance shock cuts optimal exposure ~50% on impact, below 1 for ~12 months; E[R] rises less but persists (p.4, p.24-25, p.53). -- VERIFIED (lines 175-186, 1240-1268, 2760-2767). CORRECTION: text p.24 says one lag, Fig 5 caption says two lags -- noted both, kept caption detail.
  18. Horizon test: T-month non-overlapping holds scaled by lagged monthly RV; alphas significant at 10% up to 18 months, decaying (p.25-26, p.54). -- VERIFIED (lines 1299-1332, 2815-2821).
  19. Alpha identity alpha = -(c/E[sigma^2]) cov(mu/sigma^2, sigma^2); mu = gamma*sigma^2 -> alpha 0; constant mu -> alpha = c(E[mu]/E[sigma^2])J_sigma, J_sigma = E[sigma^2]E[1/sigma^2]-1 > 0 (p.27-28). -- VERIFIED (lines 1403-1471, 1437-1442).
  20. Model challenge: habits (CC 1999), LRR (BKY 2012/BY 2004), rare disasters (Wachter 2013), intermediaries (HK 2013); sims match weak risk-return regressions but not alphas; BY matches alpha in only 0.2% of samples; implies cov(effective risk aversion, variance) < 0 in data (p.34-35, p.55). -- VERIFIED (lines 1767-1837, 2859-2870).
- Diff results: all 20 matched the digest on re-open; 3 minor corrections applied (P75/P90 precision, page location of risk-neutral case, VAR lag-count discrepancy noted). drift=0 after 3 corrections over 20 summaries.

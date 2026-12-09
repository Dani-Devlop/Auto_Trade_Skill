# Synthesis: Pseudo-Mathematics and Financial Charlatanism (Bailey, Borwein, Lopez de Prado, Zhu 2013)

Source: committed distillation (chunk 1, p.1-32 = 100% accounting, 30 actionable). Native frame: strategy-selection statistics and fraud mechanics, NOT trade signals — every candidate below targets the validation/risk/journal modules.

## Book thesis (own words)
A backtest is the winner of an unreported tournament. Selecting the best of N configurations on IS data guarantees an inflated Sharpe (expected max of N Gaussians), and when the series has memory — which financial returns do — that selection actively MAXIMIZES out-of-sample loss. Two defenses exist: report N (all trials, like alltrials.net) and demand a backtest long enough (MinBTL) with a Sharpe above the expected-max floor. Anything else — seasonal rules, TA filter stacks, machine-learning configs — is pseudo-mathematics, and publishing a backtest without its trial count is fraud by random screening.

## Doctrine mapping (S5)
### Validation (backtest-engine / gate-engine)
- [p.7] Expected-max floor: threshold Sharpe for acceptance = E[max] of N trials, (1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(N·e)); N=10 already ⇒ 1.57 expected IS SR at zero skill (rule; feeds DSR gate from Book 14)
- [p.8] MinBTL screen: backtest length in years must satisfy Theorem 1 before results count as evidence; calibration point: N=45 configs needs ≥5y at SR*=1 (rule)
- [p.9] Trial-count disclosure gate: no promotion review without recorded N; unreported N ⇒ BLOCKED (rule)
- [p.9] Complexity budget: every added filter/parameter multiplies trials (N=2^k for k binomial params); 7 params ⇒ expected max SR 2.6 skill-less (analysis; feeds grid-size caps)
- [p.4] ML caveat: regression anti-overfitting tools don't transfer — qualitative signals, tunable non-forecast components (stops, sizing, thresholds), and hidden trials each break the fix (principle)
- [p.8] MinBTL necessary-not-sufficient: passing length screen does not clear a backtest — PBO/DSR still required (condition; cross-ref Books 14/19)

### Risk (risk-manager)
- [p.14-15] Seasonality suspect-by-default: "time interval every ___" questions always find an arbitrary optimum (8,800-node demo hit SR 1.27 + PSR 2.83 on a pure random walk) (rule)
- [p.11-13] Memory-aware OOS expectation: for serially correlated performance, IS optimization ⇒ NEGATIVE OOS; treat OOS underperformance of overfit rules as the predicted outcome, not noise (principle)
- [p.9] Overfit-then-overleverage path: inflated backtest Sharpe leads to oversizing; cap sizing by the DEFLATED Sharpe, never the IS Sharpe (principle; cross-ref Taleb never-full-Kelly)

### Operations / Journal (journal / onboarding / reporter)
- [p.13] Full-disclosure standard: every backtest presented anywhere must carry trials attempted + selection procedure (alltrials.net norm) (process)
- [p.13] Upgraded disclaimer: without overfitting controls, good backtest performance is an indicator of NEGATIVE future results — quote as-is in report templates (rule)
- [p.13] Fraud-recognition training: forecast-mailing random-screening scheme (n rounds, drop the losers) as owner-education material (setup)
- [p.5] Charlatanism vocabulary list (stochastic oscillators, Fibonacci ratios, cycles, Elliott wave, golden ratio, Hindenberg Omen, parabolic SAR, pivot points) — flag in onboarding questionnaire (checklist)

## Playbook candidates (9, candidate status)
- BPM-TRIAL-LOG [p.9]: permanent trial counter wired to every grid search; N recorded per candidate; no N ⇒ no gate run.
- BPM-EVALMAX-FLOOR [p.7]: acceptance SR threshold ≥ expected max of N skill-less trials (Prop 1 formula; γ=0.5772156649).
- BPM-MINBTL [p.8]: backtest length screen in years vs N and target SR (Theorem 1; 45@5y@SR1 calibration; effective-N correction from Book 14 when trials correlate).
- BPM-SEASONAL-FLAG [p.14]: any calendar/seasonal candidate enters validation flagged suspect-by-default; requires PBO+DSR pass and a stated economic mechanism before paper trading.
- BPM-MEMORY-OOS [p.11-13]: for AR(1)-detected performance series, project OOS = max(0, IS − E[max inflation]); IS optimization bias sign-flips to negative.
- BPM-FILTER-BUDGET [p.9]: cap playbook filter count via N=2^k arithmetic; k=7 ⇒ demand SR>2.6.
- BPM-DISCLOSURE [p.13]: journal/reporter emits trials-attempted field in every backtest report; missing field = report BLOCKED.
- BPM-CHARLATAN-LEXICON [p.5]: onboarding quiz on the pseudo-math vocabulary list + forecast-mailing fraud mechanics.
- BPM-PSR-INSUFFICIENT [p.15]: PSR/other single-strategy significance (e.g. PSR-Stat 2.83 on random walk) explicitly NOT sufficient — always pair with PBO/DSR.

## Open questions
- Wire effective-N (Book 14) into MinBTL before using BPM-MINBTL on correlated trial families.
- Decide what counts as one trial in our pipeline (grid node vs session vs model family) — same unresolved question from Book 14.

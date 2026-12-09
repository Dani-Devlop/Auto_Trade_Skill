# Learned: Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance (Bailey, Borwein, Lopez de Prado & Zhu)

**book_id:** bailey_pseudo_math · **author:** David H. Bailey, Jonathan M. Borwein, Marcos Lopez de Prado, Qiji Jim Zhu · **source:** SSRN author version, this version 7 Oct 2013 (ssrn.com/abstract=2308659), agent-fetched 2026-12-10 from portfolioconstructionforum.edu.au mirror of the same author PDF · **source sha256:** `77d6ceade397…` · **pages:** 32 · **distilled entries:** 79 · **figure notes:** 8 · **needs_ocr pages:** 0

## Honesty notes
- Own-language distillation; no long excerpts (verbatim <=15 words); raw PDF never committed (stays in gitignored inbox/raw/batch7/).
- Figure notes from captions + surrounding text; Figure 3 (p.25) additionally verified VISUALLY against 150dpi render; remaining figures rendered at 150dpi under inbox/raw/batch7/figures_bailey_pseudo_math/ (re-derivable).
- Per-page notes in docs/research/learned/_chunks/bailey_pseudo_math/chunk_1.md; formulas reconstructed in plain notation because the SSRN text layer drops inline math glyphs (garbled equations preserved in own words, matching B3 convention for aronson/menkhoff_op).
- Cross-reference: this paper is the companion/popularization of Book 19 (bailey_pbo_main, the PBO paper) and overlaps Book 14 (bailey_dsr); overlaps are flagged per note, NEW contributions (MinBTL, expected-max-Sharpe trials math, compensation-effects theory, fraud framing, seasonal-rule worked example) listed in playbook section.

## Coverage (S2/S3)
| chunk | pages | actionable | entries | figures | needs_ocr |
|---|---|---|---|---|---|
| chunk_1 | 1-32 | 30 | 79 | 8 | 0 |
| **total** | 1-32 | **30** | **79** | **8** | **0** |

- actionable pages (30): 1-30 (body 1-16, appendices+proofs 17-22, figures 23-30)
- skipped (1 range entry): pp.31-32 references list only
- pages missing from accounting: none — actionable + skipped = pages total
- figure-page renders: 150dpi PNGs for pp.23-30 (Figures 1-8); OCR not needed (digital text layer, math glyphs reconstructed manually)

## Entry kinds (S4)
| kind | count |
|---|---|
| principle | 19 |
| analysis | 13 |
| definition | 11 |
| rule | 9 |
| parameter | 8 |
| figure | 8 |
| setup | 5 |
| condition | 2 |
| quote | 2 |
| process | 2 |

## Doctrine areas (S5)
| area | count |
|---|---|
| validation | 41 |
| analysis | 12 |
| entry | 8 |
| operations | 6 |
| psychology | 6 |
| risk | 6 |

## Definitions captured (selection)
- Backtest (p.3): historical simulation of an algorithmic strategy producing the P&L series it would have generated; realism = IS performance consistent with OOS performance.
- In-sample vs out-of-sample (p.3): IS = design sample ("training set"); OOS = untouched sample ("testing set").
- Overfitting / data snooping (p.3-4): model targets particular observations rather than general structure; snooping = tuning parameters to remove known IS losers.
- Backtest overfitting (p.2): spurious validation of a pseudo-mathematical argument via backtest after trying many configurations.
- MinTRL vs MinBTL (p.6): MinTRL judges ONE realized track record (N=1); MinBTL judges selection among N configurations — this paper's contribution.
- Compensation effects (p.11-12): memory in the performance series (global constraints, serial dependence) converts IS optimization into OOS LOSS.

## Rules captured (with page cites)
1. [p.7] Proposition 1 (Eq. 4): expected max Sharpe of N skill-less trials ≈ (1−γ)·Φ⁻¹(1−1/N) + γ·Φ⁻¹(1−1/(N·e)), γ≈0.5772156649; upper bound √(2 ln N). N=10 ⇒ expected best-IS SR 1.57 with true SR 0.
2. [p.8] Theorem 1 (Eq. 6): MinBTL (years) grows with ln(N)/SR²; worked number: 5 years of data + SR threshold 1 ⇒ ≤45 independent configurations.
3. [p.8] MinBTL is necessary, NOT sufficient; precise overfitting probability deferred to Bailey et al. 2013 (PBO/CSCV).
4. [p.9] 7 binomial independent parameters ⇒ N=128 ⇒ expected max Sharpe > 2.6; brute force is not needed to overfit.
5. [p.9] KEY: a researcher who does not report the number of trials N makes overfitting risk unassessable; N is almost never reported ⇒ large share of published backtests may be misleading.
6. [p.11-12] Proposition 2: with a global constraint (e.g. re-centered returns), the IS-optimal configuration underperforms OOS — optimization becomes loss-inducing (Fig 6: negative IS-OOS relation, slope p=0).
7. [p.12-13] Propositions 3-4: AR(1) serial dependence (half-life ln(0.5)/ln(φ); φ=0.99 ⇒ ~138 obs) reproduces the same detrimental effect without any global constraint; hedge-fund returns are known serially correlated.
8. [p.13] Not reporting trials = fraud by random screening (forecast-mailing scheme, cf. Harris 2003 p.473); require n (trials) large enough to make the scheme uneconomic; standard to copy: alltrials.net full disclosure.
9. [p.15-16] Suspicion rule: remain highly suspicious of backtests whose researcher fails to report trials attempted; demand a higher IS Sharpe the more trials were run.

## Figures (S3)
| fig | page | content (plain language) | verification |
|---|---|---|---|
| 1 | 23 | Expected max Sharpe of optimal IS strategy vs number of trials N; dotted upper bound √(2 ln N) | caption + appendix text; render appendix-23.png |
| 2 | 24 | MinBTL (years) vs N trade-off curve at SR threshold 1 | caption + Theorem 1 text; render appendix-24.png |
| 3 | 25 | SR IS vs SR OOS scatter before selection: circular cloud centered (0,0), adjR²=−0.0 — no memory ⇒ no relation | VERIFIED visually vs 150dpi render (page-25.png) |
| 4 | 26 | One selected path: IS half (optimized) vs OOS half (what the investor receives) | caption + text; render page-26.png |
| 5 | 27 | After selection: IS 1.2-2.6 vs OOS −1.5..1.5 around zero | caption + text; render page-27.png |
| 6 | 28 | Re-centered paths: significant NEGATIVE IS-OOS relation (p 0.5005/0) | caption + text; render page-28.png |
| 7 | 29 | AR(1) paths: same negative relation (p 0.4513/0) | caption + text; render page-29.png |
| 8 | 30 | Random walk + overfit seasonal node (Entry_day=11, Holding=4, SL=−1, Side=1), SR 1.27 | caption + text; render page-30.png |

## Cross-links to earlier anchors (S5)
- Book 19/20 (bailey_pbo_main/appx): this paper cites Bailey et al. 2013 (ssrn 2326253) as the precise PBO measure; PBO paper operationalizes what this paper warns about (CSCV/PBO, minBTO).
- Book 14 (bailey_dsr): DSR = PSR evaluated at expected-max Sharpe SR* — the expected-max formula here (Prop 1) is the SR* inside DSR; N=45/5y worked numbers complement DSR's N=100/T=1250 worked rejection.
- Book 22 (ldp_afml): same authors; AFML ch.11-14 implements the backtest-overfitting machinery; the "8,800-node" example here is the canonical demo.
- Book 23 (aronson_ebta): same "TA = filters ⇒ trial inflation" warning from the data-mining side.
- Book 40/41 (taleb): memory/compensation-effects theory supplies the mechanism Taleb's black-swan guards assume.

## Doctrine mapping (targets: gate-engine / backtest-engine / risk-manager / journal)
- GATE (validation): demand recorded trial count N for every playbook candidate before promotion gates run; candidates without N are BLOCKED from validation (p.9 key concept).
- GATE (validation): MinBTL screen — required months of data ≥ MinBTL(N, SR*) before any candidate's backtest is considered evidence (p.8 Theorem 1; 45-config/5y rule as calibration).
- GATE (validation): expected-max floor — acceptance threshold rises with N: threshold SR ≥ (1−γ)Φ⁻¹(1−1/N) + γΦ⁻¹(1−1/(Ne)) (p.7 Prop 1; matches DSR gate in Book 14).
- RISK (risk-manager): treat seasonality/calendar answers ("time interval every ___ that made money") as suspect by default; require PBO/DSR before such a rule may even reach paper trading (p.14-15 example).
- RISK: memory-aware caveat — for serially-correlated strategies, IS optimization bias predicts NEGATIVE OOS; OOS underperformance is the default expectation for overfit rules, not an anomaly (p.11-13).
- JOURNAL (journal/reporter): every published/presented backtest must state trials attempted + selection procedure (full disclosure standard, p.13); the disclaimer "past performance is not an indicator of future results" is upgraded to: uncontrolled overfitting ⇒ good backtest indicates NEGATIVE future results.
- OPERATIONS (onboarding): warning education — the vocabulary of charlatanism (p.5 list) and the forecast-mailing fraud (p.13) belong in owner-education material.

## Playbook candidates
See docs/research/learned/synthesis/bailey_pseudo_math.md (9 candidates, candidate status).

## Open questions
- Exact MinBTL closed-form: Eq. (6) glyphs are garbled in the text layer; formula reconstructed from text + Prop 1 upper bound — re-derive symbolically before wiring into gate-engine constants.
- How to count trials for OUR pipeline: does one grid-search node = one trial, or one grid-search SESSION? (Same question flagged in Book 14 open questions; needs a decision rule before validation phase.)
- The paper's N is independent configurations; our real trial families are correlated — effective-N correction lives in Book 14 (N_hat = ρ + (1−ρ)M); apply it when using MinBTL numbers.

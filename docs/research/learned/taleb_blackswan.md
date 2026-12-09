# Learned: The Black Swan (Nassim Nicholas Taleb — Indonesian edition)

**book_id:** taleb_blackswan · **author:** Nassim Nicholas Taleb · **source sha256:** `deb0e9c26662…` · **pages:** 614 (pdf; Indonesian edition; book ≈ pdf − 38) · **distilled entries:** 727 (212+283+223+9) · **figure notes:** 6 numbered figures chunk-annotated (Fig 1 turkey/induction b.53–54; Figs 11–12 lens-cap scale invariance b.348–349; Fig 14 S&P 500 top-10-moves b.367; Figs 15–16 power-law tails b.528) + 1 unnumbered plate (Caravaggio, *The Fortune-Teller*, b.222) · **needs_ocr pages:** 614 (full-page OCR, tesseract `ind` 150dpi with eng fallback for near-empty pages) · **translation-risk flags:** 118 (27+34+52+5)

## Honesty notes
- INDONESIAN EDITION protocol (same as the Steenbarger Spanish-edition treatment): all content extracted from a full-page OCR layer (tesseract `ind`, 150dpi; eng fallback on near-empty pages) of the Gramedia Indonesian translation (transl. Alex Tri Kantjono Widodo; 1st ed. 2009, revised 6th printing May 2020, per pdf 6 copyright page), then distilled to English. Everything below is own-language paraphrase; verbatim strings ≤12 words; no long excerpts reproduced.
- Raw PDF never committed; distilled per-page notes live in committed chunks under `_chunks/taleb_blackswan/` (md only — no JSON sidecars for this book). 100% page accounting: every page marker verified contiguous per chunk.
- Cites are BOOK pages captured from OCR running heads (book = pdf − 38 for pdf ≥ 39; Prologue pdf 21–38 = book xix–xxxvi); `[pdf p.N]` used where the running head is garbled. All numbers preserved exactly as printed; Indonesian numeric conventions checked (`miliar` = billion, NOT trillion).
- OCR quality is noisy: garbled fragments flagged inline in the chunks; the 118 translation-risk flags are the per-chunk glossary items; a reseller-spam watermark on pdf 200 shows the scan is a pirated reprint — treat page/ISBN fidelity accordingly (see Errata).
- Edition quirks: this printing is the updated 2nd edition (back cover cites the 2008 crash); it includes the 9-chapter Postscript essay (captured by c3) and has NO back-of-book glossary/index (chunk-4 range ends at the back cover); a mid-book DAFTAR ISTILAH glossary exists at b.401–405 (pdf 439–443, partially OCR-truncated).
- No invented content: every claim below traces to a committed chunk line with a page cite.

## Coverage (S2/S3)

| chunk | pdf pages | actionable | entries | figures | needs_ocr | skipped ranges (reason) |
|---|---|---|---|---|---|---|
| c1 | 1–208 | 189 | 212 | 1 | 614 | 1–7, 9–18 front matter (title/half-title pdf 1,3,5; copyright statute pdf 4; publisher page pdf 6; Mandelbrot dedication pdf 7; TOC pdf 9–18); 2, 8, 20 blanks (19 pages) |
| c2 | 209–410 | 200 | 283 | 3 | 614 | 218, 324 blank versos (2 pages); inline garble flags at 219, 261, 341, 390–391, 401, 403, 410 |
| c3 | 411–595 | 154 (411–427, 431–443, 445–568) | 223 | 2 | 614 | 428 blank, 429–430 Part Four "PENUTUP" divider, 436, 444 blanks, 569–595 DAFTAR PUSTAKA bibliography (31 pages; chunk enumerates 32 slots — see Errata) |
| c4 | 596–614 | 8 (605–611, 614) | 9 | 0 | 614 | 596–604 bibliography S–Z, 612–613 blanks (11 pages) |
| **total** | **614** | **551** | **727** | **6** | **614** | **63** |

Accounting line: actionable 551 + skipped 63 = 614 ✓. All 614 pages are OCR-dependent (`ind` + eng fallback), hence needs_ocr = 614. Bibliography (pdf 569–604) verified page-by-page as reference list only.

## Entry kinds (S4)

| kind | c1 | c2 | c3 | c4 | total (raw) |
|---|---|---|---|---|---|
| translation-risk glossary pair (= flag) | 27 | 34 | 52 | 5 | 118 |
| definition / fallacy-taxonomy item | 21 | 30 | 35 | 0 | 86 |
| rule / principle | 23 | 27 | 40 | 0 | 90 |
| argument / example anchor | 65 | 160 | 69 | 0 | 294 |
| table / number datum | 51 | 42 | 37 | 0 | 130 |
| doctrine-mapping bullet (gate/journal/risk/onboarding) | 5 | 4 | 4 | 0 | 13 |
| open question | 7 | 10 | 8 | 0 | 25 |
| recall anchor | 10 | 10 | 10 | 3 | 33 |
| coverage / structural note | 3 | 2 | 5 | 1 | 11 |

Derivation line: kinds = committed-chunk section roles, regex-counted per section. The pipeline ledger of per-page distilled notes is 212/283/223/9 = **727** (authoritative for book accounting); raw section bullets (≈797) exceed the ledger because long multi-claim bullets — chiefly c2's 160 argument items and c3's 69 argument/backstage items — were merged into single semantic units when the ledger counted. Per-entry authority stays in the chunk files.

## Doctrine areas (S5)

| doctrine area | approx. entries | anchor pages (book; b. = pdf − 38) |
|---|---|---|
| Black Swan definition & epistemic relativity | ~30 | b.xx–xxiii, 58, 221, 401–405, 452–453 |
| Mediocristan/Extremistan, scalability, power laws | ~60 | b.34–49, 290–317, 344–362 |
| Induction, confirmation error & negative empiricism | ~35 | b.52–81, 260, 375, 405 |
| Narrative fallacy, memory & compression | ~40 | b.84–99, 254–270, 404 |
| Prediction failure & expert problem | ~70 | b.171–264, 405, 455–461, 466–477 |
| Silent evidence, survivorship & anthropic bias | ~40 | b.133–162, 472, 515 |
| Ludic fallacy, Gaussian critique & the fractal/Mandelbrot program | ~70 | b.168–175, 305–372, 381–383, 519–530 |
| Barbell, optionality & convexity | ~35 | b.276–284, 401, 422–425, 496 |
| Robustness, redundancy, fragility & size limits | ~45 | b.412–421, 437–438, 496–499 |
| Fourth Quadrant decision framework | ~35 | b.458–499 |
| Anti-debt, big-is-fragile, institutions & ten principles | ~40 | b.417–419, 500–506 |
| Risk psychology (System 1/2, hedonic, framing, affective forecasting) | ~35 | b.101–121, 263–264, 478–479, 490–491 |
| Stoic practice, epistemocracy & trainee culture | ~25 | b.394–396, 429–430, 504–506 |
| Backstage/philological anchors & postscript program | ~30 | b.407–530 |

Method: entries assigned by chunk-section topic cross-checked against running heads; counts approximate (±3–5) since grouped notes span two areas; remainder of the 727 ledger entries are numbers/tables/questions/anchors. Per-entry authority stays in the chunks.

## Translation-risk glossary (Indonesian → English; consolidated from 118 chunk flags)

| # | Indonesian (as printed) | English | risk note |
|---|---|---|---|
| 1 | Black Swan (kept in body) | Black Swan | edition retains English; lowercase `black swan` = logical metaphor vs capitalized = real event (b.xx fn); the guess "Bola Hitam" does NOT occur |
| 2 | angsa kelabu / ANGSA(-ANGSA) KELABU | Gray Swan | part title pluralizes ("swans of Extremistan"); = Mandelbrotian tractable extreme events |
| 3 | kesalahan spontan | ludic fallacy | NOT literal ("ludic" = game/play); the SAME Indonesian phrase also renders "spontaneous error"; glossary adds "uncertainty of the nerd" — never read as gambler's fallacy; highest-risk term |
| 4 | kesalahan naratif | narrative fallacy | literal; Taleb: "properly it's fraud, but fallacy sounds polite" (b.84) |
| 5 | bukti bisu / bukti tak bicara; kesalahan bukti bisu | silent evidence / fallacy of silent evidence | "mute evidence"; glossary uses the kesalahan (fallacy) form |
| 6 | kesalahan konfirmasi | confirmation error | ch.5 opener OCRs as "KONFIRMASI INFORMASI!" — garble of "Corroboration shmorroboration"; misleading title |
| 7 | kekeliruan bolak-balik | round-trip fallacy | literal "back-and-forth error"; glossary long form: kerancuan ketiadaan bukti ≠ bukti ketiadaan |
| 8 | Mediokristan | Mediocristan | k-spelling; grep both spellings |
| 9 | Ekstremistan | Extremistan | canonical coinage (credited to Chris Anderson in acknowledgments); grep spelling variants |
| 10 | tiga hal yang serba-kabur | triplet of opacity | "the all-murky triad"; keburaman = opacity |
| 11 | Platonisitas | Platonicity | map-territory mistake; backstage: risk of using the WRONG form, not denial that forms exist |
| 12 | lipatan Platonik | Platonic fold | boundary where models meet reality; where Black Swans form |
| 13 | kebutaan masa depan / kebutaan pikiran | future blindness / mind blindness | autism analogy; "kebutaan" = blindness |
| 14 | kebutaan rentang waktu | duration blindness | refugee/time-scale term |
| 15 | arogansi epistemik | epistemic arrogance | double effect: overestimate knowledge AND underestimate uncertainty |
| 16 | kesahajaan epistemik | epistemic humility | "kesahajaan" = unassuming plainness; mild rendering |
| 17 | epistemokrasi / epistemokrat | epistemocracy / epistemocrat | utopia ruled by awareness of ignorance |
| 18 | Masalah pakar / Pakar-pakar pembual | expert problem / empty-suit problem; Locke's madmen | glossary render loses the Locke reference |
| 19 | PARA PEMBUAL / pembual | "Locke's Madmen" (Ch.17) AND "The Uncertainty of the Phony" (Ch.18); back-cover "blowhards" | SAME Indonesian phrase for two different chapter titles + blurb insult — highest cross-reference risk; Ch.17 confirmed by digest TOC + pdf403 opener "Bab Tujuh Belas" (S8 audit; earlier Ch.16 label was wrong) |
| 20 | kebetulan menguntungkan (serendipity) | serendipity | lit. "profitable coincidence"; English kept parenthetically |
| 21 | peristiwa kebetulan yang positif/negatif | positive/negative accidental event (Black/Gray Swan exposure) | "accidental" ≠ mishap; means convex vs concave exposure |
| 22 | strategi barbel | barbell strategy | literal "dumbbell"; core sizing-doctrine term |
| 23 | Strategi ala Apelles | Apelles-style strategy | maximize exposure to good Black Swans (thrown-sponge origin) |
| 24 | hukum pangkat | power law / scalable law | "law of powers"; Pareto-Zipf family |
| 25 | keacakan scalable; keacakan tipe 1 / tipe 2 | scalable randomness; Type 1 / Type 2 (mild/wild) randomness | "scalable" kept English throughout |
| 26 | kesamaan diri statistik | self-similarity | self-affinity kept English — Mandelbrot's family-resemblance nuance lost |
| 27 | proses maju / proses mundur | forward process / backward process | ice→puddle vs puddle→ice |
| 28 | penjangkaran | anchoring | Kahneman/Tversky |
| 29 | keengganan mengubah kepercayaan | belief perseverance | lit. "reluctance to change belief" |
| 30 | saintisme | scientism | Hayek's term |
| 31 | denarasi | denervation (denarration) proposal | kill TV/news/blogs program; don't read as "denial" |
| 32 | pengetahuan nerd / efek nerd | nerd knowledge / nerd effect | risks outside the model are too abstract to plan for |
| 33 | epilogisme / historia | epilogism / historia | theory-free historiography |
| 34 | rata-rata emas / aurea mediocritas | golden mean | humanist ideal but rejected as epistemology |
| 35 | efek Matius / keunggulan kumulatif | Matthew effect / cumulative advantage | citation-chain lock-in |
| 36 | lampiran preferensial | preferential attachment | "lampiran" also = annex; c2 keeps the English term |
| 37 | keberlebihan | redundancy | lit. "excessiveness" — MUST read as defensive spare capacity/insurance, not waste; key robustness term |
| 38 | agen penekan | stressor | hormetic sense; distinct from weakening exposures (radiation) |
| 39 | ketergantungan terhadap lintasan | path dependence | mark of nonergodic systems |
| 40 | sistem ergodik / nonergodik | ergodic / nonergodic systems | roulette (ergodic) vs path-dependent finance |
| 41 | pra-asimtotik | pre-asymptotic | life happens before the asymptote |
| 42 | risiko Knight / ketidakpastian Knight | Knightian risk / Knightian uncertainty | computable vs not; Taleb calls the cut bad (b.460–461) |
| 43 | harapan-harapan rasional | rational expectations | lit. "rational hopes"; loose render |
| 44 | batasan buku Belanda | Dutch book constraint | lit. "Dutch-book limitation" |
| 45 | kerusakan moral | moral hazard | lit. "moral damage"; never read as ethical corruption |
| 46 | Kuadran Keempat; paparan biner / momen ke-0 | Fourth Quadrant; binary exposure / M0 (0th moment) | vs M1 = open-ended expectation |
| 47 | iatrogenika | iatrogenics | harm caused by the healer/model user; never used outside medicine |
| 48 | aturan-aturan fronetik | phronetic rules | Fourth-Quadrant survival rules |
| 49 | Saran Negatif | negative advice | "don't" advice empirically stronger than "do" advice |
| 50 | risiko model | model risk / model error | Taleb's declared academic specialization |
| 51 | SEPULUH PRINSIP … TANGGUH | ten principles for a Black-Swan-robust world | FT mistranslation anecdote: ketangguhan (robustness) → "bukti" (evidence) |
| 52 | Budayawan gadungan | bildungsphilister | "fake cultured person" |
| 53 | masalah rujukan diri | self-reference problem | with Pilpel; statistical undecidability |
| 54 | Skandal prediksi | scandal of prediction | "Scandal of Debt" kept English (b.418) |
| 55 | keacakan ontologis / epistemis | ontological / epistemic randomness | "distinction without a difference" in practice |
| 56 | amor fati ("takdir cinta") | love of fate | Stoic protocol; apatheia kept Latin |
| 57 | felix qui nihil debet (OCR "felix gui") | "Happy he who owes nothing" | Roman anti-debt motto |
| 58 | miliar | billion (NOT trillion) | numeric trap; "seratus ribu" = 100,000 |
| 59 | "f## you money" (OCR) | f*** you money | glossed as a four-letter word implying independence |
| 60 | pialang | trader / broker | author bio renders trader as broker; Greenspan "as a trader [pialang]" quote |

## Definitions / Fallacy taxonomy (consolidated)
1. **Black Swan (b.xx)** — three attributes: outlier outside regular expectations; extreme impact; retrospective (not prospective) explanations. Triplet: rarity + extreme impact + retrospective predictability.
2. **Epistemic relativity (b.xxii fn, 58, 452–453)** — a Black Swan is relative knowledge, observer-bound: turkey ≠ butcher; 9/11 victims ≠ perpetrators; 2008 crisis was one for economists, not for Taleb.
3. **Symmetric definition (b.xx fn, 76 fn)** — non-occurrence of a highly expected event is also a Black Swan.
4. **Triplet of opacity (b.10)** — illusion of understanding; retrospective distortion; overvaluation of factual information + category-creation (Platonicity).
5. **Platonicity / Platonic fold (b.xxxi–xxxii, 404)** — mistake the map for the territory; fold = explosive boundary where models meet reality and Black Swans form.
6. **Mediocristan vs Extremistan (b.42–48)** — Mediocristan: large sample, no single instance moves the aggregate, mild Type 1 randomness, bell curve (GIF). Extremistan: single observations dominate, wild Type 2 randomness, winner-take-almost-all; where Black Swan action concentrates.
7. **Scalability (b.34–39)** — professions where output takes added zeros with little extra labor; Extremistan ecology of "a few giants and a multitude of dwarfs".
8. **Problem of induction (b.52–55)** — the turkey fed 1,000 days infers rules that fail on day 1,001; confidence peaks exactly when risk peaks.
9. **Confirmation error / naive vs negative empiricism (b.67–75)** — seek confirming instances; round-trip fallacy: "no evidence of X" ≠ "evidence of no X"; one disconfirmation outweighs a thousand confirmations.
10. **Narrative fallacy (b.84)** — over-interpretation, preference for condensed stories; ties to Kolmogorov compression (b.90–91); statistical form = data mining (b.404).
11. **Tunneling (b.66, 81)** — focusing on a too-specific list of imaginable Black Swans while ignoring what doesn't come to mind.
12. **Silent evidence (b.133–144)** — history hides the graveyard; a.k.a. wrong reference class (philosophy), anthropic bias (physics), survivorship bias (statistics) (b.515).
13. **Anthropic bias / self-sampling (b.157)** — you cannot compute probability from the survivor's seat; history's rosy scenarios are the only ones with an observer.
14. **Ludic fallacy (b.168, 403)** — "uncertainty of the nerd": sterilized game randomness mistaken for life randomness; its product is the bell curve = GIF (Great Intellectual Fraud).
15. **System 1 vs System 2 (b.108–110)** — experiential vs cogitative; most errors = System 1 used while believing it's System 2.
16. **Bleed vs blow up (b.128)** — risking pennies to win dollars vs risking dollars to win pennies; Extremistan bleeders look safe short-term.
17. **Gray Swan (b.48–49, 351, 363, 403)** — extreme events partly computable via fractal exponents; shock reduced, not eliminated.
18. **Masquerade problem (b.355)** — measured fractal exponents run systematically too high; a true 1.7 process measures as 2.4 even with a million points.
19. **Epistemic arrogance (b.186–189, 402)** — gap between actual and believed knowledge; overestimates what you know, compresses the uncertainty range.
20. **Expert / empty-suit problem (b.195–196, 402)** — arrogance without competence; question error rates, not procedures.
21. **Knightian risk vs uncertainty (b.171, 460–461)** — computable vs uncomputable; a bad cut because almost everything real is non-computable, especially small probabilities.
22. **Calibration failure (b.187)** — 98%-confidence ranges miss 45% (MBAs) to 100% (Eco library, 60 people); 15–30% typical.
23. **Future blindness (b.262–263, 403)** — inability to place oneself before a future observer; autism-analogous.
24. **Forward vs backward process (b.265–266, 470–471)** — ice→puddle easy; puddle→ice (history) blocked like un-frying an egg.
25. **Epilogism / historia (b.269, 413)** — record facts maximally, theorize minimally, reject the universal (empiric medical school).
26. **Scandal of prediction / Scandal of debt (b.405, 418)** — bad forecast records with no self-awareness; borrowing raises vulnerability to forecast error.
27. **Statistical regress argument / self-reference, undecidability (b.405, 468–469)** — need data to pick the distribution and the distribution to know whether data suffice; formalized with Pilpel/Douady.
28. **Goodman's grue (b.254–255)** — same past data confirms "green" and "grue"; infinite stories fit — common sense fails under Extremistan variables.
29. **Complexity → Extremistan (b.479)** — temporal/horizontal/diagonal interdependence; reinforcing feedback loops produce fat tails and block the CLT.
30. **Ontological vs epistemic randomness (b.458–459)** — philosophically important, practically inseparable; a distinction without a difference.
31. **Ergodicity & pre-asymptotics (b.459–460)** — nonergodic systems are path-dependent; the "long run" doesn't exist in practice.
32. **Iatrogenics (b.484, 492–494)** — harm caused by the healer, extended to harm from the need to use quantitative models.
33. **Metaprobability (b.457 fn, 471 fn)** — the probability that your probability is wrong; variance-of-variance = ignorance about the ignorance; fat tails = absence of knowledge about absence of knowledge.
34. **Subjective probability (b.458)** — degree of belief (Ramsey 1925, de Finetti 1937); Dutch-book-consistent; treat "objective probability" with suspicion.
35. **Fourth Quadrant + M0/M1 (b.485–489)** — only a priori assumption is Mediocristan vs Extremistan generators; M0 binary vs M1 open-ended; Q4 = complex × Extremistan = Black Swan domain; move exposure Q4→Q3.
36. **Greater uncertainty principle (b.382–383)** — mocking expansion of Heisenberg: subatomic randomness cancels by averaging; social randomness doesn't — an expert who imports it is a phony.
37. **Lottery-ticket fallacy (b.403)** — collecting positive Black Swans ≠ collecting lottery tickets; tickets are not scalable.
38. **Nerd knowledge (b.404)** — what cannot be Platonified is treated as nonexistent.
39. **Positional asymmetry / great asymmetry (b.283–284)** — place yourself where favorable consequences vastly exceed unfavorable ones; focus on consequences, not probabilities.
40. **Locke's madness (b.377, 403)** — correct conclusions from false premises; the neoclassical modelers' disease.
41. **Informational cascade & fractal memory (b.529)** — rational imitation chains inflate manias; past influence decays by power law, not exponentially.
42. **Hedonic calculus (b.120–121)** — many small wins beat one big; $1M once ≠ 10×$100k.
43. **Positive vs negative Black Swan businesses (b.278–279)** — film/research/VC lose little, win hugely; lending/insurance/banking/soldiering take adverse surprises.
44. **Scalable vs nonscalable as the only two paradigms (b.311 fn)** — rejecting the nonscalable approach for a domain is sufficient (negative empiricism).

## Core doctrine (uncertainty, prediction, tail risk, robustness)

### Uncertainty (epistemics)
1. Focus on robustness to error, not on improving prediction (b.xxiii fn).
2. Never take absence of evidence for evidence of absence (b.68).
3. Negative empiricism: seek falsifying instances; a thousand days can't prove you right, one can prove you wrong (b.74–75).
4. Rank beliefs by the damage they can cause, not by likelihood (b.274).
5. Be confident only about what is WRONG (Popperian disconfirmation) (b.260, 298).
6. Never compute probability from the winning seat — use the full starting cohort (b.159).
7. When a survival filter shaped the data, reverse the argument before explaining (b.160–161); limit "cause" claims to experiment-derived ones (b.161).
8. Question experts' error rates, never their procedures (b.195).
9. Skepticism is expensive — spend it only where errors are actionable (b.388–389, 459).
10. Counter stories with experiments; write predictions down before outcomes (b.111–112, 93–94, 96–98).
11. In judgment, be interested in one side only: the side that would hurt you (b.74–75).
12. Deliberately run ideas through opponents who will find your smallest errors (b.571/pdf609).

### Prediction
1. No forecast without an attached error rate; accuracy degrades with horizon; forecast variables are random (b.217–219).
2. Worst case (lower bound) dominates policy when the bad scenario is unacceptable (b.219).
3. Law of iterated expectations: future technological discoveries cannot be forecast (b.232–233).
4. Waiting-time asymmetry: the longer overdue, the longer yet to wait (b.214–215) — Extremistan time; life expectancy shrinks instead (Mediocristan).
5. Regular events forecast regular events; extreme events are almost never forecast from past extremes (b.456).
6. Prediction markets fine for binary outcomes, fail for open-ended damage (b.476).
7. The naive taxi-driver benchmark beats star economists — run the synthetic-agent test (b.200).
8. Tetlock: ~27,000 predictions — bigger reputation, worse forecasts (b.203).
9. Forecasting for pay without results is an ethics problem: fools or frauds (b.220–221).
10. Avoid computing small probabilities you cannot compute — kurtosis instability (b.475).
11. Hearing "equilibrium" or "normal distribution" in a forecast → ignore it (b.282–283).

### Tail risk (tail guards)
1. Classify every exposure generator as Mediocristan vs Extremistan before sizing (Table 1, b.47–48; single a priori assumption, b.485).
2. Extremistan trades must be bleed-shaped — never blow-up-shaped (b.128–131).
3. Casino rule: cap per-bet size so the owner sleeps; forbid whale exposure (b.319–320).
4. Falling volatility + rising jump risk = entering Extremistan — the Bernanke trap (b.437, 498).
5. Past-anchored stress tests are loser methods: anchoring on the worst past deviation fails the day before the next one (b.457, 477, 497).
6. Kurtosis instability: one observation can carry 90% of kurtosis in 10,000 points; a tail-exponent slip moves probabilities ×10 (b.474).
7. Correlation/σ outputs are regime-dependent noise in Extremistan — never net exposures with them (b.320–321).
8. Interlocking fragility: few giant connected banks on Gauss risk — "when one falls, all fall" (b.303–304); RiskMetrics/VaR spread the ludic fallacy (b.303 fn).
9. Reinsurer doctrine: decades of underwriting losses do NOT imply safety — price for one century-scale event (b.280 fn).
10. Focus on consequences (knowable), not probabilities (unknowable) (b.283–284).
11. Negative tails are fast: destroyed in hours, built in years — guard the fast side (b.59).
12. Silent-evidence stress test: name the graveyard before judging resilience claims (b.150–153).

### Robustness (barbell, redundancy, sizing caps)
1. Barbell: 85–90% ultra-safe + 10–15% maximally speculative; medium risk is the only forbidden zone (b.276–277).
2. Sizing caps (never full Kelly): Extremistan is winner-take-almost-all ⇒ no single scalable bet may dominate the book; hold many small, cheap option-like exposures instead of one big planned bet (b.xxv–xxvi, 37–38, 141–142, 277 fn).
3. Redundancy over naive optimization — an economist would sell your spare kidney (b.414–415).
4. Eliminate speculative debt: removes ~90% of economic Black Swan risk (b.417–418, 436).
5. The Universe limits the SIZE of units, not interactions — big is fragile (Lehman, Sept 2008) (b.418).
6. Ignore any performance record shorter than ~10 years; accounting periods hide bleeder risk (b.56–57, 129–130).
7. Maximize serendipity: parties, cities, tinkering; cancel plans when opportunity calls (b.274–281).
8. Half-and-half rule: maximally aggressive only where failure costs little; maximally conservative where negative Black Swans live (b.394).
9. Amor fati / plan-B grave: reduce dependence on what you have; a Black Swan can't easily destroy one who knows his final destination (b.504–506).
10. Operator–thinker separation: running a business occupies the brain's cognitive space; Spitznagel's engineered approach preserved rare-event exposure (b.572/pdf610).
11. Functional redundancy = optionality (convexity to uncertainty): benefit from randomness > harm (b.422–425).
12. De-financialize economic life; investment as entertainment (b.500–503).
13. "I don't run for trains" — you can't lose a game you designed yourself (b.395–396).

## Arguments / Examples worth anchoring
- Casino paradox: the only place with known odds lost ~$100M to a tiger mauling; total off-model losses (bomb plot, IRS forms, kidnapping) overwhelmed modeled risk ≈1,000:1 (b.174–175).
- Oct 19, 1987: largest modern crash, no triggering news; >20σ — under Gauss recurs every few billion universe-lifetimes (b.24–27, 368).
- Amaranth (Sept 2006): ~$7bn lost in days despite 12 risk managers — past data cannot bound the tail (b.56 fn).
- 1982 US banks lost nearly all cumulative past earnings (Latin American loans); early-1990s bailout "over half a trillion dollars" (b.56–57).
- LTCM (summer 1998): two Nobel laureates, portfolio-theory risk management, Russian-crisis Black Swan outside their models; formulas kept Black-Scholes-Merton's name, not Bachelier/Thorp (b.375–376, 371).
- Yevgenia Krasnova (flagged fictional, fn p.34): 10-copy rejection → millions sold, 40 languages; her second book also a Black Swan; publisher ruined in 1.5 years (b.30–33, 399–400).
- Turkey problem: 1,000 days of feeding, maximum trust at day 1,000, slaughter on day 1,001 (Fig 1) (b.52–55).
- Fat Tony vs Dr. John on 99 heads: 50% (in-box) vs ≤1% "the coin is biased" (out-box) — the ludic-fallacy calibration drill (b.163–167).
- Eco's 30,000-volume antilibrary: of 60 London workshop participants, nobody's 98% range contained the true number (b.1–2, 187–188).
- Sydney Opera House: planned AUD 7M, opened 10+ years late at ~AUD 104M — epistemic arrogance monument (b.185).
- Tetlock: ~27,000 predictions, ~300 specialists; PhD = undergraduate; only regularity is reputation ↓ accuracy (b.203).
- Oil forecast $27/barrel held 25 years, revised to $54 within months (market ~$79); 1970 Cabinet forecast vs tenfold 1980 rise (b.217).
- Waiting-time scaling: overdue at day 90 → 58 more; day 600 → 1,590 more (b.214–215).
- 10-DM note: Gauss portrait + bell curve on currency of a nation whose reichsmark went 4 → 4 trillion marks/USD (b.308–309).
- Ten days in fifty years: half of all money-market profits accrued in 10 trading days; remove the 10 largest one-day moves (Fig 14) and total profit collapses (b.366–367).
- Diagoras: "Where are the paintings of those who prayed and drowned?" — origin of silent evidence (b.133–134).
- Health-club-for-mice: every mouse weaker while the cohort "strengthens" — selection ≠ treatment (b.142–144).
- ≈99.5% of all species extinct — fossil counts hide the graveyard (b.144–145).
- 9/11 indirect toll: ~2,500 direct deaths; ~1,000 extra road deaths in the last three months of 2001 (b.149–150).
- Katrina vs silent cancer victims; Bastiat's seen and unseen (b.146–148).
- Beirut, August 2006: airport closed by war — the true limit of knowledge; the elephant ignored while something tiny captures attention (b.383).
- Lebanese "paradise": 12+ sects, ~13 centuries of coexistence → >15-year civil war (b.3–11).
- *Il deserto dei tartari*: Drogo's 35 years on the veranda of hope — the sweet trap of anticipation (b.122–125).
- Goldstein–Taleb experiments: rare-event impact underestimated up to 33×; up to 97% of professionals fail elementary questions about their own tools (b.105, 450–451, 477–478).
- Framing: "one crash per 1,000 years if you fly yearly" → 100% fly; "1 in 1,000 flights crashed" → 70% fly — same 1/1,000 (b.478–479).
- Conditional expectations don't converge in Extremistan: loss >5 → ~8; >50 → ~80; >100 → 250; a war >5M deaths implies ~10M or more (b.475–476).
- Berry's billiard balls: 9th collision needs a person nearby; 56th needs every particle in the universe (b.240–241).
- Lehman (Sept 2008): toppled the whole building; "once in 10,000 years" claims came three days in a row in Aug 2007 (b.418, 466–467); Rubin pocketed >$100M then "this never happened before" (b.456 fn).
- 2008 crisis was NOT a Black Swan — a white swan born of fragility; nothing hadn't happened before on a smaller scale (1982) (b.428–429, 449–450).
- Friday-afternoon philosophers: 16% of income auto-invested while professionally doubting everything else (b.385–386).
- Asperger probability: systematizers (most quant professors) lack theory of mind; in 1998 ALL hedge-fund professors bet AGAINST Black Swans vs 1/3–1/2 of non-professors (b.453–455).
- The 13-error reader list (b.440–443): including "a wrong map is better than no map" — would you fly with an Atlanta map "because we have nothing else"?

## Tables / Numbers
- **Table 1 (b.47–48)** — Mediocristan vs Extremistan, 16 rows: nonscalable/mild Type 1/typical member mediocre/winners take a small slice/NOT vulnerable to Black Swan/history crawls/bell-curve GIF vs scalable/wild Type 2/no typical member/winner-take-almost-all/vulnerable to Black Swan/history jumps/Mandelbrotian Gray Swan or intractable Black Swan (full row list in chunk 1).
- **Height table (b.310–311)** — mean 1.67 m, 10 cm = 1σ: +10 cm → 1 in 6.3; +20 → 1 in 44; +30 → 1 in 740; +40 → 1 in 32,000; +50 → 1 in 3.5M; +60 → 1 in 1 billion; +70 → 1 in 780 billion; +80 → 1 in 1.6 quadrillion; +90 → 1 in 8.9 quintillion; +100 (2.67 m) → 1 in 1.3×10^23; +110 (2.77 m) → ~1 in 3.6×10^64; beyond 22σ → 1 followed by ~100 zeros.
- **Scalable wealth table (b.311–312)** — >€1M → 1 in 62.5; >€2M → 250; >€4M → 1,000; >€8M → 4,000; >€16M → 16,000; >€32M → 64,000; >€320M → 6,400,000 (4× cut per doubling). Concentrated fractal variant (b.312): 63/125/250/500/1,000/2,000/20,000/40,000 (2× per doubling). Gaussian absurdity (b.312–313): >€2M → 1 in 127,000; >€3M → 1 in 14 billion; >€4M → 1 in 886 quadrillion; >€8M → ~1 in 1.6×10^32; >€16M → "computer can't handle this computation."
- **TABLE 2 exponents (b.352/pdf390, source Newman 2005 + author)** — word frequency 1.2; web-site visits 1.4; US book sales 1.5; phone calls received 1.22; earthquake strength 2.8; moon-crater diameters 2.141; solar-flare intensity 0.8; war intensity 0.8; US net worth 1; people per family name 1; large-US-city population 1.5; market movements 3 (or lower); size of US companies [OCR garbled]; terrorist deaths 2 (possibly much lower).
- **TABLE 3 concentration (b.353/pdf391)** — exponent → top-1%/top-20% share: 1 → 99.99/99.99; 1.1 → 66/86; 1.2 → 47/76; 1.3 → 34/69; 1.4 → 27/63; 1.5 → 22/58; 2 → 10/45; 2.5 → 6/38; 3 → 4.6/34. Between exponent 1.1 and 1.3 the top-1% share collapses 66%→34% — a 0.2 slip flips the world.
- **Table 4 (b.379–380)** — two ways of approaching randomness: skeptical empiricism (Fat Tony, Extremistan-first, ad-hoc math, honors "I don't know") vs Platonic (Dr. John, Mediocristan-first, elegant top-down math, precisely wrong).
- **Fourth-Quadrant tables (b.486–488)** — M0 binary (single-patient outcome, roulette, prediction markets) vs M1 open-ended (epidemics, book sales, war damage, securities, insurance, casinos, retirement savings); Q1 extraordinarily safe / Q2 relatively safe / Q3 safe / Q4 Black Swan domain; move Q4→Q3.
- **Figures** — Fig 1 turkey (b.53–54, axis 200/400/600/800/1000); Figs 11–12 lens-cap/bare-soil scale invariance (b.348–349, source Prof. Stephen W. Wheatcraft); Fig 14 S&P 500 minus top-10 daily moves (b.367); Figs 15–16 power-law tails: straight line slope −a (~1.5) that can turn vertical anywhere — we don't know where (b.528).
- **Key numbers** — casino $100M tiger loss, ~1,000:1 (b.174–175); calibration 98%→45% HBS, 15–30% general (b.187); Eco 30,000 volumes/60 participants/100% miss (b.188); opera house 7M→104M AUD (b.185); oil 27→54, ~79 market (b.217); student projects 26/47/56 days (b.211); Tetlock 27,000/~300/25% economists (b.203); Bouchaud intern 2,000 analyst forecasts (b.202); coin-flip 2^40 = 1,099,511,627,776; 40 heads ~4M lifetimes; 50 heads ~4 billion lifetimes (b.330–331); ±1σ = 68.2%; 4σ tail = 1 in 32,000 (b.334); S&P: 74 of 1957's top-500 survive 40 years (b.298); superstar pay ~20× in two decades (b.290–291); Rome 1.2M → ~12,000 (b.297); casino $20M total/$20 average bet/no $1B winner "until doomsday" (b.319–320); US books 97/20; 20 of 8,000 = half of sales (b.315); Zipf ~60,000 words (b.295); Da Vinci Code ≈60M vs Bible ≈1 billion copies (b.360–361); wealth ladder $50B→$100B→$200B→$500B ≠ 0 (b.361); terrorist base-rate 99%→0.001% ≈50,000× overestimate (b.68); lottery 1-in-1,000 ≈ 1-in-1,000,000 (b.103); rare-event impact 33× (b.105); disasters ~13M deaths/yr (b.106); species ≈99.5% extinct (b.144–145); 9/11 ~2,500 direct/~1,000 indirect (b.149); Nero: ~20 years trading, 4 good years, ignores records <10 years (b.126–131); house destroyed in hours = 7,000× faster than built (b.59); book late ~15 months (b.211 fn).
- **Postscript numbers** — philosophers' 16% auto-invested income (b.386); 97% of professionals fail probability-tool questions (b.451); one observation = 90% of kurtosis in 10,000 points (b.474); tail-exponent error ×10 (b.474); Gaussian conditional expectations 0.8/2.37/10 SD vs Extremistan 5→8, 50→80, 100→250 (b.475–476); drug-sales forecasts up to 22× low (b.476); <1.25% of companies = half of market cap; <0.1% of drugs = 50% of pharma sales; <0.1% of risky events = ≥half of damage (b.470); framing 70% flight; 3.3%/yr = 30-year ruin (b.478–479); decade-2010 equities −23% vs promised ~75% (b.473); ~1M people worldwide doing economic forecasting (b.429 fn); German judges +50% sentence length after high dice (b.491); project life-expectancy exponent 3/2 (b.521); modern wars 20,000–50,000 deaths/yr (b.524); non-professor fragile style 1/3–1/2 in 1998 (b.454); Goldstein-Taleb thresholds 180 cm/125 kg/$5bn (b.478); double bubble: tail exponent ≥3 underlyings square to halve the exponent — Black-Scholes-Merton unsuitable (b.529–530); Sharpe ratio meaningless outside Mediocristan (b.530); GARCH fits in-sample, fails out-of-sample — 3-month historical volatility beats high-order GARCH (b.530).

## Gate/Journal/Risk mappings (rule → gate-engine / journal / risk-manager / onboarding)
**Stance: this book supplies guard/sizing/journal/education doctrine ONLY — NEVER entry signals. All mappings below are anti-overfit reinforcement, tail guards, and sizing caps.**

- **gate-engine (pre-trade filters / anti-overfit)**: (a) survivorship fallacy → a strategy validated only on surviving windows/funds is unvalidated — require full-cohort (graveyard-inclusive) evaluation; fire losers yearly before ranking "geniuses" (b.140–141, 150–153); (b) narrative fallacy → forbid causal back-stories in validation write-ups unless experiment-derived; log predictions ahead of outcomes (b.96–98, 111–112, 161); (c) ludic fallacy → refuse game/exam-style calibrated probabilities (Gaussian exam math, dice logic) as market evidence — after 99 anomalies question the premise, not the streak (b.166–167); (d) confirmation/round-trip → require falsification-style checks: negative instances and out-of-sample failures logged, not just confirming windows (b.74–78); (e) Goodman's grue → same data supports infinite stories; demand the story class be bounded a priori (b.254–255); (f) gate on metrics: reject entries whose sole risk evidence is σ/variance/Sharpe/least-squares/Markowitz/ANOVA/GARCH in fat-tailed domains (b.474, 497, 529–530); (g) positive-vs-negative Black Swan gate: deploy predictive machinery only where surprises pay you (b.278–279); (h) Fourth-Quadrant rule: any open-ended (M1) loss function in an Extremistan generator validated only on past data = BLOCK or force explicit tail-exposure cap (b.487–489).
- **journal**: (a) log forecasts WITH stated error bands; grade direction AND magnitude (b.217); (b) keep a Tetlock-style track record; re-score after outcomes — expect reputation to correlate negatively (b.203); (c) journal the "unexpected" cause of every miss as a tunneling audit (b.210–211); (d) note anchoring inputs (opening numbers, recent prints) that contaminated estimates (b.213–214, 490–491); (e) after a delay, extend expected remaining time — waiting-time asymmetry (b.214–215); (f) log generator class + M0/M1 + quadrant for every trade (b.485–486); (g) record framing used at decision time (survival% vs death%) (b.478–479); (h) diary as therapy: dated entries defuse hindsight revision of memory (b.93–94, 96–98); (i) separate regular-event skill from extreme-event depth non-forecasting in reviews (b.452–453, 476).
- **risk-manager (tail guards → house DD ladder / kill-switch / gap-news circuit breakers)**: (a) casino lesson: fatal losses come OFF-model (tiger, bomb, kidnapping) — justify house kill-switch and gap/news circuit breakers as exposure caps independent of any model probability (b.171–175); (b) treat 10-days-in-50-years profit concentration as the base case; stress tests must remove the top-10 daily moves (b.366–367); (c) masquerade problem: measured tail exponents biased HIGH — use the lower exponent for capital math (b.355); (d) monitor volatility DECLINE as a risk-increasing signal (b.437, 498); (e) barbell capital structure: maximum redundancy/cash + small aggressive slice; medium risk forbidden (b.276–277, 401, 417, 496); (f) eliminate speculative leverage — removes ~90% of economic Black Swan risk (b.436); (g) cap per-bet size (casino rule) and forbid whale exposure — direct support for sizing caps never full Kelly (b.319–320); (h) concentration (big counterparties, crowded trades) is THE vulnerability variable; the Universe limits unit size, not interactions (b.418); (i) diversify pollutant-analog: many small imperfectly-correlated exposures over one concentrated dose (b.420–421); (j) long loss runs ≠ safety — price one century-scale event (b.280 fn); (k) bleed-shape mandate: no single event may blow you up; if losing streaks would force apology-loops, sizes are too big (b.128–131); (l) ignore records <10 years; bonuses reward hidden-risk guessing — incentive asymmetry audit (b.129–130, 456 fn, 497); (m) past-anchored stress tests measure model-error LEVEL, not tail risk (b.477, 497).
- **onboarding (trainee culture)**: (a) teach the 5-deformation defect map (confirmation error, narrative fallacy, act-as-if-no-BS, silent evidence, tunneling) (b.66); (b) turkey drill: what does day 1,001 look like? (b.52–55); (c) Mediocristan/Extremistan classification drill on Table 1 before any sizing discussion (b.47–48); (d) Fat Tony vs Dr. John coin question to calibrate in-box vs out-box thinking (b.166–167); (e) calibration exercise: 98% ranges miss ~45% — humility first (b.187); (f) framing drills (flight 1/1,000; 30-year ruin vs 3.3%/yr) (b.478–479); (g) conditional-expectation drill (0.8/2.37/10 vs 5→8, 50→80, 100→250) to kill "normal outcome" intuition (b.475–476); (h) phony-expert detection via the Heisenberg test and the 16% fat-tail quiz (b.383, 477); (i) teach negative advice first: the "don't" checklist (ten principles, b.500–503) and omission-over-commission (b.441 fn, 491); (j) "you need to love losing" — error logging is tuition, reward it (b.276, 313); (k) trainee must define "risk" for a portfolio — PM definitions that exclude Black Swans fail (b.xxi); (l) epistemocratic script: "I don't know" is a career asset; refusing to predict kept clients honest (b.220, 258–260); (m) Table-4 dichotomy as house epistemology: skeptical empiricism over Platonism (b.379–380).

## Open questions
1. Ch.5 title OCRs as "KONFIRMASI INFORMASI!" — original "Corroboration shmorroboration"; confirm against a clean copy.
2. Ch.17 title garbled "PARA PEMBUAL, ATAU KURVA LONCENG YANG SALAH TEMPAT" — likely "Locke's Madmen, or Bell Curves in the Wrong Places"; and the same phrase serves Ch.18 "The Uncertainty of the Phony" — confirm mapping. — RESOLVED (S8 audit): digest TOC + pdf 403 chapter opener print "Bab Tujuh Belas / PARA PEMBUAL, ATAU KURVA LONCENG YANG SALAH TEMPAT" (= "Locke's Madmen, or the Bell Curve in the Wrong Place", b.365); Bab 18 = KETIDAKPASTIAN PARA PEMBUAL (b.381); mapping confirmed.
3. TABLE 2 (b.352/pdf390): exponent for "size of US companies" missing in OCR; verify Newman 2005 values for earthquake 2.8 / moon craters 2.141 / war 0.8 / city population 1.5; TABLE 3 header garbled ("Peran di 190 / 2096") — verify rows 1.1 (66/86) and 1.4 (27/63).
4. Which exponent does Taleb actually use for market P&L? Text says market movements "3 (or lower)" (b.352) and a fractal exponent 3 would render 1987 non-Black (b.363) — reconcile for gate calibration.
5. Crossover points for wealth/books/markets explicitly unknown even with ~20M data points (b.354) — bounds any tail extrapolation.
6. "rizk" footnote garbled (b.363) — likely Arabic rizq (provision/livelihood); verify.
7. Sornette's predictive models: which uses are legitimate in risk work vs forecasting? (b.362, 400).
8. Indonesian edition numbers "The Uncertainty of the Phony" as Bab 18 while the postscript renumbers its own chapters 1–9 — which English base edition (2007 + postscript?) feeds the translation; verify cross-reference mapping.
9. "KO" entry in the Mediocristan list (chunk 1, Table 1 context) unresolved OCR — check English "height, car accidents, mortality, 'KO'".
10. c3 skipped enumeration: chunk lists 32 page-slots (428–430, 436, 444, 569–595) but range arithmetic gives 31 (185 − 154 processed) — one page unresolved; harmless to accounting (both reconcile to 614 with the stated split).
11. "George Martin" of the 1998 hedge-fund-professors calculation (b.454) — identity unverified (not necessarily George R.R. Martin).
12. pdf 219 part-two title reconstructed from garble as "KITA CUMA TIDAK DAPAT MEMBUAT PREDIKSI" — CONFIRMED (S8 audit) via running heads that print it in full (pdf 224 = b.186, pdf 252 = b.214); still open: whether "Gray Swan" terminology changed in later editions (third quadrant).

## Errata/anomalies (OCR garble list, edition quirks)
- OCR garbles (flagged inline in chunks): pdf 62–63 two-column quant passage (partial reconstruction); pdf 74 tail of "adding zeros" paragraph; pdf 200 reseller-spam watermark ("JOIN RESELLER TERJEMAHAN BUKU MOKU…") — piracy artifact, not book content; pdf 219 part-title fragmentary; pdf 261 chapter-title garble; pdf 341/403 footnote fragments; pdf 390–391 Tables 2–3 numeric corruption; pdf 401 "rizk" gloss garble; pdf 403 Ch.17 title garbled ("PARA PEMBUAL") + glossary truncations (e.g., Mediocristan entry cut mid-sentence); pdf 410 final line truncated mid-sentence (picked up by c3).
- c3 numeric OCR artifacts: "2346" (1987 crash ~23%), "109o" (~10% earlier crashes), "felix gui nihil debet" (felix qui), "conwexity" (convexity), "16 persen" (16%), "9796" (97%), "2396" (23%), "6096/10046/5096" (60%/100%/50%), "0,196" (0.1%), "1,2596" (1.25%), Lucretius line garble ("guae vivit guisgue" for maxima quae vidit quisque).
- c4 noise on SKIPPED pages only: "Imational Exuberance" (Irrational Exuberance), "Fischhoft", "Critigue" — irrelevant since bibliography S–Z was skipped.
- Running-head anomaly: pdf 610 reads "572 DAFTAR ISI" although the content is acknowledgments end-matter — cited by pdf page there.
- Edition quirks: book = pdf − 38 (verified at pdf209→b.171, pdf220→b.182, pdf345→b.307, pdf403→b.365, pdf410→b.372); Prologue roman-numbered (pdf 21–38 = xix–xxxvi); front matter includes Indonesian copyright-crime statute boilerplate (penalties Rp100,000,000–Rp4,000,000,000; jail 1/3/4/10 years, pdf 4) and dedication to Benoit Mandelbrot ("orang Yunani di antara orang-orang Romawi", pdf 7); ISBN 978-602-06-4400-4 / 978-602-06-4401-1 (PDF); back cover confirms 2nd edition (cites the 2008 crash as anticipated; Kahneman/Chris Anderson/FT blurbs; price Rp148.000 P. Jawa); the 9-chapter Postscript essay IS present (captured by c3) while NO back-of-book glossary/index exists in range (chunk-4 span ends at back cover); mid-book DAFTAR ISTILAH glossary sits at b.401–405 partially truncated by OCR; source scan is a pirated reprint (watermark pdf 200) — treat ISBN/page fidelity accordingly.

## Distilled notes location
- `_chunks/taleb_blackswan/chunk_1.md` — pdf 1–208 (front matter + Prologue + Part One through Ch.9 start); 212 notes.
- `_chunks/taleb_blackswan/chunk_2.md` — pdf 209–410 (book 171–372: prediction/expert chapters, Extremistan/Gauss critique, Mandelbrot, Nobel critique); 283 notes.
- `_chunks/taleb_blackswan/chunk_3.md` — pdf 411–595 (book 373–557: Ch.17 tail "Locke's Madmen" b.373–380 + Ch.18/19, Epilogue, DAFTAR ISTILAH, 9-chapter Postscript essay, Backstage notes); 223 notes.
- `_chunks/taleb_blackswan/chunk_4.md` — pdf 596–614 (bibliography S–Z skipped; Acknowledgments, About the author, back cover); 9 notes.
- No JSON sidecars for this book (md-only chunks).

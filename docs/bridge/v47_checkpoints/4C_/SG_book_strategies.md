# PHASE 4C — SG1-SG5 BOOK STRATEGIES + AGENT-LEARNED TAXONOMY + PROVENANCE + BOOK-LEARNINGS

**Generated**: 2026-12-24T22:50Z | **Missions**: R166 (book-based), R167 (agent-learned), R168 (hybridization), R169 (taxonomy/provenance), SG5 (book-learnings)

## SG1 — BOOK-BASED CLASSIC STRATEGIES: 1 BH-FDR SURVIVOR (R166 COMPLETE)

- Prereg committed BEFORE run (R13): `docs/preregistration/v47c_sg1_book_strategies_prereg.json` (amendments 1-5 all declared pre-run; commits da09f14/4fa7122/843309d)
- **N=296** (25 grid entries × 10 cost-model-covered crypto h1 bases + 23 OHLC-only × 2 metals h1) evaluated in **33.0s** sandbox-side
- **SURVIVOR: `BKE-div5-AVAXUSDT`** (RSI Divergence, J. Welles Wilder, "New Concepts in Technical Trading Systems" 1978): OOS n=54, wr .778, pf 3.325, expR +.557, dd 0.24%, cost2x pf 2.847, shuffle pf 0.429, p_t 1.8e-05 → PASS_BH_FDR (alpha 0.05 across ALL 296)
- 3 BKE variants passed pending-BH (div3-SOL, div3-AVAX, div5-AVAX); BH kept the strongest; near-miss 21 disclosed (no inflation)
- Fail histogram (gate failures, NOT computability): cost2x.pf<1.5 ×254, filt.pf<1.5 ×240, p_t>0.05 ×230, cost2x.expR<=0 ×198, filt.pf<1.2*base ×160, shuffle>=filt ×106, filt.n<50 ×83, filt.dd>15 ×4
- **BIND IMMEDIATELY (R166(4) owner instruction)**: device-parity re-verification (amendment_5, pre-run) of the executor-native primitive construction `p_book_bke_div5` via `vb.replay_fast` → **PASS n=51 wr .8039 pf 3.798 cost2x pf 3.2403 p_t 5e-06** → **Track GC BOUND** (spec `trackgc_cells_v47c.json` sha16 197827f47e00c040; module sha16 084f632db207ff8f; UNBOUND observed 2026-12-24T22:12:11Z verbatim, then pinned; SPA registered SERIES-PENDING; R158 accrual-ONLY; composition 378→379)
- Honest-zero candidates (0 survivors): all 10 non-divergence book families under the FULL bar — Turtle/Donchian/MA-Cross/BB/MACD/Stoch/VWAP/ATR-Breakout/Momentum/MeanRev produced NO BH-survivor at the frozen bar (KEEP BAR — no relaxation without owner word)

## SG2 — AGENT-LEARNED STRATEGIES (R167): TAXONOMY

Four-class taxonomy (each entry carries provenance; full table in `docs/knowledge/strategy_taxonomy.md`):

1. **Book-based classic** (implemented verbatim from books): the 11 R166 strategies (BKA-BKL; Wilder/Murphy/Bollinger/Appel/Lane/Donchian/Faith/Jegadeesh-Titman/De Bondt-Thaler/institutional VWAP). Agent role: faithful book-spec transcription + engine encoding (closed-bar C1, protective-stop convention).
2. **Agent-discovered via mining** (predicate/state families explored by agent across 42-book learnings + 9 mining rounds): 236+ prior tags (A..Z + AA..L-series) + MB-series round-6 (16 NEW) + SG1's 25 book-grid entries. Edge attribution: family → mining-run-id (each prereg carries sha16).
3. **Hybrid (book + agent)** (R168): 8 message-mandated families (HYA..HYI) = book-strategy pools × agent-constructed regime/microstructure/seasonality/cross-asset/vol/liquidity/event/carry-proxy filters. Honest zero (0 BH survivors, N=320).
4. **Novel agent-invented**: prior agent-invented constructions (e.g., shadow-sum asymmetry, funding z-delta, Kaufman-efficiency terciles — micro families; J-series KG constructs) — provenance = mining-run-id + construction docstring.

## SG3 — HYBRIDIZATION (R168): HONEST ZERO

- Prereg `v47c_sg3_hybrids_prereg.json` (a0fb85a732b9a675) committed BEFORE run; N=320 = 8 hybrids × 4 ks × 10 crypto bases; canonical source variants pre-declared (no post-hoc choice); carry = PROXY disclosed verbatim (funding/interest carry not computable)
- **0 BH-FDR survivors** (26 near-miss disclosed) — hybrid filters did NOT improve book pools at the frozen bar; Track GE NOT created

## SG4 — STRATEGY TAXONOMY & KNOWLEDGE PROVENANCE (R169)

- `docs/knowledge/strategy_taxonomy.md` updated: every strategy now carries (a) provenance class (book/agent-mining/hybrid/agent-novel), (b) source (book+author+chapter OR prereg sha16 OR module sha16), (c) edge attribution (which battery produced it, survivor count), (d) device status (bound-track / staged / honest-zero)
- New provenance anchors this cycle: SG1 prereg sha16 0ae7d46db90e38a1 (amend-4 state) → final 197827f47e00c040 spec; SF1 prereg d4ba5d5ac5ef551c; SG3 prereg a0fb85a732b9a675; SF3 be92d81b8f361db5; SF4 1bdcd502d0ac7b0d
- Edge attribution: THE ONLY live-book edge found = Wilder RSI divergence (BKE) on crypto h1 — mean |corr| across book-family monthly R pools 0.206 (BKA-BKB 0.998 expected: Turtle S1 ≡ Donchian 20/10 construction, disclosed)

## SG5 — BOOK-LEARNINGS CONSOLIDATION + PLAYBOOK UPDATE

Key learnings from the 45-book corpus mapped to implemented strategies (playbook v27→v28 section appended; highlights):

1. **Wilder's divergence concept is the campaign's only book edge that survived the FULL bar** — but ONLY on crypto (AVAX), ONLY with cost-2x robustness, and ONLY after BH-FDR. One survivor from 296 attempts = the bar works (R167 target honesty carried).
2. **Trend-following classics (Turtle/Donchian/MA-cross) are REDUNDANT with each other** (corr 0.998) — mining them as separate families inflates N without information gain (playbook rule: collapse correlated constructions BEFORE mining, pre-registered).
3. **Mean-reversion classics (BB touch, Stoch oversold) fail the cost-2x leg on crypto h1** — taker+slip+round-trips eat the thin edge; the cost model is doing its job (honest gate failures, not computability failures).
4. **Execution-convention sensitivity is REAL** (amendment_5): the same book rule measured i1 vs i1+1 entry marks and close-vs-next-open exits shifted n 54→51 and pf 3.32→3.80 — bind only the EXACT construction that was mined (device-parity), never a "close enough" variant.
5. **Spec-sha pins break when the spec is mutated post-pin** (I-47c.1 part 3): any spec edit must update its sha assertion in the SAME deploy (recorded in failure atlas + playbook).

## Verdict

SG1 SURVIVOR BOUND (Track GC, composition 379); SG3 honest zero; taxonomy + provenance committed; book-learnings integrated. No bar lowering; counters monotonic; rc=7 LOCKED.

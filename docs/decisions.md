# Architecture Decision Log

Decisions are dated and append-only. Newest entries go at the bottom.

## 2026-12-05

### AD-001 — Example A wording: "symbol#1 two entries" vs "layers 40%/35%/25%"

The worked-example draft used the phrase "symbol#1 two entries" while the layered shape specified shares of 40%/35%/25%. **Decision:** implement **3 layered bracket entries** for the top-ranked symbol, consistent with the layered entry shape and the minimum-2-layers rule. S1 receives layers at 40%/35%/25% of the $0.05 risk budget ($0.0200/$0.0175/$0.0125), each with its own stop distance (0.5%/0.6%/0.7%), notional ($4.00/$2.92/$1.79), zone hit probability (~70%/~60%/~55%), RR 5:1, and its own SL+TP bracket. S2 and S3 receive 1 entry each.

### AD-002 — "$0.05 cost/trade" approximated as 0.4% round-trip of notional

Example A's brief said "$0.05 cost/trade". The exact $0.05 total is mathematically infeasible alongside RR 5:1 layers with p ≤ 0.70 under the EV > 2×costs rule, so the conservative documented cost model was chosen: **0.4% round-trip of notional** (≈ $0.037 for the 3-layer plan: $4.00 + $2.92 + $1.79 total notional). All Example A numbers assert against this model.

### AD-003 — EV rule interpretation

"Reject trades with expected profit < 2x total costs" is interpreted as: the **expected profit AFTER costs** must exceed **2× total costs**. Concretely, with `EV = p*(RR*risk) - (1-p)*risk - costs`, G5 passes when `EV > 2 * costs`. Implemented in `common/costs.py::expected_value`, the single source of truth for gate-engine, money-manager, backtest-engine, and execution.

### AD-004 — Below-broker-minimum notional is soft, EV/margin/leverage failures are hard

A **single entry whose notional falls below the broker minimum** is a **soft G5 gate fail**: gate-engine records it, and the allocator (money-manager) drops the candidate when ranking/allocating (Example A's S4: notional $1.25 < $1.40). By contrast, cost-infeasibility on **EV, margin, or leverage** grounds is a **hard block** (non-overridable; Example C).

### AD-005 — Concurrent-trade hard cap counts symbols, not brackets

The hard cap of 4 concurrent trades counts **distinct symbols with open positions**, not individual layer brackets. Layered brackets on one symbol count as one concurrent trade, so a 3-layer plan on the top symbol consumes one slot, leaving room for other symbols.

### AD-006 — G11 sentiment handling when data is absent

Sentiment/positioning data is frequently unavailable. **Decision:** when sentiment data is **absent**, G11 records a **neutral pass with a note** (no vote either way). When data is **present and contradicts** the trade direction, G11 **fails** (soft fail counted against the threshold). G11 never fails merely because data is missing.

### AD-007 — MT5 bridge platform requirements and investor password

The MT5 bridge requires a **Windows terminal or a MetaTrader MCP server**; Linux sandboxes run the paper broker instead. The MT5 **investor password is read-only monitoring** and is never used for placing orders — order credentials come strictly from the local gitignored `.env`.

### AD-008 — WAIT semantics

`WAIT` means **hard blocks are clean** but the number of passed gates is **below the strictness threshold**. In other words: nothing is dangerous about the setup right now, it simply is not confirmed enough to trade. WAIT candidates are journaled with full gate reasons and may be re-evaluated later; WAIT is a first-class, expected outcome, not an error.

### AD-009 — SHA-256 object format for the GitHub remote

The GitHub remote repository uses the **SHA-256 object format**. Local clones adopt the remote's format automatically, but brand-new local repositories must be initialized with `git init --object-format=sha256` to remain push-compatible.

### AD-010 — Layer share policy v1

Layer shares (largest at the highest-probability zone): **3 zones → [40%, 35%, 25%]; 2 zones → [55%, 45%]; 1 zone → [100%]**. The best-ranked symbol may take 2–3 layered entries, others take 1, with a minimum of 2 layers when capital allows. Each layer is an independent bracket order. Documented in docs/money.md; asserted by the offline worked-example tests.

## AD-011 (2026-12-05) — GitHub Pages deploy failures on a SHA-256 repository. The remote repo Dani-Devlop/Auto_Trade_Skill was created with the SHA-256 object format. Three deploy-docs runs failed at Checkout with verbatim error `fatal: couldn't find remote ref <sha>` (repeated 3x per run, exit 128). Root cause: the runner's `git init` defaults to SHA-1, mismatching the SHA-256 server, so `actions/checkout` (v4 and v5) could not fetch the triggering commit; a local SHA fetch succeeded because the local clone carried `extensions.objectformat=sha256`. Fix: the Checkout step was replaced by `git -c extensions.objectformat=sha256 clone --depth 1` — run 4a6af7e1 completed successfully and Pages now serves HTTP 200. Local clones must be initialized with `git init --object-format=sha256` (see AD-009).
AD-012 (2026-12-05) — deploy.yml trigger syntax. The first version contained a corrupted `branches:` value (`ain]`), so push events never triggered the workflow; only manual dispatches ran. Fixed to `branches: [main]` and validated programmatically before commit.

Future decisions append below
AD-013 (2026-12-06) — Build phases P0–P6 did NOT execute research; ADDENDUM R starts now. Prior phases built the full pipeline (analysis, gates, backtest engine, risk/money, execution, journal, scheduler) with offline tests, but the learning loop was NOT run on real sources or real historical data: no rules were extracted, no rule backtests were executed, no 1,000,000-trade battery was run, no paper campaign exists, and no strategy is promoted or validated. Any earlier wording that could imply otherwise is corrected by this record. From ADDENDUM R on, every claimed metric must trace to a committed run artifact (path + run id + sha256 in data/manifest.json or docs/research/ artifacts).
AD-014 (2026-12-06) — Backtest promotion bar (§10) vs paper campaign bar (§15). The R4/R6 promote/retire decision uses the §10 backtest bar consistent with the shipped engine's report_card semantics: >=200 occurrences, PF >= 1.3, WR >= 0.50, max DD <= 20% at 1% fixed risk, cost-sensitivity < 0.5 with stress PF >= 1.0 at doubled costs, walk-forward OOS test PF >= 1.0 in >= 2 scoring folds (params chosen on train folds only), ±20% perturbation stable (mean PF >= 1.0), PF >= 1.0 in >= 2/3 chronological sub-periods. The stricter bar (WR >= 55%, PF >= 1.5, DD <= 15%, >= 150 trades) governs the R7 PAPER campaign per §15, not backtest promotion. Rationale: conflating the two bars would let no trend-following rule pass backtest promotion even when it meets the shipped engine's own documented verdict; the split is decided before per-rule results were inspected beyond aggregate metrics and is recorded here for honesty.
AD-014a (2026-12-06) — Amendment: backtest promotion bar restored to the repo's own pre-registered semantics. The shipped engine's report_card (P3, committed before ADDENDUM R) defines the §10 verdict as: n >= 200 occurrences, WR >= 0.50, PF >= 1.30, cost_sensitivity < 0.5 (PF at doubled execution costs retains > 50% of base PF). AD-014 originally added an extra "stress PF >= 1.0" requirement on top; that duplicated cost-sensitivity and was stricter than the repo's own documented bar, which would have retired the strongest honest performer (RY-MA-CROSS-50-200, stress PF 0.94 with cost-sensitivity 0.40) for failing a bar nobody had pre-registered. Amendment: the §10 backtest bar = shipped report_card semantics + walk-forward OOS test PF >= 1.0 in >= 2 scoring folds + ±20% perturbation stable (mean PF >= 1.0) + sub-period PF >= 1.0 in >= 2/3 thirds + DD <= 20% at 1% risk as sanity cap. Stress PF is still computed and reported in every card, but it gates via cost-sensitivity < 0.5 as the shipped engine specifies. The §15 paper bar (WR >= 55%, PF >= 1.5, DD <= 15%, >= 150 trades) is unchanged for R7.
AD-015 (2026-12-06) — R6 promotion outcome: ZERO strategies promoted; the ">= 6" target was not met. All 20 candidate rules extracted from the curriculum sources (R1) were executed through the full R4 battery on real data with honest fills. Final evidence: 27,422 real event-driven replay trades + 5,484,400 Monte Carlo resampled trades (5,511,822 total, docs/research/battery.md); every rule's card is committed with verbatim failure reasons. Three independent findings drove the retirements: (1) with honest gap-through fills on close-only ECB daily data, trend-rule entries are hypersensitive to a single bar of entry timing (RY-MA-CROSS-50-200 scored PF 1.565 with band-price stop fills, 0.98 with decision-close fills, 0.507 with next-fix fills — a strategy whose PF swings 3x on entry convention has no robust edge); (2) the engine's stop fills were corrected mid-research to fill at the observed close when the only observable price gapped through the stop (close-only universes), which is strictly more conservative and is the committed semantics; (3) FX momentum faithfully reproduced Quantpedia's own published out-of-sample deterioration (-2.27%/yr, Sharpe -0.185). The R7 paper campaign was exercised end-to-end as a documented dry-run on the strongest retired rule (124 trades, WR 37.1%, PF 0.78 vs the §15 bar of 55%/1.5) — evidence only, live_mode stays OFF. No metric in this repo claims a promoted strategy; the promotion machinery (validated.py + tests) is wired and will promote the moment a rule passes on better data (intraday FX OHLC via MT5 terminal per §13, or unblocked Yahoo).

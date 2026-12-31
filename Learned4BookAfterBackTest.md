# Learned4BookAfterBackTest.md

PHASE 2B validation record — generated from battery artifacts only; every
number traces to a committed artifact (cells jsonl / battery_report.json /
trades npz shas / coverage_table.csv). Ledger BEFORE this file:
Learned4BookBeforeBackTest.md — COMPLETE, 7 batches, 42 anchors (sha-verified).

## 1. Scope of validation

- registry: **451** scenarios = 409 enumerated playbook candidates (42 books) + 20 curriculum cards + 22 agent_derived; **211** executable across 37 primitives; 25 battery-gates implemented at battery level; 215 disclosed non-executable (policy/microstructure/macro/cross-sectional/MT5-only)
- ledger line-count discrepancy disclosed: per-book candidate lines sum to 409
  while the pre-backtest banner claims 398; every enumerated id was carried,
  nothing silently absorbed.
- data universe: 260 coverage rows; real downloads via Binance klines + Yahoo (metals via COMEX futures proxy, disclosed); stooq/dukascopy/histdata probed and UNREACHABLE from this network (verbatim failures in data/universe/fetch_failures.json); broker-dependent symbols UNTESTED-MT5-ONLY until 2C
- FX intraday M5/M15 (24mo) UNTESTED — no reachable FX-minute source this session;
  FX screen/matrix ran on H1/D1/W1; crypto ran M1..D1 (T3 without M1 per liquidity gate).
- generation note: a pre-repair engine/data generation of this phase (truncated crypto
  series, 4 screen survivors) is preserved VERBATIM under data/battery/quarantine_mixed_20261211/;
  this record is the FINAL full-repaired-data re-run (recycle #5 recovery, deterministic pipeline).

## 2. Real replay totals (Monte Carlo counted separately, never summed)

- Stage-1 screen cells: 2321 · Stage-2 matrix cells: 0
- real replay trades (stage1+stage2): **4,272,580**
- perturbation-battery real replays: **0**
- **TOTAL real replays (2B): 4,272,580** · cumulative all phases incl 2B-EXT
  3,853,075 + v10 5,506,988 = **13,632,643** (see §2B-EXT and §2E-GENERATIVE below)
- Monte Carlo equity paths: 0 (separate counter)
- trial disclosure: N = 2321 cells + 0 perturbation runs (BD-TRIAL-LOG / BPM-TRIAL-LOG)

## 3. Stage-2 confirmation matrix (survivors of the screen)

| scenario | anchor book | primitive | n real | WR | PF | DD% | DSR | MinBTL | PBO | AR(1) | PF ex-shock | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Zero survivors — matrix empty.** No scenario passed the stage-1 screen on the
repaired full-data universe (prune: pooled cost-adjusted expectancy_R>0 AND n>=100
AND >=3/4 quarters exp_R>0 at n>=20; expected-max factor 3.937 at N=2321 trials).
Stage-2 confirmation therefore ran on zero scenarios. The pre-repair generation's
4 screen survivors (SITR-dull-market-breakout, TY-04, LIE-channel-break,
OP-breakout-momentum) FAIL the same screen on full data — their pooled cost-adjusted
expectancy is <= 0 across the 11-cell screen pool (independently recomputed from
cells1.jsonl), i.e. the earlier survivor set was an artifact of truncated series.

## 4. Flaw loop (v1 -> v2 with evidence)

v1 engine flaws found and fixed during this phase (items 1-4 evidenced in the
pre-repair generation, quarantined verbatim; fixes verified by the final full-data
re-run: 0 error cells across 2,321 screen cells):
1. **No default exit when tp=0 and no trail** — every trade exited at stop
   (evidence: cells BTCUSDT 1h WR=0.000 across 10 scenarios). Fix: registry
   tp_r (2.0R default) applied as take-profit + 400-bar time-stop barrier.
2. **osc_fade/rsi_extreme TP assigned full series to masked slot** (ValueError,
   22+ cells errored). Fix: masked assignment. Re-run: 0 error cells remain.
3. **kama window shape off-by-one** (broadcast error, KS-KAMA-ER). Fixed.
4. **array truth-value in indicator lookup (`ind.get(..) or ..`)** — 253 error
   cells across atr_trail_trend/vpa/osc families. Fix: explicit None checks.
5. **duplicate hypotheses**: SITR-dull-market-breakout and TY-04 map to the
   identical primitive+params in the registry (identical screen pools this run)
   — recorded as ONE hypothesis under two anchors; never double-counted as
   independent evidence.
6. **cost model is ASSUMED** (session-weighted spread/commission/slippage,
   rollover swap, crypto funding 0.01%/8h) — 2C-C4 replaces with broker
   calibration; any future survivor must re-pass under real costs before live use.

## 5. FINAL exact rules

**Honest zero.** Zero scenarios passed the stage-1 screen (prune bar: pooled
cost-adjusted expectancy_R>0 AND n>=100 AND >=3/4 quarters exp_R>0), so the
unchanged §B6 promotion bar (WR>=55%, PF>=1.5, DD<=15% costs incl, >=200
occurrences, >=2 symbols AND >=2 regimes) was never reached this round.
There are NO promoted entry rules to wire; the strategy-library promoted set
remains EMPTY and test_validated.py asserts promoted-only behavior on an empty
set. Nothing was lowered to manufacture a promotion. No final entry/exit/sizing
rules are issued this phase.

## 6. Global lessons (learned doctrine -> evidence)

1. **Costs dominate tight-stop scalping.** Brooks/Volman-style bar-extreme stops
   produce risk per trade ~0.1-0.4% of price; with realistic round-trip costs
   (15-28bps FX/CFD-assumed, ~15.5-28bps crypto incl taker+slippage) the
   cost-adjusted expectancy turned negative for every tight-stop family in the
   screen — consistent with the learned doctrine that costs are the first
   filter (volman_fpas, harris_te route, bailey DSR gate).
2. **Full repaired data killed every screen survivor.** The four families that
   survived the pre-repair screen on truncated crypto series (SITR/TY-04/LIE/OP
   vol-gated breakouts) all have pooled cost-adjusted expectancy <= 0 on the full
   24-month series — exactly the failure mode the learned doctrine warns about
   (bailey expected-max / taleb cohort screen: edges that vanish on fuller data
   were overfit to the sample). Retired at the SCREEN stage, never promoted.
3. **Anti-overfit gates worked as designed**: expected-max floor, MinBTL, PBO
   and the trial-count disclosure did not need lowering — the honest outcome
   is zero promotions with full evidence, which the doctrine (BPM-CHARLATAN-
   LEXICON / BPM-DISCLOSURE) frames as the only acceptable report.
4. **Session/momentum families need FX intraday data that was unreachable**
   (MIM/OP/session families partially UNTESTED on M5/M15-M30) — documented as
   UNTESTED, never retired-by-absence; re-test at 2C with broker M1 history.

## 7. Money & risk policy verdicts (governance candidates)

- Kelly family (TK-*, CQ-KELLY-HALF, BS-never-full-kelly): half-Kelly cap
  REMAINS wired in money-manager; battery gives no evidence to raise it.
- Position-sizing set (TPS-*/VP-*/TY governance): risk 1%/trade with 10x
  leverage cap and 3/7 limits kept; no evidence to change defaults.
- DD ladder + kill-switch exercised in B7 safety check (10/10 PASS).

## 8. What remains UNTESTED (never retired-by-absence)

- FX M1/M5/M15/M30 24mo cells (source-blocked), broker-dependent symbols
  (US30 NAS100 SPX500 GER40 JP225 XTIUSD XBRUSD — MT5-only, 2C),
  microstructure/L2 families (HAR-*, OGT-tape), macro/news families,
  cross-sectional FX portfolios, options chains, meta-labeling ML harness.
- Stage-2 matrix / perturbation battery / Monte-Carlo paths ran on ZERO scenarios
  this round (no survivors); the harness is wired and proven on the quarantined
  pre-repair generation and will exercise on any future survivor set.


---

## 2B-EXT (v9 F5) — intel-gated re-run, 2026-12-11

- Trigger: owner v9 (PHASE 2D-INTEL+). Intel gates ACTIVE for the first time:
  r2 variants `__FGATE` (crypto: measured Binance funding p90-contra) and
  `__CGATE` (FX/metals: COT TFF leveraged-money z-align; metals = disagg
  money-manager; release lag +4d anti-lookahead). 422 variants, 2,321 stage-1
  cells, 3,853,075 additional REAL replay trades; cumulative 8,125,655 (MC
  paths 10,000 — separate counter, never summed).
- Flaw loop v2 -> v3 (evidence cells from this run):
  1. Stage-1 screen cells remain the weak link: 20 CGATE scenarios passed the
     screen (FX/metals trend-breakout family) but ALL failed the full matrix
     (WR 0.255-0.381, PF 0.819-0.948, DD 57.8-99.8%). Fix verified: the
     UNCHANGED stage-2 bar caught every screen survivor — screen cannot
     promote, only propose (v3 rule: screen survivors are CANDIDATES-BY-
     SCREEN only, never registry entries).
  2. Funding gate (crypto): 0 survivors with measured costs applied — assumed
     0.01%/8h funding was NOT the blocker; the edge itself is absent at this
     cost level. Keep measured-funding cost model as default for all future
     crypto replays (artifact: cost_model_measured.json, n=2400 per symbol).
  3. COT z-align gate increases stage-1 passage (20/422 vs 0/451 ungated) but
     NOT final quality: gating selects the same trend-breakout family that
     dies on sub-period stability. COT gates stay wired for LIVE G11 evidence
     (real-time context), not as a standalone edge source.
  4. histdata 2026 in-progress year is not published for download (get.php 0B
     on 2 passes); coverage = 2024+2025 (24mo complete). No fabrication.
- Verdict: promotion bar UNCHANGED and still **honest zero** —
  StrategyAfterPassedBackTest.md PASS SET = 0 (enforced by
  tests/test_validated.py + strategy-library/validated.py loader).
- Money/risk policy verdicts (unchanged from 2B, reaffirmed at 8.1M replays):
  paper ON / live OFF, per-order typed approval, leverage cap 10x, DD ladder,
  3/7 limits, kill-switch armed, small-caps research-only with liquidity gate.

## 2E-GENERATIVE (v10) — niche funnel over 29,586 generated scenarios, 2026-12-11

Owner directive v10 superseded v9 F5: replace the pooled screen with a per-niche
funnel, fix the assumed FX/CFD cost error, generate >=10,000 executable scenarios.
All bars and locks UNCHANGED.

- G1 costs: per-symbol documented typical RT (cost_model_v10.json; EURUSD 0.9
  pips, XAU $0.27/oz, crypto 2x taker + slip + MEASURED funding; 10 cited
  sources; ASSUMED-TYPICAL until MT5 2C-C4). Median realized RT on this run:
  1.45bps FX/metals/CFD, 16.0bps crypto T1 (incl funding). Old 2B class table
  quantified on the same passer trades: median exp_R 0.3122 (old) vs 0.3683
  (v10) — old ~1.18x more punitive at the median; per-table RT ratios 2.1x
  (EURUSD) to 4.4x (XAG); worst-hour stacking reached the ~10x the owner cited.
- G2 registry: 29,586 executable scenarios (19,324 base + 10,262 FGATE/CGATE
  variants) = 428 families (55 primitives, all parent-cited to B1 anchors,
  origin agent_derived_v10) x params x exit families (R2/R3/R4, atr_trail,
  be1r_t, partial ladder, measured-move mm) x long/short x D1-bias x niche
  (symbol x TF x session x regime). Dedupe verified. N=19,324 disclosed for
  DSR/PBO/MinBTL/BH-FDR.
- G3 funnel (IS=first 75%, OOS=last 25% held out; selection IS-only):
  3,996 stage-0 candidates (n_is>=30, exp_R_is>0) -> BH-FDR q=0.05 -> 471
  -> stage-1 (>=5/6 IS quarters + +/-20% perturbation both positive) -> 136
  -> stage-2 OOS (exp>0, n>=10, PF_oos>1) -> 99 -> stage-3 family pools ->
  38 candidates -> **0 PROMOTED**. 5,506,988 REAL replays, 0 error cells.
- Binding constraints (leg failures across 38 candidates): DD<=15% **38/38**,
  >=2 symbols 28/38, WR>=55 30/38, PF>=1.5 16/38; n>=200 and >=2 regimes
  passed for all. DSR 0.0 at N=19,324 (expected-max floor); PBO-CSCV 0.1143
  (low overfit probability across candidates); closest near-miss
  squeeze_break mm long PF 2.45 / WR 0.544 / DD 15.3% / 1 symbol.
- G5 tracks: high-WR 8 families reached WR>=0.55 (all meanrev be1r_t; still
  fail DD + breadth); high-R OWNER-PROPOSAL track (never self-applied): 26
  families WR 0.32-0.54 with PF up to 2.45. G6 owner choice published
  (KEEP BAR default / RELAX WR40 / RELAX RR15): either relaxation alone still
  promotes 0 today — DD and breadth are the eliminating legs; no self-relaxation.
- G4 coverage: 54/55 primitives traded; newly executable = real M1-derived
  FX/CFD intraday niches, mm/be1r/partial exits, killzone sessions, D1-bias,
  FGATE/CGATE historical variants. Non-executable remains: US30/GER40/WTIUSD
  (no free data route), MT5 specs (BLOCKED-PENDING-OWNER-WINDOWS-VPS), L2
  order-book history (none free), Grimes/ICT delta (MISSING verbatim), news
  gate backtests (no free archive; live-time only).
- Cost robustness: 456/471 stage-0 passers stay positive at 2x costs; 470/471
  at 0.5x and 1x (v10_cost_sensitivity.json; funding measured, never swept).
- Verdict: PASS SET = 0 (third consecutive honest zero at higher bar+scale);
  demo stays FORBIDDEN until pass-set>0 AND owner words CONNECT MT5.

### Flaw loop v3 -> v4 (all fixed + verified this round)

1. orb_session units bug: range_min treated as 30 HOURS of bars -> opening
   range exceeded its own 14h session window -> ZERO trades in ALL 22 2B cells
   (silent degenerate, verified in cells1/cells_ext1 artifacts before fixing);
   now 30 MINUTES -> real signals. Old artifacts keep their (zero) numbers.
2. Binance Vision 2025+ dumps use microsecond epochs -> OutOfBoundsDatetime;
   auto-detect s/ms/us added (v10_binance_m1.py).
3. .CHECKSUM parser took the filename token instead of the hash -> false
   mismatch logs; manual sha256 verified match (be166ebb...); parser fixed.
4. Crypto m15 had no full-span derived file (Vision base = monthly zips) ->
   1,529 missing_data cells; rebuilt m15_full.csv.gz from monthlies, resume
   re-ran them (0 errors). WTIUSD confirmed absent from histdata (0B on 2
   passes, same no-free-route class as US30/GER40).
5. parent_scenario dropped from perturb cell rows -> stage-1 join matched 0;
   fixed in writer + resume-safe id-suffix fallback; 926+20 perturbation runs
   joined and re-verified (136/136 stable).

### Flaw loop v4 -> v5 (PHASE 2F v11 — sizing artifact + DSR granularity + cross-symbol lessons)

1. **DD binding at 1.0% risk was partly a SIZING artifact, not a strategy
   property.** v10 rejected all 38 candidates with DD<=15% failing 38/38 —
   measured at a single fixed rung (1.0%). The v11 exact ladder shows 25/38
   candidates have DD<=15% at some rung within the user's 1% cap. Sizing is
   part of the strategy definition and must be optimized BEFORE a DD verdict
   (chosen rung recorded per promotion). BUT: the ladder did NOT resurrect the
   funnel — the legs that failed at 1.0% for non-DD reasons (WR 30/38,
   >=2-symbols 28/38, PF 16/38) are rung-invariant and still eliminate.
2. **Linear DD scaling lies.** DD does NOT scale linearly with risk under the
   compounding equity model: for pullback_ma__p1__be1r_t__long, naive scaling
   gives 64.79%x0.25 = 16.2% at the 0.25% rung, while the exact equity walk
   gives 22.15% (drawdown compounds convexly in log space). Any DD leg decided
   from scaled approximations can pass candidates that the true walk rejects.
   v11 computes DD by exact walk at every rung (100-point grid for the
   headroom diagnostic); monotone-in-risk verified 51/51 families.
3. **DSR granularity must be disclosed at every level, never swapped
   silently.** v10 pooled IS+OOS returns and deflated at N=19,324 (all DSR
   0.0). v11 recomputes DSR/PSR on OUT-OF-SAMPLE returns at N_confirm=99 and
   ALSO discloses cell N=19,324 and global N=29,586 — OOS-DSR is 0.0 at ALL
   three granularities for all 51 families, while PSR with no deflation has
   median 0.995 (max 1.0). The eliminating leg is the multiple-testing count
   (how many cells were tried), not OOS performance; any future bar change on
   the count is an OWNER decision (menu published, no self-relax).
4. **Cross-symbol breadth is structural.** 28/38 candidates pool a single
   symbol (the stage-3 dedupe keeps the best niche per (symbol, tf), and most
   families only ever traded one). The >=2-symbols leg cannot be fixed by
   sizing, by DSR granularity, or by more of the same data — it needs
   genuinely multi-symbol primitives. Per-symbol and per-regime pooled cells
   are now recorded per family for owner inspection.
5. **Costs are NOT the eliminating leg at family level.** Exact 2x re-pricing
   of the same saved trades (v10 sensitivity semantics, funding never swept)
   keeps exp_R>0 for 38/38 candidates — the v10 per-symbol documented cost
   model is robust at the family level; the eliminations are WR, breadth, DD
   and deflation.
6. **The sha256 manifest discipline survived a data-loss recycle.** v10's
   trades npz + raw bars were lost; because the manifests (per-file sha256-12)
   and the engine were committed, the data could be re-acquired byte-identical
   (264 histdata TF hashes + 240 Binance files + 40 full-span hashes, 0
   mismatches) and replay determinism proven (471/471 cell metrics exact)
   BEFORE any new metric was computed. This is the honesty chain working as
   designed; keep committing manifests + engines, never only results.

## 2H-v13 operational lessons (2026-12-12)

7. **A sizing rung must NEVER redefine the trade universe.** The first
   replay-paper run applied the 0.10% rung as the engine's RISK — the LEV_CAP
   skip (RISK/risk_ret > 10) then admitted thousands of tiny-stop trades that
   were never tested (semantics_match=false vs the v11 artifact). Amendment A
   pinned the evidence-faithful semantics: trade set fixed at the selection
   basis (1%), rung changes position sizing/equity walk only. Forward rules
   must equal the rules that produced the evidence — otherwise it is silent
   rule drift, the exact failure mode the honesty chain exists to catch.
8. **Sandbox MT5 is not achievable honestly today (M7 invoked).** Four Kron4ek
   builds + staging + payload-protocol reverse-engineering all failed inside
   this sandbox: the seccomp filter kills non-x86_64 syscall ARCHs (root-caused
   with committed ptrace tracers; wow64 builds bypass it) and the MT5
   installer's periodic anti-debug re-check aborts mid-install (reached 80%
   download before the dialog). Verbatim log committed. Requested: owner
   Windows VPS. A fake connection was never an option.

## 2O-EXT v24.1 cycle-1 lessons (2026-12-16)

9. **Broker quote availability is a subscription problem, not an action
   problem.** SYMBOLINFO returned bid=0/spread=0 for unsubscribed symbols
   (XAUUSD/XAGUSD/CHFJPY) while EURUSD (chart symbol) streamed live. The
   EA's CONFIG action (symbol+chartTF registration) unlocks Market-Watch
   quotes within one connection; subscriptions are SESSION-SCOPED — any
   terminal restart silently re-zeroes quotes. Operational rule: re-run
   CONFIG probe after every restart before trusting sweeps.

10. **Wine FILE_COMMON is under users/root/Application Data, not
   ProgramData.** The v20 bootstrap mapping path was wrong; AgentBridge.ex5
   writes to drive_c/users/root/Application Data/MetaQuotes/Terminal/Common/
   Files/bridge. Wrong-path assumptions look identical to "EA did nothing" —
   locate by artifact search, not by assumed path.

11. **Cost calibration flipped one assumption and confirmed the rest.**
   Measured demo spreads: EURUSD 0.6-0.7x of the v10 assumed RT (cheaper),
   XAUUSD 1.11x, XAGUSD 0.46x, CHFJPY 1.06x. Linear re-price (committed
   sensitivity artifact slopes) moves Track A exp_R by <±0.09R at the 2x
   band — cost risk is NOT the binding constraint for Track A; swap on
   overnight gold longs (−12.6 pts/night ≈ −3.4e-05 notional frac) is 5.7x
   the v10 assumption and binds only on multi-day holds. Commission remains
   unmeasurable on EA v3.04 (disclosed band used).

12. **Forward regression is visible early if you look per-family.**
   round_number_fade XAUUSD m15: historical n=5126 WR 53.6% exp +0.287 vs
   first 50 forward trades WR 36% exp −0.706. Anatomy lifts point at
   asia-session entries and sun/fri entries (LOW POWER n=50, selection-
   biased extremes). Two rule-exact variants drafted (asia-skip, sun/fri-
   skip) but BLOCKED-BACKTEST-DATA: no historical bars in this environment,
   and no EA HISTORY action — honest state is "variants defined, untested".
   Per-loss post-mortems continue every forward loss.

## 2P v25 cycle-1 lessons (2026-12-16)

13. **Under-power diagnosis (Z1) confirmed verbatim, with two data starvations on top.**
    Track A/B pre-registered on H4/H1 accrue 0-0.25 signals/day in forward (t200 = 400-800d
    or NEVER); only the XAUUSD m15 cell accrues (2.75/day, t200≈73d). Root causes beyond
    slow TF: (a) v14 universe never wired 15m for SI=F/CHFJPY=X — 10 of 35 cells
    DATA-BLOCKED (forward_bars=0 forever); (b) h1 context stores hold ~1600 rows < 2400
    required by the h4-derivation warmup rule — all 6 h4 cells blocked. Proposals P-1..P-3
    (data-mechanics revisions) listed for owner; nothing changed silently.

14. **Historical backfill (Z2) unblocked variant backtests: 66/66 stores.** Binance klines
    m5 195d / m15 715d / h1 715d for 18 crypto symbols + Yahoo GC=F, SI=F, CHFJPY=X,
    EURUSD=X 15m 43d / 1h 697d / 1d 1099d — all strictly PRE-forward_start, sha manifest,
    resume-safe, gaps logged verbatim (Yahoo 15m caps: 422 on 58d range -> 14d chunks;
    actual depth 43d). Sandbox-side re-fetch was REQUIRED: the battery's 8.1M-replay bars
    were VPS-local and absent in this environment (v25 root cause (b) confirmed).

15. **Track D cycle-1: 20/20 variants FAIL — the family edge does NOT transfer to crypto
    fast TFs.** Pre-registered grid (3 families x {m15,m5} x {none, asia_skip, sunfri_skip}
    on crypto T1 + 2 XAUUSD m15 cells), params verbatim from parents. OOS verdicts:
    pullback_ma WR 40.5% exp −0.75R; squeeze_break 34.2% −0.20R; vol_breakout 25.5% −0.18R;
    m5 uniformly worse (−0.44..−1.12R); BH-FDR rejects all 18 crypto variants (p≈0);
    PBO 0.8825. Lessons: edge is TF+asset-class specific; m5 dead at this cost structure;
    session filters cannot rescue a negative strategy; grids must start from a transfer
    hypothesis, not a TF sweep. NONE enqueued to forward; PASS SET = 0.

16. **Broker source activation (Z4) done owner-worded and isolated.** instance-3
    (Metatrader3 /portable + AgentBridge.ex5 sha aac51b05, InpSymbols=EURUSD,XAUUSD,
    XAGUSD,CHFJPY) streams closed-M1 via file-IPC from 17:01Z; ts conversion verified
    (server = UTC+2; UTC = server_epoch + offset). Re-subscription loop (900s) +
    boot_restore extension persistent on-device. Broker series remains ADDITIONAL
    (cross-check/calibration) — counted-trade source unchanged for ACTIVE pre-regs;
    FX/metals fast-TF via broker M1 is a cycle-2+ candidate ONLY after parity evidence.

17. **Slow-TF starvation was a DATA-pipeline defect, not a strategy verdict — quantify
    per-cell before concluding "no edge".** Mechanism (v26.1, owner-worded data fixes
    P1-P3): (a) h4 cells derive from h1 stores; engine loads a series only if total
    bars > warmup (600), so h1 context 1575-1692 (<2400) left h4 cells at ~443 buckets
    -> 6 of 17 Track A/B cells returned "insufficient forward/context bars yet" for the
    entire forward window; (b) SI=F / CHFJPY=X had NO 15m feed -> 3 more cells dead;
    (c) fetch_context sized the calendar window as n_bars*TF_sec, but Yahoo FX/metals
    trade ~24/5 with a ~1h/day COMEX maintenance gap (measured yield 1711-1986 h1 bars
    per 100 calendar days). Fix was operational only (chunked Yahoo fetch + 1.75x
    calendar-inflated context windows + 15m wiring; contexts rewritten to 2400/1200/700
    with sha manifest; counting semantics untouched). Result: STARVED_CELLS 9/17 -> 0/17;
    Track A rate 2.71 fwd trades/day -> n200 ~74d; Track B 2.46/day -> ~81d. Lesson:
    an under-powered forward track can look like a flat strategy — diagnose the pipeline
    cell-by-cell before judging the edge.

18. **A 3-month forward campaign must run on the persistent device, not a recycling
    cloud sandbox.** v26.1 moved the whole pipeline on-device (Railway /root volume):
    code via codeload tarball (device git 2.30.6 can't do SHA-256 repos), state in
    /root/forward_state, restart-on-crash supervisor, sandbox demoted to auditor
    (SFTP-fetch -> commit -> TG). Verified 2+ cycles rc0 + boot_restore one-liner now
    restores sshd + both MT5 instances + resub loop + pipeline. Sandbox-era pauses show
    up as pause_gap_backfill entries (backfilled bars are still FORWARD, logged verbatim).

19. **Device-compat layers need A/B proof before deploy, and untested files crash
    silently until a bounded supervisor contains them.** Alpine musl py3.8 has no
    musllinux numpy wheels (musllinux starts numpy 1.26/py3.9); musl-native numpy
    1.19.5 lacks sliding_window_view (1.20+) -> executor rc=1 on first device cycle;
    as_strided shim validated byte-identical (incl. NaN + error parity) before commit.
    Separately, a string-literal + % tuple split across lines crashed tg_daily 8x
    (SyntaxError never seen in the sandbox because that file was never imported there).
    Rules adopted: py_compile EVERY device-side script in CI step; keep bounded
    restart backoff so a crashing child cannot wedge the campaign.
20. **Entry-signal attribution must be proven by a shuffle leg, not assumed from PF.** v27.1 B1:
    all 5 mined near-bar families (6/7 and 5/7 FULL-bar legs, PF 1.65-2.05 @1x, PF 1.56-1.98 @2x)
    FAILED the shuffle-attribution test — random entries at the same frequency with the same be1r_t
    exits keep PF 1.3-2.0 on 2024-25 long-only metals (gold bull beta). The battery's own
    regime/session-GATED variants of the same primitive families DID show entry attribution
    (shuffle pf -> 0.88-1.34). Rules adopted: (a) any new candidate passes a shuffle leg
    (shuffle pf < base pf AND shuffle expR < 0.5x base) before forward enqueue; (b) prefer
    gated variants over ungated pools; (c) ungated historical PF on strongly trending assets is
    treated as exit+beta until proven otherwise.

21. **The battery's be1r_t exit has NO stop-loss: the stop only defines the R unit.** Code-verified
    (v10_battery.replay_fast): the generic SL branch EXCLUDES (atr_trail, be1r_t, partial), so a
    be1r_t trade that never reaches +1R MFE rides to the 24-bar time stop with unbounded downside
    (Track C n=51 forward research trades: 59% of losses beyond -1.01R, median -1.73R, p5 -6.32R).
    This is a PRE-REGISTERED semantic (Track A disclosure listed the time stop) but its loss-tail
    consequence was under-weighted: sizing math must use the MEASURED tail (p5), not the nominal
    1R. Any SL-restoring exit variant = NEW hypothesis through the full gate (an attempt this cycle
    was discarded for a harness count discrepancy — see 22).

22. **A validation harness must prove itself on a known case before its results are evidence.**
    The be1r_sl experiment produced base-vs-variant OOS counts that cannot both be true (187 vs 388;
    85 vs 237) given identical signal arrays; 3 bounded debug attempts failed to isolate it, so the
    comparison was discarded per R12 and the harness rebuild deferred. Corollary of 22-in-21: never
    commit a variant comparison whose reproduction sanity check (identical entry ts_in sets) was
    not explicitly asserted. The battery-faithful gate itself passed this bar first: fresh runs
    reproduced battery cells EXACTLY (n/WR/PF identical 4/4) on sha-verified restored data before
    any gate verdict was used.

23. **Substitute series are not evidence.** The first gate attempt ran on data/historical stores
    (43-day windows; XAUUSD h1 pf 1.437 vs battery 2.0521 on ~698d) — discarded before any decision.
    Original battery data (histdata m1 2024-25) was re-fetched and sha256-12-verified BYTE-IDENTICAL
    to the committed manifest before re-running. Same root discipline as lesson 9 (sha manifests):
    a gate verdict is only as good as the series sha it ran on. Corollary: a truncated
    coverage/manifest rewrite by a re-download tool must be git-checked out to HEAD immediately
    (caught and fixed same session).

24. **Selection sets carry their own deflation risk — measure PBO at the SET level.** CSCV PBO
    across the 8 tested B2 variants = 0.705 (IS=complement roles; v11's 0.114 used different
    roles — both disclosed): the top-5 selection has substantial set-level overfitting risk even
    though each member passed per-candidate gates. The protections are structural (forward-only
    counting, n>=30 verdict gates, fixed retirement conditions, FULL bar unchanged) — not
    optimistic reframing. Pre-commit: any Track E expansion recomputes set-level PBO and
    purged-WF (>=5/6 folds positive) before enqueue.


25. **The be1r_t edge IS the drawdown-riding — exit-side tail fixes destroy the edge.** v28.1 D1
    (engine-exact harness, battery-verified base 4/4): executing be1r_t's nominal BE intent
    (SL=1R pre-BE, SL=entry post-BE) bounds the tail perfectly (worst -1.09..-1.58R) but turns
    expectancy NEGATIVE on 3/4 cells (PF<1 on 4/4); cost caps (1.0-1.5R pre-BE) cut p5 by ~3-5R
    yet collapse expR to <0.6x base everywhere; time-decay keeps expR but fails the material-tail
    bar. 24/24 variant legs failed the pre-committed dual bar -> family retired verbatim. The
    same trades that produce the deep time-stop tails produce the winners that recover through
    them; tails must be handled by SIZING (C4: worst measured -16.60R = 1.66% equity at 0.10%
    rung), never by exit modification.

26. **"Own forward_start" must be a mechanical bound, not a label.** Track E's counters honored
    the global v14 forward_start while the pre-reg doc said "first executor cycle after refresh;
    nothing before that counts" — ~4 pre-reg-window trades were counted for ~2 cycles before the
    auditor caught it (counters snapshot corrected on restart by recompute semantics; no
    append-only contamination). Rule: every track's forward_start must exist as a code constant
    compared against trade entry ts, verified by the auditor each fetch; a pre-reg whose
    mechanics disagree with its text is an A3-class defect to surface verbatim.


## v70.2 OD0 addendum (2026-12-30)

LESSON: BH-survivor count is not edge. 26/28 grid WF survivors were duplicate
session/regime variants of two d1 turn-of-month families (tec-seasonal-menkhoff
x10 + tec-seasonal-gao x10) on a 2-year window — wr 0.98, pf 147.77,
artifact-grade, not tradeable-credible. CSCV PBO 0.0 reflects the fold matrix,
not tradeability. Promotion path requirements: dedup by (symbol, primitive,
effective-rule), cost-floor at execution granularity (R252), n>=30 test trades
per fold, pre-registered staging. Disposition: SCIENCE-PASS ONLY; registry v2
(93 cells) UNCHANGED (R214); no live claim (rc=7 LOCKED).


## v75 MK/ML delta (2026-12-31, verbatim)

- MK0 trade log: no demo/paper trades this cycle (15557/15558 DOWN; dispatcher G1-G9 armed; no valid signal) -> verbatim 'signal pending, order not placed' per-minute decisions only.
- MK1/MK2 analysis: NOT COMPUTABLE at n=0 (honest zero; milestone 60-70% not evaluable).
- MK3 retire rule (expectancy<0 @50): DORMANT (no retired candidates; n=0).
- MK4 scale proposal @100: NOT TRIGGERED (n=0 << 100). PROPOSE only via owner SCALE_UP_ACK after criteria met.
- MK5 slippage/latency calibration: no fills -> no calibration delta (cost model carried; G7 price-space floor enforced).
- MK6 TF/SL/TP tuning: WALK-FORWARD-GATED ONLY (od0 carried; no re-tune without prereg+WF pass).
- ML0-ML3 post-mortem: zero losses -> anatomy queue empty verbatim; failure atlas unchanged.
- Zero-delete held; additive only (R214).

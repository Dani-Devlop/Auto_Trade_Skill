# PHASE 6A-FULL (v54.1) — MISSION NV CHECKPOINT (NV0-NV8, R207/R208/R209/R210)
Generated: 2026-12-26T16:40Z. Module: `scripts/v541_news_veto.py` (pure decision
layer, no order path, stricter-only). Pins: `tests/test_v541_news_veto.py` (50/50
combined with GA). Honest scope disclosure is part of the module docstring.

## NV0 ECONOMIC CALENDAR — COMPLETE_SANDBOX_SIDE (code+pins; live fetch forward-only)
- `fetch_calendar()` reads the free ForexFactory weekly JSON
  (nfs.faireconomy.media/ff_calendar_thisweek.json); `parse_ff_calendar()` normalizes
  rows with per-row provenance (source url, fetched_utc, keys). Bad/missing-ts rows
  dropped (tested). Scheduled ts only — veto window compares bar ts vs event ts, no
  lookahead by construction.
- **Fail-closed on unknown calendar** (tested): calendar UNAVAILABLE => block
  high-impact-affected entries (stricter), never silently allow.
- Optional owner key (FMP) contract documented; absent => free feed only (honest).

## NV1 CREDIBLE SOURCES (R207 hierarchy) — COMPLETE_SANDBOX_SIDE
- `classify_source()`: PRIMARY official whitelist (federalreserve.gov, sec.gov,
  bls.gov, bea.gov, ecb.europa.eu, exchange ann.) / SECONDARY reputable RSS
  (reuters.com, apnews.com, bloomberg.com, ft.com, wsj.com) / TERTIARY social
  (x.com, twitter.com, reddit.com) — unknown => TERTIARY (strictest).
- A trade signal NEVER originates from a single social post (tested:
  single social post + zero corroboration => UNVERIFIED_IGNORED).

## NV2 FAKE-NEWS CREDIBILITY (R208, fail-closed) — COMPLETE_SANDBOX_SIDE
- `credibility()`: VERIFIED only with >=2 INDEPENDENT (distinct-domain) PRIMARY/
  SECONDARY corroborations OR official-account whitelist anchor. Account heuristics
  (age<90d, follower-ratio, bot markers: airdrop/giveaway/guaranteed-profit/...).
  High sensitivity: doubt => UNVERIFIED (tested: same-domain double count fails;
  1 primary + 1 tertiary fails; young account fails; bot markers fail).
- Provenance per item (SocialItem.provenance) + fetched_utc (R202).

## NV3 NEWS VETO — COMPLETE_SANDBOX_SIDE (live forward-only)
- `news_veto(symbol, ts, calendar, window_min=30)`: HIGH-impact events whose
  currency map touches the symbol (USD => USD pairs + XAU/XAG + BTC/ETH macro;
  JPY => JPY crosses; ALL => *) inside ±30min => BLOCK with verbatim reason
  (title + event ts + source + fetched). Tested: in-window block, out-window pass,
  low-impact pass, currency specificity, fail-closed unknown.

## NV4 VOL-SPIKE + REGIME-SHIFT VETO — COMPLETE_SANDBOX_SIDE
- `vol_veto()`: ATR% rolling z>=3.0 OR realized-vol jump>=2.5x => block
  (+flatten flag option). `regime_shift_veto()`: fast-slope z>=2.0 + range>=5%
  => de_risk; z>=3.0 => flatten. Insufficient bars => fail-closed block (tested).

## NV5 NLP SENTIMENT SECONDARY (R210) — COMPLETE_SANDBOX_SIDE
- Lexicon sentiment [-1,1] with negation handling; `sentiment_confluence()` blocks
  only when sentiment strongly OPPOSES the trade direction (|conflict|>=0.5) —
  applies to BOTH directions (bidirectional stricter; test corrected, module right).
  NEVER relaxes; NEVER primary (tested).

## NV6 TIMEMACHINE HONEST-ODDS — COMPLETE_SANDBOX_SIDE
- `honest_odds()`: day-trader-skill method adapted to 24/7 crypto — 10k
  block-bootstrap replays over the asset's OWN bars, P(target first)/P(stop first)/
  P(neither), mean R; deterministic seed (tested partition=1.0 and seed determinism;
  invalid input => ok=false honest).

## NV7 VETO ON vs OFF HELD-OUT — COMPLETE (HONEST MIXED RESULT)
- Tool: `scripts/v541_nv6_nv7_validate.py`; real Binance M5 taker data
  (data/altdata/taker, IS 2025-01..06, OOS 2025-07..12). Reference probe rule
  = 20-bar momentum long (measurement probe, NOT a promoted strategy).
- **Scope disclosure (verbatim)**: only NV4 legs are replayable on real history;
  NV0/NV3 calendar leg (thisweek feed has no history) and NV5 sentiment leg
  (no historical headline archive) are validated by unit pins + fail-closed tests
  + FORWARD monitoring only — claiming OOS numbers for those legs is refused.
- Pre-declared pass rule: veto ON must NOT push OOS expectancy<=0 while reducing
  max DD; any other outcome => verbatim fail => leg stays OFF pending owner words.
- Result (report `data/forward/reports/v541_nv7_veto_validation.json`):
  - **BTCUSDT: FAIL** — OFF n=1693 exp=-0.0313R DD=91.0R; ON n=1755 (866 blocked)
    exp=-0.0519R DD=125.0R. Path-dependency disclosed: blocking entries while a
    position would have been open shifts later entries (ON trade count > OFF).
  - **ETHUSDT: PASS** — OFF n=1571 exp=+0.0108R DD=99.0R; ON n=1546 (934 blocked)
    exp=+0.0116R DD=98.0R.
  - **Verdict: leg stays OFF by default until owner words** (no gate change; a
    FAIL on one symbol is not averaged away). NV6 odds tables included per symbol.
- Simulator reporting bug (win-rate numerator) caught from an impossible statistic
  (100% WR at negative expectancy) and fixed BEFORE artifact commit (playbook I-54.4).

## NV8 LOCKED — VERIFIED
- Module has NO order path (inspected in tests); rc7-compatible pin; demo-first;
  NO scheduled tasks (R97); layer invariants machine-checked
  (`layer_invariants()`: stricter_only, sentiment_never_primary,
  social_never_signal_source, fail_closed_calendar_unknown — all true, tested).

## Mission verdict
NV0-NV6, NV8 COMPLETE_SANDBOX_SIDE (code + 50/50 new pins passing);
NV7 COMPLETE with HONEST MIXED RESULT => vol/regime leg default OFF pending owner words;
live calendar/sentiment behavior is FORWARD-only by construction (disclosed).

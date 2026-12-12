# PHASE 2I-v14 PRE-REGISTRATION — VPS FORWARD CAMPAIGN (owner chose PATH A)

> **OF-RECORD ARTIFACT:** `data/preregistration/prereg_v14.json`
> (committed BEFORE any forward bar is used — V2). This document renders it.
> Enforced by `tests/test_v14.py`. Bars/locks UNCHANGED; no self-relaxation;
> no book re-learning; AD-017 (no retroactive pre-registration) applies.

- **forward_start (binding):** `2026-12-12T16:53:54Z` (epoch 1797094434)
  > ERRATUM (2026-12-13, recorded at 2I-PERSIST): this render line was committed
  > at 1736cc2 still showing the stale digit string `1765560834` (2025-dated
  > transcription typo). The BINDING artifact `data/preregistration/prereg_v14.json`
  > always carried `1797094434` (verified every run by `tests/test_v14.py
  > :: test_prereg_v14_structure` epoch==timegm). Render corrected; prereg
  > semantics, window and bars/locks UNCHANGED (AD-017 intact).
- **rule:** any bar with `ts >= forward_start` is FORWARD. Historical 8,125,655 real replays are NEVER summed with forward counters (separate counters).

## V0 connectivity (recorded verbatim, masked)

Sandbox SSH attempt bounded at 2 tries — both failed honestly:
1. `ssh: No such file or directory` (no SSH client in sandbox)
2. paramiko 5.1.0 → `BadAuthenticationType; allowed types: ['publickey']` — server demands a publickey while owner config states "token-as-username, NO password/SSH key". Raw TCP to `ssh.instabox.sh:2222` SUCCEEDED (egress open).

→ **PATH: OWNER-BOOTSTRAP.** Agent orchestrates via GitHub artifacts; owner runs the bootstrap once per VPS session. Never faked.

## Track A (reaffirmed UNCHANGED from prereg_v13.json)

K=1 `pullback_ma__p1__be1r_t__long` @ 0.10% rung; cells V10-017850 / V10-017900 / V10-017853; FULL B6 bar UNCHANGED, evaluated on FORWARD data only; N_confirm=1; DSR/PSR on FORWARD returns only; retirement R1–R6 unchanged. Trade-selection basis stays RISK=0.01 (Amendment A); rung applies to sizing/equity walk only (exact walk on $3,000, AD-016).

## Track B (AWAITING-OWNER-WORDS; selection rule pre-registered here)

Owner v14 words, verbatim: **"USE DEFAULTS = top-2 by PF among the 38 v11 candidates, disclosed"** (or owner names two families). The RULE is committed HERE, before the forward window starts — activation is mechanical from the committed v11 artifact (zero agent judgment, fully disclosed). Bar: RELAX WR40 at owner-chosen rung; N_confirm=2; DSR at N=2 on FORWARD returns only; live gate: owner words PROMOTE RELAXED only, separate registry, never mixed with Track A. Until the owner word arrives, Track B trades 0.

## Track C (research-only, zero execution rights)

5 committed families (squeeze_break/vol_breakout_lowvol/sr_test_hold/profile_extreme_fade/round_number_fade — p0/p1 variants per registry) on XAUUSD/XAGUSD/CHFJPY; target ≥10,000 forward research trades; never enters pass-set.

## Semantics (disclosed BEFORE forward start)

- Engine = v10_battery UNCHANGED (primitives, indicators, masks, replay, gate_filter, cost application); forward series assembled from collector stores with the SAME column contract.
- WARMUP = 600 pre-forward context bars per TF (d1: 600 days) for indicator convergence (EMA200 residual weight ≤ ~0.3%); counted trades require entry `ts_in >= forward_start`; warmup-entry trades NEVER counted.
- h4 derivation: UTC left-closed 14400s buckets OHLCV first/max/min/last/sum — identical to historical `p2d_histdata.py` resample rule.
- CGATE: historical COT merged with collector's forward COT store before CostEngine construction (same `cot_z` code; stale carry = identical bisect semantics).
- Portfolio sim (paper): limits 3/7 (3 concurrent symbol-level positions, 7 new entries per UTC day), pause after 3 consecutive losses (resume next UTC day), kill-switch at DD>15% at rung, post-mortem for every loss.
- Costs: v10 ASSUMED-TYPICAL + 2x sensitivity until `cost_model_broker.json` exists (only via successful V4/M6 on the VPS).

## Sources / collector

Binance REST klines 1m (T1/T2 always; T3 gated quoteVolume ≥ 5e6 USDT/24h); Yahoo chart 15m/1h/1d for CHFJPY=X, GC=F (XAUUSD proxy), SI=F (XAGUSD proxy — COMEX futures proxy disclosed since 2B); CFTC COT weekly via intel fetcher. Append-only csv.gz per symbol/TF/UTC-day + sha256-12 manifest; resume-safe; backfill ranges logged verbatim (still forward); rate-limit polite.

## Counters (never summed)

- `forward_demo_trades` = 0 (increments ONLY on real demo orders via MT5 — forbidden until pass-set>0 AND owner words CONNECT MT5)
- `forward_paper_trades` = VPS paper execution on forward bars (research mode, V8)
- `research_trades` = Track C
- historical 8,125,655 replays — separate, never summed

## Owner words accepted

USE DEFAULTS / Track B names / CONNECT MT5 / CONNECT LIVE / PROMOTE RELAXED / STOP CAMPAIGN

## Timeline honesty (V9)

≥200 forward occurrences per candidate ≈ weeks at current signal rates (Track A historical rate ≈ 1.9 trades/day over the 3-cell pool → ~3 months for 200). The ≥10,000 Track C research target accumulates in parallel. VPS pause/2h-session gaps are logged, backfilled, never fabricated. No bar lowering; no retroactive pre-registration; every number traces to artifact (path + run id + sha256).

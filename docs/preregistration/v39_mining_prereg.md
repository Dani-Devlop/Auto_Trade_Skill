# PRE-REGISTRATION — v39.1 AE4 NEW-FEATURE MINING (owner word NEW-FEATURE MINING)

Frozen 2026-12-18, BEFORE any evaluation run. Machine-readable twin:
`data/preregistration/v39_mining_prereg.json` (sha16 ab0661bac577e3e2, hashed into the results
artifact). No rule may be added or edited after results are seen (R10). No bar lowering.

## Declared scale

- **N = 48 hypotheses** (8 families x declared bases, every rule deterministic and stated below).
- Bases: 6 registry cells (V10-017853 XAU m15 pull, V10-017850 XAG h4 pull, V10-024378 XAG m30
  trend3, V10-002209 XAU m30 bp, V10-005713 XAU h4 ewmac D1BIAS, V10-016567 XAU m15 profile_break)
  + 2 constructed crypto bases (pullback_ma p1 be1r_t long BTCUSDT/ETHUSDT m15, engine-exact
  `base_scen_for` constructs — no registry id, research-mining only, disclosed).

## Gate (frozen verbatim, identical to v36/v38 mining)

`filt.n>=50 AND filt.pf>=1.5 AND filt.pf>=1.2*base.pf AND filt.dd<=15 AND cost2x.pf>=1.5 AND
cost2x.expR>0 AND shuffle.pf<filt.pf AND p_t<=0.05 AND BH-reject (alpha .05 within the 48)`

P1 (SPRT sequential) is forward-only and not applicable to historical mining — documented, not
skipped silently. P2 cost-2x, P3 shuffle-attribution (keep-mask permutation, seed 1234, same keep
count), P4 BH-FDR, P5 DD<=15 + FULL B6 + R14 PBO rider at any future promotion.

## Families (all 48)

| Fam | Rule | Bases | Hyps |
| --- | --- | --- | --- |
| F1 lead-lag XAU→XAG | keep iff side*ret(XAU h1, k bars)>0; k=4/12/24 | 024378, 017850 | 6 |
| F2 lead-lag XAG→XAU | keep iff side*ret(XAG h1, k)>0; k=4/12/24 | 017853, 002209, 005713, 016567 | 12 |
| F3 USD-proxy→metals inverse | keep iff side*ret(UPX h1, k)<0; k=4/12/24 | 017853, 024378 | 6 |
| F4 vol term-structure | keep iff ATR14(h1)/ATR14(d1) <= q60(IS) on 017853/024378/002209/017850; > q60(IS) on 005713/016567 | 6 metal | 6 |
| F5 session-open gaps | F5a |gap|<=q70(IS) on 4 pull/trend bases; F5b sign(gap)==side on 005713/016567 | 6 metal | 6 |
| F6 DOW train-frozen | keep iff entry DOW in top-2 by train-fold expR (train = first 75% of base rows; mapping computed pre-OOS and recorded) | all 8 | 8 |
| F7 funding term-structure | keep iff side*(rate_now − rate_3obs_back)<0 | BTC, ETH constructs | 2 |
| F8 order-flow persistence | keep iff (taker12>0.55 & side=1) or (taker12<0.45 & side=-1) | BTC, ETH constructs | 2 |

## USD-proxy declaration (pre-declared substitute for DXY)

Yahoo 400-blocks DX-Y.NYB from this host (observed verbatim 2026-12-18, both 1h and 1d, after 3
retries); Stooq JS-challenge-blocked. UPX = EURUSD^-.6089 · USDJPY^.1438 · GBPUSD^-.1258 ·
USDCAD^.0391 · USDCHF^.0380 (DXY weights renormalized after dropping SEK; signs preserve
USD-strength direction). NOT the official ICE index — mining feature only, no tradable claims.

## Contingencies (declared now)

1. A missing major h1 locally → dependent F3 legs dropped, N reduced, disclosed.
2. Crypto d1 absent → F4b/F5b restricted to metal bases as written above (already the plan).
3. Taker/funding coverage gap at an entry ts → that entry is dropped by the feature rule
   (structural, disclosed in results).
4. Zero survivors → honest zero recorded, no enqueue, near-misses enumerated.

## Enqueue plan

Survivors (gate PASS + BH reject) get Track P/Q/R pre-registration docs and counted-cell enqueue
via a bounded device refresh in this phase (v36 AC2 M/N precedent). No survivor → nothing enqueued.

## Commit order proof

This prereg (JSON + MD) is committed to GitHub BEFORE the miner runs; the results artifact embeds
this file's sha16. Any edit after results would be visible in history (R10 violation detection).

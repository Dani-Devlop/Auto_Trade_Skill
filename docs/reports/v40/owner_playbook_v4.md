# OWNER PLAYBOOK v4 + SCENARIO TREES (v40 3E)

Supersedes v3 (docs/reports/v39/owner_playbook_v3.md). Every path below reflects the v40 deep-research marathon (2026-12-18, sandbox-first; device SSH down since ~10:30Z — daemons autonomous rc0). PASS SET=0. No bar lowering. No fabricated metrics.

## 0. Standing state (post-v40)

- Executor: 41 scenarios (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 / P 1 / R 1 / C 18); Track T (12 cells) + U (0) QUEUED sandbox-side, UNBOUND (lesson-26) pending device sync.
- Counted forward n (last verified pull 2026-12-18T10:29:30Z): A 11 (auto-REJECT pre-declared), E 5, F 4, K 1, H34 2, G/L2/M/N/P/R 0; B frozen 35 (RETIRED); C research 129 (never counts); demo 0; historical 8,125,655 (never summed).
- v40 new artifacts: BA1 cross-asset (12 Track T survivors queued; Track S research-only; D2 honest negative), BA2 regime atlas (largest structure of the campaign), BA3 micro (U2 BTC short-imbalance t=-3.66 research-only), BA4 seasonality (E1/E3/E4 dead; XAU-Sep + CHFJPY-Jul month effects, tiny-n), BA5 power table (cadence is the binding constraint), BA6 tails (XAU-XAG lambda .31 = one risk unit; ruin MC 0.0000), BA7 cost frontier (costs non-binding), BA8 feeds clean.

## 1. Owner words (exact tokens; act on exact words only) — UNCHANGED from v3

CONNECT MT5 / CONNECT LIVE / AUTONOMOUS DEMO / AUTONOMOUS LIVE / PROMOTE RELAXED / RELAX WR40 / RELAX RR15 / KEEP BAR / ACCEPT_HONEST_ZERO / STOP CAMPAIGN / ROTATE NOW / RAISE FORWARD N / RETIRE F / RETIRE G / REBUILD NOW / TINY-SIZE-ACK / AUTHORIZE NEW HYPOTHESIS.

## 2. Scenario trees (updated)

### A. A-017853 n>=30 (ETA ~2026-12-28 at 1.99/d; cell silent since 12-15)
```
auto-fire bundle (read-only) → DD 28.25% > 15 bar → REJECT recorded verbatim (pre-declared)
fork now: RETIRE A | KEEP (default) | REGIME-GATE A (= AUTHORIZE NEW HYPOTHESIS + NEW prereg; BA2 atlas supplies the feature, NOT the authorization)
```
### B. E/F/K/H34 reach n=30 (ETAs: E 2027-01-15 | F/H34 2027-03-11 | K 2027-06-02 at current cadence)
```
bundle: SPRT + DD + PF + ruin (REAL tails) → ALL pass → CONFIRM-CANDIDATE → dossier → proposal → owner word
any fail → honest-fail; accrual continues (bar unchanged)
```
### C. G drought (XAU 0 entries; XAG verdict ETA 2028-01)
```
UNDERPOWERED stands → owner menu: CONTINUE (default) / RAISE FORWARD N / RETIRE G
keep-theta relaxation = BAR LOWERING — refused by rule
```
### D. Track T (12 queued cells)
```
device sync on SSH recovery → enqueue patch applies EXACTLY the committed queue
owner fork: prune to one-cell-per-base (5 cells: T-007/T-004/T-009/T-012/T-008) — AE4 precedent — NO default pruning invented
verdict ETAs 2027-05..2028-02 (BA5); 9/12 >180d
```
### E. New-hypothesis candidates (research-only leads, each needs AUTHORIZE NEW HYPOTHESIS)
```
1. Track S pairs: EURGBP-NSXUSD / EURGBP-SPXUSD / LTCUSDT-XRPUSDT (EG+Johansen+sim aligned; NO engine primitive exists)
2. U2 BTC taker-imbalance short edge (t=-3.66; needs viable crypto base — current bases PF 0.60-0.64)
3. Month effects XAU-Sep / CHFJPY-Jul (n~21 obs; cadence ~1/month → verdict ~30 months)
4. Regime-conditional allocation from BA2 atlas (entry-side regime filters)
5. Track Q (unchanged: needs collector universe expansion)
```
### F. Honest-zero contingency (~day-30)
```
if all counted cells fail their n>=30 verdicts → ledger preserved verbatim; owner menu:
ACCEPT_HONEST_ZERO | RAISE FORWARD N | AUTHORIZE NEW HYPOTHESIS (Track S/U/regime/month leads ready) | STOP CAMPAIGN
```
### G. Device SSH recovery (v40-specific)
```
bounded probe → fetch state+integrity → queue-flush TG → sync Track T queue via enqueue patch (UNBOUND until first post-patch cycle observed verbatim) → broker-vs-yahoo cross-feed validation (BA8 residual) → monitor reconcile vs counters 2026-12-18T10:29:30Z
```

## 3. Hard rules carried (verbatim)
R1 no orders (rc=7/pass-set=0) · R2 preserve /root · R3 secrets never printed · R4 verbatim · R5 alert death · R6 wheels only · R8 bounded · R9 broker isolated · R10 no bar lowering / no retroactive prereg edits · R11 DEMO before LIVE · R12 no fabrication · R13 new hyp = NEW pre-reg · R14 PBO-aware · R15 no exit change · R16 ops locked · R17 ruin<1% w/ REAL tail · R19 ONE persistent SSH · R24 sequential never relaxes bar · R25 no auto-promotion · R26 BUILD-ONLY locked · R33 COT-corrected · R35 regression suites pass · R36 per-trade ledgers · R37 single source of truth · R38 research sandbox-first · R39 power analysis mandatory.

## 4. What changed vs v3
1. A's REJECT path now has REGIME evidence (BA2: quiet-regime PF 0.78, n=317) — the DD-breach is structural, not noise.
2. G's drought is quantified (BA5): verdict ETA 2028-01 at current cadence; keep-theta relaxation explicitly refused.
3. Track T exists as a 12-cell committed queue with honest per-cell verdict ETAs; pruning is an explicit owner fork.
4. Cost frontier settled (BA7): costs are NOT the campaign constraint; expectancy is.
5. Tail risk quantified (BA6): XAU/XAG = one risk unit (lambda .31); current book ruin-proof at rung sizing.
6. Feed integrity re-proven on sandbox-feasible checks (BA8); two residual validations queued device-side.
7. Power discipline institutionalized (R39): every future viability claim MUST carry a BA5-style table.

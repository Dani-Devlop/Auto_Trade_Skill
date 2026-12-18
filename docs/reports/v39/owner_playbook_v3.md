# OWNER PLAYBOOK v3 + SCENARIO TREES (v39.1 AG5)

Supersedes v38 edition. Every path below was exercised this phase (v39.1 cycle-1, 2026-12-18).
PASS SET=0 throughout. No bar lowering. No fabricated metrics.

## 0. Standing state (post-v39.1)

- Executor: **41 scenarios** (A 3 / B 0 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 / M 1 / N 1 /
  P 1 / R 1 / C 18); Track P/R enqueued AE4, binds pin at next refresh (currently UNBOUND=0).
- Counted forward n: A 11 (DD-breach REJECT pre-declared at n>=30), E 5, F 4, H34 2, K 1,
  G/L2/M/N/P/R 0; B frozen 35 (RETIRED); C research 95 (never counts); demo 0; historical
  8,125,655 (never summed).
- P1 SPRT: ALL HOLD (21 cells, none at n>=30). Auto-fire hook LIVE (read-only; fires=0).
- Data integrity: v39 suites PASS (paths 7/7, merge 17/17, integrity 44/44); AF1-AF8 fixes
  deployed or staged for the end-of-phase refresh.

## 1. Scenario tree — owner words (exact tokens; act on exact words only)

```
CONNECT MT5          -> enable real-DEMO orders (requires pass-set>0; kill-switch armed; DEMO before LIVE)
CONNECT LIVE         -> enable LIVE orders (requires paper campaign PASS + separate word)
AUTONOMOUS DEMO      -> unattended demo operation (still no real money; pass-set>0)
AUTONOMOUS LIVE      -> unattended live (requires LIVE pass + explicit risk ack)
PROMOTE RELAXED      -> promote from the relaxed registry (pre-declared relaxed bar ONLY)
RELAX WR40           -> WR>=40% with R:R>=3 and PF>=1.5 (relaxed bar variant)
RELAX RR15           -> WR>=55% with R:R>=1.5 (relaxed bar variant)
KEEP BAR             -> current bar unchanged (standing default)
ACCEPT_HONEST_ZERO   -> close campaign at honest zero (ledger preserved)
STOP CAMPAIGN        -> stop all processes
ROTATE NOW           -> rotate all credentials (helper: scripts/v39_creds_restore.py re-sync)
RAISE FORWARD N      -> extend confirm horizon (G-002 343d projection / Track R low cadence)
RETIRE F             -> verbatim retire Track F (currently keep-as-research)
REBUILD NOW          -> switch source to deploy/Dockerfile.proposal, KEEP /root (AG2 addendum)
TINY-SIZE-ACK        -> micro-size demo on CONFIRM-CANDIDATE with written risk ack
AUTHORIZE NEW HYPOTHESIS -> fund next mining wave (AE4 machinery reusable; Track Q waits on data)
```

## 2. Scenario trees (decision flow)

### A. A cell fires n>=30 (ETA ~10d at current rate)
```
auto-fire bundle runs (read-only)
 ├─ DD 28.25% > 15 bar (pre-declared) → REJECT recorded verbatim, accrual stops for that cell
 └─ if DD recovered <15 before n=30 → SPRT legs evaluated normally (CONFIRM needs BOTH + FULL B6)
```
### B. H34/K/F cells reach n=30 (ETA 8-17d)
```
bundle: SPRT + DD + PF>1.2 + ruin(block-bootstrap, REAL tail -8.03R for be1r_t family)
 ├─ ALL pass → CONFIRM-CANDIDATE → dossier → proposal → owner word required (CONNECT MT5)
 └─ any fail → honest-fail recorded; accrual continues (bar unchanged)
```
### C. G-002 / Track R cadence starvation
```
UNDERPOWERED flagged (AE2) → owner menu: CONTINUE (default) / RAISE FORWARD N / PARK / accept
```
### D. Track Q activation
```
requires collector universe expansion (EURUSD/GBPUSD/USDCAD/USDCHF h1) → owner word
AUTHORIZE NEW HYPOTHESIS → collector patch + warmup backfill → pre-reg + enqueue patch
```
### E. Device failure / redeploy
```
boot_restore.sh one-line restore; registry-sync verifies composition; binds re-observed
(lesson-26); bars resume via collector; counters preserved (/root volume)
```
### F. Cred loss / sandbox recycle
```
scripts/v39_creds_restore.py (AF8): pulls /root/.env over the R19 channel, chmod 600,
verifies GH token without printing; verified live 2026-12-18
```

## 3. Reporting contract (T-matrix, v39.1)

AE1-10, AF1-8, AG1-5 reported on TG this cycle (reports 1-4 + daily + weekly rollup); per-1k
forward/research milestones, failures (verbatim), and the final phase summary follow the v38
contract. All reports scrubbed (no secrets), traceable (checkpoint + commit shas), verbatim.

# PHASE 3K (v31) — 3K_00 PHASE OPEN + DEVICE STATUS (R51-honest)

Generated: 2026-12-19 (UTC+8 Tehran). Owner message: PHASE 3K (v31) — SANDBOX-FIRST DEEP RESEARCH +
ENGINE IMPROVEMENT + PROJECT COMPLETION 80-85% (supersedes v30).

## OWNER WORDS EFFECTIVE (verbatim capture)
KEEP BAR ; SANDBOX-FIRST DEEP RESEARCH ; ENGINE IMPROVEMENT ; PORTFOLIO OPTIMIZATION ; OBSERVABILITY
UPGRADE ; PLAYBOOK v6 ; REGRESSION HARDENING ; COMPLIANCE AUTOMATION ; TARGET 80-85%.
(CONNECT MT5 / CONNECT LIVE / AUTONOMOUS remain gated by pass-set>0; REBUILD NOW when VNC restored.)
STOP after cycle-1; await owner words.

## DEVICE STATUS (GitHub-as-transport, R51/R62)
- Local HEAD at phase open: 819cf914a26d54fe8575b475b382a0499e978caae56a4271c971767ca025b97a
  (= 3J FINAL cycle-1 closure).
- `git fetch origin` at phase open: origin/main == 819cf91 (0 ahead / 0 behind).
- Last device-authored commit: 36fc278 (2026-12-18T10:37:23Z). Zero device pusher commits since —
  device silence duration now > 48h. Device UNREACHABLE (VNC down, SSH blocked) per owner statement.
- No device state is assumed beyond what GitHub shows. All 3K work is SANDBOX-FIRST (R62).

## CARRY INVARIANTS (re-verified at phase open)
- counters.json: historical_replays_total_all_phases EXACT 8,125,655; forward_demo_trades = 0;
  forward_and_historical_never_summed = true. NEVER summed.
- pass-set = 0. rc=7 LOCKED (ATS_ALLOW_REAL_ORDERS refusal path). No orders ever (R1).
- Forward start 2026-12-12T16:53:54Z; day-30 contingency date 2027-01-11 (23 days out).
- pytest canonical baseline: 379 passed (3 standalone scripts run separately: paths 7/7, merge 16/17
  same disclosed skip, order module main()).
- Audit chain: data/forward/audit/v36k_ledger.jsonl — 38 entries verified at 3J closure.
- Rubric 76.0 (below owner TARGET 80-85 band by 4.0; single blocker OWNER DEPLOY +6.0 -> 82.0).
- Playbook v8; dashboard v2.2; dossiers 10/10; Track U2 staged UNBOUND (57 scenarios); B RETIRED frozen35.

## MISSION MAP 3K cycle-1 (IA1..IA13)
| Mission | Deliverable (planned) | Direction |
|---|---|---|
| IA1 | Regime atlas v2: hmmlearn Baum-Welch HMM + DiagGMM, FULL 2024-25 universe, dwell+transition, expectancy ALL committed-rows families, state-gated variants G1-G5+BH-FDR, Track Y/Z staging decision | prereg BEFORE run (R13) |
| IA2 | Microstructure v2: liquidity premia (Amihud illiquidity proxy from taker m5 volume) + funding term-structure slope proxy (ACF decay lags 1-72 + half-life); taker persistence carried VERBATIM from 3J IC2 | prereg BEFORE run (R13) |
| IA3 | Risk modeling v2: bootstrap CIs on VaR95/99 + CVaR95/99 for committed pools n>=30; counted tracks carried VERBATIM | prereg BEFORE run (R13) |
| IA4 | Portfolio optimization v2: re-verification; honest refuse stands unless device FULL ledgers appear (they have not); LOCKED until CONNECT MT5 | verification |
| IA5 | Engine v313k: parallel map + npy-cache/memmap lazy loading + Kahan-compensated equity + edge hardening; EXACT-parity proven vs v10; committed benchmarks | engineering |
| IA6 | Dashboard v3: + regime indicator (atlas v2) + portfolio allocation + risk gauges + accrual ETA panels, committed JSON only | generator |
| IA7 | Owner playbook v9 (v6/v7/v8 lineage — no downgrade) + 5 decision briefs (promote / retire / pivot / accept-honest-zero / go-live) | docs |
| IA8 | Regression hardening v2: 379 -> 400+ tests (edge cases, malformed input, concurrency, memory) | tests |
| IA9 | Compliance audit trail v2: automation CLI (mandatory rationale, auto HEAD sha, chain verify) + dogfood on all 3K entries | automation |
| IA10 | Rubric recompute — evidence-backed only, no inflation (R54) | scorer |
| IA11 | Integrity: canonical pytest, paths, merge, secret scan, audit verify, TG | checks |
| IA12 | Day-30 (2027-01-11) honest-zero ladder refreshed | docs |
| IA13 | Decision-support forks restated; NOTHING decided beyond ruin default | docs |

## HARD RULES IN FORCE
R62 sandbox-first; R10 no bar lowering; R25 no auto-promotion; R11 demo before live; R13 prereg-before-run
for every research run; R47 G research-only; R48 no-lookahead; R50 gates fire ONLY on live cross; R51
GitHub-as-transport / never fake device access; R52 shadow sustained = DEVICE PENDING; R54 evidence-backed
rubric; R55 disclose N + BH-FDR; R16 ops locked; R49 demo activation locked; secrets never printed.

No orders; counters untouched; secrets scrubbed. STOP after cycle-1.

## ADDENDUM (2026-12-19, post-open): AUDIT CHAIN DEFECT DISCLOSED + REPAIRED
- DEFECT (verbatim): 3J appended entries at ledger indices 32..38 (3J_IA0-IA4 ... FINAL_cycle1_stop_3J)
  as PLAIN JSONL WITHOUT chain fields (seq/prev/sha). v36k_audit.py verify() = "chain break at 32";
  record() KeyError('seq') at first 3K append. The 3J "audit chain 38 verified" claim therefore held
  only for the first 32 entries — the tail was unchained.
- REPAIR: scripts/v313k_audit_repair.py (--apply): every entry's CORE content fields preserved
  byte-identical; ONLY chain fields added per the same sha256 scheme; disclosure entry appended
  (seq 39). Post-repair verify: OK, 40 entries. Repair tool kept in repo as evidence.
- HARDENING: v36k_audit.record() now FAIL-CLOSED if the ledger tail lacks chain fields (regression
  guard; test added in 3K IA8). Counters untouched; no orders.

# 3J IA0-IA4 — DEVICE STATUS VIA GITHUB (cycle-1, R51 honest)

generated_utc: 2026-12-19T14:05:00Z. Verified via GitHub-as-transport ONLY (R51 — sandbox
SSH egress-blocked; never fake device access). Local == origin/main == `f760776`
(v36m FINAL cycle-1 closure, 2026-12-19T11:35:20Z).

## IA0 + IA4 — REBUILD DEPLOY / REBUILD VERIFY

- Owner words (PHASE 3J v38, verbatim): "DEPLOY REBUILD (owner dashboard)"; "IA0 REBUILD
  DEPLOY (owner-authorized): owner deploys deploy/Dockerfile via Railway dashboard".
- Railway-dashboard deploy is an OWNER-side action; the sandbox can verify ONLY the
  GitHub leg (R51).
- Observed: **ZERO device pusher commits since `36fc278` (2026-12-18T10:37:23Z)** —
  27h28m stale at check (2026-12-19T14:05:05Z). No boot report, no soak report, no
  supervised-device commit has landed on origin/main after the v36m closure.
- Verdict: **REBUILD NOT VERIFIED VIA GITHUB — OWNER-PENDING VERIFICATION (honest)**.
  Owner's v38 statement "Device HEALTHY (53 scenarios rc0, supervised)" is recorded
  VERBATIM as an owner-side observation; it is NOT independently confirmable from the
  sandbox, and the GitHub pusher leg of the device is demonstrably not committing.
  If the device is up, its pusher-to-GitHub leg is down or has not yet committed.

## IA1 — DEVICE SHADOW RECORD SUSTAINED (>=24h or >=100 signals, whichever first)

- `data/forward/shadow/` contains ONLY sandbox-side validation runs:
  - `validation/` (2026-12-18T18:05:43Z): n=31 fills, 175-line journal, chain verified,
    equity 2978.6917, max DD 0.7103%.
  - `validation_1219/` (2026-12-19T09:32:50Z): n=27 fills, 107-line journal, chain
    verified, equity 3019.5356, max DD 0.254%, engine v45.1-GB1 SHADOW_DEMO, rc=7 safe.
- **DEVICE-side shadow commits: ZERO.** No device-origin shadow P&L, no journal chain
  fragments, no fill stats from the device have landed on GitHub.
- Verdict: **DEVICE SHADOW SUSTAINED = NOT MET / PENDING_DEVICE** (honest). The
  R52 threshold (>=24h sustained OR >=100 signals, DEVICE AUTONOMOUS) is not satisfied
  by any device-side evidence. Sandbox shadow evidence remains sandbox-only and does
  NOT count toward device proof (R51/R54 — no inflation).

## IA2 — ACCRUAL-MAX

- `data/forward/counters.json` (generated 2026-12-18T10:29:30Z, last device touch
  36fc278): forward_demo_trades = 0 EXACT; historical_replays_total_all_phases =
  8,125,655 EXACT; forward_and_historical_never_summed = true. Values identical to the
  v36m closure baseline — monotonicity holds (no counter moved; nothing to regress).
- Accrual is FROZEN at source: bars/trades stay VPS-local per V1; no new device commit
  => no new forward bars => no accrual progression countable from the sandbox.
- Backfill: `backfill_log.jsonl` unchanged since 36fc278. STARVED counters: not present
  in committed state (0 starvation records — disclosed verbatim).
- Verdict: **ACCRUAL FROZEN, counters EXACT and monotonic (honest)**; raising
  signals/day requires the device pipeline committing again (owner deploy verification).

## IA3 — GATE EVENTS AUTO (R50 — fire ONLY on live cross; never pre-apply verdict)

Source: `data/forward/v38_autofire_latest.json` (generated 2026-12-18T17:04:55Z,
min_n=30, SPRT p0=0.5/p1=0.55). Distances carried verbatim:

| Track | Scenario | n/30 | WR | PF | trades/day | ETA to n=30 (from 12-18T17:04Z) |
|---|---|---|---|---|---|---|
| A | V10-017853 | 11/30 | 0.4545 | 0.3298 | 1.831 | 10.4d (~2026-12-29, matches pre-declared A auto-REJECT ~12-29) |
| A | V10-017850 | 0/30 | — | — | — | no signals |
| A | V10-017900 | 0/30 | — | — | — | no signals |
| E | V10-024378 | 5 (pre-reg inspection only — E has no n=30 auto-gate) | 0.0 | 0.0 | — | — |
| F | TRACKF-003-PEF-CHFJPY | 2/30 | 0.0 | 0.0 | 1.522 | 18.4d (~2027-01-06) |
| F | TRACKF-005-PEF-USDJPY | 2/30 | 0.5 | 0.3373 | 1.522 | 18.4d (~2027-01-06) |
| H34 | TRACKH34-001-REGDIV-XAGUSD | 2/30 | 0.0 | 0.0 | 2.3049 | 12.1d (~2026-12-30) |
| K | TRACKK-001-ML-SHORT-XAUUSD | 1/30 | 1.0 | 999.0 | 1.1524 | 25.2d (~2027-01-12) |
| L2/M/N/P/R, E(4), F(3), K-002, G(2) | 0/30 | — | — | — | — | no signals |

- Exclusions (verbatim): track_b RETIRED frozen n=35 (v38 AD1 owner word; count
  corrected v38 AD6); track_c never counts; track_g RESEARCH (owner word v41.1, R47) —
  listed, never fired.
- **Live crosses this cycle: ZERO** (R50). A auto-REJECT at n=30 remains ~10.4 days out;
  H34 CONFIRM decision window ~12.1 days out; F ~18.4; K ~25.2. Pre-staged actions
  (dossier A FORWARD 11/30 auto-REJECT pre-declared; H34 dossier+PROPOSE-on-live-cross;
  F/K same pattern) remain staged, NOT fired.
- Note (owner words carry, verbatim): "Track E active (5 scenarios bound 21:52:16Z)".
  Committed data: `counters.json scenarios_meta.track_e` = exactly 5 scenarios
  (V10-023912, V10-024378, V10-005713, V10-016567, V10-002209) ✓ count matches; the
  21:52:16Z timestamp matches the bind stamps recorded for TRACKM-001-RNG2-XAUUSD and
  TRACKN-001-COT-XAGUSD (2026-12-17T21:52:16Z) in the same autofire JSON; E-cell bind
  timestamps are not stamped in committed JSON (bind_utc=null for E cells) — disclosed,
  not silently reconciled.

## Verification commands (auditor-reproducible)

```
git -C Auto_Trade_Skill fetch origin
git -C Auto_Trade_Skill rev-list --left-right --count main...origin/main   # 0 0
git -C Auto_Trade_Skill log origin/main --oneline --format='%h %ci %s' - 8  # last device commit 36fc278 2026-12-18T10:37:23Z
cat data/forward/v38_autofire_latest.json
cat data/forward/counters.json
```

## Bottom line

Device pipeline commits to GitHub remain STOPPED since 36fc278 (2026-12-18T10:37:23Z).
Everything device-side (IA0 rebuild verify, IA1 sustained shadow, IA2 live accrual) is
**PENDING_DEVICE / OWNER-PENDING** — reported honestly, no inflation (R51/R54). Sandbox
missions (IB/IC/ID) proceed in this cycle on the committed store.

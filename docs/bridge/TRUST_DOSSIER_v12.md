# TRUST DOSSIER v12 — PHASE 7E (v65) cycle-1

Generated 2026-12-29T20:1xZ. Supersedes v11 (v62). Required for demo per R213;
demo remains OWNER-WORD gated. rc=7 LOCKED posture EXCEPT the cycle-scoped R232
unlock (V9Order attached 15558 orders_enabled=true — re-lock at cycle end per
R232/SC3); CAPITAL LOCKED (demo 0.01 tiny only); counters EXACT
fwd_demo=0 / hist 8,125,655 never_summed (re-verified 20:13:51Z device
counters.json).

## 1. State carried (EXACT, origin truth)
composition **398**; tests bar **885/0 canonical suite (279s)** **+4 NEW
v65 engine tests** (T1 fail-closed contract / T2 A6 signal contract /
T3 parity byte-pin / T4 pip formula / T5 poison-NaN fail-closed = 5 files
items total in test_v65_retarget.py) **all PASS** => 889 items green across
the two runs; rubric **77.0 UNCHANGED** (SF1 recompute-as-no-op — zero new
counted evidence; single blocker OWNER ROTATE — RUBRIC HONEST held, no
inflation); audit seq **156 + v65 final append (SG2)**; pass-set=4 (AS-013
USDJPY n58 / AK-015 XAUUSD n56 / AS-007 XAGUSD n59 demo-eligible; AK-005
thin n15 excluded); portfolio REFUSE governing (v45.1-GB4 BUILD-ONLY,
p_ruin_at_accepted_heat 0.802 at artifact generation; REFUSE stands — no new
counted tracks; CAPITAL TINY owner-gated only).

## 2. NEW in v12 (vs v11) — the v65 cycle
- **SIGNAL ENGINE EXISTS (R233)**: v14_retarget.py = faithful live port of
  TRACKAS-007 / XAGUSD / V10-000507 (SB0 choice: top non-thin held-out
  exp_R 2.2841 + dd 0.5; AK-005 3.8443 EXCLUDED thin n15<30). Chain = the
  executor's and battery's OWN functions call-for-call (parity by
  construction) + ONE disclosed live-edge adapter (completed-bar entry on
  the bar after the last stored bar; broker-plane entry ref). Parity
  miner==executor byte-identical sha16 pins 4f53cda18c2baa0c == 4f53cda18c2b
  aa0c (SB2) + idempotency pins artifact data/battery/v65_retarget_pins.json.
- **TWO DEVICE DEFECTS FOUND+FIXED (R161 data repair)**: (1) the D1BIAS mask
  was silently INERT since the AS bind (the bias d1 load could never pass
  warmup 600 on the fresh tree — usable 262<600); raw engine entries 16 -> 0
  after the fix (the validated cell's bias gate now actually applied);
  (2) 1-row d1 day files lose their only row to the K-2 skip_header behavior
  => len(fwd)<2 => None. Repairs: m15 760 + h1 143 + d1 6 strictly-pre-bind
  rows + d1 bias-context +1048 (2020..2024-03) + fwd d1 3 rows (yah65 file,
  sacrificial header). ALL real Yahoo SI=F, provenance logged
  (backfill/v65_provenance.json + backfill_log.jsonl), R48 guards, duplicate
  -safe. The m15 counted-window hole [bind..12-27) deliberately NOT
  backfilled (R114 spirit — no retroactive accrual); owner fork.
- **SECURITY HYGIENE (R236)**: SA0 demo password OUT of plaintext ini =>
  .env 600 + boot-durable mt5-inject.sh (byte-identical injection PROOF);
  SA1 one-click panel closed on all charts (twice — profile restores it on
  restart; persistent global option = owner fork; disclosed); SA2 VNC
  reconciled to turntable:28066 (RFB 003.008 live; acela dead).
- **FIRST DEMO TRADE PATH ARMED (R232/R234)**: SC0 gates all TRUE (verbatim
  probes); SC1 unlock executed with full UI-automation evidence (V9Order 9.00
  attached on XAUUSD,M1; Dependencies/Inputs/Common verbatim; 15558 PONG
  orders_enabled=true max_lots=0.01). Runner safeguards: G-AUTH / G-LOSS 3% /
  G-FAT 2% / G-SIZE 0.01 / G-CB / G-ONE + client A1-A6 unchanged + EA G1-G5.
- **SC2 VERBATIM (through the watch)**: "signal pending, order not placed"
  logged per bucket (phase7_signal_log.jsonl); the full validated rule fired
  ZERO kept entries on the live plane during the window (bias enforced +
  rare d1rng_ext regime — consistent with the WA cadence 59 trades / 13.8
  months). NO order was fabricated at any point.
- **DEMO LEARNING (R235) framework live**: SD0 ledger consolidation +
  SD1 per-strategy analytics (count-only until an exit feed exists — bridge
  DEALS action = owner fork) + SD2 retire<0@50 / scale>0.5R@100 rules verbatim
  DORMANT at n=0 (honest zero).
- **SELF-IMPROVEMENT (SE)**: SE0 no retrain set (0 fills, 17d window vs 90d
  — disclosed; wf_folds machinery named); SE1 mining per prereg
  (v65_se1_prereg.json committed BEFORE run; TRACKAS-007 MINED n=0 under the
  full rule; AK cells NOT_RUNNABLE this cycle — cross-track mining = owner
  fork; N>=1000 shortfall pre-declared + disclosed as the honest result);
  SE2 LIFECYCLE LEDGER init (4 cells ALIVE; decay-retire rule verbatim; no
  decay evidence).
- **INCIDENT (disclosed)**: cold MT5 restart 19:52:57Z required mid-unlock
  (Navigator ghost panel post-SA1 window chaos); auto-login via common.ini
  (v55 AA2) worked EXACTLY as the SA0 design intended; ATS_Bridge auto-INIT
  OK from the profile; boot-durable posture re-proven under real conditions.
- **CHAOS drill (SF5)**: runner killed mid-watch => relaunched cleanly;
  state/dedup intact; the pkill self-match trap (exit 255) hit twice more and
  is now a documented rule (never combine pkill with the target name in one
  SSH command).

## 3. Blockers / owner forks (unchanged unless noted)
1. v14_retarget MISSING — **RESOLVED this cycle** (this dossier's section 2).
2. Exit capture for demo trades: bridge DEALS action (EA additive) — owner
   fork (needed for R235 PnL/R; count-only until then).
3. FX/metals m15 stores for the OTHER pass-set cells (USDJPY/XAUUSD) —
   R161-scope owner fork (this cycle repaired XAGUSD only, chosen cell).
4. Persistent one-click disable (global Options>Trade) — owner fork (wine
   menu automation failed; per-session close works and is disclosed).
5. Rubric 77.0 -> 80-85 floor: single blocker OWNER ROTATE (unchanged).
6. m15 counted-window hole [bind..12-27): backfill = owner fork (would create
   retroactively-counted candidates; R114 spirit held this cycle).

## 4. Counters (EXACT, 2026-12-29T20:13:51Z device read)
historical_replays_total_all_phases **8,125,655**; forward_demo_trades **0**;
forward_and_historical_never_summed **True**; track_b RETIRED (frozen 35).
NO orders placed this cycle; NO fabricated signals; the unlock was
cycle-scoped and re-locks at SC3.

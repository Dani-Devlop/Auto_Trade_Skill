# v65 SC2-SC3 — WATCH WINDOW RESULT + RE-LOCK (R232): 0 SIGNALS, 0 ORDERS, LOCKED

## SC2 — watch window (85 min + 55 min bounded processes, NO cron R97)

The order runner (v65_order_runner.py) evaluated every m15 bucket close from
20:00Z to 21:08Z. **Final verdict log (phase7_signal_log.jsonl, 14 lines,
archived verbatim at docs/bridge/v65_checkpoints/SC2_signal_log.jsonl):**

- 5 CONCLUSIVE engine verdicts (bucket 20:00 / 20:15 / 20:30 / 20:45 / 21:00):
  ALL `"no long signal at the just-closed bar (dirr=0)"` — the engine-exact
  chain (primitive -> bias -> range(adx) -> LEV -> bind -> fam_cond BL) ran
  on each completed bar with the broker-plane ask as the entry reference and
  produced ZERO long signals.
- 9 `"signal pending, order not placed"` verbatim lines: the store-tail
  re-check notes (the collector's 15m Yahoo poll lands the just-closed bar
  ~9 min into the next bucket — poll phase offset, disclosed) + gate-block
  notes during the runner fix iterations.
- **NO signal was ever emitted; NO order was dispatched; NOTHING fabricated.**
  `phase7_demo_trades.json` count stays 0; fwd_demo counter stays 0.

Why zero (honest, SB4-consistent): the validated cell's live cadence is rare
(WA: 59 trades / 13.8 months OOS ≈ 1 per ~5.7 days) AND the enforced D1BIAS
+ d1rng_ext gates make entries rarer still on the live plane. Zero is the
EXPECTED outcome over a 1-hour window, not a failure (SG1 rung 0).

## SC3 — re-lock executed (R232: cycle-scoped unlock, fail-safe)

The UI removal paths were blocked by the wine ghost-panel defect again
(Expert List panel opened EMPTY — screenshot evidence; the tab right-click
opens the chart menu, not a tab menu). Resolution: **cold MT5 restart
(21:14:40Z)** — the EA attach had not been written to the profile by the
ungraceful kill cycle, so the restart itself removed the V9Order session
instance. Verbatim evidence:
- experts journal 21:14:40: `ATS_Bridge: INIT OK (EURUSD,M1)` — NO V9ORDER
  bind line (contrast with the 18:28:55 attach-time bind line).
- probe 21:16:30Z: `ORDER15558: {"NO_BRIDGE":"Again"}` **DARK**;
  `DATA15557: PONG demo:true` (DATA bridge untouched).
System returned to the exact v64 RC3 locked posture: 15558 DARK, 15557
LISTEN; order path = build-only; the unlock->attach->verify->watch->re-lock
cycle is fully documented (SB/SC checkpoints + this file).

## Incidents (verbatim, all disclosed)
1. `pkill -f` self-match killed the SSH session twice (exit 255) — documented
   rule: never combine pkill with the target name in one remote command.
2. The 20:15-bucket verdict arrived ~9 min into the 20:30 bucket (collector
   poll phase) — the runner's per-bucket re-check loop handled it; no stale
   evaluation was ever counted.
3. Ghost-panel wine defect (Navigator / Expert List) — recovery = cold
   restart; documented as the standing remedy.

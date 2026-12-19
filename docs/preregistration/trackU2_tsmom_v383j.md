# Track U2 PRE-REGISTRATION — tsmom_daily D1 long + vol-percentile-40 gate (v38 3J IB1/IB3)

created_utc: 2026-12-19T14:57:00Z. Author: Dani-Devlop <214831379+Dani-Devlop@users.noreply.github.com>.
Owner words: PHASE 3J (v38) "MASSIVE MINING (200+) ... pre-reg survivors ... enqueue gate-passing";
"KEEP BAR"; "No REAL orders; no bar lowering; no fabrication; no auto-promotion; shadow rc=7".

## Provenance (traceable)

- Mining prereg: docs/preregistration/v383j_mining_prereg_ib1.json (commit 4415f38, BEFORE run, R13).
- Mining results: data/battery/v383j_ib1_results.json (2 BH-FDR survivors, verdict ENQUEUE;
  p=0.000999 each; BH-FDR q=0.10 over ALL 294 variants -> ranks 1-2 reject, math in
  3J_IB1_mining.md). Per-trade rows: data/battery/v383j_ib1_rows.npz (483,038 trades).
- Survivors = CR family (NEW primitive tsmom_daily, never mined in any prior cycle):
  config A = CRCFG-d1-long-{}-v40 (registry params VERBATIM);
  config B = CRCFG-d1-long-{"horizon_cap": 126}-v40.

## Enqueued cells (configs x G1 base-pass symbols, verbatim)

| cell | base family | params | symbol | tf | dir | entry gate |
|---|---|---|---|---|---|---|
| TRACKU2-001-TSMOML-VG40-XAUUSD | tsmom_daily__p0__R4__long | registry verbatim | XAUUSD | d1 | long | vol-pctile-40 |
| TRACKU2-002-TSMOML-VG40-XAGUSD | tsmom_daily__p0__R4__long | registry verbatim | XAGUSD | d1 | long | vol-pctile-40 |
| TRACKU2-003-TSMOML-HC126-XAUUSD | tsmom_daily__p0__R4__long | horizon_cap=126 | XAUUSD | d1 | long | vol-pctile-40 |
| TRACKU2-004-TSMOML-HC126-XAGUSD | tsmom_daily__p0__R4__long | horizon_cap=126 | XAGUSD | d1 | long | vol-pctile-40 |

- Scenario objects built EXACTLY as mining built them (reg_of: session=all, regime=any,
  intel_gate=none, bias/klass/exit_family from registry; params + tf=d1) — same eval path,
  NO re-fit, NO rule change (R15).
- Entry gate (pinned, pre-registered in the mining prereg BEFORE the run): trailing 500-bar
  percentile-40 of ATR14/price on the D1 series, current bar INCLUDED, minimum 50 obs else
  thr=0 (mining vol_pctile_threshold verbatim, no lookahead R48). Gate is ENTRY-side only;
  exits UNCHANGED (R4).

## Forward computability (IB2, verified 2026-12-19)

- D1 forward context: yah_XAUUSD_d1_context.csv.gz / yah_XAGUSD_d1_context.csv.gz — 1,900 bars
  each (>= 252 lookback + 21 skip + 500 percentile window with margin). tsmom_daily is a shared
  primitive (prim.PRIMITIVES) — already available to the executor (line: fn = prim.PRIMITIVES.get).
- Forward feed = Yahoo D1; mining feed = histdata D1 — SOURCE DIFFERENCE DISCLOSED (Track F
  m5 precedent verbatim, R9 engine-counted source = exchange).
- Warmup: U2 cells load with warmup=1200 D1 bars (>= 500 gate window + 273 momentum window).
  Warmup-entry trades are never counted (AD-017 FORWARD FILTER, engine verbatim).

## Bind / counting terms (lesson-26 mechanical bind, Track E/F/G/K/H34/L2/M/N/P/R/T/T2 precedent)

- TRACK_U2_FORWARD_START_UTC = None => UNBOUND: NOTHING counts until the first executor cycle
  AFTER this patch is observed verbatim in the device executor.log scenario-count line
  ("... U2 2 / ..." with 57 scenarios total), then the constant is set to that cycle's UTC and
  committed (two-deploy bind). Never retroactive; never summed with the historical 8,125,655.
- Scenario count: device last observed 53 (A 3 / B 14 / E 5 / F 5 / G 2 / K 2 / H34 1 / L2 1 /
  M 1 / N 1 / P 1 / R 1 / T 5 / T2 7 / C 18 — B frozen RETIRED, still listed) -> 57 post-patch.
- Verdict gates UNCHANGED: n>=30/cell + FULL B6 bar + C3 PBO-aware gate + SPRT p0=0.5/p1=0.55
  (autofire R50 — fires ONLY on live cross; never pre-applied). No promotion (R25). No REAL
  orders (R1). rc=7 shadow LOCKED (R52). counters monotonic, fwd_demo=0.

## Honesty

- Enqueue is a PREREGISTERED rule outcome (v383j prereg enqueue_rule), not a new decision.
- Regime-artifact caveat carried verbatim from 3J_IB1_mining.md (metals bull 2024-2025; forward
  SPRT judges; enqueue != promotion).
- Gate U2 cells carry their own counters namespace; A/B/E/F/G/K/H34/L2/M/N/P/R/T/T2/C untouched.

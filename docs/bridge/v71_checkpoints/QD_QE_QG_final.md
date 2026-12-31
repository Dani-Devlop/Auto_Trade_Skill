# v71.2 QD+QE+QG — LEARNING / SCIENCE / FINAL (2026-12-31T00:4xZ)

## QD learning + repair + mining
- QD0 POST-MORTEM: n/a this cycle — zero paper losses (no fills; verbatim signal-pending ruling); anatomy queue empty
- QD1 repair-first: v712_repair_ladder selected 62 FAIL cells from the newest WF plane; 0 attempts — ALL already covered by the v68-era repair ledger (ME: 42 promoted / 55 exhausted; R242 idempotence skip). No NEW repairables pre-mining; zero delete everywhere. Post-mining FAILs feed the next repair cycle.
- QD2 mining +2000: PREREG-FIRST committed (sha16 d1d0e4d4c86991be; deterministic seed-712; excludes all 15,134 existing ids; bar gate unchanged; BH-FDR family gate + PBO/SPA on promotes preregistered). Eval ran budget-bounded (25min): 1,152+ evals, 48 series-missing (crypto m30, disclosed), **bar-passers 0 so far (honest interim)**; run is RESUME-SAFE (done-set skip) and continues next cycle to the remaining ~850 cells
- QD3 retire/scale rules: retire expectancy<0 @50 = n/a (no fills); scale @100 = n/a; learning ledger updated (this file + QD2 prereg); Learned4BookAfterBackTest.md accrual note: no new loss-anatomy entries this cycle

## QE progress science (validated-only, R148)
- QE0 ensemble: ZERO validated components (no promoted-this-cycle performers; honest zero)
- QE1 decay monitor: armed; live-vs-shadow divergence n/a (no fills) — watcher/engine carry the loci
- QE2 defenses: carried stricter-only; news-veto fail-closed carried; on-chain confluence crypto forward-only carried
- QE3 portfolio/risk: REFUSE governing (CAPITAL locked); PBO/SPA re-run on new promotes: none (no promotes)

## QG scorecard + forks
- deps DEPS_OK | LFS/binaries repaired+verified | terminal+investor-login OK | bridges PONG FAIL (EA attach impossible on host — wine 4.0.3 charts broken; 10.7/11.21 crash; disclosed) | engine ALIVE | dispatcher ACTIVE (12x signal-pending) | watcher RE-ARMED | counters restored exact (fwd_demo=0) | stores warmup 199+2 | tests 947/0 | audit seq164 verified | rubric 77.0 UNCHANGED | fill ruling: "signal pending, order not placed" | MT5 trade-pw stale (owner asked)
- FORK TABLE (evidence+risk; NO auto-decide): KEEP-PAPER-ARMED (default: engine/watcher/dispatcher continue 24h; fills await bridge fix + trade pw) / DEVICE-STACK-FIX (newer wine build that survives kernel 6.18-musl, or glibc host — unblocks EA+bridges+fills; risk: none to science) / SCALE_UP_ACK (premature: 0 fills) / ROTATE (recommended: chat-exposed GH/TG/MT5-trade secrets) / RE-LOCK (returns rc=7 posture; loses dispatcher rung) / ACCEPT_HONEST_ZERO / STOP_CAMPAIGN
- day-30 contingency: if no trade-pw + no bridge fix by 2027-01-30, counters remain exact-frozen (fwd_demo=0) and the +2000/next batches continue sandbox-side (R97 no scheduled tasks; owner words govern all transitions)
- STOP after this commit: resume-safe checkpoints throughout (mining eval continues detached, budget-stop resume next cycle)

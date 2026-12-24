# PHASE 4C (v47.1) — 00 ADJUDICATION, INDEX & INVARIANTS

**Phase**: PHASE 4C (v47.1), self-label "Supersedes v47" | **Cycle-1**
**Generated**: 2026-12-24T21:30Z+ (sandbox, fresh device probes 21:25:38Z / 21:26:55Z / 21:23:37Z counters)
**Auditor**: Dani-Devlop (agent, sandbox + device key-auth SSH)

## 0.1 Version/content adjudication (3N redelivery precedent R10/R13)

- Self-label `PHASE 4C (v47.1)` collides with the existing `docs/bridge/v47_checkpoints/` cycle (UA..UJ, 9 files, earlier cycle). **Content is NEWEST** (carries v54.1-lineage state: MT5 demo-CONNECTED, EA attached+green, sustain BOTH legs MET, portfolio REFUSE p_ruin 0.9092, A PRESTAGED-REJECT, rc7) => treated as a NEW mission set EFFECTIVE; **no state rollback, no research re-runs** (R10/R13); all cycle-1 artifacts written to `docs/bridge/v47_checkpoints/4C_/` (this directory) per 3N/3H checkpoint-collision precedent. UA..UJ artifacts untouched.

## 0.2 Carried-state deltas — message vs repo/live truth (repo wins, verbatim disclosure)

| Item | Message says | Repo/live fresh truth | Disposition |
|---|---|---|---|
| composition | 338 (AJ9+AK29+AO19+AQ1+AD2+S3 bound) | **378** (breakdown 00.4; AJ9+AK29+AO19+AQ1+AD2 + AS18/AT2/AU1/CS18/BE1 3/DA17/DB20 bound) | message snapshot predates v52.1 ZB + v54.1 ZC/ZD binds; NEWER wins, no rollback |
| tests | 667/0 | **713/0** (v54.1 ZJ1, 256.19s) | newer wins; re-run fresh this cycle (SJ1) |
| audit chain | 116 | **129 rows device-side** (`/root/ats/data/forward/audit/v36k_ledger.jsonl`, seq 0..128) | newer wins; chain verified SC1 |
| A-017853 | n=21 dd28.25 | **n=22** dd 28.25% wr .5455 pf .7657 expR −.3785 | accrued +1; PRESTAGED-REJECT armed |
| K-002 | n=15 | **n=17** wr .4118 pf .9601 expR −.034 dd 8.33 | accrued +2 |
| H34 | n=9 | **n=9** wr .5556 pf 1.2152 expR +.129 dd 5.29 | unchanged |
| rubric | 93.0 | 93.0 campaign / 88.5 standalone (v54.1 ZJ3 disclosure carried) | unchanged |

## 0.3 SA0/SA1/SA2 adjudication — BIND AS/AT/AU ALREADY EXECUTED

Owner words `BIND AS` / `BIND AT` / `BIND AU` were delivered in the v52.1 message (2026-12-24) and the binds were **executed, observed and pinned** that cycle:

- `TRACK_AS_FORWARD_START_UTC = "2026-12-24T11:05:24Z"` (v52 ZB0, executor line 584; lesson-26 mechanical bind; trades counted ONLY from that instant R114)
- `TRACK_AT_FORWARD_START_UTC = "2026-12-24T11:05:24Z"` (v52 ZB1, line 596)
- `TRACK_AU_FORWARD_START_UTC = "2026-12-24T11:05:24Z"` (v52 ZB2, line 611; meta_label_lr_v51 pinned weights, no on-device fit)
- Spec sha16s (repo): AS `c8939121535e2e80`, AT `e9ce7255136a4c21`, AU `2ecb5b40d776eafe`
- Cell counts: **AS 18 / AT 2 / AU 1** (message said 12/12/12 — stale-hypothetical; actual committed specs govern, disclosed verbatim)
- Therefore mission SA0/SA1/SA2 disposition = **VERIFY, not re-bind** (re-patching would violate monotonic/idempotent discipline; nothing to activate). Verification evidence: SA checkpoint.

## 0.4 Composition 378 — exact breakdown (device counters.json scenarios_meta, 21:23:37Z)

A3, AA10, AB1, AC25, AD2, AG3, AJ9, AK29, AO19, AQ1, AS18, AT2, AU1, B0(RETIRED frozen 35 not in composition), BE1 3, C16, CS18, DA17, DB20, E5, F5, G2(RESEARCH, excluded from counted verdicts), H34 1, K1, L2 1, M1, N1, P1, R1, T5, T2 7, U2 4, V46, W37, X2, Y59, Z2 = **378**.

## 0.5 Fresh device health (probe evidence, 2026-12-24T21:23-21:27Z)

- collector_heartbeat 21:23:30Z (cycle 146s, backfills 21, t3_admitted AAVEUSDT/HBARUSDT/PEPEUSDT/UNIUSDT/XLMUSDT); forward_service_heartbeat 21:23:37Z collector_rc 0 / executor_rc 0 / degraded false / cycles 30 / mode "PAPER (research, V8) — no order code"
- kill_switch inactive (owner clear 2026-12-23 verbatim carried; r53 build-only note intact)
- device repo HEAD `29ee245` == origin/main == sandbox clone (parity)
- audit ledger device: 129 rows; counters: fwd paper 23 (wr .6957 pf 2.1182 expR +.8162 dd 1.34% @3k rung), demo 0, hist 8,125,655 never_summed=true
- selfcheck_latest.json STALE (2026-12-17T21:53:57Z — pre-reseed-era file; disclosed verbatim; superseded by fresh heartbeats + probes above; fix filed SI/SE)

## 0.6 Invariants carried this cycle

counters monotonic (idempotent recompute) | historical 8,125,655 NEVER summed with forward (never_summed=true verified) | pass-set=0 | demo orders never enabled | rc=7 LOCKED | no auto-promotion | no bar lowering | no scheduled tasks (R97) | secrets never printed/committed | prereg-first for every research run (R13) | fire-on-live-cross only (R50) | accrual-ONLY binds (R158) | STOP after cycle-1.

## 0.7 Mission index (SA..SJ → checkpoint files)

| Mission | Checkpoint | Disposition summary |
|---|---|---|
| SA0-SA2 binds AS/AT/AU | SA_binds_verification.md | ALREADY BOUND v52.1 (verified fresh; pins/sha/monotonic/parity) |
| SA3 accrual-max | SA_binds_verification.md §4 | T3+multi-symbol uplift measured from heartbeats/logs |
| SB1-SB2 monitor+focus | SB1_SB2_gate_monitor.md | 0 active@30; near-cells focus incl. NEW frontier C-022775 |
| SB3 prebuilt dossiers | SB3_SB4_SB5_first_confirm.md | machinery armed; NO FIRE |
| SB4 first-confirm push | SB3_SB4_SB5_first_confirm.md | **NO FIRE** (0 active@30 honest) |
| SB5 A prestaged-reject | SB3_SB4_SB5_first_confirm.md | armed at n≥30 (n=22, dd 28.25>15) |
| SC0-SC5 | SC0_predemo_gate.md, SC1..SC5 evidence | gate re-verified fresh |
| SD1-SD5 | SD_portfolio_risk_unlock.md | ledgers/HRP/ruin MC/unlock/PBO-SPA/costs |
| SE1-SE5 | SE_guards_ops.md | red-team/chaos/decay/data/broker/gov |
| SF1-SF5 | SF_research_expansion.md | mining prereg-first, honest zeros |
| SG1-SG5 | SG_book_strategies.md | 11 book strategies + hybrids + taxonomy |
| SH1-SH8 | SH_engineering_analytics.md | perf/memory/latency/throughput + analytics |
| SI1-SI5 | SI_docs_owner.md | runbooks/forks/contingency/brief/dashboard v4 |
| SJ1-SJ5 | SJ_final.md | tests/rubric/push-gate/audit/forks/FINAL |

## 0.8 Honest gaps declared up front

1. **First-confirm NO FIRE** (0 active@30) — expected; ETAs in SB checkpoint; earliest possible first-confirm now **≈2026-12-29 (Track C V10-022775)**, then K-002 ≈2026-12-31.
2. **pass-set=0** — demo orders owner-gated (CONNECT MT5 word never delivered); R165(c) FAIL persists.
3. **No REAL demo fills** — cost calibration from real fills impossible; proxy+shadow TCA carried.
4. **Owner word AUTONOMOUS DEMO absent** — R165(n) FAIL persists.
5. PRE-DEMO GATE therefore remains **BLOCKED** (SC0 fresh verdict; blockers enumerated; honest ETA).

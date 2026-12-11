# PHASE 2H-v13 PRE-REGISTRATION — THREE-TRACK FORWARD CONFIRMATION

> **DOCUMENT STATUS (2026-12-12):** RENDERED FROM THE COMMITTED JSON OF RECORD.
> The of-record artifact is `data/preregistration/prereg_v13.json`
> (content_sha256_12 `8b93a301425c`, committed in `b96eca3` at
> `2026-12-11T17:27:44Z`, BEFORE any forward trade). The
> `docs/preregistration_2H_v13.md` file referenced by task.md 2H.P was never
> committed before that session ended; this file was regenerated 2026-12-12
> from the committed JSON byte-for-byte in content. Nothing in this document
> is a new decision; every value below is copied from the committed JSON.
> Enforced by `tests/test_preregistration.py`.

- **version:** 2H-v13
- **preregistered_utc:** 2026-12-11T17:27:44Z
- **committed_before_any_forward_trade:** true
- **ad_ref:** AD-017 (appended to docs/decisions.md; see AD-017 item 5 recording note)

## MT5 route status (committed)

| field | value |
| --- | --- |
| status | **BLOCKED-M7** |
| verbatim_log | docs/reports/phase2h_mt5_install.md (evidence-status reconstruction, 2026-12-12) |
| consequence | A/B/C continue on REPLAY-PAPER; forward counters stay 0; >=10,000 forward demo trades start only after a real demo connection; NEVER faked |

## Track A — FULL B6 bar UNCHANGED (live-reachable)

| field | value |
| --- | --- |
| K | 1 |
| family_id | pullback_ma__p1__be1r_t__long |
| rung_frac | 0.001 (0.10% per trade) |
| user_cap_frac | 0.01 |
| rung_provenance | owner words v13 '@0.10% rung'; validity: below v11 maxDDok 0.0016 exact-walk headroom (data/battery/v11_sizing_ladder.json), DD<=15% at rung by exact-walk monotonicity (AD-016) |
| bar | FULL B6 bar UNCHANGED (WR>=0.55, PF>=1.5, DD<=15 at rung, costs incl + 2x, >=200 occ, >=2 syms, >=2 regs) |
| N_confirm | 1 |
| dsr_rule | PSR at N=1 on FORWARD returns only; historical DSR at N=1 forbidden (AD-017) |
| live_gate | owner words CONNECT LIVE / AUTONOMOUS LIVE per ladder; Track A pass-set only |

### Pre-registered cells (must exist in data/scenarios/registry_v10.json)

| cell id | symbol | tf | session | regime | intel_gate | cot_currency |
| --- | --- | --- | --- | --- | --- | --- |
| V10-017850 | XAGUSD | h4 | all | all | CGATE | XAG |
| V10-017900 | CHFJPY | h4 | kill_ny | all | CGATE | JPY |
| V10-017853 | XAUUSD | m15 | kill_ny | all | none | — |

### Evidence pool (historical, v11 artifact — NEVER counted as forward)

n=1361, WR=0.576, PF=1.9216, exp_R=1.1193 — source data/battery/v11_sizing_ladder.json

### Engine-semantics disclosures (pre-registered, part of the rule definition)

1. engine builds EMA20/50/200; primitive reads ind['ema20'] -> effective trend filter is EMA20 despite registry label trend_ema=25; p1 = flip:false
2. be1r_t: breakeven at +1R MFE, 24-bar time stop, 400-bar cap, NO TP (registry tp_r inert for be1r_t)
3. stop = signal_bar_extreme (signal-bar low - 0.1*ATR14), fallback 1.5*ATR, LEV_CAP 10.0 skip
4. session kill_ny = entry-bar UTC hour in [12,15)
5. CGATE: side*z>0 on trailing-52w TFF leveraged-money z (+4d release lag); absent currency = no-op for that trade

### Pre-written retirement conditions (R1–R6, fixed at pre-registration)

- R1: fwd>=200 AND PF<1.0
- R2: fwd>=200 AND WR<0.45
- R3: forward DD (exact walk at rung) > 15%
- R4: PF at 2x measured costs < 1.2 on >=200 fwd trades
- R5: cell fwd n>=100 AND WR<0.40 retires cell; family retires at 2/3 cells
- R6: rule-violation loss -> trade invalidated, runner fixed before further trades

## Track B — RELAX WR40 bar (owner-gated, live-reachable ONLY via owner words)

| field | value |
| --- | --- |
| K | 2 |
| candidate_slots | **AWAITING-OWNER-NAMES** |
| reason | v13 says 'owner-named high-R candidates' but names none; agent must not self-select into a live-reachable track |
| bar | RELAX WR40 (WR>=40, R:R>=3, PF>=1.5, DD<=15 at chosen rung, costs incl, >=200 occ, >=2 syms, >=2 regs) |
| N_confirm | 2 |
| dsr_rule | DSR at N=2 on FORWARD returns only |
| registry_file | data/preregistration/trackb_registry.json (slots_total=2, slots_filled=0) |
| live_gate | owner words PROMOTE RELAXED only; never auto-live; never mixed with Track A |

## Track C — research-only (NEVER live-reachable)

| field | value |
| --- | --- |
| type | research-only |
| universe (top-5 PF families by n>=200, docs/reports/phase2f_sizing.md proposal table) | squeeze_break__p1__mm__long, vol_breakout_lowvol__p0__R3__long, sr_test_hold__p1__be1r_t__long, profile_extreme_fade__p1__be1r_t__long, round_number_fade__p0__be1r_t__long |
| log_file | docs/research/track_c_log.md |
| never_enters_pass_set | **true** (enforced by tests/test_preregistration.py) |

## Counters at pre-registration (separate counters, never summed)

- forward_demo_trades: **0**
- replay_paper_trades: 0 at prereg time (18,626 recorded later by the committed 2H.F batch-1 report; still NEVER forward)
- forward_and_replay_never_summed: true

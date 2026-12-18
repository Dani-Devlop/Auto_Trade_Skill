# v40 BA5 — STATISTICAL POWER & TIMELINE (R39) (checkpoint)

- Artifact `data/battery/v40_ba5_power.json`; script `scripts/v40_ba5_power.py`. Confirm bar UNCHANGED (KEEP BAR): WR>=55% AND PF>=1.5 AND DD<=15% at rung. Method: MC bootstrap 20k draws, seed 1234, power>=0.80; tiers declared in-script. Cadence measured over 5.53d since forward_start.

## THE OWNER TIMELINE TABLE (honest ETAs from 2026-12-18)

| candidate | track | n fwd | cadence (/d) | required N | ETA | classification |
|---|---|---|---|---|---|---|
| V10-017853 | A | 11 | 1.99 | INF (expR -1.96R) | verdict n=30: **2026-12-28** | **HOPELESS-negative** — auto-REJECT stands, checkpoint due ~12-28 |
| V10-024378 | E | 5 | 0.90 | INF (expR -0.71R) | verdict n=30: **2027-01-15** | HOPELESS-negative at observed effect |
| TRACKF-003 PEF CHFJPY | F | 2 | 0.36 | 30 | **2027-03-11** | UNDERPOWERED |
| TRACKF-005 PEF USDJPY | F | 2 | 0.36 | 30 | 2027-03-11 | UNDERPOWERED |
| TRACKK-001 ML SHORT XAU | K | 1 | 0.18 | 30 | **2027-06-02** | UNDERPOWERED |
| TRACKH34-001 REGDIV XAG | H34 | 2 | 0.36 | 30 | 2027-03-11 | UNDERPOWERED |
| TRACKG-001 ML XAU | G | 0 | 0.00 (drought) | 30 | — | DATA-STARVED (0 entries post-bind; keep-rate drought) |
| TRACKG-002 ML XAG | G | 0 | 0.078 | 30 | **2028-01-06** | HOPELESS (>180d) |
| Track T 001-012 (queued) | T | 0 | 0.07-0.20 | 30 | 2027-05..2028-02 | 3 UNDERPOWERED / 9 HOPELESS at per-cell gate |
| TRACKP-001 LL2 XAU | P | 0 | 0.18 | 30 | 2027-06-03 | UNDERPOWERED |
| TRACKR-001 LL2 XAG | R | 0 | 0.10 | 30 | 2027-10-02 | HOPELESS (borderline) |
| TRACKL2-001 HTF XAU | L2 | 0 | 0.98 (upper bound) | 30 | 2027-01-18 | UNDERPOWERED |
| TRACKM-001 RNG2 XAU | M | 0 | 0.35 (upper bound) | 30 | 2027-03-14 | UNDERPOWERED |
| TRACKN-001 COT XAG | N | 0 | 1.07 (upper bound) | 30 | **2027-01-15** | VIABLE-by-cadence — BUT gate stands down while COT z<0 (documented); effective ETA unknown |

## Reading (research; no bar lowering; no auto-retire)
1. **The binding constraint is cadence, not effect size**, for everything except A/E (whose observed forward effects are NEGATIVE — no amount of waiting confirms them at the bar; A's auto-REJECT at n=30 fires ~2026-12-28 on current cadence).
2. Track T queue cells: 12 survivors but per-cell verdicts need 2027-05..2028-02 at engine-exact cadences. The one-cell-per-family dedup policy from AE4 is available to prune the queue before device sync — OWNER FORK (BA9/BA10).
3. G is the worst drought: XAU cell 0 entries post-bind, XAG 0.078 kept-trades/day → verdict ~2028. BA9 fork.
4. N is cadence-viable in the proxy but its gate stands down by design while COT z<0 — honest ETA unknown.
5. Required-N is the FLOOR (per-cell verdict gate n=30); power>=0.80 to actually CONFIRM at the bar requires more when the true effect is near the threshold — that is why A/E show INF (negative effects never confirm).

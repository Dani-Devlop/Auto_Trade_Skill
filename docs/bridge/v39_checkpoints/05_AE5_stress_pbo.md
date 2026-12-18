# v39.1 Checkpoint 05 — AE5 G/L2 + COT-dep STRESS/PBO RE-RUN on corrected COT

Generated: 2026-12-18. Script `scripts/v39_ae5_stress_pbo.py`; artifact
`data/battery/v39_ae5_stress_pbo.json`. Pre-declared HOLD rule carried verbatim from v28.1 D6:
PF >= 1.5 AND expR > 0.

## COT-dependency proof (structural, grep-verified in executor code)

| Track | Feature inputs | COT input? | Effect of the corrected COT |
| --- | --- | --- | --- |
| G (meta-label) | ADX14 bucket, session bucket, ATR14/ATR100, h1 EMA50 slope, RSI14 bucket | **NO** | Cannot change G evidence; v37 family PBO 0.705 and R14 rider (n>=300 + deflated) stand UNCHANGED |
| L2 (HTF overlay) | h1 EMA50 slope sign | **NO** | Cannot change L2 evidence; v38 PARTIAL verdict (stability not proven at n=147) stands UNCHANGED |
| N (CGATE) | COT z-alignment directly | **YES** | Re-run below on the fresh panel |

## Track N stress re-run (base V10-024378 + CGATE, fresh panel sha16 70d7844e8e87331d)

| Shock | n | PF | HOLD? |
| --- | --- | --- | --- |
| S0 gated base | 110 | 5.3889 | YES (reproduces the frozen prereg number exactly) |
| S1 cost 0.5x | 110 | 5.5269 | (supplementary leg) |
| S1 cost 2x | 110 | 5.1059 | YES |
| S1 cost 3x | 110 | 4.8180 | YES |
| S2 slip 1 bps/side | 110 | 5.3119 | YES |
| S2 slip 3 bps/side | 110 | 5.1610 | YES |
| S3 gap 5% bars | 98 | 5.9826 | YES |
| S4 latency 1 bar | 110 | 2.0257 | YES |

- Every pre-declared stress leg holds. The latency shock is the sensitive one (PF 5.39 → 2.03,
  a 62% decay) — recorded verbatim for the promotion dossier's execution-risk section.
- Note: forward Track N currently accrues 0 trades (z<0 stand-down regime, AE1 probe) — the
  stress table characterizes the gated OOS set, not the forward cell.

## AE4 survivor supplementary stress

Deferred with disclosure (artifact records SKIPPED_NOT_RECONSTRUCTED_HERE): the frozen mining
gate ALREADY includes cost-2x + shuffle legs per survivor; adding slip shocks would require
re-deriving each survivor's keep-mask through the miner (available via `v39_ae4_mine.py` rerun)
— scheduled as tooling under AE7/AG3 rather than inline reconstruction.

## Honesty

No bar lowered; HOLD rule pre-declared (v28.1); no promotion; PASS SET=0. The G PBO 0.705 and
L2 PARTIAL figures are NOT refreshed by this run — they are carried with their original
methodology labels (v37 HPO nested-CV PBO; v38 walk-forward stability), now with an explicit
COT-independence proof attached.

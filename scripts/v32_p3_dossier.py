#!/usr/bin/env python3
"""v32.1 P3 — PROMOTION DOSSIER AUTO-BUILDER (owner word BUILD PROMOTION DOSSIER LOCKED).

For any candidate that passes FULL B6 + C3 PBO-aware gate, this builds the complete
promotion dossier in docs/dossiers/<cell>_dossier.md:
  StrategyAfterPassedBackTest row (pre-formatted), stress attach (D6-style S1-S5),
  sizing recommendation (C4 tail math + rung ladder), runbook (demo first, R11),
  retirement conditions (P1 SPRT reject / DD breach / n-gate), version bump note.
MOCK-TESTED on a dry-run candidate (labeled DRY-RUN, NOT a pass claim). rc=7 unchanged.
Usage: v32_p3_dossier.py --dry-run V10-024378 | --candidate <id> (only after gate PASS).
"""
import argparse, json, pathlib, time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
DOSS = ROOT / "docs" / "dossiers"

TEMPLATE = """# PROMOTION DOSSIER — {cell}

Generated {utc} by v32_p3_dossier.py. **STATUS: {status}**
Gate evidence attached: {gate_evidence}

## 1. Identity
- cell: `{cell}` ({symbol} {tf}, family `{family}`, track {track})
- forward window: since {bind} (lesson-26 mechanical bound)
- forward n at dossier time: {n} (verdict gate needs n>=30/cell; promotion needs the C3 bar)

## 2. FULL B6 bar re-measured at stop time (NO relaxation, R10/R24)
- [ ] WR >= 0.55 (measured: {wr})
- [ ] PF >= 1.5 (measured: {pf})
- [ ] DD <= 15% @0.10% rung incl. costs (measured: {dd_pct}%)
- [ ] costs included (CostEngine pay-side; funding where applicable)
- [ ] n >= 30/cell minimum {min_n_ok}

## 3. C3 PBO-aware promotion gate
- set-level PBO: {pbo} (PBO>0.5 => strict bar: n>=300 + PSR>=0.95@N=1 + >=3 positive OOS
  sub-periods + stress attach)
- deflated Sharpe / PSR: {dsr_line}
- stress attach (S1 cost 0.5/2/3x, S2 slippage 1/3bps, S3 bar-gap, S4 latency, S5 regime): {stress_line}

## 4. Sequential confirmation (P1) — the acceleration record
- SPRT status at stop: {sprt_status}
- alpha 0.025/leg, beta 0.20/leg; CONFIRM required BOTH legs + DD bar; effect bar NOT relaxed.

## 5. Sizing (C4 REAL-tail math; sizing is the ONLY tail path — R15 no exit change)
- measured tail: p5 {p5_R}R, worst {worst_R}R (source: {tail_source})
- rung ladder: 0.10% default; worst-trade equity impact at 0.10% = {worst_eq_pct}% (intentional
  daily-halt trip if >1%); ladder alternatives 0.25/0.5/0.75/1.0% only with ruin-gate
  P(DD>=15%) <= {ruin_bar}% per H2 verdict table
- portfolio allocation: only-validated-edges corr-adjusted (H6 gate); cap per cell 1/3 of
  risk budget until >=3 validated cells

## 6. Demo runbook (R11 DEMO before LIVE; kill-switch armed)
1. owner word CONNECT MT5 unlocks demo (pass-set>0 prerequisite ALREADY required)
2. v28_demo_ops pre-trade checklist (spread caps FX 1.5/2.5, XAU 4.0, XAG 8.0 bps;
   daily-loss headroom 1%; max open 3)
3. kill-switch harness one-command HALT+FLATTEN-ALL; tamper-evident journal
4. demo soak >= 2 weeks or >= 30 demo trades before any LIVE word

## 7. Retirement conditions (pre-committed)
- P1 REJECT leg-cross (alpha-controlled) -> retire verbatim, ledger anatomy auto-append
- forward DD > 15% at any evaluation -> retire
- pre-registered effect bar re-measure at stop fails -> retire (no bar lowering)
- Track F-style underpower (projected n200 > 180d) -> owner fork (R22)

## 8. Version bump + files on promotion (H10)
- StrategyAfterPassedBackTest.md: append row + block + stress + sizing
- PASS SET 0 -> 1 (test_validated green); README version bump; push; THEN demo unlock
"""


def build(cell, status, meta, gate_evidence="pending", dry_run=True):
    DOSS.mkdir(parents=True, exist_ok=True)
    txt = TEMPLATE.format(
        utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        cell=cell, status=("DRY-RUN (mock — NOT a pass claim)" if dry_run else "GATE-PASSED — pending owner words"),
        gate_evidence=gate_evidence,
        symbol=meta.get("symbol", "?"), tf=meta.get("tf", "?"), family=meta.get("family", "?"),
        track=meta.get("track", "?"), bind=meta.get("bind", "?"),
        n=meta.get("n", 0), min_n_ok="YES" if (meta.get("n") or 0) >= 30 else "NO (VARIANCE)",
        wr=meta.get("wr", "—"), pf=meta.get("pf", "—"), dd_pct=meta.get("dd_pct", "—"),
        pbo=meta.get("pbo", "pending C3 measurement"), dsr_line=meta.get("dsr", "pending"),
        stress_line=meta.get("stress", "pending D6-style suite"),
        sprt_status=meta.get("sprt", "pending (P1 engine per fetch)"),
        p5_R=meta.get("p5_R", "—"), worst_R=meta.get("worst_R", "—"),
        tail_source=meta.get("tail_source", "forward npz at n>=30"),
        worst_eq_pct=meta.get("worst_eq_pct", "1.66 (battery D1 worst -16.60R at 0.10%)"),
        ruin_bar=1.0)
    out = DOSS / ("%s_dossier.md" % cell)
    out.write_text(txt)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run")
    ap.add_argument("--candidate")
    a = ap.parse_args()
    if a.dry_run:
        # pull the candidate's real forward aggregates from the last fetched cells state
        last = {}
        for line in (ROOT / "data/forward/cells_v14.jsonl").read_text().splitlines()[-4000:]:
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("scenario"):
                last[d["scenario"]] = d
        c = last.get(a.dry_run, {})
        out = build(a.dry_run, "DRY-RUN", {
            "symbol": c.get("symbol"), "tf": c.get("tf"), "family": c.get("family_id"),
            "track": "track_e" if a.dry_run.startswith("V10-024") else "?",
            "bind": "2026-12-16T21:29:11Z", "n": c.get("n"), "wr": c.get("win_rate"),
            "pf": c.get("profit_factor"), "dd_pct": c.get("max_dd_pct"),
            "sprt": "P1 status: HOLD (n<30 floor) per v32_p1_sequential_status.json"},
            gate_evidence="DRY-RUN demo of the builder; no gate pass implied")
        print("DRY-RUN dossier written:", out)
        return 0
    if a.candidate:
        raise SystemExit("REFUSING: promotion dossiers are built ONLY after FULL B6 + C3 gate "
                         "PASS is verified from committed artifacts (no pass exists; PASS SET=0). "
                         "This refusal is the builder's locked behavior (R16).")
    print("usage: --dry-run <cell>")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""v24 Y5 — PROFITABLE-TRADE ANATOMY (bounded, artifact-traceable).

Corpora (both committed, separate counters, NEVER summed for promotion):
  A) TRADE-LEVEL: data/forward/trades/*.npz — real FORWARD trades (Track C
     research series; Track A/B have 0 forward trades today). 14-col schema
     of v10_battery.metrics_and_save: [ts_in, side, entry, ex, gross, c,
     net, net_r, hold, risk_ret, ts_out, hour_in, reg, is_oos].
  B) SCENARIO-LEVEL: data/battery/v10_cells.jsonl — all committed battery
     rows (8,125,655 historical replays behind them; aggregates only).

Honest limitations (disclosed in the doc):
  - historical trade-level corpus unavailable in this environment (V1:
    bars/trades VPS-local; only forward trades npz present);
  - MAE/MFE, VWAP/EMA distance, candle-pattern features are NOT in the
    trade tuple schema -> not fabricated;
  - trade-level n=50 -> LOW POWER, buckets need n>=8 to be reported.
"""
import json
import os
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(os.environ.get("ATS_REPO", "/home/z/my-project/repo-work/Auto_Trade_Skill"))
OUT_MD = ROOT / "docs" / "research" / "profitable_trade_anatomy.md"
OUT_JSON = ROOT / "data" / "research" / "profitable_trade_anatomy.json"

SESSIONS = [("asia", 0, 8), ("london", 8, 13), ("overlap", 13, 17), ("ny", 17, 21), ("late", 21, 24)]
WEEKDAY = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
REG_TAG = {0.0: "mixed(20-25)", 1.0: "trend(>=25)", 2.0: "range(<20)"}


def session_of(h):
    for name, a, b in SESSIONS:
        if a <= h < b:
            return name
    return "?"


def trade_level():
    tdir = ROOT / "data" / "forward" / "trades"
    import numpy as np
    rows = []
    for f in sorted(tdir.glob("*.npz")):
        d = np.load(f)
        A = d["trades"]
        sid = f.stem
        for r in A:
            rows.append({"scenario": sid, "ts_in": r[0], "side": r[1],
                         "entry": r[2], "net_r": r[7], "hold": r[8],
                         "risk_ret": r[9], "ts_out": r[10],
                         "hour": int(r[11]) % 24, "reg": REG_TAG.get(r[12], "?%s" % r[12]),
                         "is_oos": r[13]})
    return rows


def qtag(x, qs):
    for i, q in enumerate(qs):
        if x <= q:
            return "q%d" % i
    return "q%d" % len(qs)


def lifts(rows, keyfn, min_n=8):
    g = defaultdict(list)
    for r in rows:
        g[keyfn(r)].append(r["net_r"])
    out = {}
    import numpy as np
    base = float(np.mean([r["net_r"] for r in rows]))
    for k, v in sorted(g.items()):
        if len(v) < min_n:
            continue
        out[k] = {"n": len(v), "wr": round(float(np.mean(np.array(v) > 0)), 3),
                  "exp_R": round(float(np.mean(v)), 4),
                  "lift": round(float(np.mean(v)) - base, 4)}
    return out, base


def main():
    import numpy as np
    fwd = trade_level()
    res = {"trade_level": {"n": len(fwd)}, "scenario_level": {}}

    lines = ["# Profitable-Trade Anatomy (v24.1 cycle-1)",
             "",
             "Generated corpora, separate counters, never summed with each other or with",
             "the historical 8,125,655 replays for promotion purposes.",
             "",
             "## A) Trade-level: FORWARD trades (real forward data)",
             ""]

    if fwd:
        rs = np.array([r["net_r"] for r in fwd])
        wr = float((rs > 0).mean())
        gw = float(rs[rs > 0].sum()); gl = float(abs(rs[rs <= 0].sum()))
        pf = gw / gl if gl > 0 else 999.0
        holds = np.array([r["hold"] for r in fwd])
        costs = np.array([r["risk_ret"] * 0 + 1 for r in fwd])  # placeholder guard
        res["trade_level"].update({"wr": round(wr, 4), "pf": round(pf, 4),
                                   "exp_R": round(float(rs.mean()), 4),
                                   "hold_bars_mean": round(float(holds.mean()), 1),
                                   "hold_bars_p50": float(np.median(holds)),
                                   "win_R_p50": float(np.median(rs[rs > 0])) if (rs > 0).any() else None,
                                   "loss_R_p50": float(np.median(rs[rs <= 0])) if (rs <= 0).any() else None,
                                   "scenarios": sorted({r['scenario'] for r in fwd})})
        lines += [
            "- n=%d (scenarios: %s)" % (len(fwd), ", ".join(sorted({r['scenario'] for r in fwd}))),
            "- WR=%.3f  PF=%.4f  exp_R=%.4f  mean hold=%.1f bars" % (wr, pf, rs.mean(), holds.mean()),
            "- winner R p50=%.3f | loser R p50=%.3f" % (
                res["trade_level"]["win_R_p50"] or 0, res["trade_level"]["loss_R_p50"] or 0),
            "- CROSS-CHECK vs counters.json track_c_metrics (n=50 wr=0.36 pf=0.5842 exp_R=-0.7064):",
            "  recomputed wr=%.4f pf=%.4f exp_R=%.4f -> %s" % (
                wr, pf, rs.mean(),
                "MATCH" if (abs(wr - 0.36) < 0.02 and abs(pf - 0.5842) < 0.05 and abs(rs.mean() - (-0.7064)) < 0.05) else "DIFFERS (disclose)"),
            ""]

        # features
        hq = list(np.quantile(holds, [0.25, 0.5, 0.75]))
        rq = list(np.quantile([r["risk_ret"] for r in fwd], [0.25, 0.5, 0.75]))
        feats = {
            "session_utc": lifts(fwd, lambda r: session_of(r["hour"])),
            "weekday": lifts(fwd, lambda r: WEEKDAY[int(r["ts_in"] // 86400) % 7]),
            "hold_quartile": lifts(fwd, lambda r: qtag(r["hold"], hq)),
            "risk_frac_quartile": lifts(fwd, lambda r: qtag(r["risk_ret"], rq)),
            "regime_adx": lifts(fwd, lambda r: r["reg"]),
            "hour_bucket_6h": lifts(fwd, lambda r: "h%d" % ((r["hour"] // 6) * 6)),
        }
        res["trade_level"]["features"] = {k: v[0] for k, v in feats.items()}
        res["trade_level"]["base_exp_R"] = float(rs.mean())
        lines += ["### Per-feature expectancy lift (E[R|feature] - E[R]; buckets n>=8)",
                  "", "| feature | bucket | n | wr | exp_R | lift |", "|---|---|---|---|---|---|"]
        for fname, (tab, base) in feats.items():
            for k, v in sorted(tab.items(), key=lambda kv: kv[1]["lift"]):
                lines.append("| %s | %s | %s | %s | %s | %s |" % (
                    fname, k, v["n"], v["wr"], v["exp_R"], v["lift"]))
        lines += ["", "LOW POWER disclosure: n=50 trades total; bucket lifts are exploratory",
                  "evidence for Y6 variant proposals ONLY (each variant = NEW prereg + full gate).", ""]

    # B) scenario-level across committed battery corpus
    cells = [json.loads(l) for l in open(ROOT / "data" / "battery" / "v10_cells.jsonl")]
    res["scenario_level"]["rows"] = len(cells)
    lines += ["## B) Scenario-level: committed battery corpus (v10_cells.jsonl)",
              "",
              "Rows: %d scenarios (historical replays behind them; aggregates only)." % len(cells),
              ""]
    total_n = sum(c.get("n", 0) for c in cells)
    pos_rows = sum(1 for c in cells if c.get("expectancy_R", 0) > 0)
    pos_n = sum(c.get("n", 0) for c in cells if c.get("expectancy_R", 0) > 0)
    lines += ["- total historical trades behind rows: %d (NEVER re-summed as forward)" % total_n,
              "- rows with exp_R>0: %d scenarios (%d trades)" % (pos_rows, pos_n)]

    def scen_group(keyfn, wfn=lambda c: c.get("n", 0)):
        g = defaultdict(lambda: [0, 0.0])
        for c in cells:
            k = keyfn(c)
            if not k:
                continue
            g[k][0] += wfn(c)
            g[k][1] += wfn(c) * c.get("expectancy_R", 0.0)
        return {k: {"trades": v[0], "wexp_R": round(v[1] / v[0], 4) if v[0] else 0.0}
                for k, v in sorted(g.items(), key=lambda kv: -kv[1][0])}

    groups = {
        "session": scen_group(lambda c: c.get("session")),
        "regime": scen_group(lambda c: c.get("regime")),
        "tf": scen_group(lambda c: c.get("tf")),
        "klass": scen_group(lambda c: c.get("klass")),
        "asset": scen_group(lambda c: "crypto" if c.get("symbol", "").endswith("USDT") else "fx_metal"),
        "exit_family": scen_group(lambda c: c.get("exit_family")),
    }
    res["scenario_level"]["groups"] = groups
    lines += ["", "### Weighted expectancy by feature (weights = row trade count n)",
              "", "| feature | bucket | trades | weighted exp_R |", "|---|---|---|---|"]
    for gname, g in groups.items():
        for k, v in sorted(g.items(), key=lambda kv: kv[1]["trades"], reverse=True)[:8]:
            lines.append("| %s | %s | %s | %s |" % (gname, k, v["trades"], v["wexp_R"]))

    lines += ["", "## Actionable-filter candidates (Y6 proposals; each = NEW prereg + P1-P5 gate)",
              ""]
    cands = []
    for fname, (tab, base) in feats.items():
        for k, v in sorted(tab.items(), key=lambda kv: kv[1]["lift"], reverse=True):
            if v["n"] >= 8 and abs(v["lift"]) >= 0.25:
                cands.append("trade-level: %s=%s (n=%d, lift=%+.3f)" % (fname, k, v["n"], v["lift"]))
    for gname in ("session", "regime", "klass", "exit_family"):
        g = groups[gname]
        top_pos = sorted(g.items(), key=lambda kv: kv[1]["wexp_R"], reverse=True)
        if top_pos:
            k, v = top_pos[0]
            if v["trades"] >= 200:
                cands.append("scenario-level: favor %s=%s (trades=%d, wexp_R=%+.3f)" % (gname, k, v["trades"], v["wexp_R"]))
    for c in cands[:12]:
        lines.append("- %s" % c)
    if not cands:
        lines.append("- none crossed the disclosure threshold this cycle (no invention)")

    lines += ["", "## Honest limitations", "",
              "- historical TRADE-LEVEL corpus unavailable in this environment (V1: bars/trades",
              "  VPS-local; data/ deleted from working copy). Trade-level anatomy uses the 50",
              "  FORWARD trades only; scenario-level uses committed aggregates.",
              "- MAE/MFE, VWAP/EMA distance, candle-pattern features NOT in the tuple schema;",
              "  not fabricated. Candidate feature additions require engine-side re-run on the",
              "  historical VPS data (owner decision) or forward accrual.",
              "- Track A/B forward trades = 0 today; their anatomy accrues as forward occurrences build.",
              "- no counters changed; nothing summed for promotion; PASS SET=0 unchanged.",
              ""]

    OUT_MD.write_text("\n".join(lines))
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(res, indent=1, sort_keys=True))
    print("saved", OUT_MD)
    print("saved", OUT_JSON)
    print("trade-level n:", len(fwd), "| scenario rows:", len(cells))
    for fname, (tab, base) in feats.items() if fwd else []:
        top = sorted(tab.items(), key=lambda kv: kv[1]["lift"], reverse=True)[:3]
        print(" %s:" % fname, ", ".join("%s(n=%d,lift=%+.3f)" % (k, v["n"], v["lift"]) for k, v in top))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""v56.1 RE1 — BASE SCAN (prereg-first, mechanical): pick 80 NEW zero-overlap
bases in registry order, excluding EVERY sid used in ANY prior prereg
(mechanical scan over docs/preregistration/*.json bases_registry + staging
specs) and failing the data test corrected_bias_rows OOS rows >= 50.

Output: data/battery/v561_re1_base_scan.json (chosen + excluded verbatim).
This scan runs BEFORE the prereg is frozen (prereg-first discipline; the prereg
then carries this exact registry).
"""
import json
import pathlib
import sys
import time

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v35_ab1_walkforward as ab1   # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v33_conventions as cc        # noqa: E402
import v10_battery as vb            # noqa: E402

OUT = ROOT / "data/battery/v561_re1_base_scan.json"
NEED = 85
OOS_MIN = 50


def log(m):
    print(time.strftime("%H:%M:%S"), m, flush=True)


def main():
    used = set()
    for f in sorted((ROOT / "docs/preregistration").glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        br = d.get("bases_registry")
        if isinstance(br, list):
            for b in br:
                used.add(b if isinstance(b, str) else (b or {}).get("sid"))
        elif isinstance(br, dict):
            used.update(br.keys())
        for b in (d.get("excluded_bases") or []):
            if isinstance(b, str):
                used.add(b)
    # staging specs / binds
    for f in sorted((ROOT / "data/preregistration").glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except Exception:
            continue
        cells = d.get("cells") or d.get("staging") or []
        if isinstance(cells, list):
            for c in cells:
                if isinstance(c, dict):
                    for k in ("sid", "base", "base_sid"):
                        if isinstance(c.get(k), str):
                            used.add(c[k])
    log("mechanical used-set: %d sids" % len(used))

    order = [s for s in ab1.SCENS.keys() if s not in used]
    log("registry candidates after exclusion: %d" % len(order))

    chosen, excluded = [], []
    for sid in order:
        if len(chosen) >= NEED:
            break
        try:
            rows_all, bc = cc.corrected_bias_rows(sid, ab1, vb, g1)
            n_oos = sum(1 for r in rows_all if r[13] == 1)
        except Exception as e:
            excluded.append({"sid": sid, "reason": "data_error:%s" % type(e).__name__})
            continue
        if n_oos >= OOS_MIN:
            sc = ab1.SCENS[sid]
            chosen.append({"sid": sid, "symbol": sc["symbol"], "tf": sc["tf"],
                           "n_oos": int(n_oos)})
        else:
            excluded.append({"sid": sid, "reason": "oos%d<%d" % (n_oos, OOS_MIN)})
        if (len(chosen) + len(excluded)) % 10 == 0:
            log("scanned %d (chosen %d)" % (len(chosen) + len(excluded), len(chosen)))

    out = {"schema": "v561-re1-base-scan",
           "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "method": "registry order (v10 registry_v10.json scenario order); "
                     "exclude ALL prereg/staging-used sids (mechanical); "
                     "data test corrected_bias_rows OOS>=50",
           "used_tag_note": "tags ZA..ZP mechanically free (13 family modules, "
                            "195 prior tags, grep corpus no-hit)",
           "n_needed": NEED, "n_chosen": len(chosen), "n_excluded": len(excluded),
           "bases_registry": [c["sid"] for c in chosen],
           "bases_detail": chosen, "excluded_bases": excluded}
    OUT.write_text(json.dumps(out, indent=1))
    log("WROTE %s chosen=%d excluded=%d" % (OUT.name, len(chosen), len(excluded)))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""SD1 round-7 base selection: registry order, exclude EVERY sid referenced in
any prior staging/prereg/battery file (mechanical scan), candidate must PASS
walk-forward data test (corrected_bias_rows loads + >=30 OOS rows), first 80
passing. Output: docs/preregistration/v48_sd1_bases_selected.json (committed
BEFORE run). Sandbox-side only (R101/R143); no counters touched."""
import glob as _g
import hashlib
import json
import pathlib
import re
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import v10_battery as vb            # noqa: E402
import v27_b1_tracke_gate as g1     # noqa: E402
import v35_ab1_walkforward as ab1   # noqa: E402
import v33_conventions as cc        # noqa: E402

OUT = ROOT / "docs" / "preregistration" / "v48_sd1_bases_selected.json"
NEED = 80


def main() -> int:
    t0 = time.time()
    used = set()
    files = (_g.glob(str(ROOT / "docs" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "preregistration" / "*.json"))
             + _g.glob(str(ROOT / "data" / "battery" / "*.json")))
    for f in files:
        try:
            txt = pathlib.Path(f).read_text()
        except Exception:
            continue
        for m in re.findall(r"\bV10-(\d{4,8})\b", txt):
            used.add("V10-" + m)
    print("[%5.1fs] used sids: %d from %d files" % (time.time() - t0, len(used), len(files)))
    selected = []
    tested = 0
    for sid in sorted(ab1.SCENS.keys()):
        if sid in used:
            continue
        sc = ab1.SCENS[sid]
        # FX/metals bases ONLY (cross-TF h1+h4+d1 predicates; crypto excluded mechanically)
        if sc["symbol"].endswith("USDT"):
            continue
        try:
            rows_all, bias_corrected = cc.corrected_bias_rows(sid, ab1, vb, g1)
            rows_oos = [r for r in rows_all if r[13] == 1]
            tested += 1
            if len(rows_oos) >= 30:
                selected.append({"sid": sid, "symbol": sc["symbol"], "tf": sc["tf"],
                                 "n_oos": len(rows_oos), "bias_corrected": bool(bias_corrected)})
        except Exception as e:
            tested += 1
            continue
        if len(selected) >= NEED:
            break
    out = {"schema": "v48_sd1_bases_selected", "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "excluded_used_sids": len(used), "files_scanned": len(files), "tested": tested,
           "n_selected": len(selected), "selection_rule": "registry order, exclude all prior-used, FX/metals only, corrected_bias_rows loads + >=30 OOS rows, first 80",
           "bases": selected}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print("[%5.1fs] selected %d bases -> %s" % (time.time() - t0, len(selected), OUT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""v10 — enrich bare zero-trade cell rows (early-return lacked context fields)
by joining the registry; verdict (n=0) unchanged, fields restored from
registry definitions. Deterministic, no metric is altered."""
import json
import pathlib

ROOT = pathlib.Path("/home/z/my-project/Auto_Trade_Skill")
REG = ROOT / "data" / "scenarios" / "registry_v10.json"
CELLS = ROOT / "data" / "battery" / "v10_cells.jsonl"
PERT = ROOT / "data" / "battery" / "v10_perturb.jsonl"

reg = json.loads(REG.read_text())
fams = {f["family_id"]: f for f in reg["families"]}
by_id = {s["id"]: s for s in reg["scenarios"]}


def enrich(path: pathlib.Path) -> int:
    if not path.exists():
        return 0
    out, n = [], 0
    for line in path.read_text().splitlines():
        c = json.loads(line)
        s = by_id.get(c.get("scenario"))
        if s is not None and ("symbol" not in c or c.get("intel_gate") is None
                              and "symbol" not in c):
            f = fams[s["family_id"]]
            c.update({"symbol": s["symbol"], "tf": s["tf"],
                      "session": s["session"], "regime": s["regime"],
                      "family_id": s["family_id"], "primitive": f["primitive"],
                      "exit_family": f["exit_family"], "dir": f["dir"],
                      "intel_gate": s["intel_gate"], "klass": f["klass"],
                      "missing_data": s["symbol"] == "WTIUSD"})
            n += 1
        elif s is not None and "symbol" not in c:
            f = fams[s["family_id"]]
            c.update({"symbol": s["symbol"], "tf": s["tf"],
                      "session": s["session"], "regime": s["regime"],
                      "family_id": s["family_id"], "primitive": f["primitive"],
                      "exit_family": f["exit_family"], "dir": f["dir"],
                      "intel_gate": s["intel_gate"], "klass": f["klass"],
                      "missing_data": s["symbol"] == "WTIUSD"})
            n += 1
        out.append(json.dumps(c))
    path.write_text("\n".join(out) + "\n")
    return n


n1 = enrich(CELLS)
n2 = enrich(PERT)
print("enriched cells: %d, perturb: %d" % (n1, n2))

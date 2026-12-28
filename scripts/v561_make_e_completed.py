#!/usr/bin/env python3
"""PHASE 6C-FULL (v56.1) — RB0 builder: mechanically derives the corrected
E-series predicates module (v561_families_e_completed.py) from the frozen
v54_families_e.py by replacing ONLY the flawed _d1_j with the canonical
completed-bar helper. Predicates themselves are byte-identical (asserted).

Deterministic; idempotent; writes sha16 of both modules to stdout.
"""
import hashlib
import pathlib
import re

ROOT = pathlib.Path("/home/z/my-project/repo-work/Auto_Trade_Skill")
SRC = ROOT / "scripts/v54_families_e.py"
DST = ROOT / "scripts/v561_families_e_completed.py"

src = SRC.read_text()

FLAWED = '''def _d1_j(d1, ts):
    if d1 is None or d1.get("n", 0) < 2:
        return None
    jd = int(np.searchsorted(d1["ts"], ts, side="right")) - 1
    return jd if jd >= 0 else None
'''

FIXED = '''def _d1_j(d1, ts):
    """RB0 (v56.1): canonical COMPLETED-bar read (R220) via
    v561_completed_bar.d1_completed_index; fail-closed None. The v54.1
    original returned the FORMING daily bar for intraday ts (I-54.6
    lookahead; EC/EN/EJ/EF 12/17 survivors voided)."""
    return cb.d1_completed_index(d1, ts)
'''

assert FLAWED in src, "flawed _d1_j block not found verbatim — module drifted"
out = src.replace(FLAWED, FIXED, 1)
# canonical import right after the numpy import
out = re.sub(r"(import numpy as np\n)", r"\1import v561_completed_bar as cb  # noqa: E402\n", out, count=1)
assert "import v561_completed_bar as cb" in out

header = (
    '# RB0 CORRECTED COPY (v56.1) — mechanically derived from v54_families_e.py\n'
    '# (sha16 %s) with the ONLY change being _d1_j -> canonical completed-bar\n'
    '# (R220). Predicates byte-identical; provenance in\n'
    '# scripts/v561_make_e_completed.py. NOT the module used at v54.1 bind time.\n'
) % hashlib.sha256(SRC.read_bytes()).hexdigest()[:16]
marker = '#!/usr/bin/env python3\n'
assert out.startswith(marker)
out = out[len(marker):]
DST.write_text(marker + header + out)

for p in (SRC, DST):
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest()[:16])
# sanity: predicates section byte-identical between the two modules
def strip(text):
    text = re.sub(r"\nimport v561_completed_bar as cb[^\n]*\n", "\n", text)
    text = re.sub(r"def _d1_j\(d1, ts\):.*?(?=def _h4_j)", "<D1J>\n", text,
                  flags=re.S)
    return text

src_body = SRC.read_text()
dst_body = DST.read_text()
assert dst_body.startswith(marker + header)
dst_body_noheader = marker + dst_body[len(marker) + len(header):]
assert strip(src_body) == strip(dst_body_noheader), \
    "predicates diverged beyond _d1_j"
print("PREDICATES_IDENTICAL_EXCEPT_D1J: YES")

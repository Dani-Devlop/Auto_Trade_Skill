#!/usr/bin/env python3
"""B5 assembly prep: per-book bullet kind/area distributions from chunk md files
(md recount authoritative) + dump of each book's 'Chunk highlights' sections."""
import json
import re
from pathlib import Path

LEARNED = Path("/home/z/my-project/state-recon/Auto_Trade_Skill/docs/research/learned/_chunks")
OUT = Path("/home/z/my-project/workspace/assembly_b5")
OUT.mkdir(parents=True, exist_ok=True)

BOOKS = ["harris_trading_exchanges", "lien_day_swing_currency", "laidi_intermarket",
         "menkhoff_currency_momentum", "gao_intraday_momentum", "menkhoff_taylor_obstinate"]
BULLET = re.compile(r"^- \[(\w+)/(\w+)\]")

summary = {}
for book in BOOKS:
    kinds, areas = {}, {}
    per_chunk = []
    chunks = sorted(Path(LEARNED / book).glob("chunk_*.md"))
    for c in chunks:
        n = int(re.search(r"chunk_(\d+)", c.name).group(1))
        bullets = [m for m in (BULLET.match(ln) for ln in c.read_text().splitlines()) if m]
        for m in bullets:
            kinds[m.group(1)] = kinds.get(m.group(1), 0) + 1
            areas[m.group(2)] = areas.get(m.group(2), 0) + 1
        per_chunk.append((n, len(bullets)))
    j_meta = []
    for c in sorted(Path(LEARNED / book).glob("chunk_*.json")):
        j = json.loads(c.read_text())
        j_meta.append({"chunk": j["chunk"], "pages": j["pages"], "actionable": len(j["actionable"]),
                       "skipped": len(j["skipped"]), "entries": j["entries"], "figures": j["figures"],
                       "needs_ocr": j.get("needs_ocr", [])})
    summary[book] = {"chunks": per_chunk, "entries_total": sum(x[1] for x in per_chunk),
                     "kinds": dict(sorted(kinds.items(), key=lambda kv: -kv[1])),
                     "areas": dict(sorted(areas.items(), key=lambda kv: -kv[1])),
                     "json": j_meta}
    # dump highlights sections
    hl = [f"# {book} — chunk highlights dump\n"]
    for c in chunks:
        txt = c.read_text()
        if "## Chunk highlights" in txt:
            sec = txt.split("## Chunk highlights", 1)[1]
            hl.append(f"\n## chunk {c.name}\n{sec.rstrip()}\n")
    (OUT / f"{book}_highlights.md").write_text("\n".join(hl))

(OUT / "_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
for b, s in summary.items():
    print(f"{b}: chunks={s['chunks']} entries={s['entries_total']}")
    print(f"  kinds={s['kinds']}")
    print(f"  areas={s['areas']}")

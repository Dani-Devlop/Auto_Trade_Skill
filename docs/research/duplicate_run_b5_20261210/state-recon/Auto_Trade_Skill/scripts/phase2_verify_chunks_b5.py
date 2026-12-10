#!/usr/bin/env python3
"""B5 chunk verification: recount entries/figures from committed chunk md files,
verify coverage accounting (actionable+skipped == pages in range), cross-check
against needs_ocr index, and correct chunk_N.json where the md recount differs.
Recount from md is authoritative."""
import json
import re
from pathlib import Path

LEARNED = Path("/home/z/my-project/state-recon/Auto_Trade_Skill/docs/research/learned/_chunks")
PAGES = Path("/home/z/my-project/workspace/pages")

CHUNKS = {
    "harris_trading_exchanges": [(1, 110), (111, 220), (221, 330), (331, 440), (441, 550), (551, 657)],
    "lien_day_swing_currency": [(1, 98), (99, 196), (197, 292)],
    "laidi_intermarket": [(1, 102), (103, 204), (205, 305)],
    "menkhoff_currency_momentum": [(1, 89)],
    "gao_intraday_momentum": [(1, 57)],
    "menkhoff_taylor_obstinate": [(1, 37)],
}
BULLET = re.compile(r"^- \[(\w+)/(\w+)\]")
HEAD = re.compile(r"^### p\.(\d+)")

problems = []
report = {}
for book, ranges in CHUNKS.items():
    idx = json.loads((PAGES / book / "index.json").read_text())
    needs = {p["page"] for p in idx["pages"] if p["needs_ocr"]}
    book_rep = []
    for n, (a, b) in enumerate(ranges, start=1):
        md_p = LEARNED / book / f"chunk_{n}.md"
        js_p = LEARNED / book / f"chunk_{n}.json"
        if not md_p.exists() or not js_p.exists():
            problems.append(f"MISSING {book} chunk_{n}: md={md_p.exists()} json={js_p.exists()}")
            book_rep.append({"chunk": n, "status": "MISSING"})
            continue
        md = md_p.read_text()
        bullets = [m for m in (BULLET.match(ln) for ln in md.splitlines()) if m]
        entries = len(bullets)
        figures = sum(1 for m in bullets if m.group(1) in ("figure", "table"))
        heads = [int(m.group(1)) for m in (HEAD.match(ln) for ln in md.splitlines()) if m]
        j = json.loads(js_p.read_text())
        act = j.get("actionable", [])
        skip = j.get("skipped", [])
        skip_pages = [s["page"] for s in skip]
        in_range_needs = sorted(needs & set(range(a, b + 1)))
        # duplicate page check
        dup_heads = len(heads) - len(set(heads))
        # pages neither actionable nor skipped
        accounted = set(act) | set(skip_pages)
        unaccounted = sorted(set(range(a, b + 1)) - accounted)
        # needs_ocr pages not covered by any accounting (they should be actionable)
        needs_uncovered = sorted(set(in_range_needs) - accounted)
        ok_cov = len(act) + len(skip_pages) == (b - a + 1) and not unaccounted and not dup_heads
        # fix json: entries/figures from md recount; needs_ocr per-chunk intersection
        fixed = []
        if j.get("entries") != entries:
            j["entries"] = entries
            fixed.append("entries")
        if j.get("figures") != figures:
            j["figures"] = figures
            fixed.append("figures")
        if sorted(j.get("needs_ocr", [])) != in_range_needs:
            j["needs_ocr"] = in_range_needs
            fixed.append("needs_ocr")
        if fixed:
            js_p.write_text(json.dumps(j, indent=1) + "\n")
        status = "OK" if ok_cov else "PROBLEM"
        if not ok_cov:
            problems.append(
                f"COVERAGE {book} chunk_{n}: actionable={len(act)} skipped={len(skip_pages)} "
                f"expected={b-a+1} unaccounted={unaccounted[:10]} dup_heads={dup_heads}"
            )
        book_rep.append({
            "chunk": n, "status": status, "entries": entries, "figures": figures,
            "actionable": len(act), "skipped": len(skip_pages),
            "headings": len(set(heads)), "needs_ocr_in_range": in_range_needs,
            "json_fixed": fixed, "pages_declared": j.get("pages"),
        })
    report[book] = book_rep

print(json.dumps(report, indent=1))
print("PROBLEMS:" if problems else "NO PROBLEMS")
for p in problems:
    print(" -", p)

#!/usr/bin/env python3
"""Assemble docs/research/learned/<book>.md from committed chunk files.

- verifies 100% page accounting from the chunk .md section headers
  ("### p.N (actionable)" / "(skipped: ...)" / "(needs_ocr)")
- builds coverage table + kind/area matrix from chunk JSONs
- emits workspace digest (non-figure statements) for supervisor synthesis
Usage: python3 scripts/phase2_assemble.py <book_id> <total_pages>
"""
from __future__ import annotations
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WS = Path("/home/z/my-project/workspace")
TITLES = {
    "brooks_trends": ("Trading Price Action Trends", "Al Brooks"),
    "brooks_ranges": ("Trading Price Action: Trading Ranges", "Al Brooks"),
    "brooks_reversals": ("Trading Price Action: Reversals", "Al Brooks"),
    "volman_upa": ("Understanding Price Action: Practical Analysis of the 5-minute Time Frame", "Bob Volman"),
    "volman_fpas": ("Forex Price Action Scalping", "Bob Volman"),
    "beggs_ytc": ("YTC Price Action Trader (All 6 Volumes)", "Lance Beggs"),
    "naked_forex": ("Naked Forex: High-Probability Techniques for Trading Without Indicators", "Alex Nekritin & Walter Peters"),
}
SHA = {
    "brooks_trends": "787300b78dcc3748e2aef49092f22ae2b422e1a316d394983ca3098f686158ba",
    "brooks_ranges": "fa0d635fd144863810e330a1316cf96e7a59984a52d5625524c8a9e8ce8988dc",
    "brooks_reversals": "881f25611518287870e27bd03ce39dbabe5f478a1ade82e31e27d564a5cf2e06",
    "volman_upa": "a566b445a611d8eda9365beb77a24f2e86e46fb0a0f55a048bb3c3153f37c6c8",
    "volman_fpas": "907e8c89dc0f3e2ad7c8f2eedb1da58fbd5cc9e41a0264c81be393bb65b10953",
    "beggs_ytc": "3440af4509396a0edbb9ff5d09b84bb6a6606e81f0f67d4c5c6a447ebe6a4413",
    "naked_forex": "5039e34432a4f58cbe73483b72fb6e8c4c9818118c7d51cb8a5106a5274b7b72",
}


def compact_ranges(pages):
    if not pages:
        return "none"
    pages = sorted(pages)
    out, start, prev = [], pages[0], pages[0]
    for p in pages[1:]:
        if p != prev + 1:
            out.append(f"{start}-{prev}" if start != prev else f"{start}")
            start = p
        prev = p
    out.append(f"{start}-{prev}" if start != prev else f"{start}")
    return ", ".join(out)


def assemble(book: str, total: int) -> dict:
    cdir = REPO / "docs/research/learned/_chunks" / book
    chunks = sorted(cdir.glob("chunk_*.json"))
    entries, page_kind, chunk_stats = [], {}, []
    md_ledger = {}
    for jf in chunks:
        data = json.loads(jf.read_text())
        es = [x for x in data if isinstance(x, dict) and "page" in x and "kind" in x]
        st = [x for x in data if isinstance(x, dict) and "entries" in x and "chunk" in x]
        chunk_stats.append(st[-1] if st else {"chunk": jf.stem, "entries": len(es)})
        for e in es:
            e["_chunk"] = jf.stem
            entries.append(e)
            if e["page"] in page_kind:
                prev_kind = page_kind[e["page"]]
                if not (prev_kind == "figure" and e["kind"] not in ("figure", "needs_ocr")):
                    continue
            page_kind[e["page"]] = e["kind"]
        md_text = (cdir / (jf.stem + ".md")).read_text()
        for m in re.finditer(r"^### p{1,2}\.(\d+)(?:\s*-\s*(\d+))?\s*\((.*)\)\s*$", md_text, re.M):
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a  # range headers expand to every page
            cls = m.group(3).strip()
            kind = ("actionable" if cls.startswith("actionable")
                    else "skipped" if cls.startswith("skipped")
                    else "needs_ocr" if cls.startswith("needs_ocr") else None)
            if kind:
                for pg in range(a, b + 1):
                    md_ledger[pg] = kind

    missing = [p for p in range(1, total + 1) if p not in md_ledger]
    kinds = Counter(e["kind"] for e in entries)
    areas = Counter(e["area"] for e in entries)
    figures = [e for e in entries if e["kind"] == "figure"]
    ocr = [e for e in entries if e["kind"] == "needs_ocr"]

    cov_lines = ["| chunk | pdf pages | entries | figures | needs_ocr |", "|---|---|---|---|---|"]
    for st in chunk_stats:
        pg = st.get("pages", ["?", "?"])
        no = st.get("needs_ocr", [])
        cov_lines.append("| %s | %s-%s | %s | %s | %s |" % (
            st.get("chunk"), pg[0], pg[-1], st.get("entries", "?"),
            st.get("figures", "?"), len(no) if isinstance(no, list) else no))

    matrix = ["| kind | count |", "|---|---|"] + [f"| {k} | {v} |" for k, v in kinds.most_common()]
    amatrix = ["| area | count |", "|---|---|"] + [f"| {a} | {v} |" for a, v in areas.most_common()]

    title, author = TITLES[book]
    hdr = f"""# Learned: {title} ({author})

**book_id:** {book} · **source pdf sha256:** `{SHA[book]}` · **pdf pages:** {total} · **distilled entries:** {len(entries)} · **figure notes:** {len(figures)}

## Honesty notes
- Text extracted with `pdftotext -layout`; citations use PDF page ids (printed page may differ by a front-matter offset).
- Figure notes are plain-language descriptions derived from captions, figure references and surrounding text; rendered page images were NOT visually inspected by the distiller (confidence=med by construction).
- Pages containing only printer typesetting codes (part dividers) are flagged needs_ocr in chunk files and counted as non-actionable below.
- This file is an own-language distillation for research purposes: no long excerpts are reproduced; raw PDFs are never committed.
- Chunk files: docs/research/learned/_chunks/{book}/ (committed; per-page accounting in each chunk md/json).

## Coverage (S2/S3)
{chr(10).join(cov_lines)}

- actionable pages: {compact_ranges([p for p, k in md_ledger.items() if k == "actionable"])}
- needs_ocr / part-divider pages: {compact_ranges([p for p, k in md_ledger.items() if k == "needs_ocr"])}
- skipped pages (front matter/TOC/blank/index/ads; reasons in chunk mds): {compact_ranges([p for p, k in md_ledger.items() if k == "skipped"])}
- pages missing from accounting: {compact_ranges(missing) if missing else "none — 100% page accounting"}

## Entry kinds (S4)
{chr(10).join(matrix)}

## Doctrine areas (S5, aggregated by distiller)
{chr(10).join(amatrix)}
"""

    body_parts = []
    for jf in chunks:
        md = (cdir / (jf.stem + ".md")).read_text()
        body_parts.append(md)
    body = "\n\n---\n\n".join(body_parts)

    learned = REPO / "docs/research/learned" / f"{book}.md"
    learned.write_text(hdr + "\n## Full distilled notes (S4, page-by-page)\n\n" + body)

    digest_dir = WS / "digests"
    digest_dir.mkdir(parents=True, exist_ok=True)
    lines = []
    for e in entries:
        if e["kind"] in ("figure", "needs_ocr"):
            continue
        lines.append(f"p.{e['page']} [{e['kind']}/{e['area']}] {e['statement']}")
    digest_path = digest_dir / f"{book}_digest.txt"
    digest_path.write_text("\n".join(lines))

    learned_sha = hashlib.sha256(learned.read_bytes()).hexdigest()
    return {"book": book, "entries": len(entries), "figures": len(figures),
            "needs_ocr_pages": [e["page"] for e in ocr], "missing_pages": missing,
            "learned_file": str(learned), "learned_sha256_12": learned_sha[:12],
            "digest": str(digest_path), "digest_lines": len(lines)}


if __name__ == "__main__":
    print(json.dumps(assemble(sys.argv[1], int(sys.argv[2])), indent=1))

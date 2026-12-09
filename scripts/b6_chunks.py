#!/usr/bin/env python3
"""B6 digest + chunk builder. Joins per-page text into digests and splits into
<=420KB chunk inputs at page boundaries. Idempotent; per-book optional args."""
import json
import sys
from pathlib import Path

PAGES = Path("/home/z/my-project/workspace/pages")
DIG = Path("/home/z/my-project/workspace/digests")
TMP = Path("/home/z/my-project/workspace/tmp")

B6 = ["douglas_zone", "steenbarger_tp2_es", "bellafiore_ogt",
      "bellafiore_playbook", "taleb_fooled", "taleb_blackswan"]
MAXC = 420_000

def build(bid: str) -> dict:
    files = sorted((PAGES / bid).glob("*.txt"))
    files = [f for f in files if len(f.stem) == 4 and f.stem.isdigit()]
    digest_path = DIG / f"b6_{bid}_digest.txt"
    sizes, parts = [], []
    with open(digest_path, "w") as out:
        for f in files:
            n = int(f.stem)
            body = f.read_text(errors="replace").strip()
            chunk = f"==== PAGE {n} ====\n" + body + "\n\n"
            out.write(chunk)
            parts.append(chunk)
            sizes.append((n, len(chunk)))
    total = digest_path.stat().st_size
    chunks, cur, cur_len, start_page = [], [], 0, None
    prev_page = None
    for (n, c), part in zip(sizes, parts):
        if start_page is None:
            start_page = n
        cur.append(part)
        cur_len += c
        prev_page = n
        if cur_len >= MAXC:
            chunks.append((start_page, prev_page, cur_len, "".join(cur)))
            cur, cur_len, start_page = [], 0, None
    if cur:
        chunks.append((start_page, prev_page, cur_len, "".join(cur)))
    plan = {"book": bid, "digest": str(digest_path), "total_chars": total,
            "pages": len(files), "chunks": []}
    for k, (s, e, l, text) in enumerate(chunks, 1):
        cin = TMP / f"b6_{bid}_c{k}_in.txt"
        cin.write_text(text)
        plan["chunks"].append({"chunk": k, "pages": [s, e], "chars": l,
                               "input": str(cin)})
    return plan

def main() -> None:
    DIG.mkdir(exist_ok=True)
    TMP.mkdir(exist_ok=True)
    books = sys.argv[1:] or B6
    out = TMP / "b6_chunk_plan.json"
    plans = json.loads(out.read_text()) if out.exists() else {}
    for bid in books:
        pdir = PAGES / bid
        nfiles = len(list(pdir.glob("*.txt"))) if pdir.exists() else 0
        if nfiles == 0:
            print(f"{bid}: no page text yet — skipped")
            continue
        p = build(bid)
        plans[bid] = p
        rng = " ".join(f"c{c['chunk']}:{c['pages'][0]}-{c['pages'][1]}({c['chars']//1000}k)"
                       for c in p["chunks"])
        print(f"{bid}: {p['pages']}pp {p['total_chars']//1000}k chars -> {rng}")
    out.write_text(json.dumps(plans, indent=1))
    print(f"plan -> {out}")

if __name__ == "__main__":
    main()

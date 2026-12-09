#!/usr/bin/env python3
"""B6 S2 text extraction for the 4 text-layer books. Resumable (skips nothing,
rewrites page files deterministically). Also prints per-book stats."""
import json
import sys
from pathlib import Path

from pypdf import PdfReader

RAW = Path(__file__).resolve().parent.parent / "inbox" / "raw" / "batch6" / "6"
PAGES = Path("/home/z/my-project/workspace/pages")

BOOKS = {
    "douglas_zone": "Trading in the Zone Master the Market",
    "steenbarger_tp2_es": "Trading Psychology 2.0",
    "bellafiore_ogt": "One Good Trade Inside",
    "bellafiore_playbook": "The PlayBook An Inside",
}

def main() -> int:
    only = sys.argv[1:] or list(BOOKS)
    report = {}
    for bid in only:
        frag = BOOKS[bid]
        pdf = next(p for p in RAW.glob("*.pdf") if frag.lower() in p.name.lower())
        r = PdfReader(str(pdf))
        outdir = PAGES / bid
        outdir.mkdir(parents=True, exist_ok=True)
        empty, figs = [], []
        for i, pg in enumerate(r.pages, 1):
            try:
                t = (pg.extract_text() or "").strip()
            except Exception:
                t = ""
            (outdir / f"{i:04d}.txt").write_text(t)
            if len(t) < 120:
                empty.append(i)
            try:
                res = pg.get("/Resources", {}) or {}
                xo = res.get("/XObject", {}) or {}
                for k in xo:
                    if xo[k].get_object().get("/Subtype") == "/Image":
                        if len(t) < 600:
                            figs.append(i)
                        break
            except Exception:
                pass
        report[bid] = {"pages": len(r.pages), "low_text": empty, "fig_candidates": figs}
        print(f"{bid}: {len(r.pages)}pp low_text={len(empty)} figs={len(figs)}", flush=True)
    out = Path("/home/z/my-project/workspace/tmp/b6_extract_report.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    old = json.loads(out.read_text()) if out.exists() else {}
    old.update({k: v for k, v in report.items()})
    out.write_text(json.dumps(old, indent=1))
    return 0

if __name__ == "__main__":
    sys.exit(main())

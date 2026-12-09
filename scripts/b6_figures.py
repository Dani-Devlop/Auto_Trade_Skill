#!/usr/bin/env python3
"""B6 S3 figure renders (targeted): agent-flagged figure/chart pages per book.
Renders @150dpi PNG into workspace/figures/b6/<id>/pNNNN.png."""
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RAW = REPO / "inbox" / "raw" / "batch6" / "6"
FIGS = Path("/home/z/my-project/workspace/figures/b6")

FIG_PAGES = {
    "douglas_zone": [],
    "steenbarger_tp2_es": [],
    "bellafiore_ogt": [65, 101, 102, 120, 121, 122, 124, 125, 177, 263],
    "bellafiore_playbook": [35, 58, 90, 109, 119, 144, 145, 149, 151, 152,
                            153, 154, 155, 206, 207, 280, 281, 319, 363,
                            401, 403, 431],
    # blackswan book pages (Fig 1 b.53-54; Figs 11-12 b.348-349; Fig 14 b.367;
    # Figs 15-16 b.528; Caravaggio plate b.222) → pdf = book + 38
    "taleb_blackswan": [91, 92, 386, 387, 405, 566, 260],
    "taleb_fooled": [],  # decorative part-titles only; no content figures
}
FRAGS = {
    "bellafiore_ogt": "One Good Trade Inside",
    "bellafiore_playbook": "The PlayBook An Inside",
    "taleb_blackswan": "Black Swan",
}

def main() -> int:
    for bid, pages in FIG_PAGES.items():
        if not pages:
            print(f"{bid}: 0 content figure pages (noted in learned file)")
            continue
        pdf = next(p for p in RAW.glob("*.pdf") if FRAGS[bid].lower() in p.name.lower())
        d = FIGS / bid
        d.mkdir(parents=True, exist_ok=True)
        done = 0
        for i in pages:
            out = d / f"p{i:04d}.png"
            if out.exists():
                done += 1
                continue
            prefix = d / f".tmp{i:04d}"
            subprocess.run(["pdftoppm", "-f", str(i), "-l", str(i), "-r", "150",
                            "-png", str(pdf), str(prefix)], capture_output=True)
            cands = sorted(d.glob(f".tmp{i:04d}*.png"))
            if cands:
                cands[0].rename(out)
                done += 1
        print(f"{bid}: {done}/{len(pages)} renders in {d}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

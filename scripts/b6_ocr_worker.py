#!/usr/bin/env python3
"""B6 OCR worker for one page range: python3 b6_ocr_worker.py <book> <start> <end>
Resumable; skips existing page files. Requires local tessdata with eng+ind:
  scripts/tessdata_setup.sh  (downloads ind.traineddata, copies eng/osd)
"""
import os
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

REPO = Path(__file__).resolve().parent.parent
RAW = REPO / "inbox" / "raw" / "batch6" / "6"
PAGES = Path("/home/z/my-project/workspace/pages")
SCAN = Path("/home/z/my-project/workspace/tmp/b6_scan")
TESSDATA = "/home/z/my-project/scripts/tessdata"
BOOKS = {
    "taleb_fooled": ("Fooled by Randomness", "eng"),
    "taleb_blackswan": ("Black Swan", "ind"),
}

def main() -> None:
    bid, start, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    frag, lang = BOOKS[bid]
    pdf = next(p for p in RAW.glob("*.pdf") if frag.lower() in p.name.lower())
    n = len(PdfReader(str(pdf)).pages)
    rawdir = SCAN / bid
    rawdir.mkdir(parents=True, exist_ok=True)
    outdir = PAGES / bid
    outdir.mkdir(parents=True, exist_ok=True)
    env_marker = f"#OCR {lang} 150dpi"
    e = dict(os.environ)
    e["TESSDATA_PREFIX"] = TESSDATA
    for i in range(start, min(end, n) + 1):
        outfile = outdir / f"{i:04d}.txt"
        if outfile.exists():
            continue
        cand = rawdir / f"p{i:04d}.pgm"
        if not cand.exists():
            subprocess.run(["pdftoppm", "-f", str(i), "-l", str(i), "-r", "150",
                            "-gray", str(pdf), str(rawdir / f"p{i:04d}")],
                           check=False, capture_output=True)
        cand = next(iter(sorted(rawdir.glob(f"p{i:04d}*.pgm")) +
                         sorted(rawdir.glob(f"p{i:04d}*.png"))), None)
        if not cand:
            outfile.write_text(env_marker + "\n#RENDER-FAILED\n")
            print(f"{bid} p{i}: RENDER-FAILED", flush=True)
            continue
        r = subprocess.run(["tesseract", str(cand), "-", "-l", lang, "--psm", "1"],
                           capture_output=True, text=True, env=e)
        txt = r.stdout
        if len(txt.strip()) < 40 and lang == "ind":
            r2 = subprocess.run(["tesseract", str(cand), "-", "-l", "eng", "--psm", "1"],
                                capture_output=True, text=True, env=e)
            if len(r2.stdout.strip()) > len(txt.strip()):
                txt = r2.stdout
        outfile.write_text(env_marker + "\n" + txt)
        cand.unlink()
        print(f"{bid} p{i} ok", flush=True)

if __name__ == "__main__":
    main()

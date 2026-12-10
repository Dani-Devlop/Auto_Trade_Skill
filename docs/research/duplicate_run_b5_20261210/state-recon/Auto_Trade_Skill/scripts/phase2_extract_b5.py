#!/usr/bin/env python3
"""Phase-2 Batch-5 S2/S3 extraction — per-page text, needs-OCR detection,
150dpi PNG renders + tesseract OCR, digests. Checkpointed (safe to re-run).

Books (folder-5 reading order; books first, then FX papers):
  1 harris_trading_exchanges  (Trading and Exchanges, Larry Harris, 657pp)
  2 lien_day_swing_currency   (Day Trading & Swing Trading the Currency Market, Kathy Lien, 292pp)
  3 laidi_intermarket         (Currency Trading and Intermarket Analysis, Ashraf Laïdi, 305pp)
  4 menkhoff_currency_momentum (paper, 89pp)
  5 gao_intraday_momentum      (paper, 57pp)
  6 menkhoff_taylor_obstinate  (paper, 37pp)
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

REPO = Path("/home/z/my-project/state-recon/Auto_Trade_Skill")
RAW = REPO / "inbox/raw/batch5/5"
PAGES = Path("/home/z/my-project/workspace/pages")
DIGESTS = Path("/home/z/my-project/workspace/digests")
FIGS = REPO / "inbox/figures/batch5"
DPI = 150
LOW_TEXT_CHARS = 150

BOOKS = {
    "harris_trading_exchanges": "Trading and Exchanges Market Microstructure for Practitioners - FULL - (Larry Harris) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "lien_day_swing_currency": "Day trading and swing trading the currency market technical and fundamental strategies to profit from market moves (Lien, Kathy, 1980-, Lien, Kathy etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "laidi_intermarket": "Currency Trading and Intermarket Analysis How to Profit from the Shifting Currents in Global Markets (Ashraf Laïdi) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "menkhoff_currency_momentum": "Currency Momentum Strategies (Menkhoff, Lukas Sarno, Lucio Schmeling etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "gao_intraday_momentum": "Market intraday momentum (Gao, Lei Han, Yufeng Zhengzi Li etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "menkhoff_taylor_obstinate": "The Obstinate Passion of Foreign Exchange Professionals Technical Analysis (Menkhoff, Lukas Taylor, Mark P) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
}
OCR_ALL = set()  # decided after first-pass text stats


def n_pages(pdf: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def extract_text(book: str, pdf: Path):
    out_dir = PAGES / book
    out_dir.mkdir(parents=True, exist_ok=True)
    total = n_pages(pdf)
    txt = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True
    ).stdout
    pages = txt.split("\f")
    idx = []
    for i, ptxt in enumerate(pages[:total], start=1):
        body = ptxt.rstrip()
        (out_dir / f"page_{i:04d}.txt").write_text(body + "\n")
        idx.append({
            "page": i,
            "chars": len(body),
            "needs_ocr": (book in OCR_ALL) or (len(body.strip()) < LOW_TEXT_CHARS),
        })
    (out_dir / "index.json").write_text(
        json.dumps({"book": book, "pdf": pdf.name, "pages_total": total,
                    "pages": idx}, indent=1) + "\n"
    )
    needs = sum(1 for p in idx if p["needs_ocr"])
    print(f"TEXT {book}: {total} pdf pages, {needs} need OCR")
    return book, total, [p["page"] for p in idx if p["needs_ocr"]]


def ocr_one(args):
    book, page = args
    pdf = RAW / BOOKS[book]
    fig_dir = FIGS / book
    fig_dir.mkdir(parents=True, exist_ok=True)
    png = fig_dir / f"page_{page:04d}.png"
    ocr_txt = PAGES / book / f"page_{page:04d}_ocr.txt"
    if not ocr_txt.exists():
        if not png.exists():
            subprocess.run(
                ["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(DPI),
                 "-png", "-singlefile", str(pdf), str(png.with_suffix(""))],
                check=True, capture_output=True,
            )
        subprocess.run(
            ["tesseract", str(png), str(ocr_txt.with_suffix(""))],
            check=True, capture_output=True,
        )
    return book, page, ocr_txt.stat().st_size if ocr_txt.exists() else 0


def main():
    which = sys.argv[1:] or list(BOOKS)
    pending = []
    for book in which:
        pdf = RAW / BOOKS[book]
        if not pdf.exists():
            print(f"MISSING {book}: {pdf.name}")
            continue
        _, total, needs = extract_text(book, pdf)
        pending += [(book, p) for p in needs]
    if pending:
        print(f"OCR queue: {len(pending)} pages")
        done = 0
        workers = min(8, os.cpu_count() or 4)
        with ProcessPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(ocr_one, a): a for a in pending}
            for fut in as_completed(futs):
                try:
                    fut.result()
                    done += 1
                    if done % 100 == 0:
                        print(f"OCR {done}/{len(pending)}")
                except Exception as e:
                    print(f"OCR_FAIL {futs[fut]}: {type(e).__name__}")
        print(f"OCR done {done}/{len(pending)}")
    for book in which:
        out_dir = PAGES / book
        if not out_dir.exists():
            continue
        lines = []
        for f in sorted(out_dir.glob("page_*.txt")):
            if f.name.endswith("_ocr.txt"):
                continue
            page = int(f.name[5:9])
            body = f.read_text()
            ocr_f = out_dir / f"page_{page:04d}_ocr.txt"
            ocr_body = ocr_f.read_text().strip() if ocr_f.exists() else ""
            content = body.strip()
            if ocr_body and len(ocr_body) > len(content):
                content = "[OCR]\n" + ocr_body
            lines.append(f"=== pdf p.{page} ===\n{content[:600]}")
        DIGESTS.mkdir(parents=True, exist_ok=True)
        (DIGESTS / f"{book}_digest.txt").write_text("\n".join(lines) + "\n")
        print(f"DIGEST {book}: {len(lines)} pages")


if __name__ == "__main__":
    main()

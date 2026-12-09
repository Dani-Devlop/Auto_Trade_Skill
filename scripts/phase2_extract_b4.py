#!/usr/bin/env python3
"""Phase-2 Batch-4 S2/S3 extraction (v2, rebuilt 2026-12-09 post-recycle with all fixes):
per-page text, needs-OCR detection, 150dpi PNG renders + tesseract OCR, digests.
Checkpointed (safe to re-run).

Books (F4.2 reading order):
  1 tharp_trade_your_way   (2-up scan, noisy text layer -> OCR ALL; book p = LEFT 2*pdf-20 / RIGHT 2*pdf-19)
  2 tharp_position_sizing  (scanned, no text layer -> OCR ALL)
  3 vince_portfolio_math   (text layer; auto OCR)
  4 thorp_kelly            (text layer; auto OCR)
  5 elder_new_trading      (text layer; auto OCR)
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

REPO = Path("/home/z/my-project/Auto_Trade_Skill")
RAW = REPO / "inbox/raw/batch4/4"
PAGES = Path("/home/z/my-project/workspace/pages")
DIGESTS = Path("/home/z/my-project/workspace/digests")
FIGS = REPO / "inbox/figures/batch4"
DPI = 150
LOW_TEXT_CHARS = 150

BOOKS = {
    "tharp_trade_your_way": "Trade Your Way to Financial Freedom (Van K. Tharp) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "tharp_position_sizing": "Van Tharps Definitive Guide To Position Sizing (Van K. Tharpe) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "vince_portfolio_math": "The Handbook of Portfolio Mathematics Formulas for Optimal Allocation Leverage (Wiley Trading) (Ralph Vince) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "thorp_kelly": "Handbook of Asset and Liability Management The kelly criterion in blackjack sports betting, and the stock market (Thorp, Edward O.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
    "elder_new_trading": "The new trading for a living psychology, discipline, trading tools and systems, risk control, trade management (Elder, Alexander, 1950- author etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf",
}
OCR_ALL = {"tharp_position_sizing", "tharp_trade_your_way"}
TWO_UP = {"tharp_trade_your_way"}


def n_pages(pdf: Path) -> int:
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def mark_two_up(body: str, pdf_page: int) -> str:
    left = right = None
    if pdf_page >= 10:
        left, right = 2 * pdf_page - 20, 2 * pdf_page - 19
    l_txt = body[: len(body) // 2].strip()
    r_txt = body[len(body) // 2 :].strip()
    head = (
        f"[pdf p.{pdf_page} — 2-up scan | LEFT≈book p.{left if left and left > 0 else '?'} "
        f"| RIGHT≈book p.{right if right and right > 0 else '?'} (calibrated, ±1 near front matter)]"
    )
    return head + "\n[LEFT]\n" + l_txt + "\n[/LEFT]\n[RIGHT]\n" + r_txt + "\n[/RIGHT]"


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
        if book in TWO_UP:
            body = mark_two_up(body, i)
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

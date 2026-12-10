#!/usr/bin/env python3
"""B5 digest splitter: workspace/digests/<book>_digest.txt -> per-chunk slices
workspace/digests/slices/<book>/chunk_N.txt for the distillation agents.
Also prints slice stats (lines, bytes, page ranges)."""
import re
from pathlib import Path

WS = Path("/home/z/my-project/workspace/digests")

CHUNKS = {
    "harris_trading_exchanges": [(1, 110), (111, 220), (221, 330), (331, 440), (441, 550), (551, 657)],
    "lien_day_swing_currency": [(1, 98), (99, 196), (197, 292)],
    "laidi_intermarket": [(1, 102), (103, 204), (205, 305)],
    "menkhoff_currency_momentum": [(1, 89)],
    "gao_intraday_momentum": [(1, 57)],
    "menkhoff_taylor_obstinate": [(1, 37)],
}

HDR = re.compile(r"^=== pdf p\.(\d+) ===$")


def main() -> None:
    for book, ranges in CHUNKS.items():
        blocks = {}
        cur = None
        buf: list[str] = []
        for line in (WS / f"{book}_digest.txt").read_text().splitlines():
            m = HDR.match(line)
            if m:
                if cur is not None:
                    blocks[cur] = "\n".join(buf).rstrip()
                cur = int(m.group(1))
                buf = [line]
            elif cur is not None:
                buf.append(line)
        if cur is not None:
            blocks[cur] = "\n".join(buf).rstrip()

        out_dir = WS / "slices" / book
        out_dir.mkdir(parents=True, exist_ok=True)
        for n, (a, b) in enumerate(ranges, start=1):
            pages = [p for p in range(a, b + 1) if p in blocks]
            missing = [p for p in range(a, b + 1) if p not in blocks]
            text = "\n\n".join(blocks[p] for p in pages) + "\n"
            fp = out_dir / f"chunk_{n}.txt"
            fp.write_text(text)
            print(f"SLICE {book} chunk_{n}: p.{a}-{b} pages={len(pages)} "
                  f"bytes={len(text)} missing={missing}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Setup local tessdata (survive-proof): download ind.traineddata (tessdata_fast)
into /home/z/my-project/scripts/tessdata and copy eng/osd from system pack.
Run before OCR if the dir was wiped by a sandbox recycle."""
import shutil
import subprocess
import sys
from pathlib import Path

DST = Path("/home/z/my-project/scripts/tessdata")
URL = "https://github.com/tesseract-ocr/tessdata_fast/raw/main/ind.traineddata"

def main() -> int:
    DST.mkdir(parents=True, exist_ok=True)
    if not (DST / "ind.traineddata").exists():
        r = subprocess.run(["curl", "-sL", "--max-time", "90", "-o", str(DST / "ind.traineddata"), URL])
        if r.returncode != 0 or not (DST / "ind.traineddata").exists():
            print("DOWNLOAD FAILED: ind.traineddata — fallback to eng OCR only")
    for f in ("eng.traineddata", "osd.traineddata"):
        src = Path("/usr/share/tesseract-ocr/5/tessdata") / f
        if src.exists() and not (DST / f).exists():
            shutil.copyfile(src, DST / f)
    out = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True,
                         env={**dict(__import__("os").environ), "TESSDATA_PREFIX": str(DST)})
    print(out.stdout, out.stderr)
    return 0

if __name__ == "__main__":
    sys.exit(main())

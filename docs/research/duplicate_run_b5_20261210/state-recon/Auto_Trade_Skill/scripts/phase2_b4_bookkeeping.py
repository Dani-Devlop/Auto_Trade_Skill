#!/usr/bin/env python3
"""B4 bookkeeping v2 (rebuilt 2026-12-09 post-recycle): append §T message texts
(Telegram DOWN -> log), update state.json batch4 key. Task.md edited separately."""
import json
from pathlib import Path

REPO = Path("/home/z/my-project/Auto_Trade_Skill")

LOG_LINES = """
--- §T messages (Telegram DOWN: api.telegram.org HTTP 000 x2 on 2026-12-09; logged per §2 fallback + delivered via chat) ---
R1.3 RESUME CONFIRM (would-be send): "🔄 RESUMED: B1-B3 verified from canonical remote (24 anchors: B1×7 + B2×5 + B3×12; chan_algorithmic MISSING §5.7). Credentials NOT verified this session (owner message contained placeholder strings; GitHub ping HTTP 401 Bad credentials; Telegram HTTP 000 x2). Integrations STOPPED per R1.2; fresh tokens requested via chat. B4 intake complete (2/2 units byte-exact; 5 books). Backtest gate CLOSED. Next: Tharp — Trade Your Way to Financial Freedom."
📥 (would-be): "📥 Received batch4_1.zip | batch 4 | sha256 b18703d0fa59 | next: Van Tharp — Definitive Guide to Position Sizing (batch4_2.zip)"
📥 (would-be): "📥 Received batch4_2.zip | batch 4 | sha256 2ff586127462 | next: Tharp — Trade Your Way to Financial Freedom (book 1 of 5)"
ENV note: sandbox recycle mid-session restored the pre-session snapshot; the workspace repo copy reverted (stale B1-era state) and session artifacts were rebuilt from the canonical remote + upload/ + re-run pipeline. All recomputed values re-verified byte-exact against manifest.txt. Durability snapshots of work-in-progress now written to download/ after each phase (download/ survives recycles; see scripts/phase2_b4_snapshot.sh).
"""

BATCH4 = {
    "intake": {
        "date": "2026-12-09",
        "manifest_units": 2,
        "units_ok": 2,
        "units": [
            {
                "unit": "batch4_1.zip",
                "bytes": 34131253,
                "sha256_12": "b18703d0fa59",
                "zip_slip_safe": True,
                "books": ["thorp_kelly", "vince_portfolio_math",
                          "elder_new_trading", "tharp_trade_your_way"],
            },
            {
                "unit": "batch4_2.zip",
                "bytes": 28576864,
                "sha256_12": "2ff586127462",
                "zip_slip_safe": True,
                "books": ["tharp_position_sizing"],
            },
        ],
        "extract_dir": "inbox/raw/batch4/",
        "raw_bytes_never_committed": True,
    },
    "books": {
        "tharp_trade_your_way": {
            "reading_order": 1, "pdf_pages": 181,
            "format": "2-up scan; book pages calibrated LEFT=2*pdf-20, RIGHT=2*pdf-19",
            "ocr": "full 181pp (noisy text layer)", "sha256_12": "6ee3290e0548",
            "status": "extracted",
        },
        "tharp_position_sizing": {
            "reading_order": 2, "pdf_pages": 399,
            "format": "scanned, no text layer", "ocr": "full 399pp",
            "sha256_12": "6264df4a1bb1", "status": "extracted",
        },
        "vince_portfolio_math": {
            "reading_order": 3, "pdf_pages": 445, "ocr": "12 chart pages",
            "sha256_12": "c1af6f615f19", "status": "extracted",
        },
        "thorp_kelly": {
            "reading_order": 4, "pdf_pages": 44, "ocr": "0 needed",
            "sha256_12": "785fc9b66be3", "status": "extracted",
            "verification": ("uploaded 2,407,121B (~2.4MB) file VERIFIED as Thorp "
                             "'The Kelly Criterion in Blackjack Sports Betting, and the "
                             "Stock Market' (Handbook of Asset and Liability Management "
                             "ch.9); official-fetch branch NOT triggered"),
        },
        "elder_new_trading": {
            "reading_order": 5, "pdf_pages": 312,
            "ocr": "17 chart pages (13 chart-only, OCR empty by nature)",
            "sha256_12": "4737b541cff6", "status": "extracted",
        },
    },
    "backfill": ("no batch4_3.zip in folder-4 manifest/uploads; chan_algorithmic "
                 "remains MISSING (B3)"),
    "extraction": {
        "pages_total": 1581,
        "ocr_pages": 609,
        "figure_renders_png_150dpi": 609,
        "digests": "workspace/digests/<id>_digest.txt (5 files, gitignored sidecar)",
    },
    "batch4_status": "intake + S1/S2/S3 complete; S4-S10 pipeline in progress",
}


def main() -> None:
    log = REPO / "inbox" / "intake_log_b4.txt"
    txt = log.read_text()
    if "R1.3 RESUME CONFIRM" not in txt:
        log.write_text(txt + LOG_LINES)
        print("log appended")
    else:
        print("log already appended")

    sp = REPO / "inbox" / "state.json"
    state = json.loads(sp.read_text())
    if "batch4" not in state:
        state["batch4"] = BATCH4
        state["next_expected"] = ("B4 books in progress; after B4 closeout await "
                                  "Folder 5 (Batch 5) from owner; backtest gate CLOSED")
        sp.write_text(json.dumps(state, indent=1) + "\n")
        print("state.json batch4 added")
    else:
        print("state.json already has batch4")


if __name__ == "__main__":
    main()

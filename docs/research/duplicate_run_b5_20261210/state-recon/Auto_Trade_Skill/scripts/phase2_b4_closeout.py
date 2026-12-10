#!/usr/bin/env python3
"""B4 closeout v2: state.json per-book learned statuses, task.md check-offs,
batch report text. Anchors were appended separately. Idempotent."""
import json
from pathlib import Path

REPO = Path("/home/z/my-project/Auto_Trade_Skill")

BOOK_STATS = {
    "tharp_trade_your_way": {
        "pages_total": 181, "pages_actionable": 176, "chunks": 3,
        "entries": 661, "figures": 38, "needs_ocr": 10,
        "learned_sha256_12": "49df4711c4c2",
        "audit": "drift=0 over 45 summaries (6 corrections)",
        "format": "2-up scan; book-page cites via calibrated mapping",
        "playbooks": 14,
    },
    "tharp_position_sizing": {
        "pages_total": 399, "pages_actionable": 352, "chunks": 4,
        "entries": 821, "figures": 59, "needs_ocr": 70,
        "learned_sha256_12": "47fb22f4b6c0",
        "audit": "drift=0 over 40 summaries (7 corrections)",
        "format": "scanned, full OCR; appendix tables best-reading (ocr?)",
        "playbooks": 15,
    },
    "vince_portfolio_math": {
        "pages_total": 445, "pages_actionable": 414, "chunks": 4,
        "entries": 1036, "figures": 83, "needs_ocr": 7,
        "learned_sha256_12": "d1cf8857f86e",
        "audit": "drift=0 over 64 summaries (8 corrections)",
        "format": "text layer (radicals reconstructed, flagged)",
        "playbooks": 13,
    },
    "thorp_kelly": {
        "pages_total": 44, "pages_actionable": 42, "chunks": 1,
        "entries": 139, "figures": 14, "needs_ocr": 0,
        "learned_sha256_12": "923bb15a486e",
        "audit": "drift=0 over 24 summaries (5 corrections)",
        "format": "Handbook of A&LM ch.9; pdf p = book p - 384",
        "playbooks": 10,
    },
    "elder_new_trading": {
        "pages_total": 312, "pages_actionable": 257, "chunks": 3,
        "entries": 698, "figures": 71, "needs_ocr": 6,
        "learned_sha256_12": "59ca8c56abcf",
        "audit": "drift=0 over 43 summaries (4 corrections)",
        "format": "text layer; book = pdf - 18",
        "playbooks": 15,
    },
}

TASK_LINES = {
    "tharp_trade_your_way": (
        "- [x] B4.B1 Tharp Trade Your Way to Financial Freedom — 181 pdf pp (2-up scan; "
        "book-page cites calibrated), 661 entries, 38 figures, 14 playbooks, drift=0/45, sha 49df4711c4c2"
    ),
    "tharp_position_sizing": (
        "- [x] B4.B2 Tharp Definitive Guide to Position Sizing — 399 pdf pp (OCR), 821 entries, "
        "59 figures, 15 playbooks (SQN/CPR/heat/R-drawdown parametrized), drift=0/40, sha 47fb22f4b6c0"
    ),
    "vince_portfolio_math": (
        "- [x] B4.B3 Vince Handbook of Portfolio Mathematics — 445 pdf pp, 1036 entries, 83 figures, "
        "13 playbooks (HPR/TWR/optimal-f/LSD/new-model parametrized), drift=0/64, sha d1cf8857f86e"
    ),
    "thorp_kelly": (
        "- [x] B4.B4 Thorp Kelly criterion paper — 44 pdf pp, 139 entries, 82 parametrized formulas "
        "(f*=(bp−q)/b, f*=(m−r)/s², drawdown exponent law, fractional band), 10 playbooks, drift=0/24, sha 923bb15a486e"
    ),
    "elder_new_trading": (
        "- [x] B4.B5 Elder The New Trading for a Living — 312 pdf pp, 698 entries, 71 figures, "
        "15 playbooks (2%/6% rules + Iron Triangle + triple-screen as gate/exit candidates), drift=0/43, sha 59ca8c56abcf"
    ),
}

REPORT = """
--- §T batch report (would-be send; Telegram DOWN; delivered via chat) ---
📊 Skill Trade Report — Batch 4
🕒 UTC 2026-12-09 (session end)
[████████████████████] 100.0%
Done ✅:
 - Tharp — Trade Your Way to Financial Freedom (181pp 2-up, 661 entries, drift=0/45)
 - Tharp — Definitive Guide to Position Sizing (399pp OCR, 821 entries, drift=0/40)
 - Vince — Handbook of Portfolio Mathematics (445pp, 1036 entries, drift=0/64)
 - Thorp — The Kelly Criterion (44pp, 139 entries, 82 parametrized formulas, drift=0/24)
 - Elder — The New Trading for a Living (312pp, 698 entries, drift=0/43)
 - Anchors Book 25-29 appended (29 total); batch-4 playbooks 67 (cumulative 222)
Undone:
 - none (5/5 learned at 100% coverage each)
Broke (verbatim scrubbed):
 - GH_TOKEN/TG_BOT_TOKEN placeholders → GitHub ping HTTP 401 {"message":"Bad credentials"}; Telegram getMe HTTP 000 ×2 — integrations STOPPED, §T texts logged, fresh tokens requested
 - Sandbox recycle mid-session restored pre-session snapshot — full rebuild from canonical remote 315e163 + upload/ (byte-exact re-verified); durability snapshots now in download/
 - Push BLOCKED (no GH_TOKEN): `fatal: could not read Username for 'https://github.com'` (GIT_TERMINAL_PROMPT=0); commits local under verified identity, awaiting token
 - No batch4_3.zip arrived → chan_algorithmic (B3) stays MISSING (§5.7)
Backtest gate: CLOSED (all 7 batches must be learned + this file complete; awaiting Folder 5)
STOP: awaiting Folder 5 (Batch 5).
"""


def main() -> None:
    sp = REPO / "inbox" / "state.json"
    state = json.loads(sp.read_text())
    b4 = state["batch4"]
    for book_id, st in BOOK_STATS.items():
        cur = b4["books"][book_id]
        cur.update(st)
        cur["status"] = "learned"
        cur["coverage"] = "100%"
    b4["batch4_status"] = (
        "COMPLETE: 5/5 books learned @100% coverage; anchors Book 25-29 (29 total); "
        "67 batch-4 playbook candidates (cumulative 222); batch report logged; "
        "STOP awaiting folder 5; backtest gate CLOSED"
    )
    b4["batch_report_sha256_12"] = ""
    state["next_expected"] = (
        "Folder 5 (Batch 5) from owner — do NOT start B5 until manifest+zips arrive; "
        "backtest gate remains CLOSED"
    )
    sp.write_text(json.dumps(state, indent=1) + "\n")
    print("state.json updated")

    tp = REPO / "task.md"
    txt = tp.read_text()
    changed = 0
    for old, new in [
        ("- [ ] B4.B1 Tharp Trade Your Way to Financial Freedom (2-up scan; book-page cites via calibration)",
         TASK_LINES["tharp_trade_your_way"]),
        ("- [ ] B4.B2 Tharp Definitive Guide to Position Sizing (OCR book; SQN + sizing models)",
         TASK_LINES["tharp_position_sizing"]),
        ("- [ ] B4.B3 Vince Handbook of Portfolio Mathematics (optimal-f parametrized)",
         TASK_LINES["vince_portfolio_math"]),
        ("- [ ] B4.B4 Thorp Kelly criterion paper (parametrized Kelly required)",
         TASK_LINES["thorp_kelly"]),
        ("- [ ] B4.B5 Elder The New Trading for a Living (2%/6% rules + triple-screen as gate/exit candidates)",
         TASK_LINES["elder_new_trading"]),
        ("- [ ] B4.X1 anchors Book 25-29 appended; position-sizing formulas parametrized (R-multiples, optimal-f, Kelly; Elder 2%/6% + triple-screen)",
         "- [x] B4.X1 anchors Book 25-29 appended (29 total; 222 cumulative playbook candidates); position-sizing formulas parametrized (R-multiples + SQN, optimal-f/LSD, Kelly + drawdown law; Elder 2%/6% + Iron Triangle + triple-screen)"),
        ("- [ ] B4.X2 batch report (§T4; Telegram DOWN → logged to inbox/intake_log_b4.txt + delivered via chat); push attempt after secret-scan; STOP awaiting folder 5",
         "- [x] B4.X2 batch report logged to inbox/intake_log_b4.txt + delivered via chat (§T4 format; Telegram DOWN); push attempted after secret-scan (BLOCKED, no token — verbatim error logged); STOP awaiting folder 5"),
    ]:
        if old in txt:
            txt = txt.replace(old, new)
            changed += 1
    tp.write_text(txt)
    print(f"task.md: {changed}/7 lines updated")

    log = REPO / "inbox" / "intake_log_b4.txt"
    if REPORT.strip().splitlines()[0] not in log.read_text():
        with open(log, "a") as f:
            f.write(REPORT)
        print("batch report appended to intake log")


if __name__ == "__main__":
    main()

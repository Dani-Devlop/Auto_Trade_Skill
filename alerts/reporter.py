"""Telegram reporter (§T): direct Bot API sends, exact §T4 message format.

- T2: plain text via api.telegram.org/bot<TOKEN>/sendMessage, chat_id=owner,
  disable_web_page_preview=true. NEVER scheduled messages; sends on trigger.
- T4/T5: progress bar (20 chars, filled = round(percent/5)), percent 1 decimal.
- S8: every outbound text is secret-scrubbed first.
- T8: on send failure retry once after 60s, then log locally and continue.
"""
from __future__ import annotations

import datetime
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# ---- secret scrubbing (S8) -------------------------------------------------
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"gho_[A-Za-z0-9]{20,}"),
    re.compile(r"ghu_[A-Za-z0-9]{20,}"),
    re.compile(r"ghs_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b"),          # telegram bot tokens
    re.compile(r"AKIA[0-9A-Z]{16}"),                          # aws keys
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),              # slack
    re.compile(r"(?i)(password|passwd|pwd|secret|api[_-]?key|token)\s*[=:]\s*\S+"),
    re.compile(r"(?i)(MT5_PASSWORD|GH_TOKEN|TELEGRAM_BOT_TOKEN)\s*=\s*\S+"),
]


def scrub(text: str) -> str:
    """Remove any secret-looking substring before send/log (S8)."""
    out = text
    for pat in SECRET_PATTERNS:
        out = pat.sub("****", out)
    return out


# ---- .env loader (never prints values) --------------------------------------
def load_env(path: Path | None = None) -> dict:
    env = {}
    p = path or (ROOT / ".env")
    if p.exists():
        for line in p.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]  # strip surrounding quotes (quoted .env values)
            env[k.strip()] = v
    return env


def _env_value(key: str) -> str | None:
    val = os.environ.get(key)
    if val:
        return val
    return load_env().get(key)


# ---- §T4/T5 formatting -------------------------------------------------------
def progress_bar(percent: float, width: int = 20) -> str:
    filled = int(round(percent / 5.0))
    filled = max(0, min(width, filled))
    return "[" + "█" * filled + "░" * (width - filled) + "]"


def build_report(done: list[str], undone: list[str], broke: list[str] | None = None,
                 extra_lines: list[str] | None = None, now_utc: datetime.datetime | None = None) -> str:
    """Exact §T4 layout. done/undone are task ids like 'P0.1 scaffold'."""
    total = len(done) + len(undone)
    percent = (len(done) / total * 100.0) if total else 0.0
    ts = (now_utc or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "Skill Trade",
        "",
        "📊 Skill Trade Report",
        "🕒 %s UTC" % ts,
        "",
        "%s %.1f%%" % (progress_bar(percent), percent),
        "Done ✅:",
    ]
    lines += (done or ["(none)"])
    lines.append("")
    lines.append("Undone:")
    lines += (undone or ["(none)"])
    lines.append("")
    lines.append("Broke:")
    lines += (broke or ["none"])
    if extra_lines:
        lines.append("")
        lines += extra_lines
    return "\n".join(lines)


# ---- task.md parsing (T5: percent from task.md checkboxes) -------------------
def parse_task_md(path: Path | None = None) -> tuple[list[str], list[str]]:
    p = path or (ROOT / "task.md")
    done, undone = [], []
    for line in p.read_text().splitlines():
        m = re.match(r"^\s*-\s\[([ xX])\]\s*(.+?)\s*$", line)
        if m:
            (done if m.group(1).lower() == "x" else undone).append(m.group(2))
    return done, undone


def report_from_task_md(extra_lines: list[str] | None = None,
                        broke: list[str] | None = None,
                        now_utc: datetime.datetime | None = None) -> str:
    done, undone = parse_task_md()
    return build_report(done, undone, broke=broke, extra_lines=extra_lines, now_utc=now_utc)


# ---- sending (T2, T8) --------------------------------------------------------
TG_LIMIT = 3800  # safe under Telegram's 4096-char hard limit


def _chunk(text: str, limit: int = TG_LIMIT) -> list[str]:
    """Split text into <=limit-char chunks at line boundaries (part n/N)."""
    if len(text) <= limit:
        return [text]
    lines, parts, cur = text.splitlines(keepends=True), [], ""
    for ln in lines:
        while len(ln) > limit:  # single overlong line: hard-split
            parts.append(cur)
            cur = ""
            parts.append(ln[:limit])
            ln = ln[limit:]
        if len(cur) + len(ln) > limit:
            parts.append(cur)
            cur = ln
        else:
            cur += ln
    if cur.strip():
        parts.append(cur)
    if len(parts) > 1:
        parts = [p + "(part %d/%d)" % (i + 1, len(parts)) if i == len(parts) - 1
                 else p.rstrip("\n") + "\n(cont.)" for i, p in enumerate(parts)]
    return parts


def send_telegram(text: str, bot_token: str | None = None, chat_id: str | None = None,
                  retry_wait_seconds: int = 60, _sleep=time.sleep) -> dict:
    """Direct HTTPS POST. Scrubs secrets (S8). Retries once after 60s (T8).
    Chunks long reports into multiple messages (Telegram 4096-char limit).
    Returns dict {ok: bool, status/error}. NEVER raises, NEVER blocks builds.
    """
    token = bot_token or _env_value("TELEGRAM_BOT_TOKEN")
    chat = chat_id or _env_value("TELEGRAM_OWNER_CHAT_ID")
    if not token or not chat:
        return {"ok": False, "error": "missing TELEGRAM_BOT_TOKEN or TELEGRAM_OWNER_CHAT_ID"}
    chunks = _chunk(scrub(text))
    first_error = None
    for chunk in chunks:
        res = _send_one(chunk, token, chat, retry_wait_seconds, _sleep)
        if not res["ok"]:
            if first_error is None:
                first_error = res
    if first_error is not None:
        return first_error
    return {"ok": True, "status": 200, "messages": len(chunks)}


def _send_one(payload_text: str, token: str, chat: str,
              retry_wait_seconds: int, _sleep=time.sleep) -> dict:
    url = "https://api.telegram.org/bot%s/sendMessage" % token
    data = urllib.parse.urlencode({
        "chat_id": chat,
        "text": payload_text,
        "disable_web_page_preview": "true",
    }).encode()
    attempts = [0, retry_wait_seconds]
    result = {"ok": False, "error": "untried"}
    for i, wait in enumerate(attempts):
        if i > 0:
            _sleep(wait)  # T8: retry once after 60s
        try:
            req = urllib.request.Request(url, data=data, method="POST")
            with urllib.request.urlopen(req, timeout=20) as resp:
                body = resp.read().decode()
                if resp.status == 200 and '"ok":true' in body.replace(" ", ""):
                    return {"ok": True, "status": resp.status}
                result = {"ok": False, "error": "http %s: %s" % (resp.status, scrub(body[:200]))}
        except Exception as exc:  # noqa: BLE001 - reporter must never crash the build
            result = {"ok": False, "error": scrub("%s: %s" % (type(exc).__name__, exc))}
    return result


# ---- CLI ---------------------------------------------------------------------
def main() -> int:
    import argparse
    ap = argparse.ArgumentParser(description="Send a §T4 Skill Trade report")
    ap.add_argument("--auto", action="store_true", help="build report from task.md")
    ap.add_argument("--text", default=None, help="raw text to send instead")
    ap.add_argument("--dry-run", action="store_true", help="print message, do not send")
    args = ap.parse_args()
    msg = args.text or report_from_task_md()
    print(scrub(msg))
    if args.dry_run:
        return 0
    res = send_telegram(msg)
    print("send result:", res)
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())

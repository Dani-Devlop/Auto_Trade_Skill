"""Reporter tests: exact §T4/T5 format, scrubbing, task.md parsing, send+retry."""
import datetime
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401  (adds module dirs to sys.path)

import unittest
from unittest import mock

import reporter
from reporter import (build_report, progress_bar, scrub, parse_task_md,
                      report_from_task_md, send_telegram)

NOW = datetime.datetime(2026, 12, 5, 18, 0, 0, tzinfo=datetime.timezone.utc)


class TestFormat(unittest.TestCase):
    def test_progress_bar(self):
        self.assertEqual(progress_bar(0.0), "[" + "░" * 20 + "]")
        self.assertEqual(progress_bar(100.0), "[" + "█" * 20 + "]")
        self.assertEqual(progress_bar(50.0), "[" + "█" * 10 + "░" * 10 + "]")
        self.assertEqual(progress_bar(33.3), "[" + "█" * 7 + "░" * 13 + "]")

    def test_exact_t4_layout(self):
        msg = build_report(done=["P0.1 scaffold"], undone=["P1.1", "P1.2"],
                           broke=[], now_utc=NOW)
        expected = ("Skill Trade\n"
                    "\n"
                    "📊 Skill Trade Report\n"
                    "🕒 2026-12-05 18:00:00 UTC\n"
                    "\n"
                    "[███████░░░░░░░░░░░░░] 33.3%\n"
                    "Done ✅:\n"
                    "P0.1 scaffold\n"
                    "\n"
                    "Undone:\n"
                    "P1.1\n"
                    "P1.2\n"
                    "\n"
                    "Broke:\n"
                    "none")
        self.assertEqual(msg, expected)

    def test_broke_lines_rendered(self):
        msg = build_report(done=["a"], undone=["b"], broke=["P9.9 oops"])
        self.assertIn("P9.9 oops", msg)
        self.assertNotIn("none\n", msg.split("Broke:")[1])

    def test_percent_one_decimal(self):
        msg = build_report(done=["1", "2", "3"], undone=["4"], now_utc=NOW)
        self.assertIn("75.0%", msg)
        msg0 = build_report(done=[], undone=list("abcdefghij"), now_utc=NOW)
        self.assertIn("0.0%", msg0)


class TestScrub(unittest.TestCase):
    def test_scrubs_github_pat(self):
        self.assertEqual(scrub("token " + "ghp_" + "A" * 24 + " done"),
                         "token **** done")

    def test_scrubs_telegram_token(self):
        text = "bot 1234567890:" + "A" * 35 + " failed"
        self.assertNotIn("A" * 35, scrub(text))
        self.assertIn("bot", scrub(text))

    def test_scrubs_password_assignment(self):
        text = "connect failed password=hunter2secret retry"
        self.assertNotIn("hunter2secret", scrub(text))

    def test_plain_text_untouched(self):
        self.assertEqual(scrub("build phase P3 complete, 61 tests ok"),
                         "build phase P3 complete, 61 tests ok")


class TestTaskMd(unittest.TestCase):
    def test_parse_real_task_md(self):
        from pathlib import Path
        raw = (Path(reporter.__file__).resolve().parents[1] / "task.md").read_text()
        expected = sum(1 for line in raw.splitlines()
                       if line.strip().startswith("- ["))
        done, undone = parse_task_md()
        total = len(done) + len(undone)
        self.assertEqual(total, expected)
        self.assertGreaterEqual(total, 20)
        for task in done + undone:
            self.assertRegex(task.split()[0],
                             r"^(?:(?:\d{1,2}[A-Z]|[A-Z]{1,2})\.)?[A-Z]{1,2}\d*[A-Za-z0-9]*(?:\.[A-Za-z0-9]+)*$")  # P=build, R=research, B=batch, 2B/2C/2H=phase, F=intel+ scheme (2H allows letter-only segments: 2H.CONFIG, 2H.P)

    def test_report_from_task_md_shape(self):
        msg = report_from_task_md(now_utc=NOW)
        self.assertIn("Skill Trade Report", msg)
        self.assertIn("%", msg)


class TestSend(unittest.TestCase):
    def _resp(self, status=200, body='{"ok":true,"result":{}}'):
        m = mock.MagicMock()
        m.status = status
        m.read = lambda: body.encode()
        m.__enter__ = lambda s: m
        m.__exit__ = lambda s, *a: False
        return m

    def test_send_ok(self):
        with mock.patch("urllib.request.urlopen", return_value=self._resp()) as urlopen:
            res = send_telegram("hello", bot_token="1234567890:" + "A" * 35,
                                chat_id="42")
        self.assertTrue(res["ok"])
        args, kwargs = urlopen.call_args
        data = args[0].data.decode()
        self.assertIn("chat_id=42", data)
        self.assertIn("disable_web_page_preview=true", data)

    def test_retry_once_after_60s(self):
        sleeps = []
        with mock.patch("urllib.request.urlopen",
                        side_effect=[Exception("boom"), self._resp()]) as urlopen:
            res = send_telegram("hello", bot_token="1234567890:" + "A" * 35,
                                chat_id="42", retry_wait_seconds=60,
                                _sleep=sleeps.append)
        self.assertTrue(res["ok"])
        self.assertEqual(sleeps, [60])
        self.assertEqual(urlopen.call_count, 2)

    def test_failure_never_raises(self):
        with mock.patch("urllib.request.urlopen",
                        side_effect=Exception("down")):
            res = send_telegram("hello", bot_token="1234567890:" + "A" * 35,
                                chat_id="42", _sleep=lambda s: None)
        self.assertFalse(res["ok"])
        self.assertIn("down", res["error"])

    def test_missing_config_reported_not_raised(self):
        with mock.patch("reporter.load_env", return_value={}):
            res = send_telegram("hello", bot_token=None, chat_id=None)
        self.assertFalse(res["ok"])
        self.assertIn("missing", res["error"])


if __name__ == "__main__":
    unittest.main()

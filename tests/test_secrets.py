"""Secret-contract tests (§S3): no secret patterns in tracked files; .env ignored."""
import subprocess
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import bootstrap  # noqa: F401  (adds module dirs to sys.path)

import unittest
from pathlib import Path

from secret_scan import scan, tracked_files, PATTERNS

ROOT = Path(__file__).resolve().parents[1]


class TestSecretContract(unittest.TestCase):
    def test_no_secret_patterns_in_tracked_files(self):
        hits = scan(ROOT)
        self.assertEqual(hits, [], "secret scanner hits: %s" % hits)

    def test_env_file_is_gitignored(self):
        out = subprocess.run(["git", "check-ignore", ".env"], cwd=ROOT,
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, ".env must be gitignored (§S3)")

    def test_env_not_tracked(self):
        files = tracked_files(ROOT)
        self.assertNotIn(".env", files)
        self.assertNotIn("trader/config.json", files)

    def test_gitignore_covers_contract_paths(self):
        gi = (ROOT / ".gitignore").read_text()
        for entry in [".env", ".env.*", "*.secret", "trader/secrets*"]:
            self.assertIn(entry, gi)

    def test_scanner_detects_known_patterns(self):
        import re
        names = [name for name, _ in PATTERNS]
        self.assertIn("github-pat", names)
        self.assertIn("aws-access-key", names)
        for name, pat in PATTERNS:
            if name == "github-pat":
                self.assertTrue(pat.search("x " + "ghp_" + "A" * 24 + " y"))
            if name == "telegram-bot-token":
                self.assertTrue(pat.search("1234567890:AA" + "b" * 30))

    def test_precommit_config_exists(self):
        cfg = ROOT / ".pre-commit-config.yaml"
        self.assertTrue(cfg.exists())
        self.assertIn("secret_scan", cfg.read_text())


if __name__ == "__main__":
    unittest.main()

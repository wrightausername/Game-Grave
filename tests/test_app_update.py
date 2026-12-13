"""The sidebar Update button's rules (owner, 2026-12-13: "I want an update button like my CB studio on game grave")."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gg_desktop import update_install_core as core  # noqa: E402


class Rules(unittest.TestCase):
    def test_builds_compare_by_run_number(self):
        self.assertEqual(core.run_number("preview-run-49031997227"), 49031997227)
        self.assertIsNone(core.run_number("preview"))
        self.assertEqual(core.verdict("preview-run-50000", "preview-run-40000"), "update")
        self.assertEqual(core.verdict("preview-run-40000", "preview-run-50000"), "current")
        self.assertEqual(core.verdict("preview-run-50000", "preview-run-50000"), "current")
        self.assertEqual(core.verdict("preview-run-50000", ""), "unknown")
        self.assertEqual(core.verdict("", "preview-run-1000"), "none")

    def test_words(self):
        self.assertTrue(core.when_text("2026-12-12T22:45:25Z", local=False).startswith("Dec 12, 10:45 PM"))
        self.assertEqual(core.when_text("soon"), "")
        q = core.update_question("Dec 12, 5:45 PM", 271.9)
        self.assertIn("272 MB", q)
        self.assertIn("SHA-256", q)
        self.assertIn("opens again", q)
        self.assertNotIn("safe", q.lower())
        self.assertIn("may be the same one", core.update_question("", 10, known=False))
        self.assertIn("contents=write", core.TOKEN_URL)
        self.assertIn("expires_in=366", core.TOKEN_URL)


class Check(unittest.TestCase):
    def setUp(self):
        from gg_desktop import app_update
        self.au = app_update
        from updater import gg_updater
        self.up = gg_updater

    def release(self, tag="preview-run-60000"):
        return {"tag": tag, "created": "2026-12-13T15:00:00Z", "setup": {"url": "u", "size": 100}, "sum": {"url": "s"}}

    def run_check(self, mine, token="k", releases=None, pick=None, error=None):
        with patch.object(self.au.build_stamp, "TAG", mine), \
             patch.object(self.up, "find_token", return_value=token), \
             patch.object(self.up, "list_releases", side_effect=error, return_value=releases or []), \
             patch.object(self.up, "pick_release", return_value=pick):
            return self.au.check_now()

    def test_answers(self):
        self.assertEqual(self.run_check("preview-run-1000", token="")["status"], "needs_key")
        self.assertEqual(self.run_check("preview-run-1000", pick=self.release())["status"], "update")
        self.assertEqual(self.run_check("preview-run-60000", pick=self.release())["status"], "current")
        self.assertEqual(self.run_check("", pick=self.release())["status"], "unknown")
        hidden = self.run_check("preview-run-1000", pick=None)
        self.assertEqual(hidden["status"], "needs_key")
        self.assertIn("Read and write", hidden["message"])
        refused = self.run_check("preview-run-1000", error=self.up.UpdaterError("GitHub did not allow this request (401)."))
        self.assertEqual(refused["status"], "needs_key")
        offline = self.run_check("preview-run-1000", error=self.up.UpdaterError("Could not reach GitHub: offline"))
        self.assertEqual(offline["status"], "error")

    def test_own_build_falls_back_to_the_updaters_record(self):
        with patch.object(self.au.build_stamp, "TAG", ""), \
             patch.object(self.up, "read_state", return_value={"installed_tag": "preview-run-7000"}):
            self.assertEqual(self.au.my_tag(), "preview-run-7000")


class Key(unittest.TestCase):
    def test_key_round_trip_and_forget(self):
        import os
        import tempfile
        from updater import gg_updater as up
        with tempfile.TemporaryDirectory() as temp, patch.object(up, "state_dir", return_value=Path(temp)), \
                patch.dict(os.environ, {"GG_UPDATE_TOKEN": "", "GITHUB_TOKEN": "", "GH_TOKEN": ""}):
            how = up.save_token(" github_pat_abc \n")
            self.assertEqual(how, "windows" if os.name == "nt" else "file")
            self.assertEqual(up.find_token(), "github_pat_abc")
            if os.name == "nt":
                self.assertFalse((Path(temp) / "token.txt").exists(), "never kept as plain text on Windows")
                self.assertNotIn(b"github_pat_abc", (Path(temp) / "token.dpapi").read_bytes())
            up.forget_token()
            self.assertEqual(up.find_token(), "")


if __name__ == "__main__":
    unittest.main()

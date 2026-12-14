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
        self.assertIn("contents=read", core.TOKEN_URL)
        self.assertIn("expires_in=366", core.TOKEN_URL)


def raw(tag, created="2026-12-13T15:00:00Z", draft=False, body="- New thing"):
    return {"tag_name": tag, "name": tag, "created_at": created, "draft": draft, "body": body,
            "assets": [{"name": "GameGrave-Crimson-Preview-Setup.exe", "url": "https://api.github.com/a/1", "size": 100},
                       {"name": "GameGrave-Crimson-Preview-Setup.sha256", "url": "https://api.github.com/a/2", "size": 9}]}


class Check(unittest.TestCase):
    def setUp(self):
        from gg_desktop import app_update
        self.au = app_update
        from updater import gg_updater
        self.up = gg_updater

    def run_check(self, mine, token="", releases=(), error=None):
        with patch.object(self.au.build_stamp, "TAG", mine), \
             patch.object(self.up, "find_token", return_value=token), \
             patch.object(self.up, "list_releases", side_effect=error, return_value=list(releases)) as listed:
            return self.au.check_now(), listed

    def test_answers_without_a_key(self):
        two = [raw("preview-run-60000"), raw("preview-run-50000", "2026-12-12T15:00:00Z")]
        result, listed = self.run_check("preview-run-50000", releases=two)
        self.assertEqual(result["status"], "update")
        self.assertEqual(listed.call_args[0][0], "", "no key is needed")
        self.assertEqual(result["release"]["notes"], "- New thing")
        self.assertEqual(self.run_check("preview-run-60000", releases=two)[0]["status"], "current")
        self.assertEqual(self.run_check("", releases=two)[0]["status"], "unknown")
        self.assertEqual(self.run_check("preview-run-1000", releases=[])[0]["status"], "none")
        offline = self.run_check("preview-run-1000", error=self.up.UpdaterError("Could not reach GitHub: offline"))[0]
        self.assertEqual(offline["status"], "error")

    def test_published_builds_win_over_old_drafts(self):
        result, _ = self.run_check("preview-run-1000", releases=[raw("preview-run-90000", draft=True),
                                                                   raw("preview-run-60000")])
        self.assertEqual(result["release"]["tag"], "preview-run-60000")

    def test_a_refused_key_falls_back_to_no_key(self):
        calls = []

        def answer(token):
            calls.append(token)
            if token:
                raise self.up.UpdaterError("GitHub did not allow this request (401).")
            return [raw("preview-run-60000")]
        with patch.object(self.au.build_stamp, "TAG", "preview-run-50000"), \
             patch.object(self.up, "find_token", return_value="old"), patch.object(self.up, "list_releases", side_effect=answer):
            self.assertEqual(self.au.check_now()["status"], "update")
        self.assertEqual(calls, ["old", ""])

    def test_go_back_picks_the_build_before(self):
        rel = [self.up.pick_release([raw(t)]) for t in ("preview-run-60000", "preview-run-50000", "preview-run-40000")]
        self.assertEqual(core.previous_release(rel, "preview-run-60000")["tag"], "preview-run-50000")
        self.assertIsNone(core.previous_release(rel, "preview-run-40000"))
        self.assertIsNone(core.previous_release(rel, ""))

    def test_own_build_falls_back_to_the_updaters_record(self):
        with patch.object(self.au.build_stamp, "TAG", ""), \
             patch.object(self.up, "read_state", return_value={"installed_tag": "preview-run-7000"}):
            self.assertEqual(self.au.my_tag(), "preview-run-7000")


class Notes(unittest.TestCase):
    def test_release_notes_from_commits(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
        import release_notes
        text = release_notes.notes(["Deals: chime \u2014 hourly", "Merge branch x", "CI: rerun", "deals: chime \u2014 hourly",
                                    "sidebar update button"])
        self.assertEqual(text, "- Deals: chime : hourly\n- Sidebar update button")
        self.assertEqual(release_notes.notes([]), "- Fixes and polish.")
        self.assertIn("And 5 smaller changes", release_notes.notes([f"change {n}" for n in range(20)]))
        stamped = release_notes.stamp("preview-run-5", "2026-12-14T00:00:00Z", "- A\n- B")
        scope = {}
        exec(stamped, scope)
        self.assertEqual((scope["TAG"], scope["NOTES"]), ("preview-run-5", "- A\n- B"))

    def test_notes_in_the_question_and_no_reopen_on_close(self):
        q = core.update_question("Dec 14, 9:00 AM", 280, notes="- One\n- Two")
        self.assertIn("What's new:\n- One\n- Two", q)
        self.assertNotIn("What's new", core.update_question("", 280))
        self.assertIn("And 2 more", core.short_notes("\n".join(f"- {n}" for n in range(10))))
        script = core.install_script("C:\\s.exe", "preview-run-5", "C:\\st.json", "C:\\gg.exe", reopen=False)
        self.assertNotIn("Start-Process -FilePath $exe", script)
        self.assertIn("Start-Process -FilePath $exe", core.install_script("C:\\s.exe", "preview-run-5", "C:\\st.json",
                                                                          "C:\\gg.exe"))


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

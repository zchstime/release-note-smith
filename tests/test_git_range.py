import io
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from release_note_smith.__main__ import main


class GitRangeTests(unittest.TestCase):
    def git(self, *args):
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=Example",
             "-c", "user.email=example@example.invalid", *args],
            check=True, capture_output=True,
        )

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "example repository"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("commit", "--allow-empty", "-m", "feat: previous release")
        self.git("tag", "v1")
        self.git("commit", "--allow-empty", "-m", "fix(core): included change")
        self.git("tag", "-a", "release/v2", "-m", "Release two")
        self.git("commit", "--allow-empty", "-m", "docs: unreleased change")
        self.git("branch", "release/v2")

    def notes(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            main([str(self.repo), "--repo", "--version", "2", *args])
        return output.getvalue()

    def test_tag_range_excludes_start_and_stops_at_annotated_tag(self):
        notes = self.notes("--from-tag", "v1", "--to-tag", "release/v2")
        self.assertIn("**core:** included change", notes)
        self.assertNotIn("previous release", notes)
        self.assertNotIn("unreleased change", notes)

    def test_open_ranges_and_default_history(self):
        since = self.notes("--from-tag", "v1")
        self.assertIn("unreleased change", since)
        self.assertNotIn("previous release", since)
        through = self.notes("--to-tag", "release/v2")
        self.assertIn("previous release", through)
        self.assertNotIn("unreleased change", through)
        self.assertIn("unreleased change", self.notes())

    def test_invalid_tags_and_file_mode_leave_output_untouched(self):
        output = self.repo / "notes.md"
        output.write_text("unchanged")
        for args in (["--repo", "--to-tag", "HEAD"],
                     ["--repo", "--from-tag=v1..HEAD"],
                     ["--repo", "--to-tag=--all"],
                     ["--repo", "--to-tag", "missing"],
                     ["--from-tag", "v1"]):
            with self.subTest(args=args), redirect_stderr(io.StringIO()) as err:
                with self.assertRaises(SystemExit) as exc:
                    main([str(self.repo), "--version", "2", "-o", str(output), *args])
                self.assertEqual(exc.exception.code, 2)
                self.assertIn("tag", err.getvalue())
                self.assertEqual(output.read_text(), "unchanged")

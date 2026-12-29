"""scripts/release_check.py, on throwaway repositories (python3 -m unittest discover -s scripts/tests)."""

import json
import os
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "release_check.py"
TITLE = "Release 2.1: something worth telling"
NOTES = f"""Title on GitHub: **{TITLE}**

<!-- notes: begin -->
What is new.
<!-- notes: end -->
"""


class ReleaseCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        self.root = self.tmp / "repo"
        self.root.mkdir()
        # No GIT_* variable: under a hook they would point git at the real repository.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        for name in ("GITHUB_REPOSITORY", "DEFAULT_BRANCH"):
            self.env.pop(name, None)
        self.env.update(HOME=str(self.tmp), XDG_CONFIG_HOME=str(self.tmp), PYTHONDONTWRITEBYTECODE="1")
        self.git("init", "--quiet", "--initial-branch=main")

    def git(self, *arguments):
        command = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                   "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false",
                   "-c", f"core.hooksPath={self.tmp / 'no-hooks'}", *arguments]
        result = subprocess.run(command, cwd=self.root, env=self.env, capture_output=True,
                                text=True, check=True)
        return result.stdout.strip()

    def commit(self, version="2.1", notes=NOTES):
        (self.root / "VERSION").write_text(version + "\n", encoding="utf-8")
        if notes is not None:
            (self.root / "tasks").mkdir(exist_ok=True)
            (self.root / "tasks" / "release-2.1-notes.md").write_text(notes, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "--quiet", "--allow-empty", "-m", "state")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def check(self, tag="v2.1", *extra, source=("--version-file", "VERSION"), make_tag=True):
        if make_tag:
            self.git("tag", tag)
        self.out = self.tmp / "out.md"
        return subprocess.run(
            [sys.executable, str(SCRIPT), tag, *source, "--notes-out", str(self.out),
             "--root", str(self.root), *extra],
            env=self.env, capture_output=True, text=True, check=False)

    def refused(self, result, reason):
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(reason, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertFalse(self.out.exists())

    def test_good_tag(self):
        self.commit()
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, TITLE + "\n")
        self.assertEqual(self.out.read_text(encoding="utf-8"), "What is new.\n")

    def test_version_from_a_command(self):
        self.commit()
        command = shlex.join([sys.executable, "-c", "print(2.1)"])
        result = self.check(source=("--version-command", command))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_wrong_form(self):
        self.commit()
        for tag in ("v3", "v3.1.0", "3.1", "v03.1"):
            with self.subTest(tag):
                self.refused(self.check(tag), "is not a release tag")

    def test_version_mismatch(self):
        self.commit(version="2.0")
        self.refused(self.check(), "reports version '2.0'")

    def test_commit_not_on_the_default_branch(self):
        self.commit()
        self.git("checkout", "--quiet", "-b", "side")
        self.git("commit", "--quiet", "--allow-empty", "-m", "side")
        self.refused(self.check(), "not on main")

    def test_missing_notes(self):
        self.commit(notes=None)
        self.refused(self.check(), "release-2.1-notes.md is missing")

    def test_missing_title_line(self):
        self.commit(notes=NOTES.replace("Title on GitHub", "Title"))
        self.refused(self.check(), "has no line 'Title on GitHub")

    def test_title_of_another_release(self):
        self.commit(notes=NOTES.replace("Release 2.1", "Release 2.0"))
        self.refused(self.check(), "has no line 'Title on GitHub")

    def test_empty_notes_block(self):
        self.commit(notes=NOTES.replace("What is new.\n", "  \n"))
        self.refused(self.check(), "has no text between")

    def test_checkout_is_not_the_tag(self):
        self.commit()
        self.git("tag", "v2.1")
        self.git("commit", "--quiet", "--allow-empty", "-m", "later")
        result = self.check(make_tag=False)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("check out v2.1 first", result.stderr)

    def test_tag_that_does_not_exist(self):
        self.commit()
        result = self.check(make_tag=False)
        self.assertEqual(result.returncode, 2, result.stderr)

    def fake_gh(self, answer, status=0):
        """A gh on the PATH that answers every call the same way."""
        folder = self.tmp / "bin"
        folder.mkdir(exist_ok=True)
        (self.tmp / "answer.json").write_text(json.dumps(answer), encoding="utf-8")
        gh = folder / "gh"
        gh.write_text(f"#!/bin/sh\ncat '{self.tmp / 'answer.json'}'\nexit {status}\n", encoding="utf-8")
        gh.chmod(0o755)
        if not self.env["PATH"].startswith(f"{folder}{os.pathsep}"):
            self.env["PATH"] = f"{folder}{os.pathsep}{self.env['PATH']}"

    def run_of(self, created, status, conclusion):
        return {"created_at": created, "status": status, "conclusion": conclusion}

    @unittest.skipIf(os.name == "nt", "the stand-in for gh is a shell script")
    def test_checks(self):
        self.commit()
        self.git("tag", "v2.1")
        old = self.run_of("2026-01-01T00:00:00Z", "completed", "success")
        for runs, reason in (
            ([old], None),
            ([], "has no run"),
            ([old, self.run_of("2026-01-02T00:00:00Z", "completed", "failure")], "is not green"),
            ([old, self.run_of("2026-01-02T00:00:00Z", "in_progress", None)], "still running"),
        ):
            with self.subTest(reason):
                self.fake_gh({"workflow_runs": runs})
                result = self.check("v2.1", "--checks", "check.yml", make_tag=False)
                if reason is None:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.out.unlink()
                else:
                    self.refused(result, reason)

    @unittest.skipIf(os.name == "nt", "the stand-in for gh is a shell script")
    def test_gh_that_fails(self):
        self.commit()
        # The answer would pass: only gh's exit status says that it must not count.
        self.fake_gh({"workflow_runs": [self.run_of("2026-01-01T00:00:00Z", "completed", "success")]},
                     status=1)
        result = self.check("v2.1", "--checks", "check.yml")
        self.assertEqual(result.returncode, 2, result.stderr)


if __name__ == "__main__":
    unittest.main()

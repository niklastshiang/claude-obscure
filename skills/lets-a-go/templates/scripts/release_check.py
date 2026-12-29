#!/usr/bin/env python3
"""May this tag become a release? The gate of .github/workflows/release.yml.

    python3 scripts/release_check.py v2.1 --version-file VERSION --notes-out notes.md
    python3 scripts/release_check.py v2.1 --version-command "<prints 2.1>" --notes-out notes.md \\
        --checks check.yml

A version is <major>.<minor>, its tag v<major>.<minor>. Checked: the tag has that form, it equals
the version the project reports, its commit is checked out and on the default branch,
tasks/release-<major>.<minor>-notes.md has the line `Title on GitHub: **Release <major>.<minor>:
<catcher>**` and text between `<!-- notes: begin -->` and `<!-- notes: end -->`, and with --checks
the newest run of that workflow for the commit's push to the default branch is green (needs gh).

Prints the title and writes the notes' text to --notes-out.
Exit 0: yes. 1: no, with the reasons. 2: could not run.
"""

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

BEGIN, END = "<!-- notes: begin -->", "<!-- notes: end -->"
NUMBER = r"(?:0|[1-9][0-9]*)"
TAG = re.compile(rf"v({NUMBER}\.{NUMBER})")


class Broken(Exception):
    """The check could not run; the message says why."""


def run(command: list[str], root: Path) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(command, cwd=root, capture_output=True, text=True, check=False)
    except OSError as error:
        raise Broken(f"{command[0]} could not be started: {error}") from None


def output(command: list[str], root: Path) -> str:
    result = run(command, root)
    if result.returncode != 0:
        raise Broken(f"{shlex.join(command)} failed: {(result.stderr or result.stdout).strip()}")
    return result.stdout.strip()


def reported_version(root: Path, file: str | None, command: str | None) -> str:
    if command is not None:
        words = shlex.split(command)
        if not words:
            raise Broken("--version-command is empty")
        return output(words, root)
    try:
        return (root / file).read_text(encoding="utf-8").strip()
    except OSError as error:
        raise Broken(f"the version file could not be read: {error}") from None


def on_branch(commit: str, branch: str, root: Path) -> bool:
    ref = f"refs/remotes/origin/{branch}"
    result = run(["git", "merge-base", "--is-ancestor", commit, ref], root)
    if result.returncode not in (0, 1):
        raise Broken(f"cannot compare with origin/{branch}: {result.stderr.strip()}")
    return result.returncode == 0


def read_notes(root: Path, version: str) -> tuple[str, str, list[str]]:
    """The title, the text and what is wrong with the notes file."""
    path = f"tasks/release-{version}-notes.md"
    file = root / path
    if not file.is_file():
        return "", "", [f"{path} is missing"]
    text = file.read_text(encoding="utf-8")
    faults = []
    title = re.search(
        rf"^Title on GitHub:[ \t]*\*\*(Release {re.escape(version)}: [^\n]*[^\s*])\*\*[ \t]*$",
        text,
        re.MULTILINE,
    )
    if not title:
        faults.append(f"{path} has no line 'Title on GitHub: **Release {version}: <catcher>**'")
    block = re.search(rf"{re.escape(BEGIN)}(.*?){re.escape(END)}", text, re.DOTALL)
    body = block[1].strip() if block else ""
    if not body:
        faults.append(f"{path} has no text between '{BEGIN}' and '{END}'")
    return title[1] if title else "", body + "\n", faults


def checks_fault(workflow: str, commit: str, branch: str, root: Path) -> str | None:
    repository = os.environ.get("GITHUB_REPOSITORY") or "{owner}/{repo}"
    path = (
        f"repos/{repository}/actions/workflows/{workflow}/runs"
        f"?head_sha={commit}&branch={branch}&event=push"
    )
    answer = output(["gh", "api", path], root)
    try:
        runs = json.loads(answer)["workflow_runs"]
        if not runs:
            return f"{workflow} has no run for {commit[:7]} on {branch}"
        newest = max(runs, key=lambda entry: entry["created_at"])
        if newest["status"] != "completed":
            return f"{workflow} is still running for {commit[:7]}: run this again when it is green"
        if newest["conclusion"] != "success":
            return f"{workflow} is not green for {commit[:7]}: {newest['conclusion']}"
    except (ValueError, KeyError, TypeError):
        raise Broken(f"GitHub's answer about {workflow} could not be read") from None
    return None


def check(given: argparse.Namespace) -> tuple[str, str, list[str]]:
    """The title, the notes' text and the reasons against the release."""
    root = given.root
    match = TAG.fullmatch(given.tag)
    if not match:
        return "", "", [f"'{given.tag}' is not a release tag: v<major>.<minor>, such as v2.1"]
    version = match[1]
    commit = output(["git", "rev-parse", "--verify", f"refs/tags/{given.tag}^{{commit}}"], root)
    if output(["git", "rev-parse", "HEAD"], root) != commit:
        raise Broken(f"the files are read from the checkout: check out {given.tag} first")
    faults = []
    reported = reported_version(root, given.version_file, given.version_command)
    if reported != version:
        faults.append(f"the tag is {given.tag}, but the project reports version '{reported}'")
    if not on_branch(commit, given.branch, root):
        faults.append(f"{given.tag} is on {commit[:7]}, which is not on {given.branch}")
    title, body, wrong = read_notes(root, version)
    faults += wrong
    if given.checks:
        fault = checks_fault(given.checks, commit, given.branch, root)
        if fault:
            faults.append(fault)
    return title, body, faults


def main(arguments: list[str]) -> int:
    parser = argparse.ArgumentParser(description="May this tag become a release?")
    parser.add_argument("tag")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--version-file", help="a file that holds the version and nothing else")
    source.add_argument("--version-command", help="a command that prints the version")
    parser.add_argument("--notes-out", required=True, type=Path)
    parser.add_argument("--checks", metavar="WORKFLOW", help="require this workflow to be green")
    parser.add_argument("--branch", default=os.environ.get("DEFAULT_BRANCH") or "main")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    given = parser.parse_args(arguments)
    try:
        title, body, faults = check(given)
        if not faults:
            given.notes_out.write_text(body, encoding="utf-8")
    except (Broken, OSError, UnicodeError) as reason:
        print(f"release_check: could not run: {reason}", file=sys.stderr)
        return 2
    if faults:
        for fault in faults:
            print(f"release_check: {fault}", file=sys.stderr)
        return 1
    print(title)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

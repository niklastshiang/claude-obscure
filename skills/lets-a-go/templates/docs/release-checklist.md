# Release checklist

For every release (`<major>.<minor>`, tag `v<major>.<minor>`). It grows with the product: a release
that adds a feature that matters adds a line under "Tried by hand".

## Before the tag

- [ ] `git fetch`; the checkout is current; the default branch is green.
- [ ] The repository's security alerts read.
- [ ] Versions checked on the web with the date; an update is its own commit.
- [ ] `docs/lessons.md` read through to the newest commit; a lesson seen twice is a rule.
- [ ] Two readers with a fresh context: one compared every document with the code, one reviewed
      the code changed since the last release. Their findings are fixed or listed as known, and
      fixes that came from a review were reviewed once more.
- [ ] Usage recorded (`python3 scripts/ai_usage.py --record <device>` on every device that worked
      on it) and the README's figures regenerated.
- [ ] The owner has said whether this is a major release (it has a catcher worth announcing) or a
      minor one, and the version is raised accordingly.
- [ ] `tasks/release-<major>.<minor>-notes.md` is final, with its title line and notes block, and
      the README shows this release's catcher near its top.
- [ ] Once, before the first release by tag: the environment `release` exists at the forge with
      the owner as its required reviewer and holds the signing secrets. A workflow that names an
      environment which does not exist gets one without protection, and signing would not wait.

## The tag and the draft

- [ ] The release commit is on the default branch and its checks are green.
- [ ] `git tag v<major>.<minor>` on that commit, then `git push origin v<major>.<minor>`.
- [ ] The release workflow is green up to the signing job; the owner approves it.
- [ ] A draft with title, notes and artefacts waits on GitHub.

## Tried by hand

With the artefacts of the draft, not a local build:

- [ ] Installed over the release before: everything is kept.
- [ ] A fresh install.
{{TRIED_BY_HAND}}

Then the owner publishes the draft. A published release is never replaced.

## After publishing

- [ ] Every public listing looked at as a user sees it.
- [ ] Branches that are wholly merged deleted; the others listed for the owner.

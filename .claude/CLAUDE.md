# claude-obscure: project rules

This repository follows its own skill, `skills/house-rules/SKILL.md` (plugin `kickoff`). The Day 1 decisions
for this repository:

- Language: files, comments and commit messages in English; Claude talks with the owner in
  German.
- Licence: MIT (owner, 2026-11-16). Third-party skills keep their own licence (agent-skills, clarity,
  TokenEconomizer: MIT as of 2026-11-17; graphify: Apache-2.0 as of 2026-11-18) and are fetched,
  never copied into this repository.
- Runtime: Claude Code 2.1.324 or later (TokenEconomizer's marketplace is pinned by commit);
  bash and git for `install.sh`; Python 3.10 or later for the checks and for TokenEconomizer, 3.11 or later for graphify.
- Versions: `<major>.<minor>` as in `principles.md` (owner, 2026-12-29; plain integers before,
  2026-11-18). Until the first release, after Phase 3 of `tasks/plan.md`, the plugin manifest has
  no `version`, so every commit is an update. The first release sets `"version": "1.0"` and the
  tag `v1.0`, together with a check that the two agree; whether the manifest takes two parts is
  read in Claude Code's documentation on that day.
- Hosting: GitHub, public.
- Third-party code is pinned to reviewed commits. To move a pin, read the diff since the old
  commit (for plugins with hooks: every hook and script), then change the sha in
  `.claude-plugin/marketplace.json` and `install.sh` together, and write the review into the commit
  message. `scripts/check_repo.py` fails when the two files disagree. graphify is a Python
  package, not a plugin: its sha stands in `install.sh` (`GRAPHIFY_SHA`) and `README.md`; to move
  it, read what `graphify install` writes, the hooks it can register, and every network path.
- Facts about outside projects (licence, last commit, maintenance) come from the web on the
  day they are written down, with that date.
- Secrets: none belong in this repository.
- Usage per device (owner, 2026-11-24): every computer that works here records its Claude Code
  tokens and active time at the end of a session that commits and before a release:
  `python3 scripts/ai_usage.py --record <device>` (a short name of one's own, never the host's;
  this Linux computer is `linux`), and `docs/usage/<device>.json` goes into that commit. A session
  started in another folder counts with `--log <its .jsonl>`. Then `python3 scripts/badges.py`
  and the README's table under ORIGIN (`--summary`).

## Checks

One tier, it takes seconds: `scripts/check.sh` (shellcheck, `scripts/check_repo.py`,
`claude plugin validate .`). The pre-commit hook and CI (`.github/workflows/check.yml`) run it.
Enable the hook in every clone: `git config core.hooksPath .githooks`.

# Spec: Lessons, part 4

Status: approved by the owner (2026-12-29: "ja, alle regeln", "ansonsten wie du gesagt hast") and built the same day. Plan and tasks: `tasks/plan.md`, Phase 2d. The owner's answers to the open questions are at the end.

## Objective

`house-rules` and `lets-a-go` hold what Stickler taught up to 2026-11-26 (`SPEC-lessons-3.md`). Since then Stickler made releases 11 to 21 (about 500 commits), and a second project was started with `/kickoff:lets-a-go` and brought to ten releases: Tiggidy Taggidy, an Android app with a Rust core (about 850 commits, from 2026-11-28). It is the first project that kept a `docs/lessons.md` from the start.

This change brings in what holds for any project, by the measure of part 3 (owner, 2026-11-26): a rule names no language, framework, operating system or tool, and a project of another kind could break it. The owner asked on 2026-12-29 for CI and languages in particular, and for a check of version numbers with a major and a minor part.

## Sources

- **Tiggidy Taggidy:** `docs/lessons.md` (read through to 2b5d7655, 2026-12-29), `CLAUDE.md`, ADRs 0003, 0008 and 0013 and the release checklist on `origin/main`, read by Claude on 2026-12-29. A subagent read the history of the workflows, the check scripts, the floor guard and `CONSTRAINTS.md`.
- **Stickler:** it has no lessons file. A subagent read the subjects and messages of the commits on `origin/main` since 2026-11-26 15:00, ADRs 0006, 0009 and 0010 and the done notes; it did not read most diffs, the release notes or CI logs.
- Of the subagents' claims, 25 commits were opened and compared; all held. Counts they took from `gh` (runs by result) were not counted again.
- Releases and tags of Stickler, Tiggidy Taggidy, Taaada and the tshia.ng theme, read with `gh release list` and `git tag` on 2026-12-29.

## The changes

"Seen" counts separate occasions. T is Tiggidy Taggidy, S is Stickler.

### `house-rules`, new section: CI That Earns Its Minutes

1. **Count the red runs by cause before changing CI.**
   *Evidence: S, 29 of the 44 runs that were not green among the last 120 had only got no Mac runner (1a75693); T, 9 of 19 commits that repaired CI mended tests that depended on timing or on what another test left.*
2. **One commit is checked once, and a newer push ends the older run**, never on `main` and never for a tag. Costly jobs start only for the files they read. Where a run is left out, every doubt answers "run", and the guard over the diff runs always.
   *Evidence: T b0e228a8 (`ci_scope.sh`); S 1a75693.*
3. **A slow tier is split into parts that run side by side, by the same script**, and a test holds that the parts together are the whole tier.
   *Evidence: T b0e228a8; the median green run went from 10.2 to 3.5 minutes, a figure that also counts runs which skip the slow jobs.*
4. **What a check or a build fetches from outside is cached under the key of what pins it, fetched with a retry that lasts minutes, and, for a build input, kept as a checked copy.**
   *Evidence: T be02b6ba (90 MB on every run, four answers 429 within 7 s; 294 s without the cache, 72 s with it); S 2d054ec (a host answered 503 for over an hour, twice in a day), 3a8446b. Seen 4 times in both projects.*
5. **A change to the checks is run once the way CI runs them, and a check that reports is made to fail once before it is pushed.**
   *Evidence: T e00befe, 32f620c, 7b89079 (rule in its CLAUDE.md since 2026-12-05); S 34d7c62 (a job broken on purpose, then reverted). Seen in both.*
6. **CI keeps the reports of a failed run**, and a failure that goes away on the next run is read there before the run is started again. Extends *A red check says why*.
   *Evidence: T 108d4152, cf870484 (a hang found only by thread dumps taken in CI).*
7. **A check that guards `main` runs on the branch first, on every system it runs on there.**
   *Evidence: S, `main` red four times in six days by tests that held on one system only (5e3291f, e3da716, 3f4f1d3, 46a1350).*
8. **What picks tests, caches or files by name fails when the name is gone.**
   *Evidence: S 5d1f74f (a renamed test "would have been left out without a word"), a38bca9, f564779.*
9. **A check that compares with an earlier state fetches that state. Work after a merge gets a new branch name, not a force push over the old one.**
   *Evidence: T a2c3509, b30400d2 ("no merge base").*
10. **Every place that commits can run the task tier, or its commits say that CI is the only check.** A cloud session without the toolchain is such a place; `lets-a-go` asks on Day 1 whether cloud sessions will work on the project and how they get the toolchain.
    *Evidence: T, 25 commits of 2026-12-28 and -29 say the hook was left out for want of the SDK; five later commits mend what the hook would have caught (c5ca79d1: 2 of 4769 tests).*

### `house-rules`, *Checks and Tests That Do Not Lie*

11. **A test ends what it started and waits for an event, never for a time.** A loop, a thread, a service or a child is held by a handle and joined; a fake answers the caller that asked.
    *Evidence: T, seen 7 times (6552538 to cf870484; one fix took a test from 22 failures in 100 runs to 0 in 300); S, 7 commits (93dc8aa to b744fb0: waits of 30 ms, 300 ms and 3 s). The strongest finding of this part.*
12. **Tests that run side by side share nothing they write**: no fixed file name, no folder of the source tree, no process-wide state left behind. A test writes only below the build folder.
    *Evidence: T c5cd379, bea4969 (18 of 3135 tests wrote to a path of the owner's computer), c433bc7; S 87fd39b.*
13. **A test takes the other side's answer from its definition, from the real component or from what was measured, never from what the code under test expects.** A test of a setting is not a test of its effect.
    *Evidence: T 46a2ef0 (test and code shared one misreading), 16c8c1c; S aa29c26 (the app became the default for a file type its tests said it never claims), bb49b9b.*
14. **A test that fails once in many runs gets a task with its log, is run many times in one process before anything is guessed, and is mended before new work builds on its area.**
    *Evidence: S tasks 334, 338, 344 (one was a real fault of the uninstaller, 4f5d2cd); T 2d2c3ab, SetupRouteTest.*
15. **A test that runs git removes the hook's variables first; a subagent does not change the repository's git settings.**
    *Evidence: T 4f68694, 53ddc90 (a hook test wrote into the real config from a worktree), and a subagent that moved `core.hooksPath`.*

### `house-rules`, new section: State and Answers From Outside

Rules for the spec of anything that stores, deletes or reacts. Each became a rule in Tiggidy after it was seen at least twice; each names nothing of that app once "song" reads "item".

16. **A rule that reacts to a change names who can cause the change, the program itself included**, and has a test that the program's own action does not set it off.
    *Evidence: T, seen 4 times (86efa49 to b6b765f: 225 starts in 20 seconds).*
17. **What is kept beside a thing follows it on every path that writes it**, and the spec lists the ways a write can end (done, put back, stopped, killed). One place moves it; the test runs the table.
    *Evidence: T, seen 6 times, three of them by reviews of fixes.*
18. **Code that deletes, restores or forgets on the word of a read lists every answer the source can give without an error** (empty, partly filled, pending, gone), and the fake of the system gives each one. A "not measured" in a spec is a step on the real device before the release, or the code is written for the worst answer.
    *Evidence: T, the write grants of release 7: one gone item among 133 stopped every grant, silently; three reviews in a row found one more answer.*
19. **What comes from outside is tried on real samples before the release**: files other programs made, some 200 answers of a service with a known truth, every error a library can return.
    *Evidence: T tags-11, tags-12, c1d5317 (7 of 193 wrong, measured in ten minutes after the fault had shipped), e750e28.*
20. **A new module is tried from the state the last release leaves behind**, and the release checklist installs over the release before.
    *Evidence: T d3813c4 (30 of 35 items were "done" and never reached the new module).*
21. **One state has one definition and one list of the places that show it**, with a test over all of them in every language. A word list per language is fixed early.
    *Evidence: T 1b3e01d, 8c763cc, 1fca385 (three rounds on one day), `docs/wording.md` (one German word used for three things, found at release 8 over 702 texts); S 94e1202 (two wrong meanings in French).*

### `house-rules`, *Decisions Belong to the Owner* and *Orchestrating Subagents*

22. **A fact about the project is read from the file that says it before the owner is told.**
    *Evidence: T, seen 4 times (three wrong statements in two days; b8993e2 reopened an ADR on a wrong one).*
23. **A text that waits for the owner is a file the task list names.** So are working agreements between sessions.
    *Evidence: T (a README draft written twice); S task 345 (the delegation rule written into the task list because memory differs between computers).*
24. **For a question of looks, two or three variants as pictures first.**
    *Evidence: T 0d8136a to 4812132 (four commits of guesses, each through the whole task tier).*
25. **What Claude chose inside an owner's decision is marked as Claude's choice**, in the ADR and the spec, and Claude never writes a rule as if the owner had made it.
    *Evidence: T ADR 0013 marks them; ADR 0010 had a release step the owner had not asked for, stopped by him on 2026-12-07.*
26. **A brief asks for every test to be seen red and for a list of those that were not**, forbids paths outside the repository, and work that arrives by cherry-pick or rebase passes the task tier again. A toolchain update lands before subagents branch off or after their work is in.
    *Evidence: T, seen 3 times (app-shell-1; 202297b, e818eaa; af05fb3: three broken builds).*
27. **A review's finding about behaviour is reproduced before it is listed as a fault, and fixes that came from a review are reviewed once more before the release.**
    *Evidence: T 5587f0e (a fault that did not exist, open for two days); a4f19f3 and b93231c, 5abebd4 and e3b1b3f.*
28. **The owner's device is not a test bench**: a setting is read before it is changed and put back, and a check reads only the folder it is about.
    *Evidence: T 2026-12-08, twice (names of private files listed in a session).*

### `house-rules`, *Release*

29. **A release is made by its tag, and a machine checks the tag first**: number, branch, green checks, written notes. The build has no access to a signing key; signing waits for the owner's approval and leaves a draft; the owner tries the draft and publishes it.
    *Evidence: T ADR 0013 (owner, 2026-12-28); S ADR 0006, update 2026-12-28 (owner: "ja, alles").*
30. **CI tests the copy users get from each channel, a distributor's own recipe included, and after publishing Claude looks at every listing as a user does.**
    *Evidence: S release 18 did not start from FlatPark, found by chance; release 20 was listed without notes (627839d). Owner, 2026-12-11 and 2026-12-29.*
31. **After every release the branches that are wholly merged are deleted; the others are listed for the owner.**
    *Evidence: S, owner, 2026-12-29 ("grundsätzlich nach jedem Release").*
32. **Before a release two fresh readers: one compares every document with the code, one reviews the code changed since the last release.**
    *Evidence: T, a line of its checklist since release 3 (three blockers then); S dde25bc, cf932b5, a74dbe0.*
33. **A rewrite of the history keeps its old-to-new map and replaces the hashes the files name.**
    *Evidence: T 6fc16277 (434 commits, 143 mentions).*

### The quality bar: principle, floor guard, templates

34. **Principle *Quality bar*, new wording** (the owner decided this on 2026-12-04 and -05 for infra, Tiggidy and Stickler; the row still says 95 %): line coverage is a net at 85 %, asked per language; what the tests check is measured by a mutation run and by property tests; a mutation run starts only when the owner asks, and is no release step.
    *Evidence: S eec5c19 (98 % of lines, 79 % of 12,449 mutants caught), ADR 0009; T ADRs 0010, 0011.*
35. **The floor guard knows the owner's word.** A line in the commit message (`Owner-approved: <finding> - <reason>`, beside `Test-deleted:` and `Tests-removed:`) lets exactly that finding pass, read by a commit-msg hook and by CI.
    *Evidence: T, ways through added one at a time (03ee94fb to fe2ccf52), and none for a lowered number: b756140b, 6764963e and S fa41b63, 9ee12d8 went past the hook and turned CI red.*

### `lets-a-go`

36. **New Day 1 questions**, each answered late in Tiggidy: which author address and which data may become public (before the first push); which licence texts the artefact carries (from release 1, generated and checked); where releases are built and signed; whether cloud sessions work on it; whether the strictness of the build decides the oldest supported system (T ADR 0008: one day after the scaffold); what a packaged library brings along beside its code (T 7736f50: telemetry).
37. **Templates:** `check.yml` with parts side by side, one run per commit, cancelled older runs, the cache with retry and kept reports; `check.sh` with parts and a test that they add up; a `commit-msg` hook; a `release.yml` with the gate of rule 29; `docs/release-checklist.md`; `docs/wording.md`. `CLAUDE.md` gets the rules 5, 11, 22 and 26 as lines.
38. **`stack-notes.md`, a new file beside `principles.md`**: what each language and toolkit taught, with its date, read by `lets-a-go` when the stack is chosen. It is where everything goes that names a tool and so cannot be a rule. First entries: Python (tests in parallel took the task tier from 7 minutes to 40 seconds), Kotlin and Robolectric (measures no real text; one process keeps static state across test classes), Rust (the mutation tool copies the tree into the temp folder), Swift, WinUI, GTK.

## Version numbers with a major and a minor part: checked

**What is there.** *Release numbering* says plain integers, +1 per release, fixes included (owner, 2026-11-17). Stickler is at 21 after 47 days and Tiggidy at 10 after 26; they made two releases on one day four and two times. Three ways of writing a tag are in use: `3` (Taaada, Tiggidy up to 5), `v21` (Stickler, Tiggidy from 6, because Taaada announces only tags that begin with `v`) and `v5.0.0` (the tshia.ng theme). Tiggidy's titles say "Release v9", Stickler's "Release 21".

**What the number cannot say today.** Whether a release is one to look at. Stickler 17 ("ready for FlatPark, nothing changes for an installed Stickler") counts like 18 ("Your band, minus you"). Of the nine releases whose notes were read for this, none was a fix alone, so the gain is the size of a release, not a place for fixes.

**Recommendation: yes, as `<major>.<minor>`, and still not SemVer.**

- **Major** is a release with a catcher worth announcing. **Minor** is everything between two of them: fixes, a new package, a small change. No third part, and no promise about compatibility.
- The owner says which it is when the catcher is settled, as he settles the catcher now. No catcher worth telling: minor.
- One way to write it everywhere: tag `v<major>.<minor>`, title `Release <major>.<minor>: <catcher>`. Where a tool asks for three parts (a module index), `.0` is added.
- Counting goes on and never starts again: Stickler's next is 22.0 or 21.1, Tiggidy's 11.0 or 10.1.
- A number that a system needs to count upwards (a build number of an app store) stays a plain counter of its own.
- The check that tag and code agree stays; the version test of the scaffold changes from "an integer" to "major.minor, the same everywhere".

**What it costs, per project:** the version test, the tag check of the release workflow, the names of the notes and plan files (`release-<n>-notes.md`), and the packages' metadata. Whether every place accepts `22.1` (the package formats, the store's metadata, the plugin manifest of this repository) is read on the web on the day of the change, per project, before its first such tag.

## Left out, and why

- A speed test takes the best of several rounds (T 3a64d268): seen once.
- A check is looked at for what it leaves behind (T 27fe947): seen once; into `stack-notes.md`.
- A merge is checked for its second parent (T e48ad3a): seen once.
- A release gate that reads someone else's live files (S 496b5b2): seen once, and wanted as it is.
- Everything that names a format or a system call: it stays in the projects.
- *More than one OS*: neither project gave new evidence for or against Flutter.

## Open questions for the owner

1. Rules 1 to 33: all as proposed, or which not? Rules 16 to 21 are about design rather than about the way of working; they are the ones that cost Tiggidy most.
2. Rule 34: is the principle's new wording right (85 % per language, mutation only when asked)?
3. Rule 35: one line `Owner-approved:`, or keep `--no-verify` with the red run?
4. Rule 38: `stack-notes.md`, yes or no?
5. Version numbers: major.minor as recommended? If yes: do minors go to the Telegram channel, and do Stickler and Tiggidy change with their next release?

## Decided (owner, 2026-12-29)

- Questions 1 to 4: yes to every rule, to the principle's new wording, to the line `Owner-approved:` and to `stack-notes.md`.
- Question 5: major and minor as recommended, and "auch in die anderen Projekte danach einbringen": each project changes in a task of its own after this one.
- Minor releases do not go to the Telegram channel, only major ones (owner, 2026-12-29, after the projects' branches were built). Taaada's reusable workflow decides it by the tag.
- Confirmed the same day: Stickler publishes one last plain `v22` that carries the reader for both forms, and dotted tags after it; Tiggidy Taggidy's title is `Release <major>.<minor>: <catcher>` without the "v", and its version code is `major * 1000 + minor` after 10.0.
- Found while the other projects were read, after the approval: every installed Stickler since release 12 reads only tags of the form `v<integer>` when it looks for an update. The rule on version numbers in `house-rules` got a sentence for it, and Stickler's change needs the owner's word on the way across.

## Out of scope

- Changing Stickler, Tiggidy Taggidy or any other project; each gets its own task after question 5.
- The first release of this repository (`TODO.md`, *Version numbering*).

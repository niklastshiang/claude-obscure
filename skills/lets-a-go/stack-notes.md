# Stack notes

What single languages, toolkits and tools taught in the owner's projects. Nothing here is a rule: a rule names no tool and stands in `house-rules`. `lets-a-go` reads the entries of the chosen stack before the recipe (step 4.2) and checks each against today's state of the tool, because a note is as old as its date.

An entry is one line: what was seen, where, and when, as exactly as the source says. A project adds to this file when a lesson in its `docs/lessons.md` names a tool and would have saved time on Day 1.

## Any stack

- A build that treats warnings as errors and allows no suppressions can decide the oldest system the program supports: a call that is deprecated on the newest system and the only way on older ones cannot be written. Tiggidy Taggidy raised its minimum Android version from 13 to 16 a day after the scaffold (2026-11-29).
- A second language means a second coverage tool, a second threshold and a second version file; ask each threshold on its own. Tiggidy Taggidy was asked about Rust only, and Kotlin stayed at the old figure until a second question (2026-12-05).
- A packaged library can bring behaviour beside its code. Read what it adds to the program's manifest, its permissions and what it starts by itself. An Android package of a model runtime started a telemetry client at every start (Tiggidy Taggidy, 2026-12-02).
- A temp folder in memory fills up: tests that leave their files, and tools that copy the tree per job. Give each check run a temp folder of its own on the disk and remove it (Tiggidy Taggidy, 2026-12-11: 3,241 files, 1.8 GB).

## Python

- `pytest-xdist` took Stickler's task tier from 7 minutes to 40 seconds (task 331, 2026-12). Tests must then share no files: each works on its own copy of the fixtures.
- An exported `PYTHONPATH` reaches child interpreters. Children get a clean environment (Stickler, task 316).
- mutmut 3 needs a limit on its address space on Linux, or one run can take 16 GB; macOS refuses that limit (Stickler, ADR 0009, 2026-12-06). A hard-coded help text gives mutants that only a `--help` test catches (infra, 2026-12-05).
- A version of the form `22.1` is valid for packaging; `22.10` and `22.1` are different versions as text and the same number as a float, so a version is never written as a JSON number.

## Kotlin, Jetpack Compose, Robolectric

- Robolectric measures no real text and draws nothing a person sees. A layout that depends on text widths gets a test in native graphics mode, and a changed screen is read on the phone (Tiggidy Taggidy, 2026-12-03).
- Under Robolectric a back without a gesture starts and ends in one frame; motion is recorded on the phone and read frame by frame (2026-12-04).
- The test classes of one JVM share static state, and their order is not fixed: a library kept the first application it was given. A test rule resets such statics by name and fails when it finds one left behind (2026-12-18).
- A flow or service that a test builds by hand gets every dispatcher from the test. WorkManager runs a worker on its own executor whatever the test sets (2026-12-10, 2026-12-18).
- The arm64-only APK crashes under an x86_64 emulator's translation; the emulator build adds that architecture. The emulator checks the system's behaviour, not a vendor's variant, and no timings (2026-11-30).
- R8 can remove what only native code calls. A check of the release build names the symbols that must survive (Tiggidy Taggidy, ADR 0009).
- Kotlin's table of supported Gradle and Android plugin versions lags behind the newest releases of both; take the newest pair inside it (ADR 0003, 2026-11-28).

## Rust

- cargo-mutants copies the whole tree per job into the temp folder. Point `TMPDIR` at the disk, run with `-j 1` in a worktree without large untracked folders, and continue a stopped run with `--iterate` (Tiggidy Taggidy, 2026-12-05).
- The tests of one binary run as threads of one process: a helper that writes a file under a fixed name is shared by all of them (2026-12-11).
- Cargo needs three parts; `<major>.<minor>.0` is the mapping.
- cargo-deny reads the advisories at every full check, so an advisory against a locked crate shows on a day the code did not change; the update is its own commit (2026-12-07: one crate raised for two advisories).
- A figure measured with a quantised model belongs to the CPU it was measured on: with and without VNNI the same model gave 15 and 6 wrong results of 132 (2026-12-29).

## Swift, macOS

- A file type the app declares as its own beats another app's general claim, whatever the declared rank; "offered, never the default" has to be asked of the real system (Stickler, 2026-12).
- XcodeGen writes version "1.0" into a generated property list unless both version keys are set (Stickler).
- Hosted Mac runners are scarce: start Mac jobs only for the files they read, and keep them in a workflow of their own (Stickler, 2026-12-28).

## C#, WinUI, Windows

- A fresh Windows lacks root certificates that are fetched on demand, and a bundled Python never fetches them; the program trusts the system's store (Stickler, 2026-12-23).
- Processes of an embedded browser outlive the app and block its uninstall; directory junctions are deleted before their targets (Stickler, 2026-12).
- A file version has four numeric parts: `<major>.<minor>.0.0`.
- The framework-dependent Windows App SDK took the installer from 154 to 122 MB (Stickler, task 336).

## GTK

- A cairo surface ends at 32,767 pixels (Stickler).
- A headless mutter maximises the first window; pictures taken there need the size set afterwards (Stickler, task 338).

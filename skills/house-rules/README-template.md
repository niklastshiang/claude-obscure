# README template

The shape the READMEs of Stickler and Tiggidy Taggidy settled on (owner, 2026-12-29), a desktop
program and a phone app. A reader gets to "what is it, does it fit me, what must I know, how do I
install it" in that order. Before using it, compare it with the READMEs of successful projects of
the same kind (SKILL.md, *Learning from comparable projects*) and adapt: drop what this project
does not need, and move up what its readers look for first. *(optional)* marks parts that only
some projects need.

## How it is written

- A section's heading is its name in capitals, as code with a prompt sign in front
  (a second-level heading holding `> WHAT IS THIS` in backticks). Sections are separated by `---`.
- Whatever only some readers need is folded away in a `<details>` block whose summary says what
  is inside: a bold label, a colon, one line (`<b>Done</b>: releases 1–21`).
- Each section is short and links to `docs/` for depth. Figures come from a script and are
  committed (SKILL.md, *Release*); pictures show the real product with free-licensed content,
  credited in a small line under them.
- The words are the owner's: "I" where the owner speaks, plain sentences, no praise of the
  product. Every text goes through `clarity`.

## The top, centred, before the first section

1. **The first thing a reader sees.**
   - *An app with windows:* an animated overview of the real app (open a file, the work running,
     the result; a few seconds, recorded by a script that drives the app, so it can be made again
     after a change), then the app's icon.
   - *A phone app:* one banner picture, the name, a line of what it does and several screens side
     by side, made by a script from real screenshots.
   - *No interface:* nothing; the title comes first.
2. **Title** as code, `NAME://WHAT-IT-MAKES`, unless the banner already carries the name.
3. **Tagline** in bold: what it is, in one sentence a stranger understands. *(optional)* a second
   line in italics that plays on the name.
4. **Latest release** *(once there is one)*: `Latest: Release <major>.<minor>: <catcher>`, linked
   to the release (SKILL.md, *Release*). It changes with every release.
5. **Where to get it** *(optional)*: the buttons of the stores or channels it is on, each linked.
6. **Fact badges,** one row: licence (linked), the runtime or system it needs, test coverage,
   version (linked to the latest release), and at most one fact that sets it apart ("runs 100%
   local"). Rendered by `scripts/badges.py` and committed as SVGs. *(optional)* one badge for fun
   in a row of its own. A small line under them says where the badges and buttons come from.
7. **Links,** one row: Install first and in bold, then the two or three sections and documents
   readers want most, then Releases.

## The sections, in this order

1. **WHAT IS THIS.** What it does, for whom, what goes in and what comes out, and how good it
   really is, with a number and a link to *Results*. Then where it runs. The story of how it came
   about is one paragraph at the end, or the section *Why*.
2. **THE APP** *(with an interface; otherwise what it offers, under a name of its own)*. Three or
   four pictures of the real program in a row, one small line of captions (a bold word and a
   phrase each), one small line crediting the content shown, then "How it goes" in a few steps.
3. **WARNINGS AND LIMITS** *(before Install whenever the program changes the user's files or
   data, costs something or has to be trusted)*. It starts "Read this before you install it."
   Each point leads with its claim in bold: what the program writes or sends, what can be undone,
   where it is wrong and how often, which third-party terms bind the user. A folded list
   "Known in release <major>.<minor>" holds the smaller things that are not fixed yet.
4. **INSTALL THE APP** (or INSTALL). One sentence on what a release contains; a table "What / How
   much" (system, download size, what is fetched on first start, memory, time); then each way to
   install, the shortest first. Three subsections follow: **Updating**, **Moving to another
   computer** *(optional)*, **Removing it**, the last with one folded block per way of
   installing.
5. **WHY** *(optional)*. The owner's reason, in the owner's voice, a few sentences.
6. **RESULTS** *(for projects that measure quality)*. The key numbers in a small table, the
   takeaways as bullets, what the numbers do not cover, a link to the full report; "More
   findings" folded away.
7. **HOW IT WORKS.** One diagram or a numbered path through the parts, and a few bullets.
8. **What it is built on** *(optional; named for the thing: MODELS, CANDIDATES)*. A table of the
   third-party parts that matter to a user, each with its source, size and licence, and whether
   the project ships it or fetches it.
9. **ROADMAP.** "Next" as open boxes; "Done" per release as ticked boxes, folded away once it is
   longer than a screen.
10. **BUILD IT YOURSELF.** Prerequisites per system, setup (clone, dependencies, the hook), the
    first command and the check command; anything longer folded away or in the developer docs.
11. **ORIGIN** (principle *How it was made*). The badges "built with <agent>", "code: 100% AI",
    "decisions: 100% human" and "tokens"; one sentence on what the AI did and one on what the
    owner does. Folded: the rules the repository enforces ("How the code is kept honest: four
    rules the repository enforces"), and "What the AI used: <n> M tokens for release
    <major>.<minor>" with the table from `scripts/ai_usage.py --summary`, the method and what is
    missing. No money figures.
12. **MORE DETAILS.** Only folded blocks: key figures for developers (generated), the repository
    layout as an annotated tree, and what is too special for a section of its own.
13. **LICENSE.** The code's licence and its history if it changed, then what is not covered by
    it: third-party parts, models, data, each with its terms.
14. **SUPPORT MY WORK** *(optional)*. One or two sentences.

## The end, centred

A row of links (Releases, Report a bug, the main documents, Contributing) and one closing line as
code that plays on the name.

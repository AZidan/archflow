---
layout: guide
title: "Running Claude Code overnight"
heading: "How to run Claude Code overnight and wake up to work you can review"
description: "What actually stops an unattended Claude Code run, how to set Claude Code up for one, and how /archflow:autopilot asks its questions before you leave, parks the ones it meets at 3am, and stops short of main."
permalink: /guides/run-claude-code-overnight/
last_checked: "2026-12-11"
image: "/assets/video/studio-release-poster.jpg"
image_width: 1152
image_height: 720
---

Leaving Claude Code to work while you sleep is easy to start and hard to get right. Most overnight
runs fail in one of two ways: they stop at the first question and do nothing for seven hours, or
they never stop, answer every question themselves, and leave you a morning of archaeology.

This guide covers both halves: setting up Claude Code itself to run without you, and giving it a
process that knows when to stop.

---

## What actually stops an overnight run

- **Permission prompts.** A command nobody approved waits for an approval that never comes.
- **Questions.** The agent hits a product decision, asks, and waits. Everything after it waits too.
- **Compaction.** A run that lasts hours compacts its context, sometimes several times. Whatever you
  told it at 11pm that only lived in the conversation may be gone by 3am.
- **A merge nobody reviewed.** The worst outcome is not a stalled run. It is a confident one that
  merged to `main`.
- **A report that only says "failed".** Seven stories, two broken, and no file or line to start from.

Each of these needs a different fix. Only the first is a Claude Code setting.

---

## Set up Claude Code to run without you

Run it non-interactively with `-p`. To keep it from waiting on prompts nobody will answer, Claude
Code's documentation pairs a permission mode with `--permission-prompts none`:

```bash
claude -p "Update the dependency pins and run the tests" \
  --permission-mode auto --permission-prompts none
```

In `auto` mode a classifier reviews each action instead of you. With `--permission-prompts none`,
anything that would have prompted is denied, Claude is told nobody can approve it, and the run
carries on. The flag needs Claude Code v2.1.259 or later. You can also pre-approve tools with
`--allowedTools`, or set a narrower baseline with `--permission-mode acceptEdits` or `dontAsk`.

Two things to know before you rely on it:

- **It removes the agent's ability to ask you anything.** The documentation says that with
  `--permission-prompts none`, tools that need an answer from a person, such as `AskUserQuestion`,
  are removed. So every decision is either made by the model or not made at all. That is the gap a
  process has to fill.
- **Wider permissions belong in a container or VM.** If you loosen permissions further than this,
  run in a sandbox where a bad command cannot reach anything you care about.

The [headless mode documentation](https://code.claude.com/docs/en/headless) has the full list of
flags.

---

## Give the run a process: `/archflow:autopilot`

Autopilot is Archflow's unattended lane. It makes one trade: you answer its questions before you
go, and in exchange the run never has to wake you or guess.

It needs an Archflow project with a release in progress, at phase 3 or later (it builds; it does not
do strategy or design), and a clean working tree. If your repo is not set up yet,
[onboard it first]({{ site.baseurl }}/guides/existing-codebase/).

```
/archflow:autopilot                 # interview, then run every eligible story in the active release
/archflow:autopilot S3-04 S3-05     # just these stories, in this order
/archflow:autopilot --plan          # interview and write the plan, but don't start
```

### 1. The interview, while you are still there

Autopilot reads every queued story, its acceptance criteria and the artifacts it depends on, then
asks you everything it cannot decide alone, in batches, each with two to four concrete options. It
does not ask what it can look up in the API contract, the design artifacts or the code.

It also asks how the run should behave:

- **When to stop:** the whole queue, a cap of N stories, or a deadline such as 07:00.
- **What a parked story means:** block the release until you answer it, or flag it as an open
  question.
- **Which branch:** it proposes one, such as `{base-branch}-autopilot`. Never `main`.

A story too vague to run unattended gets offered for grooming on the spot, or dropped from the run.

### 2. The ledger, before any code moves

Your answers go into a run ledger at `.archflow/autopilot/{run-id}.yaml`, committed on the run
branch. Autopilot re-reads it at the top of every story. After the context has compacted three
times, the ledger is still the truth about what you decided.

### 3. The run, in silence

Each story gets its own task branch off the run branch. Its status is walked, never jumped:
`in_progress` is committed before any code exists, then `review`, then `done`. Each story goes
through `qa-engineer`, any review agents your project configured, and `pm-reviewer` against its
acceptance criteria. Accepted work is merged into the run branch, not into `main`.

Three things can happen to a story that does not go to plan:

- **It parks.** A new product decision comes up mid-run. The work is committed but not merged, the
  question is written down with the context needed to answer it and two to four candidate answers,
  and the run moves to the next story.
- **It fails.** The work is broken rather than undecided: QA keeps rejecting it, the build will not
  go green. Same handling, plus the open issues with file and line.
- **The run stops.** The queue or your deadline is reached, two stories park in a row (the interview
  missed something structural), a merge conflict needs a product decision, or someone else starts
  changing files in the repo.

### 4. One report in the morning

No progress chatter overnight. You get one message:

```
Autopilot run {run-id} — {n} done, {n} parked, {n} failed  ({duration})
Branch: {run-branch}  ({n} commits, not merged to main)

DONE
  [S3-04] Saved payment methods        — 6 commits, QA pass, accepted

PARKED (blocking the release)
  [S3-07] Refund flow
  ...
```

A failed story lists what broke with the file, the line and the QA report. Then
`/archflow:autopilot resume` asks the parked questions and builds the stories you answer, even after
the run has finished.

### It stops short of `main`

Autopilot does not merge to `main`, push to `main` or open a pull request. On Claude Code, a
`PreToolUse` hook blocks any push, checkout or merge touching `main` while a run is live; on other
hosts a git `pre-push` guard does the same job. You review a night's work on one branch and merge it
yourself.

---

## What I tried: a whole build with nobody at the keyboard

One test I ran went further than autopilot. I wanted to know what Archflow does with
no human context at all, so I set up a server where one Claude Code session drove another. The
second session ran Archflow Studio and built a subscription tracker. The first answered
every question Studio asked, on its own, without anything I would have told it.

Its product, tech-stack and deployment choices matched about 90% of what I would have picked.

<!-- TODO(zidan): add the run's length, how many stories shipped, and a link to the recording or repo if you publish them. -->

Two honest readings of that number. It is better than I expected from an agent with no context, and
it is one run on one small app. The other 10% is the reason autopilot asks you first: those are the
decisions that are yours, and an agent that answers them for you is guessing, however well.

---

## What it costs in tokens

There is no honest single number for a night, because the stories decide it: a release of three
small fixes and a release of three new features cost very different amounts. What Archflow adds on
top of the work itself is small and fixed.

- **The always-loaded part is about 1,300 tokens.** That is `.archflow/instructions.md`, which is
  injected on every session start, resume and compaction. A test in the repo fails if it grows past
  1,600, so it cannot quietly creep up. Everything else (phase files, agent detail, the onboarding
  stages) is read only when a step needs it.
- **Navigation is where a long run spends most.** With the optional
  [codemap](https://github.com/AZidan/codemap) index installed, agents look up a symbol or a file's
  shape instead of reading whole files, which cuts navigation tokens by roughly 60 to 80% on a real
  codebase. Without it everything still works; each story just reads more.
- **It runs inside your coding agent.** A night's run counts against the same subscription limits
  or API bill as the same work done by hand in that agent.

---

## Before you go to bed

- Clean working tree, and a release with stories that have real acceptance criteria.
- Run `/archflow:autopilot --plan` first if you want to read the queue and the decisions before it
  starts.
- Answer the interview properly. Every question you skip is a story that parks.
- Pick a stop condition. A deadline keeps a bad night short.
- If you widened Claude Code's permissions, run it somewhere that cannot touch what you care about.
- In the morning: read the report, run `/archflow:autopilot resume` for anything parked, review the
  branch, merge it yourself.

---

## Try it

```
npx archflow@latest install
```

Then, in an Archflow project with a release in progress:

```
/archflow:autopilot --plan
```

---

## Related

- [Onboarding an existing codebase]({{ site.baseurl }}/guides/existing-codebase/)
- [Using Archflow Studio]({{ site.baseurl }}/guides/studio/)
- [Archflow vs GSD]({{ site.baseurl }}/compare/archflow-vs-gsd/), whose autonomous mode pauses where autopilot parks

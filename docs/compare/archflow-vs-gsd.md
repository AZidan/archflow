---
layout: guide
title: "Archflow vs GSD (Get Shit Done)"
heading: "Archflow vs GSD: which one when the work has to outlive the session?"
eyebrow: "Comparison"
description: "An honest comparison of two MIT spec-driven frameworks for Claude Code and other coding agents. GSD wins reach, community and lean context engineering. Archflow wins when the plan has to bind more than one agent and survive a night without you."
permalink: /compare/archflow-vs-gsd/
last_checked: "2026-12-11"
image: "/assets/video/studio-release-poster.jpg"
image_width: 1152
image_height: 720
---

GSD ("Get Shit Done") is the spec-driven workflow most Claude Code users meet first, and it earned
that. Archflow does a lot of the same things. This is the honest version of the comparison, written
by the author of one of them.

**The short answer:** if you are one person who wants the agent to stop losing the thread halfway
through a feature, use GSD. It is lighter, it runs on more tools, and far more people can help you
with it. Archflow is worth your time when the plan has to bind more than one agent (a frontend and a
backend that must agree), when a team has to see the same state, or when you want a night of
unattended work that stops and waits for you instead of deciding for you.

*GSD details below come from the GSD Core repository, its README and its published command
descriptions, read in late November and December 2026. GSD moves quickly. Verify before you quote me.*

---

## Which GSD are we talking about?

Worth settling first, because search results mix them up.

The original repository, `gsd-build/get-shit-done` by TÂCHES, passed 60,000 stars and was
**archived on 26 June 2026**. Its own notice says the project "now continues as **GSD Core**" at
[`open-gsd/gsd-core`](https://github.com/open-gsd/gsd-core), which is where current releases,
issues and contributions go. GSD Core had about 11,800 stars when I checked, installs with
`npx @opengsd/gsd-core@latest`, and was on its 1.7 line. There was also a `gsd-2`, an autonomous
long-running variant, which is archived too.

This page compares Archflow with GSD Core, and calls it GSD.

---

## Which one should I use?

| Your situation | Use |
|---|---|
| One builder, and the problem is context rot on long features | **GSD** — that is the problem it was built around |
| You live in a tool other than the big six | **GSD** — it lists Claude Code, OpenCode, Antigravity CLI, Kimi CLI, Kilo, Codex, Copilot, Cursor, Windsurf "and more" |
| You want the most tutorials, threads and people who have hit your bug | **GSD** |
| A frontend and a backend agent that must agree on every field | **Archflow** — one binding API contract both are held to |
| A product that needs personas, a design system and an API contract before code | **Archflow** |
| A team that needs to see the same plan on a board, not in a terminal | **Archflow** — Studio (beta) |
| An overnight run that parks open questions and keeps going | **Archflow** — see [running Claude Code overnight]({{ site.baseurl }}/guides/run-claude-code-overnight/) |

If the GSD rows describe you, go install GSD. I would rather you use the right tool than my tool.

---

## Does GSD work on an existing codebase?

Yes, and properly. This is not a greenfield-only tool, and any comparison that says so is out of date.

`/gsd-onboard` is GSD's brownfield entry point. It runs in a fixed order: codebase map, docs ingest,
project initialization, onboarding summary. The map step, `/gsd-map-codebase`, spawns four mapper
agents in parallel (tech, architecture, quality and concerns) that write seven documents into
`.planning/codebase/`: stack, integrations, architecture, structure, conventions, testing and
concerns. Then `/gsd-new-project` or `/gsd-ingest-docs` produces `PROJECT.md`, `REQUIREMENTS.md`,
`ROADMAP.md` and `STATE.md` under `.planning/`. Its description says it will not overwrite existing
planning artifacts without an explicit gate.

So both tools read your code up front and both write the result into your project directory. The
difference is what they write.

---

## Then what does Archflow actually do differently?

**GSD writes a description of your codebase. Archflow writes artifacts the agents are bound to.**

GSD's map is documentation: what the stack is, how it is structured, what the conventions and
concerns are. It is good context, and it is what the planner reads.

`/archflow:onboard` runs nine analysis passes in three dependency layers and produces things later
phases are *held to*:

- **An API contract.** `docs/api-contract.md` is the single source of truth. `api-engineer` and
  `ui-engineer` are both bound to it with zero tolerance for deviation, and `qa-engineer` verifies
  against it. Frontend and backend cannot quietly disagree about a field name, because neither is
  allowed to invent one. I found no equivalent artifact in GSD's docs; its executors work from the
  phase plan.
- **A design system and a styled component spec**, extracted from the UI you already have, that
  every UI agent is told to read before it produces anything.
- **A reconciled release history.** Work you have already shipped is placed into a shipped release,
  so the roadmap starts with your past filled in rather than empty. Tickets in Jira, Notion or Linear
  can be imported in the same pass via MCP.

Nothing is written until you approve it.

**The honest trade-off:** GSD's approach is lighter. Its whole design is about keeping the main
session lean: heavy work goes to fresh-context subagents, and its README says each executor "starts
with a clean 200k-token context". Archflow carries more structure, which means more files to keep
true and a slower first run. That cost only pays off if you need the contract, the release model or
the board.

---

## Releases, not just phases

GSD's unit is a phase on a roadmap, run as discuss, plan, execute, verify, ship, with milestones
above it. That is a good loop and it is where GSD's reputation comes from.

Archflow's unit is a **release**, with stories inside it, and three things you can check in any
Archflow repo:

- **Status lives in a release file.** `.archflow/releases/{slug}.yaml` is the source of truth for
  every story's status, acceptance criteria and open issues.
- **Gates have verbs.** A story carrying `needs_design` is cleared by running the design command;
  one carrying `needs_contract` by the contract command. Readiness is state on disk, not a rule you
  hope the model remembered.
- **Ceremony scales.** `quick` mode records gates without blocking; `full` mode enforces them. Same
  schema, and the upgrade is offered, never forced.

---

## What happens when you walk away?

Both tools have an unattended mode, and they make opposite choices.

GSD's `/gsd-autonomous` runs every remaining roadmap phase, discuss, plan and execute, in sequence.
In its own words it "pauses only for user decisions (hard-to-reverse and preference grey areas),
blockers, validation requests". Pausing is the safe default: nothing gets decided for you. It also
means a question at 3am waits for you until morning, and the phases behind it wait too.

Archflow's `/archflow:autopilot` moves the questions to the start. While you are still there, it
reads every queued story and the artifacts it depends on, then asks you everything it cannot decide
alone, in batches, with real options to pick from. Your answers go into a run ledger committed to the
repo before any code moves, and the ledger is re-read at the top of every story, so they survive
context compaction. A new decision mid-run **parks** that story with the question and two to four
candidate answers, and the run moves on to the next one. It never merges to `main`: a `PreToolUse`
hook blocks it on Claude Code, and a git `pre-push` guard does the same elsewhere. You get one report
in the morning.

Neither is wrong. Pausing suits a run you check on every hour. Parking suits a run you start before
bed.

---

## Do I have to read markdown and YAML to see any of this?

With GSD, yes: the state is in `.planning/` and the terminal. I found no web interface in its README.

With Archflow, no. `/archflow:studio` opens a local workspace over the same `.archflow/` files: the
roadmap becomes a board, the release becomes a pipeline, and you can watch the agents work. It can
also run onboarding from a button on a repository that has never seen Archflow.

![Archflow Studio showing a release board with Ready, In Progress and Review columns, three groomed
stories in Ready, and the assistant explaining the release state in a side panel]({{ site.baseurl }}/assets/video/studio-poster.jpg)

Studio is **beta**, it needs Claude Code because it drives the `claude` binary, and it runs locally;
nothing leaves your machine.

---

## Where GSD wins, plainly

- **Community.** The original repository passed 60,000 stars before it moved, and GSD Core is past
  11,000 on its own. Archflow has 29. When you get stuck at 2am, that gap is the whole difference.
- **Reach.** Claude Code, OpenCode, Antigravity CLI, Kimi CLI, Kilo, Codex, Copilot, Cursor,
  Windsurf and more, through one installer. Archflow runs on Claude Code, OpenAI Codex, GitHub
  Copilot CLI, Cursor, Gemini CLI and OpenCode, plus a generic `AGENTS.md` package that runs the
  roles serially with no sub-agents.
- **Lean context.** Fresh subagent contexts are the core of GSD's design, not an add-on. If your
  main complaint is that quality drops as the session fills, GSD is aimed squarely at it.
- **Less to learn.** One loop, discuss, plan, execute, verify, ship, and a small set of files.
  Archflow has phases, releases, gates, modes and a contract to understand.
- **Cross-model plan review.** `/gsd-autonomous --converge` runs each phase's planning through a
  review-convergence step. Archflow's review is a code reviewer, a performance pass and an
  acceptance gate.
- **Third-party writing.** There are many guides, videos and comparisons for GSD. There are very
  few for Archflow, so you would be relying on its own docs.

## Where Archflow wins

- **A binding API contract.** Frontend and backend build in parallel against one file that QA
  verifies against.
- **Archaeology that produces artifacts.** Design system, styled component spec, API contract,
  roadmap, backlog and a reconciled release history, not only a description of the code.
- **Releases with acceptance evidence.** Per-story acceptance criteria, a `pm-reviewer` that checks
  them, and a ship ritual that appends to `history.yaml`.
- **A night that parks instead of pausing.** Questions up front, decisions in a committed ledger,
  parked stories with ready-made options, one report, and a hard stop before `main`.
- **You can look at it.** Studio turns the same files into a board, so the plan is visible on day
  one.
- **A plan before code for new products.** Phase 1 researches the market and writes personas, KPIs
  and positioning that every later phase reads.

---

## Side by side

| | Archflow | GSD (GSD Core) |
|---|---|---|
| Licence | MIT | MIT |
| Runtimes | Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI and OpenCode, plus an `AGENTS.md` package | Claude Code, OpenCode, Antigravity CLI, Kimi CLI, Kilo, Codex, Copilot, Cursor, Windsurf and more |
| Install | `npx archflow@latest install` | `npx @opengsd/gsd-core@latest` |
| Existing codebase | `/archflow:onboard`: nine passes, reconstructs contract, design system, roadmap and release history | `/gsd-onboard`: four parallel mappers write seven codebase documents, then project init |
| Where the plan lives | `.archflow/` in the repo | `.planning/` in the project |
| Unit of delivery | A release, with stories and acceptance evidence | A roadmap phase: discuss, plan, execute, verify, ship |
| API contract | Single binding file; two agents and QA held to it | None found in its docs; executors work from the phase plan |
| Unattended mode | `/archflow:autopilot`: interview first, park and continue, never merges to `main` | `/gsd-autonomous`: runs remaining phases, pauses for decisions and blockers |
| Visual workspace | Studio (beta), local | Not in the README |
| Maturity | v2.6.0, 29 stars | 1.7 line; original repo 60,000+ stars before archiving |

---

## How do I try Archflow?

One command, from your project root. It detects the coding agents on your machine and sets Archflow
up for each of them:

```
npx archflow@latest install
```

On Claude Code you can also install it as a plugin:

```
claude plugin marketplace add AZidan/archflow
```

Then point it at a repository that already has code:

```
/archflow:onboard
```

or open Studio and press the onboarding button:

```
/archflow:studio
```

It reads, analyzes and proposes. Nothing is written until you approve it. If you already use GSD,
the fair test is the same repository and the same feature with each, and the question of which plan
you would rather hand to a teammate.

---

*See also: [Archflow vs gstack]({{ site.baseurl }}/compare/archflow-vs-gstack/) ·
[Archflow vs BMAD-METHOD]({{ site.baseurl }}/compare/archflow-vs-bmad/) ·
[A Spec Kit alternative for existing codebases]({{ site.baseurl }}/compare/spec-kit-alternative/)*

---

*Archflow is MIT and is built with itself — `.archflow/` is in its own repository. Windows is shipped
but not fully verified.*

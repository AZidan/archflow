---
layout: guide
title: "Archflow vs BMAD-METHOD"
description: "Archflow and BMAD-METHOD compared for teams choosing a spec-driven workflow. Archflow reads the repository once and keeps the plan in Git. BMAD investigates per change and keeps setup light. Here is how to pick."
permalink: /compare/archflow-vs-bmad/
heading: "Archflow vs BMAD-METHOD: which one for a codebase you already have?"
eyebrow: "Comparison"
last_checked: "2026-12-30"
image: "/assets/video/studio-onboard-poster.jpg"
image_width: 1152
image_height: 720
---

Archflow and BMAD-METHOD are both MIT-licensed frameworks that turn an AI coding agent into a set of
specialist roles with gates between them. They solve the same problem with opposite bets, and the bet
decides which one fits your project.

**The short answer:** choose Archflow when the plan has to last: a repository that already exists and
has to keep shipping, or a new project that needs personas, a roadmap and an API contract in place
before the first line of code. Choose BMAD when you want the lightest setup and the largest community
around a from-scratch workflow.

*Written by Archflow's author. BMAD's workflow details were checked against its repository and v6
documentation on 2026-09-10, at v6.12.0; its version and star count on 2026-12-30. It moves fast, so
check the version you install.*

---

## Which one should I use?

| Your situation | Use |
|---|---|
| An inherited repo you need to understand and plan around | **Archflow** |
| A prototype that works but was never planned | **Archflow** |
| New project that needs personas, a roadmap and an API contract before code | **Archflow** — Phase 1 to 2.5 produce all three |
| You want one artifact both the frontend and backend agent are bound to | **Archflow** |
| New project, and you want the most-travelled path | **BMAD** — a longer-established from-scratch workflow |
| You want the most third-party tutorials and videos | **BMAD** |
| You are on a tool neither supports natively | **BMAD** — its skills load anywhere; Archflow's generic package runs there too, but without sub-agents or hooks |

Most teams land clearly on one side. The rest of this page explains the difference behind each row.

---

## Does BMAD work on an existing codebase?

Yes. This is the thing most comparison posts get wrong, and most of the ones that get it right are
describing a workflow BMAD has since retired.

In v6, the brownfield path is deliberately light. `bmad-project-context` writes agent instructions
into your repo's `AGENTS.md`, and you are told to skip it entirely if you already keep an `AGENTS.md`,
`CLAUDE.md` or editor rules current. After that, `bmad-build` investigates the repository per change,
writes down what to reuse and what not to touch, and follows that. The guidance is explicit: *"You do
not inventory conventions beforehand."*

The v6.12.0 release note states the philosophy directly: *"Build decides how much ceremony
a change needs after investigating it, not before."*

**Note if you are following an older tutorial:** `bmad-document-project` is deprecated and the
brownfield PRD and architecture templates are gone. A lot of third-party BMAD brownfield content still
describes that flow. Check the version before you follow it.

So "BMAD is greenfield-only" is false. The real difference is when each tool investigates, and what
it keeps afterwards.

---

## Then what does Archflow actually do differently?

It makes the opposite bet, and the bet is the whole comparison.

BMAD investigates **just in time**: minimal upfront planning, per-change discovery, context kept in a
file you might already have. Archflow investigates **once, upfront**, and writes durable state — the
roadmap, releases, backlog and history reconstructed as though the process had been running since the
first commit, plus a gap report naming what it could not find.

Concretely, `/archflow:onboard` runs nine analysis passes in three dependency layers:

- **Layer 1** — a codebase audit, a deep-dive on any docs you already have, a design-system
  extraction, and a route/API extraction. All in parallel.
- **Layer 2** — `product-strategist` writes the project context; `ux-designer` and
  `api-contract-architect` build on it in parallel.
- **Layer 3** — `dsl-generator` produces the styled component spec; `feature-planner` produces the
  roadmap, backlog and release files.

Then it **reconciles work you have already shipped into a shipped release**, so your history is
populated rather than empty.

If you have tickets in Jira, Notion or Linear, it can import them in the same pass via MCP.

Nothing is written until you approve it. Onboarding reads, analyzes, proposes, then waits.

**The trade-off, on both sides:** upfront extraction costs a slower first run and files that have to
stay true. Per-change investigation costs nothing up front, and leaves no roadmap, release or history
for the next person to open. Durable state pays for itself when people can see it, which is the next
section.

---

## What does "the plan is the runtime" mean day to day?

It means the files are not a description of the work that a human keeps in sync. They are what the
agents read to decide what to build, and write back to when it is done.

Three consequences you can check in any Archflow repo:

**One contract, two agents.** `docs/api-contract.md` is the single source of truth. `api-engineer`
and `ui-engineer` are both bound to it with zero tolerance for deviation, and `qa-engineer` verifies
against it. Frontend and backend cannot quietly disagree about a field name, because neither one is
allowed to invent it.

**Status lives in a release file.** `.archflow/releases/{slug}.yaml` is the source of truth for story
status — not a comment in chat, not a board someone updates on Friday.

**Gates have verbs.** A story carrying `needs_design` is cleared by running the design command; one
carrying `needs_contract` by the contract command. The readiness check is state on disk, not a rule
you hope the model remembered.

---

## Do I have to read YAML to see any of this?

No.

Durable plan state has an obvious failure mode: files nobody opens. So the same `.archflow/` folder
has a local workspace over it. `/archflow:studio` prints a URL — `http://localhost:3456` — and the
roadmap becomes a board, the release becomes a pipeline, and the agents work in front of you instead
of behind a scroll of terminal output.

![Archflow Studio showing a release board with Ready, In Progress and Review columns, three groomed
stories in Ready, and the assistant explaining the release state in a side panel]({{ site.baseurl }}/assets/video/studio-poster.jpg)

*A release board: three stories groomed and ready to build, with the assistant flagging what is still
uncommitted on `main`.*

The part that matters for a first look: **you do not have to onboard in the terminal first.** Point
Studio at a repo with no `.archflow/` and it offers to onboard it from a button. On Claude Code the
nine analysis passes run in the panel beside the board; on other coding agents Studio hands you the
command to run in your own session. Either way you watch the board fill in with what they found in
your code. You approve the artifacts; nothing is written until you do.

![Archflow Studio open on a project that has not been onboarded, showing an Onboard Now button and
the chat panel beginning the onboarding checks]({{ site.baseurl }}/assets/video/studio-onboard-poster.jpg)

*A repository with no `.archflow/` yet. One button, and the analysis passes start in the panel beside
the board.*

That is the day-one experience. Not "install a framework, read the docs, learn some commands" — open
a repository you already have and watch a plan assemble itself out of it.

Studio is **beta**; features are still landing. It works with every supported coding agent: on Claude
Code the agent runs inside Studio's panel, and on the others Studio prepares each command for you to
paste into your own session. It runs on your machine, and no server holds, caches or brokers your
`.archflow/` folder. Anonymous usage telemetry is on by default; `npx archflow telemetry off` turns
it off. Archflow's own releases are planned and run from Studio.

---

## Where Archflow wins

- **Archaeology depth.** Nine analysis passes producing design system, styled DSL, API contract,
  roadmap, backlog and a reconciled release history — not one documentation task.
- **Contract-first parallel build.** Frontend and backend build simultaneously against a shared,
  binding contract.
- **The release model.** Releases as the outer loop, with acceptance evidence per story and a ship
  ritual that appends to `history.yaml`.
- **Ceremony that scales.** `quick` mode records gates without blocking; `full` mode enforces them.
  Same schema, and the upgrade is offered, never forced.
- **It stops.** Autopilot runs queued stories on one branch, parks on any question only you can
  answer, and never merges to `main` — a `PreToolUse` hook enforces that on Claude Code, and a git
  `pre-push` guard does the same job on hosts without one.
- **You can look at it.** Studio (beta) turns the same files into a board and a pipeline, and can run
  onboarding itself, so the plan is visible on day one rather than after you learn the commands.

## Where BMAD wins

- **Reach.** Its skills load into any skills-capable tool, with nothing to generate per host.
  Archflow runs on Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI and OpenCode,
  plus a generic `AGENTS.md` and Agent Skills package for anything else, but that generic tier runs
  the roles serially with no sub-agents and no hooks. If your team is on a tool outside that list, BMAD is the lighter fit.
- **Less to maintain.** No plan state to keep true. If your repo already has a good `AGENTS.md`, the
  v6 brownfield path is close to zero setup.
- **Community.** Roughly 57,500 stars, an active Discord, community-built extensions and a large
  body of third-party tutorials. Archflow's community is much smaller, and support runs through
  GitHub issues and discussions.
- **Track record.** Now at v7, with a documented upgrade path and visible consolidation: v6.11.0 cut
  its core skills from fourteen to eight. Archflow is at v2.6.0 and first shipped in March 2026.
- **Public write-ups of the from-scratch path.** BMAD's greenfield workflow is older and far more
  widely documented by other people. Archflow covers the same ground (`product-strategist` researches
  the market and writes personas, KPIs and positioning, and the phases after it produce a backlog, a
  design system and a contract before code), with fewer third-party accounts of it so far.

---

## Side by side

| | Archflow | BMAD-METHOD |
|---|---|---|
| Licence | MIT | MIT |
| Runtimes | Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI and OpenCode, plus an `AGENTS.md` + Agent Skills package | Claude Code, Codex, other skills-capable tools |
| Existing codebase | Nine-pass onboarding, once, upfront; reconstructs roadmap, releases and history | `bmad-project-context` writes `AGENTS.md`; `bmad-build` investigates per change |
| Specialists | 17 specialized agents across five core phases, plus on-demand enhancement | Eight consolidated core skills as of v6.11.0 |
| API contract | Single binding file; two agents and QA enforced against it | Per-change investigation of the existing code |
| Unit of delivery | A release, with per-story acceptance evidence | A story cycle |
| Track record | v2.6.0, first shipped March 2026 | v7.3.0, ~57.5k stars, established community |
| Writes during setup | Proposes, then waits for approval | Installs to `_bmad/` and `_bmad-output/`; `bmad-project-context` writes `AGENTS.md` |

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

Then pick a path. **If you want to see it, open Studio** from inside your coding agent:

```
/archflow:studio
```

That is the Claude Code spelling. The README lists
[the command for each coding agent](https://github.com/AZidan/archflow#quick-start).

Point it at a repository that already has code and take the onboarding button. You watch the passes
run and the board fill in.

**If you would rather stay in the terminal:**

```
/archflow:onboard
```

Either way it reads, analyzes and proposes. Nothing is written until you approve it, so the honest
test is to point it at your messiest repo and read the gap report. No signup and no account. The
[onboarding guide]({{ site.baseurl }}/guides/existing-codebase/) walks through each step.

If it tells you something about your own codebase you did not know, that is the pitch. If it does
not, you have lost ten minutes.

---

*See also: [Archflow vs gstack]({{ site.baseurl }}/compare/archflow-vs-gstack/) — a plan that follows the person versus a plan that follows the repo.*

*And: [Archflow vs GSD]({{ site.baseurl }}/compare/archflow-vs-gsd/) — a codebase description versus artifacts the agents are bound to.*

---

*Archflow is MIT and is built with itself — `.archflow/` is in its own repository. Windows is shipped
but not fully verified.*

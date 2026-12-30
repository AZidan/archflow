---
layout: guide
title: "Archflow vs gstack"
description: "Archflow and gstack compared for teams choosing an agent workflow. Archflow reads the repository once and keeps the plan in Git, where the whole team can see it. gstack keeps its memory per person and reviews hard. Here is how to pick."
permalink: /compare/archflow-vs-gstack/
heading: "Archflow vs gstack: which one for a codebase you already have?"
eyebrow: "Comparison"
last_checked: "2026-12-30"
image: "/assets/video/studio-onboard-poster.jpg"
image_width: 1152
image_height: 720
---

Archflow and gstack are both MIT-licensed, both first shipped in March 2026, and both turn an AI
coding agent into a set of named specialists with a process between them. They differ on where the
plan lives and how big the unit of work is, and those two choices decide which one fits your project.

**The short answer:** choose Archflow when the plan has to live in the repository: a codebase that
already exists and has to keep shipping, a team that needs to see the same state, or a new product
that needs personas, a roadmap and an API contract before the first line of code. Choose gstack when
you are one builder shipping feature by feature and you want the deepest review and a real browser
in the loop.

*Written by Archflow's author. gstack's workflow details were checked against its repository on
2026-09-10, at v1.84.1.0; its version and star count on 2026-12-30. It releases several times a week,
so check the version you install.*

---

## Which one should I use?

| Your situation | Use |
|---|---|
| An inherited repo you need to understand and plan around | **Archflow** |
| A team that needs to see the same plan, not one engineer's terminal | **Archflow** |
| New product that needs personas, a roadmap and an API contract before code | **Archflow** — Phase 1 to 2.5 produce all three |
| You want one artifact both the frontend and backend agent are bound to | **Archflow** |
| A shared `main` that no agent may merge to | **Archflow** |
| New product, one builder, shipping feature by feature | **gstack** — that is who it was built for |
| You want the agent to click through your app in a real browser | **gstack** |
| You want four plan reviews and a second model's opinion before you ship | **gstack** |
| You are on a tool neither supports natively | **gstack** — ten runtimes; Archflow's generic package runs elsewhere, but without sub-agents or hooks |

Most teams land clearly on one side. The rest of this page explains the difference behind each row.

---

## Does gstack work on an existing codebase?

Yes, and it gets better at yours the longer you use it. That is the part most comparison posts miss.

gstack does not scan your repository up front. It reads the code when a skill needs it: `/spec`
has a mandatory code-reading phase before it drafts, `/document-generate` researches the codebase
before it writes a page, and `/investigate` traces data flow before it lets anyone fix anything. On
a large repo — a thousand tracked files or more — it offers once to index the code through GBrain,
Sourcebot or Graphify, and remembers if you decline.

What it learns, it keeps. Every skill session ends by logging durable learnings — patterns, pitfalls,
preferences — and `/learn` lets you review and prune them. In the README's words, *"Learnings
compound across sessions so gstack gets smarter on your codebase over time."*

So "gstack is greenfield-only" is false. The real difference is where that knowledge ends up.

**The detail that matters for the rest of this page:** those learnings, the design docs from
`/office-hours`, the plans, the retros — all of it lives under `~/.gstack/projects/<slug>/` in your
home directory. Not in the repository. There is an optional sync that pushes it to a private git
repo so your memory follows you between machines. It follows *you*. It does not follow the repo.

---

## Then what does Archflow actually do differently?

Two things, and they are the whole comparison.

**It reads once, upfront, instead of a little at a time.** `/archflow:onboard` runs nine analysis
passes in three dependency layers:

- **Layer 1** — a codebase audit, a deep-dive on any docs you already have, a design-system
  extraction, and a route/API extraction. All in parallel.
- **Layer 2** — `product-strategist` writes the project context; `ux-designer` and
  `api-contract-architect` build on it in parallel.
- **Layer 3** — `dsl-generator` produces the styled component spec; `feature-planner` produces the
  roadmap, backlog and release files.

Then it **reconciles work you have already shipped into a
shipped release**, so your history is populated rather than empty. If you have tickets in Jira,
Notion or Linear, it can import them in the same pass via MCP. Nothing is written until you approve
it.

**It keeps what it reads in the repo.** Everything above lands in `.archflow/`, committed, next to
the code it describes. A colleague who clones the repository gets the plan. A colleague who clones a
gstack project gets the code and a `CLAUDE.md` section that says gstack is required; the plan stayed
on your laptop.

**The trade-off, on both sides:** upfront extraction costs a slower first run and files that have
to stay true. gstack's approach costs nothing at setup and starts in thirty seconds, and it leaves
the roadmap, the history and the learnings on one person's machine. Durable state pays for itself
when people can see it, which is what the next two sections are about.

---

## What does "the plan is the runtime" mean day to day?

It means the files are not a description of the work that a human keeps in sync. They are what the
agents read to decide what to build, and write back to when it is done.

gstack has a version of this — its sprint is a pipeline where `/office-hours` writes the design doc
that `/plan-ceo-review` reads, and `/plan-eng-review` writes the test plan that `/qa` picks up. The
difference is what the pipeline is made of. gstack's unit is one feature, think to ship, and there
is no backlog, roadmap or release above it by design. Its author runs ten to fifteen of these in
parallel workspaces and manages them the way a CEO manages a team. Archflow's unit is a release,
with stories inside it, and three consequences you can check in any Archflow repo:

**One contract, two agents.** `docs/api-contract.md` is the single source of truth. `api-engineer`
and `ui-engineer` are both bound to it with zero tolerance for deviation, and `qa-engineer` verifies
against it. Frontend and backend cannot quietly disagree about a field name, because neither one is
allowed to invent it. gstack has no equivalent artifact; `/plan-eng-review` locks architecture in
the plan doc, and the review catches drift afterwards.

**Status lives in a release file.** `.archflow/releases/{slug}.yaml` is the source of truth for story
status — not a comment in chat, not a board someone updates on Friday, not a JSONL file in one
engineer's home directory.

**Gates have verbs.** A story carrying `needs_design` is cleared by running the design command; one
carrying `needs_contract` by the contract command. The readiness check is state on disk, in the
repo, not a rule you hope the model remembered.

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

gstack has a browser too, for a different job: the agent drives your real Aside session or a bundled
Chromium to test the app you are building. Studio is a browser for the *plan*. They do not overlap,
and you could run both.

Studio is **beta**; features are still landing. It works with every supported coding agent: on Claude
Code the agent runs inside Studio's panel, and on the others Studio prepares each command for you to
paste into your own session. It runs on your machine, and no server holds, caches or brokers your
`.archflow/` folder. Anonymous usage telemetry is on by default; `npx archflow telemetry off` turns
it off. Archflow's own releases are planned and run from Studio.

---

## Where Archflow wins

- **Archaeology depth.** Nine analysis passes producing design system, styled DSL, API contract,
  roadmap, backlog and a reconciled release history — not learnings accumulated one session at a
  time.
- **The plan lives in the repo.** `.archflow/` is committed. Everyone who clones the repository gets
  the roadmap, the release, the contract and the history. gstack's state is per machine, with an
  optional private sync that follows the person.
- **Contract-first parallel build.** Frontend and backend build simultaneously against a shared,
  binding contract that QA verifies against.
- **A new project that needs a plan before code.** Phase 1 researches the market and writes personas,
  KPIs and positioning into a file every later phase reads. Then it produces a backlog, a release, a
  design system, wireframes and an API contract before the first line of code. gstack's unit is the
  single feature, by design.
- **The release model.** Releases as the outer loop, with a backlog, per-story acceptance evidence
  and a ship ritual that appends to `history.yaml`. gstack stops at the feature.
- **Ceremony that scales.** `quick` mode records gates without blocking; `full` mode enforces them.
  Same schema, and the upgrade is offered, never forced.
- **It stops.** Autopilot runs queued stories on one branch, parks on any question only you can
  answer, and never merges to `main` — a `PreToolUse` hook enforces that on Claude Code, and a git
  `pre-push` guard does the same job on hosts without one. gstack's `/land-and-deploy` merges the PR,
  waits for CI and verifies production in one command, which suits one builder better than a shared
  `main`.
- **You can look at it.** Studio (beta) turns the same files into a board and a pipeline, and can run
  onboarding itself, so the plan is visible on day one rather than after you learn the commands.

## Where gstack wins

- **Reach.** Claude Code, Codex CLI, OpenCode, Cursor, Factory Droid, Kiro, Slate, OpenClaw, Hermes
  and GBrain, with a two-kilobyte instruction digest for anything that reads an `AGENTS.md`. Archflow
  runs on Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI and OpenCode, plus a
  generic `AGENTS.md` and Agent Skills package that runs the roles serially with no sub-agents and
  no hooks. The overlap covers most teams; gstack covers more tools.
- **The browser.** `/qa` opens a real browser, clicks through the flows, fixes what it finds and
  writes a regression test for each fix. `/design-review` takes before-and-after screenshots.
  `/canary` watches production after a deploy. Archflow's acceptance gate writes and runs end-to-end
  tests with whatever tooling your project already has; it does not ship a browser.
- **Review depth.** Four plan reviews before code exists — CEO, design, DX and eng — with `/autoplan`
  to run them in one go, a staff-engineer `/review` after, an OWASP and STRIDE audit from `/cso`, and
  an independent second opinion from OpenAI's Codex. Archflow's review is a code reviewer, a
  performance pass and an acceptance gate.
- **Community and velocity.** Roughly 146,000 stars and 21,500 forks, with several releases a week.
  Archflow's community is much smaller, and support runs through GitHub issues and discussions.
- **Less to maintain.** No plan state in the repo. If you already keep a good `CLAUDE.md`, team
  mode is one paste and a commit, and every session auto-updates silently.
- **Safety tooling.** `/careful` warns before destructive commands, `/freeze` locks edits to one
  directory, and every off-machine send writes a hash-chained receipt you can audit. Archflow has
  one hook and one git `pre-push` guard, both there to stop an agent merging to `main`.
- **The first hour of a new idea.** `/office-hours` pushes back on your framing before it agrees to
  anything, and `/plan-ceo-review` argues about scope in four modes. Archflow's `product-strategist`
  researches the market and writes personas and positioning, but it analyzes; it does not
  interrogate. And the design pipeline from `/design-shotgun` to `/design-html` — image mockups,
  iterated on your taste, turned into production HTML — has no counterpart in Archflow.

---

## Side by side

| | Archflow | gstack |
|---|---|---|
| Licence | MIT | MIT |
| Runtimes | Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI and OpenCode, plus an `AGENTS.md` + Agent Skills package | Ten, plus an instruction-only digest for any rules-reading agent |
| Existing codebase | Nine-pass onboarding, once, upfront; reconstructs roadmap, releases and history | Reads code per skill; learnings compound per session; optional index on large repos |
| Where the plan lives | `.archflow/` in the repo, committed | `~/.gstack/projects/<slug>/`, per machine, optional private git sync |
| Specialists | 17 specialized agents across five core phases, plus on-demand enhancement | 23 specialists and eight power tools, by its own count |
| API contract | Single binding file; two agents and QA enforced against it | None; architecture locked in the plan doc, drift caught in review |
| Unit of delivery | A release, with per-story acceptance evidence | A feature sprint, think to ship; many run in parallel |
| Testing | QA and acceptance agents using the project's own test stack | Real browser: Aside or bundled Chromium, plus regression tests per fix |
| Merging to `main` | Never by the agent; a hook enforces it | `/land-and-deploy` merges, waits for CI, verifies production |
| Track record | v2.6.0, first shipped March 2026 | v1.116.2.0, first shipped March 2026, ~146k stars |
| Writes during setup | Proposes, then waits for approval | Clones to `~/.claude/skills/`, builds a browser, adds a section to `CLAUDE.md`, registers a Stop hook; team mode commits `.claude/` |
| Telemetry | Anonymous, on by default; `/archflow:telemetry off` or `DO_NOT_TRACK` turns it off | Opt-in, default off, every send receipted |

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

*See also: [Archflow vs BMAD-METHOD]({{ site.baseurl }}/compare/archflow-vs-bmad/) — just-in-time investigation versus upfront extraction into durable plan state.*

*And: [Archflow vs GSD]({{ site.baseurl }}/compare/archflow-vs-gsd/) — a codebase description versus artifacts the agents are bound to.*

---

*Archflow is MIT and is built with itself — `.archflow/` is in its own repository. Windows is shipped
but not fully verified.*

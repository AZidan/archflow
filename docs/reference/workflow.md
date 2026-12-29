---
layout: guide
title: "The Archflow workflow"
description: "How Archflow works: the phases, the 17 specialized agents, quick and full modes, project types, feature development and unattended Autopilot runs."
permalink: /reference/workflow/
---

Getting AI to write code stopped being the hard part. Keeping it coherent is. Sessions end and take
their context with them. The frontend drifts from the backend. Two weeks in, nobody can say what's
actually finished.

Instead of one AI doing everything, each task goes to an agent with deep expertise in its domain. A
`product-strategist` defines business goals. A `ux-designer` creates the design system. An
`api-contract-architect` locks down API specs. Then `ui-engineer` and `api-engineer` build frontend
and backend against that same contract, so they can't quietly disagree. Handoffs happen through
files, not chat, so context outlives the session that created it.

---

## How it works

- **Specialized agents**: A UX designer doesn't write backend code. An API engineer doesn't make design decisions. 17 agents, each scoped to one domain. Whether they run in parallel depends on the host and the task; the generic adapter runs roles serially.
- **File-based handoffs**: Context survives between conversations. Agents communicate through artifacts, not chat, so the plan is still there when a session ends.
- **Phase gates**: Five core phases from strategy to launch, followed by on-demand enhancement. Every phase ends at an approval gate, in both modes: the work is presented and the phase does not advance without your approval. (`/archflow:autopilot` pre-authorizes review for one unattended run, and still stops short of `main`.)
- **Contract-first development**: API contracts are defined before implementation. Frontend and backend build against the same spec.
- **Focused context**: Each phase loads only what the active agents need. Less noise, better results.
- **Acceptance testing**: Features aren't done until they pass acceptance testing against your roadmap criteria.

---

## The phases

```
Phase 1    Strategy & Planning         product-strategist, feature-planner
Phase 2    Design                      ux-designer, dsl-generator
Phase 2.25 High-Fidelity Screens       SuperDesign MCP (optional)
Phase 2.5  API Architecture            api-contract-architect
Phase 3    Implementation (Parallel)   ui-engineer + api-engineer, qa-engineer, pm-reviewer
Phase 4    Quality & Optimization      code-reviewer, performance-optimizer, pm-reviewer
Phase 5    Launch & Operations         devops-engineer, post-launch-analyst
Phase 6    Enhancement (On-Demand)     i18n-engineer, post-launch-analyst, any agent as needed
```

Phases 1 to 5 are the core path from strategy to launch. Phase 6 covers enhancement on demand.

Six numbered phases, plus two optional sub-phases: 2.25 needs the SuperDesign MCP server and can
be skipped entirely, and 2.5 is skipped for projects with no API. That is why you will see both
"6 phases" and eight phase files.

Each phase has explicit completion criteria, expected output artifacts, and requires user approval
before advancing.

---

## Agents

| Phase | Agents |
|-------|--------|
| 1. Strategy & Planning | `product-strategist`, `feature-planner` |
| 2. Design | `ux-designer`, `dsl-generator` |
| 2.25 High-Fidelity (optional) | SuperDesign MCP |
| 2.5 API Architecture | `api-contract-architect` |
| 3. Implementation | `ui-engineer`, `api-engineer`, `qa-engineer`, `pm-reviewer` |
| 4. Quality & Optimization | `code-reviewer`, `performance-optimizer`, `pm-reviewer` |
| 5. Launch & Operations | `devops-engineer`, `post-launch-analyst` |
| 6. Enhancement | `i18n-engineer`, any agent as needed |
| On demand (no phase dispatches them yet) | `a11y-expert`, `doc-writer`, `ui-animation-designer` |

That is 17 roles. It is a count of specialized roles, not of processes running at once: how many
work in parallel depends on the host and the task.

---

## Modes

**Ceremony scales with the project.** A solo weekend build runs in `quick` mode: one implicit
release, and story readiness gates that record but don't block. A team with a real release pipeline
runs in `full` mode. Same schema either way, so switching costs nothing, and Archflow offers the
upgrade when it notices you've outgrown the simpler mode.

Two kinds of gate are easy to confuse:

- **Phase approval** applies in both modes. Every phase ends at an approval gate, and no phase
  advances without your approval.
- **Story readiness gates** (does this story need design first, does it need a contract first)
  depend on the mode. In `quick` mode they are satisfied automatically and recorded without
  blocking. In `full` mode they are enforced.

| | `quick` | `full` |
|---|---|---|
| Releases | One implicit release | Explicit release planning |
| Story readiness gates | Recorded, not blocking | Enforced |
| Phase approval | Required | Required |
| Default for | New projects (`/archflow:init`) | Offered when the project grows |

When Archflow spots growth signals (a second release, a second contributor, a size threshold) it
*offers* `full` mode with explicit release planning and role-based gates. It never forces the
upgrade. Show or switch the mode with `/archflow:mode`.

Autopilot is an execution option, not a third mode. See
[Unattended runs](#unattended-runs-with-autopilot).

---

## Project types

Works with any project type (fullstack, frontend-only, backend-only, or mobile), adapting its
phases, agents, and artifact structure to each.

| Type | Frontend Agent | Backend Agent | Notes |
|------|---------------|---------------|-------|
| `fullstack` | Yes | Yes | Parallel frontend/backend development |
| `frontend_only` | Yes | No | Pages, components, flows |
| `backend_only` | No | Yes | Endpoints, services, modules |
| `mobile` | Yes | Yes | React Native, SwiftUI, or Jetpack Compose |

Phase instructions, agent selection, audit checks, and roadmap structure all adapt to the project type.

---

## Developing features

```
/archflow:feature          # Interactive wizard
/archflow:feature login    # Quick-add by name or description
```

Archflow creates the feature branch, breaks it into tasks, and guides implementation through the appropriate agents. Features are filtered by scope: a `backend_only` repo only sees backend-scoped work.

Capture an idea without committing to it, and detail it later when it's next up:

```
/archflow:feature          # → capture as a backlog stub
/archflow:groom S2-11      # → add acceptance criteria, subtasks, gates
/archflow:feature S2-11    # → pull it into the active release and start building
```

`S2-11` is an illustrative story ID. These are in Claude Code syntax; the
[command reference](https://archflowai.dev/reference/commands/) gives the spelling for other hosts.

---

## Unattended runs with Autopilot

```
/archflow:autopilot        # interview, then build the release's queued stories unattended
```

Autopilot is the unattended lane. It asks you everything it can't decide alone **up front, in one batch** (product behaviour, trade-offs, anything irreversible), then goes silent and builds story
after story, running QA and acceptance on each. One report at the end.

The part that makes it safe is what happens when a *new* blocker appears at 3am. It never guesses and
it never stalls the run: the story is **parked** with the open question and 2–4 candidate answers, the
work-in-progress stays committed but unmerged, and the run moves to the next story. A parked story
blocks the release until you answer.

Everything lands on one branch. **Autopilot never merges to `main`, never opens a PR, never ships**. You review the work afterwards and merge it yourself.

```
/archflow:autopilot --plan     # interview + show the queue, don't start
/archflow:autopilot resume     # answer the parked questions and build those stories, even after a run finished or was aborted
```

Autopilot pre-authorizes review for one scoped run. It is the one exception to waiting for you
between stories, and it does not extend to the merge. A run is not guaranteed to finish every story,
and your coding agent's model usage is charged as usual. These commands are in Claude Code syntax.

Guide: [running stories overnight](https://archflowai.dev/guides/run-claude-code-overnight/).

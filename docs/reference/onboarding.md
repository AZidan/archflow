---
layout: guide
title: "Starting a project with Archflow"
description: "The three starting points (existing codebase, prototype, new project), what happens inside onboarding, and how external tools feed it."
permalink: /reference/onboarding/
---

Archflow meets your codebase where it is. A blank directory, an established codebase, or a prototype
that outgrew itself: Archflow reads what already exists and picks up from there. It never assumes
you're on day one.

Onboarding presents its proposed artifacts for your approval before they are written, and no phase
advances without your approval. Your application code is not modified during setup.

All three starting points work from the terminal or from
[Archflow Studio](https://archflowai.dev/guides/studio/), which runs them for you in a browser. The
commands below are in Claude Code syntax; other hosts use their own prefix, listed in the
[command reference](https://archflowai.dev/reference/commands/).

---

## 1. Existing codebase: onboard it

```
/archflow:onboard
```

Dispatches up to 9 agents in parallel to read your codebase, imports context from tools you already use (Jira, Notion, Linear, GitHub, Confluence, Slack), and reverse-engineers the artifacts you never wrote down: design system, API contract, user flows, roadmap. Everything is presented for approval before anything is written.

It also works out which phase your project has reached, so you don't redo work that's already done.

**[Watch a real repo get onboarded](https://archflowai.dev/#start)** (3m20s, unedited) · [Full guide: onboarding an existing codebase](https://archflowai.dev/guides/existing-codebase/)

---

## 2. From prototype to product

Your prototype works. People are using it. What it doesn't have is a roadmap, an API contract, a test plan, or a defensible answer to what "1.0" means.

```
/archflow:onboard
```

Onboarding audits what you shipped and **reconstructs the plan around it**. Where it finds working code with no story behind it, it writes the story and marks it delivered, so your roadmap opens reflecting reality instead of pretending nothing exists yet.

From there, the road to a real product is the phases a prototype skips:

| What a prototype usually lacks | Where it comes from |
|---|---|
| Product direction, personas, success metrics | Phase 1 |
| A design system instead of ad-hoc styling | Phase 2 |
| An API contract both sides build against | Phase 2.5 |
| Tests and acceptance criteria per story | Phase 3 |
| Security, code quality, and performance review | Phase 4 |
| CI/CD, versioning, app store prep, analytics | Phase 5 |

You stay in `quick` mode while it's still small. When Archflow spots growth signals (a second release, a second contributor, a size threshold) it *offers* `full` mode with explicit release planning and role-based gates. It never forces the upgrade.

**What this does and doesn't do:** it gives you the plan, contracts, and quality gates your prototype never had, and Phase 4 agents will review code quality, security, and performance. It will not silently rewrite your architecture. You decide what gets refactored; Archflow makes sure you know what needs it.

[Full guide: taking a prototype to production](https://archflowai.dev/guides/prototype-to-product/)

---

## 3. New project: start from strategy

```
/archflow:init
```

Creates the state files and drops you at Phase 1. A `product-strategist` works out who this is for and what success means, a `feature-planner` turns that into a backlog, and you move through design → API contract → implementation with an approval gate at the end of every phase.

Starts in `quick` mode: one implicit release, with story readiness gates recorded rather than
blocking, so you get structure without ceremony until you ask for it.

[Full guide: starting a new project](https://archflowai.dev/guides/new-project/)

---

## Inside `/archflow:onboard`

Most AI workflows assume you're starting from scratch. This is the one that doesn't, and it's the engine behind both the *existing codebase* and *prototype to product* paths above.

```
Phase A: Interactive Collection     Answer 5 questions about your stack and context sources

Phase B: Autonomous Agent Dispatch  Up to 9 agents analyze your codebase in parallel:
                                    codebase audit → doc deep-dive → design extraction →
                                    route/API extraction → product-strategist → ux-designer →
                                    api-contract-architect → dsl-generator → feature-planner

Phase C: Synthesis & Presentation   Artifacts generated and presented for your approval
```

The onboarding agents generate ready-to-use `project-context.md`, `roadmap.yaml`, `backlog.yaml`, `api-contract.md`, `theme.yaml`, `styled-dsl.yaml`, and `user-flows.md`, all reverse-engineered from your existing code and imported documentation. It also creates or updates your project's `CLAUDE.md` with architecture context derived from the analysis.

Two things make the result honest rather than aspirational: reconciliation moves any story whose code already exists into a shipped release, and the **gap report** tells you plainly what's missing: no tests, no contract, no design system, so you're choosing what to fix rather than discovering it later.

What onboarding detects is a proposal. Code alone cannot establish every original product decision,
so review what it recovered and correct what it got wrong before you approve it.

---

## External tool integration

The `/archflow:setup-mcp` command configures MCP servers to connect with your existing tools:

| Tool | Transport | Purpose |
|------|-----------|---------|
| Jira | HTTP/OAuth | Import epics, stories, sprint data |
| Confluence | HTTP/OAuth | Import documentation |
| Notion | HTTP/OAuth | Import pages and databases |
| Linear | HTTP/OAuth | Import issues, projects, cycles |
| GitHub | HTTP/OAuth | Import issues, PRs, project boards |
| Google Drive | stdio/OAuth | Import Google Docs and Sheets |
| Slack | HTTP/OAuth | Import context from channels/threads |
| Trello | stdio/env | Import boards, lists, cards |

These integrations are primarily used during `/archflow:onboard` to pull existing project context into Archflow's format.

---

## In Studio

Point Studio at a folder and it runs onboarding for you: the same nine agents, the same approval
gates, driven from a button instead of a prompt. A project still on the v1.0 schema gets a one-button
migration to v2.0, backup included. See the [Studio guide](https://archflowai.dev/guides/studio/).

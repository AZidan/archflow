---
layout: guide
title: "Archflow command reference"
description: "Every Archflow command, how each supported coding agent spells it, and the Archflow Studio status, stop and port options."
permalink: /reference/commands/
---

Commands are entered inside your coding agent's session, not in your shell. This page writes them in
Claude Code syntax, where every command is namespaced `/archflow:<name>`.

## How each host spells a command

| Coding agent | Form | Example |
|---|---|---|
| Claude Code | `/archflow:<cmd>` | `/archflow:status` |
| OpenAI Codex | `$archflow-<cmd>` | `$archflow-status` |
| GitHub Copilot CLI | `/archflow-<cmd>` | `/archflow-status` |
| Cursor | `/archflow-<cmd>` | `/archflow-status` |
| Gemini CLI (enterprise/API) | `/archflow:<cmd>` | `/archflow:status` |
| OpenCode | `/archflow-<cmd>` | `/archflow-status` |
| Generic `AGENTS.md` + Agent Skills | `$archflow-<cmd>` | `$archflow-status` |

The dollar sign in a Codex skill is part of the skill name. Do not paste it into a shell.

---

## Getting set up

Run once per project.

| Command | What it does |
|---------|-------------|
| `/archflow:init` | Initialize a new project at Phase 1 |
| `/archflow:onboard` | Analyze an existing codebase and generate all artifacts |
| `/archflow:design` | The design system every UI agent builds against (set once), or one story's screens (`/archflow:design S7-20`). Shows the current choice with no args |
| `/archflow:setup-mcp` | Connect external tools (Jira, Notion, Linear, GitHub, etc.) |
| `/archflow:migrate` | Upgrade a v1.0 project to schema v2.0 (releases replace phases) |

## Day to day

The ones you'll actually type.

| Command | What it does |
|---------|-------------|
| `/archflow:status` | Current phase, active release, progress, and what to run next |
| `/archflow:help` | Every command with a one-line usage note, and how Archflow works |
| `/archflow:feature` | Add a story: to the backlog, or straight into the active release with a branch |
| `/archflow:groom` | Detail or refine a story: a backlog stub into `ready`, or one already in a release with its gates re-derived |
| `/archflow:contract` | The API contract architecture, or one story's endpoints |
| `/archflow:issue` | Record a defect on a story being built, see what is open, or defer a minor one to the backlog |
| `/archflow:doctor` | Check the environment and project state. `--fix` repairs drift after a plugin upgrade |
| `/archflow:studio` | Open the visual workspace over the same files (beta) |

## Planning and pace

When the project grows.

| Command | What it does |
|---------|-------------|
| `/archflow:release` | Inspect and manage releases (`new`, `start`, `ship`) |
| `/archflow:mode` | Show or switch ceremony mode (`quick` \| `full`) |
| `/archflow:autopilot` | Build the release's queued stories unattended on one branch |
| `/archflow:telemetry` | Show or change anonymous usage telemetry (on by default; `off` opts out) |

Run `/archflow:status` any time you've lost the thread: it reports where the project stands and what's sensible to do next. Run `/archflow:help` for every command and a short primer on how Archflow works.

---

## A feature, start to finish

```
/archflow:status
/archflow:feature Add saved addresses
/archflow:groom S2-11
/archflow:feature S2-11
```

`S2-11` is an illustrative story ID. `feature` with a description captures the story, `groom` adds
acceptance criteria, subtasks and gates, and `feature` with the story ID pulls it into the active
release and starts the branch. More in the
[workflow reference](https://archflowai.dev/reference/workflow/).

---

## Autopilot

```
/archflow:autopilot --plan     # interview + show the queue, don't start
/archflow:autopilot            # interview, then build the release's queued stories unattended
/archflow:autopilot resume     # answer the parked questions and build those stories, even after a run finished or was aborted
```

Autopilot never merges to `main`, never opens a PR and never deploys. The run boundaries are in the
[workflow reference](https://archflowai.dev/reference/workflow/#unattended-runs-with-autopilot).

---

## Archflow Studio

```
/archflow:studio        # opens a local workspace at localhost:3456
```

Studio is a local web workspace over the same `.archflow/` files. The roadmap becomes a board, the
release becomes a pipeline, and the agents work in front of you instead of behind a scroll of text.

**It sets itself up.** Point it at a folder and Studio runs onboarding for you: the same nine agents,
the same approval gates, driven from a button instead of a prompt. A project still on the v1.0 schema
gets a one-button migration to v2.0, backup included. After the install, the terminal is
optional.

**Its chat runs your host, or feeds it.** On Claude Code, Studio's chat runs its own `claude`
process; opt in with `STUDIO_MODE=companion` and it starts from your running session's history, on a
branch, so you don't re-explain the project to a second assistant. On Codex, Copilot CLI, Cursor,
Gemini CLI (enterprise/API), OpenCode and any `AGENTS.md` + Agent Skills agent it runs in forward mode: you compose in the panel, Studio spells the command
the way your host expects, and you paste it into the terminal session you already have open.
`/archflow:studio status` says which host Studio resolved and what its chat does.

The server is detached on purpose, so it outlives the session that started it and you can leave it
open beside your work.

```
/archflow:studio status     # is it running, and for which project?
/archflow:studio stop       # shut it down
/archflow:studio port 3457  # use a different port
```

It is marked beta because features are still landing, and because
[what you tell us is missing](https://github.com/AZidan/archflow/issues) decides which land next.

Studio binds to your machine only. What it sends and does not send is in
[Privacy and security](https://archflowai.dev/reference/privacy-and-security/#archflow-studio).

[Full guide: using Archflow Studio](https://archflowai.dev/guides/studio/)

---

## Telemetry from the shell

Two controls work outside a coding agent session:

```bash
npx archflow telemetry off
```

or set `DO_NOT_TRACK=1` in your environment. Details are in
[Privacy and security](https://archflowai.dev/reference/privacy-and-security/#telemetry).

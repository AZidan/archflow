---
layout: guide
title: "Installing Archflow"
description: "Requirements, install options for each supported coding agent, what the installer changes, upgrades, removal and troubleshooting."
permalink: /reference/installation/
---

This page holds the installation detail behind the
[Quick start](https://github.com/AZidan/archflow#quick-start): what you need, what the installer
writes, how each host differs, and how to upgrade or remove Archflow.

---

## Requirements

### Required

| Tool | Why | Used by |
|---|---|---|
| One of the supported coding agents: Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI (enterprise/API) and OpenCode (see [Hosts](#hosts)) | Archflow runs inside it | Everything |
| Git | Branch-per-story workflow, release tags, the ship ritual | All phases |
| Node.js 18+ | Archflow Studio and the `SessionStart` hook that ships with the plugin; some MCP servers too | Studio, hooks |

### Recommended

**[codemap](https://github.com/AZidan/codemap) — token optimization.** Archflow's agents navigate
your codebase through a structural index instead of reading whole files: `codemap find` locates a
symbol, `codemap show` gives a file's shape, and the agent then reads only the line ranges it needs.
On a real codebase that cuts token consumption on navigation by roughly 60-80%, which is the
difference between a story that fits in one context window and one that does not.

```bash
pip install "git+https://github.com/AZidan/codemap.git@v1.3.1"
```

Archflow works without it. Every agent falls back to ordinary file search, and you will simply pay
more tokens per story. Run `/archflow:doctor` to see what is installed.

### Per project type

| Tool | Why | Needed for |
|---|---|---|
| Python 3 + PyYAML | Runs the v1.0 to v2.0 migration script | `/archflow:migrate` only |
| An end-to-end test runner | `pm-reviewer` verifies acceptance criteria against the running app | `fullstack`, `frontend_only`, `mobile` |

Archflow does not pick your e2e tool and never installs one. `pm-reviewer` uses whatever the project
already has — Playwright, Cypress, Detox, XCUITest, Espresso, Maestro, or a backend HTTP test stack.
If a project has none, it stops and asks you to choose rather than deciding for you.

### Archflow Studio

Archflow Studio needs Node.js 18+ and a project on schema v2.0. On Claude Code its chat also needs
the `claude` binary on your `PATH`, which you already have if Claude Code works; forward mode on the
other hosts needs nothing more. A v1.0 project opens read-only until you take the one-button
migration Studio offers.

---

## Install

From your project root:

```bash
npx archflow@latest install
```

It detects the coding agents on your machine and sets Archflow up for each one: Claude Code, OpenAI
Codex, GitHub Copilot CLI, Cursor, Gemini CLI (enterprise/API) and OpenCode. Pass
`--host codex,cursor` to choose, or `--dry-run` to see the plan first.

```bash
npx archflow@latest install --dry-run
npx archflow@latest install --host codex,cursor
```

`@latest` asks npx for the current installer. An installer npx cached before 2.5.0 brings the
adapters without the Studio bundle.

### What the installer changes

`npx archflow@latest install` copies a host-native adapter into the project, merges the Archflow
block into `AGENTS.md` and installs a git pre-push guard; on Claude Code it installs the marketplace
plugin at project scope. What it writes into the project lands in your repo, so teammates get it on
clone. Two things live outside the project: the Gemini CLI extension is installed per user, and the
telemetry setting is kept in `~/.archflow/config.json`.

Installation does not analyze or modify your application code. The codebase analysis happens later,
when you run onboarding inside your coding agent; see
[Onboarding](https://archflowai.dev/reference/onboarding/).

### Claude Code: the plugin marketplace

On Claude Code the plugin marketplace works too, and is what `npx archflow@latest install` runs for
you there:

```bash
claude plugin marketplace add AZidan/archflow
claude plugin install archflow --scope project
```

### Open your coding agent in the project

```bash
cd your-project
claude        # or codex, cursor, gemini, opencode, copilot
```

Then pick the entry point that matches where you actually are. The command for each host is in the
[Quick start table](https://github.com/AZidan/archflow#quick-start). Commands are entered inside the
coding agent's session, not in your shell; the dollar sign in a Codex skill is part of the skill
name.

---

## Hosts

Archflow is files, so the same `.archflow/` state, agents and phases run on every host it supports.

| Host | What you get | Sub-agents | Hooks |
|---|---|---|---|
| Claude Code | The plugin, via the marketplace. Studio's chat runs the agent in its panel | yes | yes |
| OpenAI Codex | `.codex/` agents and `$archflow-<cmd>` skills | yes | yes |
| GitHub Copilot CLI | `.github/` agents, skills and hooks; VS Code agent mode reads the same tree | yes | yes |
| Cursor | `.cursor/` agents, commands, rules and hooks; also a Cursor Plugin | yes | yes |
| Gemini CLI (enterprise/API) | An extension, installed per user | preview | yes |
| OpenCode | `.opencode/` agents, commands and a plugin for hooks | yes | primary agent only |
| Anything with `AGENTS.md` + Agent Skills | Skills only; roles run serially; the git guard is the safety net | no | no |

Google now points individual users (free, AI Pro, AI Ultra) to its Antigravity CLI; Gemini CLI serves
Gemini Code Assist Standard/Enterprise and paid Gemini API users. Archflow support for Antigravity CLI is planned.

Studio runs on every host. Off Claude Code it runs in forward mode: its chat composes the command
and you paste it into your own terminal session, and `npx archflow@latest install` puts its bundle in
that host's install (`@latest`: an installer npx cached before 2.5.0 brings the adapters without it).
What does not port: Studio's companion mode, which forks a Claude Code session, and
`memory: user` agent memory, which has no equivalent elsewhere.

Each adapter's README lists that host's limits and the by-hand install steps:
[Codex](https://github.com/AZidan/archflow/blob/main/adapters/codex/README.md),
[Copilot CLI](https://github.com/AZidan/archflow/blob/main/adapters/copilot/README.md),
[Cursor](https://github.com/AZidan/archflow/blob/main/adapters/cursor/README.md),
[Gemini CLI](https://github.com/AZidan/archflow/blob/main/adapters/gemini/README.md),
[OpenCode](https://github.com/AZidan/archflow/blob/main/adapters/opencode/README.md) and
[generic `AGENTS.md` + Agent Skills](https://github.com/AZidan/archflow/blob/main/adapters/generic/README.md).
Something off on your host? [Open an issue](https://github.com/AZidan/archflow/issues).

---

## Upgrade

Re-running the installer is the upgrade: the adapters come from the latest GitHub release, whatever
version of the installer npx has cached, and a session-start check tells you when a newer release
exists.

```bash
npx archflow@latest install
```

When the plugin updates ahead of your project's `.archflow/`, a `SessionStart` hook says so before
your first command, names what drifted, and points at `/archflow:doctor --fix`. It goes quiet once
the project is repaired.

### Projects on the v1.0 schema

`/archflow:migrate` upgrades a v1.0 project to schema v2.0, where releases replace sprints. It needs
Python 3 and PyYAML. Studio offers the same migration as one button, backup included, and opens a
v1.0 project read-only until you take it.

---

## Uninstall

Archflow is open source and there is no lock-in. Uninstall by deleting what it added; on Claude
Code, `claude plugin uninstall archflow`.

The files under `.archflow/`, your API contract and your design artifacts are ordinary project
files. They stay readable without Archflow installed.

---

## Troubleshooting

- **Check the environment.** `/archflow:doctor` lists what Archflow needs, what is missing and how to
  fix it. `/archflow:doctor --fix` repairs drift between the project and an upgraded plugin.
- **Studio does not open.** `/archflow:studio status` says whether it is running, for which project,
  which host it resolved and what its chat does. If the port is taken, use
  `/archflow:studio port 3457`.
- **Studio is missing on a host other than Claude Code.** Re-run `npx archflow@latest install`. An
  installer cached before 2.5.0 brings the adapters without the Studio bundle.
- **Codex does not load the agents or hooks.** Project-scoped agents and hooks only load in trusted
  projects. Trust the project in Codex, then restart it.
- **Use your host's spelling.** The commands above are in Claude Code syntax. On Codex and the generic
  adapter they are `$archflow-<cmd>` skills; on Copilot CLI, Cursor and OpenCode they are
  `/archflow-<cmd>`.

Still stuck? [Open an issue](https://github.com/AZidan/archflow/issues).

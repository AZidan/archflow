---
layout: guide
title: "Archflow project structure"
description: "The files Archflow keeps in your repository, what each one is for, and the Git branching workflow it follows."
permalink: /reference/project-structure/
---

Archflow stores its state as ordinary files in your repository. They are version-controlled, they
can be reviewed in a pull request, and they are readable without Archflow installed.

---

## Key artifacts

Archflow manages these files in your project:

| File | Purpose |
|------|---------|
| `.archflow/project-context.md` | Business goals, tech stack, architecture decisions |
| `.archflow/roadmap.yaml` | Index: epic labels, release pipeline, ceremony mode |
| `.archflow/backlog.yaml` | Unscheduled scope: stubs and groomed `ready` stories |
| `.archflow/releases/{slug}.yaml` | Stories committed to a release, with gates and acceptance criteria |
| `.archflow/history.yaml` | What shipped, when, and which files it touched |
| `.archflow/current-phase.yaml` | Where the project is: phase, mode, active release |
| `.archflow/project-settings.yaml` | How the project works: type, stack, contract path, optional agents |
| `.archflow/current-feature.yaml` | Active feature scope and task tracking |
| `docs/api-contract.md` | API specifications (single source of truth). Path is configurable via `api_contract_path` |
| `design-artifacts/styled-dsl.yaml` | Component specifications with styling |
| `design-artifacts/theme.yaml` | Design system tokens |
| `design-artifacts/wireframes/` | Screen layouts |
| `docs/acceptance-reports/` | End-to-end acceptance results and verdicts |

---

## Project tree

Created by `/archflow:onboard` or Phase 1 setup. The plugin contains all framework code; your
project only stores state files.

```
your-project/
├── .archflow/                       # Project state (version-controlled)
│   ├── current-phase.yaml           # Where the project is (cursor)
│   ├── project-settings.yaml        # How the project works (settings)
│   ├── design-system.yaml           # The chosen design system (name, platform, library, theme)
│   ├── design-systems/              # The design-system reference files, copied from the plugin
│   ├── project-context.md           # Business goals, tech stack, architecture
│   ├── roadmap.yaml                 # Index: epics, release pipeline, mode
│   ├── backlog.yaml                 # Unscheduled scope (stubs + groomed stories)
│   ├── releases/                    # One file per release; archive/ for shipped
│   ├── history.yaml                 # Shipped ledger (institutional memory)
│   └── current-feature.yaml         # Active feature scope and tasks
├── .claude/settings.json            # Plugin reference (auto-created on install)
└── CLAUDE.md                        # Updated with Archflow section by onboarding
```

That is the Claude Code layout. On other hosts the installer adds that host's own directory
(`.codex/`, `.cursor/`, `.github/`, `.opencode/` or `.agents/`) and an Archflow block in `AGENTS.md`;
the `.archflow/` state is identical across hosts. See
[Installation](https://archflowai.dev/reference/installation/#hosts).

---

## Git workflow

Archflow uses a structured branching strategy:

```
main
 └── feature/user-auth              (feature branch)
      ├── user-auth/login-form       (task branch)
      ├── user-auth/auth-api         (task branch)
      └── user-auth/session-mgmt     (task branch)
```

- Feature branches from `main`
- Task branches from the feature branch
- Merges only happen after explicit user approval
- Feature completion triggers cleanup and roadmap updates

Archflow never merges to `main`; that stays yours. A git pre-push guard and, on hosts with hooks, a
`PreToolUse` hook back this up. See
[Privacy and security](https://archflowai.dev/reference/privacy-and-security/#what-archflow-runs-on-your-machine).

---

## The Archflow repository itself

Archflow is distributed as a Claude Code plugin marketplace, and for other hosts as generated adapter
packages that `npx archflow@latest install` copies into a project. The layout of the Archflow
repository, including the plugin tree and every command file, is in the
[Repository layout section of the README](https://github.com/AZidan/archflow#contributing), and
contributor rules are in
[CONTRIBUTING.md](https://github.com/AZidan/archflow/blob/main/CONTRIBUTING.md).

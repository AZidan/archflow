<div align="center">

<a name="archflow"></a>
<h1>
  <img src="https://archflowai.dev/logo.png" alt="" width="42" height="42" align="absmiddle" />
  Archflow — Spec-driven development for AI coding agents
</h1>

**Your coding agent, from idea to production.**

[![License: MIT](https://img.shields.io/badge/License-MIT-0f766e)](LICENSE) [![Studio](https://img.shields.io/badge/Studio-Beta-14b8a6)](#archflow-studio)

</div>

Archflow turns an existing codebase, a working prototype or a new idea into a roadmap, releases and stories. Open **Archflow Studio** to manage the work on a local board, or stay in your terminal.

Archflow coordinates 17 specialized agents. Plans, API contracts and decisions live in your Git repository, so a teammate or a fresh session can pick up the work.

Works with Claude Code, OpenAI Codex, GitHub Copilot CLI, Cursor, Gemini CLI (enterprise/API) and OpenCode. A generic adapter supports tools that read `AGENTS.md` and Agent Skills.

[Quick start](#quick-start) · [Watch the 59-second demo](https://www.youtube.com/watch?v=sc2qEDnDeP0) · [Compare](#compare-archflow) · [Website](https://archflowai.dev/)

From your project root with Node.js 18+ installed and a supported coding agent configured, run

```bash
npx archflow@latest install
```

**Already have a codebase?** [Watch Archflow onboard a real repository](https://archflowai.dev/#start) and turn what it finds into a plan you can review.

<div align="center">

<a href="https://archflowai.dev/assets/video/studio-onboard-3x.mp4">
  <img src="https://archflowai.dev/images/studio-onboard.webp" alt="Animation of Archflow Studio onboarding a repository: the agents read the codebase in parallel, and the assistant then summarizes the phase, roadmap and backlog it read out of the code." width="720" />
</a>

*A real repository onboarded in Archflow Studio, shown at 3x speed (67 seconds). Select it to open the video with playback controls.*

</div>

Archflow is planned with Archflow: its own [roadmap](.archflow/roadmap.yaml), [release files](.archflow/releases/) and [shipped history](.archflow/history.yaml) are in this repository.

---

## Why Archflow?

A backend change affects a screen you built last week. Archflow keeps the API contract and the story's acceptance criteria in the repository. The next session can read both before changing the UI, and the reviewer can check the result against the same criteria.

That is the whole idea: the plan lives in files beside the code, not in a chat that ends. A roadmap, a contract or a decision record written in one session is still there for the next one, for a teammate reviewing a pull request, and for a different coding agent.

---

## Quick start

1. Run `npx archflow@latest install` from the repository root. To preview the changes first, use `npx archflow@latest install --dry-run`. To select hosts, use `npx archflow@latest install --host codex,cursor`.
2. Open your coding agent in that same directory.
3. Enter the command for your tool inside its session.

| Coding agent | Open Studio | Onboard an existing repo | Start a new project |
|---|---|---|---|
| Claude Code | `/archflow:studio` | `/archflow:onboard` | `/archflow:init` |
| OpenAI Codex | `$archflow-studio` | `$archflow-onboard` | `$archflow-init` |
| GitHub Copilot CLI | `/archflow-studio` | `/archflow-onboard` | `/archflow-init` |
| Cursor | `/archflow-studio` | `/archflow-onboard` | `/archflow-init` |
| Gemini CLI (enterprise/API) | `/archflow:studio` | `/archflow:onboard` | `/archflow:init` |
| OpenCode | `/archflow-studio` | `/archflow-onboard` | `/archflow-init` |
| Generic `AGENTS.md` + Agent Skills | `$archflow-studio` | `$archflow-onboard` | `$archflow-init` |

These are typed inside the coding agent, not in your shell. The dollar sign in a Codex skill is part of the skill name.

Studio opens a local workspace. For an existing project, review the proposed onboarding artifacts. For a blank directory, begin with project strategy. Once the roadmap is ready, open a story and review its acceptance criteria.

Claude Code runs the agent inside Studio's chat panel. On other hosts, Studio prepares a prompt that you paste into your own session. [See the Studio guide](https://archflowai.dev/guides/studio/) for setup and limitations.

**What the installer changes.** It detects the coding agents on your machine and sets Archflow up for each one. Depending on the host, that adds host files to the project (such as `.codex/`, `.cursor/`, `.github/` or `.opencode/`), merges an Archflow block into `AGENTS.md` and installs a Git pre-push hook. On Claude Code it installs the plugin at project scope; the Gemini CLI extension is installed per user. Installing does not analyze or modify your application code. That happens later, when you run onboarding and approve what it proposes.

**If Studio does not open,** run your host's spelling of `/archflow:studio status` to see which host and project it resolved, and of `/archflow:doctor` to check the environment.

On Claude Code the plugin marketplace is an alternative to the installer. That, plus requirements, upgrades, removal and troubleshooting, is in the [installation reference](https://archflowai.dev/reference/installation/).

---

## Three ways to start

| Starting point | What happens | Guide |
|---|---|---|
| Existing codebase | Review what is already implemented, recover missing project context and choose the next release. | [Onboard an existing codebase](https://archflowai.dev/guides/existing-codebase/) |
| Working prototype | Capture delivered features, identify gaps and define the work needed for a production release. | [Take a prototype to production](https://archflowai.dev/guides/prototype-to-product/) |
| Blank directory | Define users, goals and success criteria before planning implementation. | [Start a new project](https://archflowai.dev/guides/new-project/) |

The first two use `onboard`. The third uses `init`. The spelling for your coding agent is in the [Quick start table](#quick-start).

Onboarding reads your code and proposes planning artifacts: project context, a roadmap, an API contract and design files. It presents them for your approval before writing them, and it does not change your application code. What it detects is a starting point. Code alone cannot establish every original product decision, so you confirm or correct what it found. [How onboarding works](https://archflowai.dev/reference/onboarding/).

---

<a name="or-skip-the-terminal"></a>

## Archflow Studio

**Archflow Studio (beta)** turns the roadmap in your repository into a local board. Open a release, refine a story and review its acceptance criteria. Changes to the underlying project files can be reviewed in Git. You can also work directly in the terminal.

Claude Code runs in the chat panel. For other supported tools, Studio prepares a prompt for your terminal session. [See how Studio works](https://archflowai.dev/guides/studio/).

On Claude Code, Studio's chat runs its own `claude` process; with `STUDIO_MODE=companion` it starts from your running session's history instead. On Codex, Copilot CLI, Cursor, Gemini CLI (enterprise/API), OpenCode and any `AGENTS.md` + Agent Skills agent it runs in forward mode: you compose in the panel, Studio spells the command the way your host expects, and you paste it into the terminal session you already have open.

The project files travel across tools, so the same roadmap, stories and contracts open on any supported host. Private session histories, hooks and host-specific memory differ by host, and the generic adapter runs roles serially rather than as sub-agents.

Studio is marked beta because features are still landing. It binds to your machine only; see [Privacy and telemetry](#privacy-and-telemetry). Status, stop and port options are in the [command reference](https://archflowai.dev/reference/commands/#archflow-studio).

---

<a name="or-let-it-run-unattended"></a>

## Archflow Autopilot

**Archflow Autopilot** asks for product decisions up front, then works through the queued stories on a branch. If a story needs a new decision, Autopilot records the question and continues with other eligible work. You review the result before merging.

These are Claude Code commands. Preview the queue and the questions before you start a run:

```
/archflow:autopilot --plan     # interview + show the queue, don't start
/archflow:autopilot            # run the release's queued stories after the interview
/archflow:autopilot resume     # answer the parked questions and build those stories, even after a run finished or was aborted
```

A parked story stays unresolved and blocks the release until you answer its question. Everything lands on one branch. Autopilot does not merge to `main`, open a pull request or deploy; you review the work and merge it yourself. It does not guarantee a finished release by morning, and your coding agent's model usage is charged as usual.

Read [the overnight guide](https://archflowai.dev/guides/run-claude-code-overnight/) before a first run. The run boundaries are described in the [workflow reference](https://archflowai.dev/reference/workflow/#unattended-runs-with-autopilot).

---

## How it works

<p align="center">
  <img src="https://archflowai.dev/archflow-overview.svg" alt="Archflow overview: specialized agents hand work from strategy and planning, through design and the API contract, to implementation, quality review and launch, with the shared project files in the repository at the center" width="700" />
</p>

Archflow runs five core phases from strategy to launch, followed by on-demand enhancement. Each phase has a small set of specialized agents, a defined output, and ends at a point where you approve the work before the next phase begins.

- **Specialized agents.** 17 roles, each scoped to one domain. A `ux-designer` does not write backend code and an `api-engineer` does not make design decisions. Whether roles run in parallel depends on the host and the task.
- **File-based handoffs.** Agents communicate through files in your repository, not through chat, so the context outlives the session that created it.
- **Contract first.** When the project has an API, the contract is written before implementation. Frontend and backend work from the same contract.
- **Acceptance review.** A story is done when `pm-reviewer` has checked it against the acceptance criteria recorded with the story.

<a name="the-phases"></a>

**The phases**

| Phase | What happens |
|---|---|
| 1 | Strategy and planning |
| 2 | Design |
| 2.25 | Optional high-fidelity design using SuperDesign MCP |
| 2.5 | API contract gate when the project has an API |
| 3 | Implementation, testing and acceptance review |
| 4 | Quality and optimization |
| 5 | Launch and operations |
| 6 | Enhancement on demand |

<a name="agents"></a>

**Agents.** Each phase dispatches its own roles: `product-strategist` and `feature-planner` in planning, `ux-designer` and `dsl-generator` in design, `api-contract-architect` for the contract, `ui-engineer`, `api-engineer`, `qa-engineer` and `pm-reviewer` in implementation, and so on through launch. The [workflow reference](https://archflowai.dev/reference/workflow/) lists every phase with its agents, completion rules and project types.

**Modes.** Every phase ends at your approval in both modes. What differs is how story readiness gates, such as whether a story needs design or a contract first, are handled.

- **Quick** uses one implicit release and records story readiness gates without blocking progress. New projects start here.
- **Full** uses explicit release planning and enforces story readiness gates.
- **Autopilot** is an execution option, not a third mode. It pre-authorizes review for one scoped run after the interview, parks any new unresolved decision, and still never merges to `main`.

---

<a name="hosts"></a>

## Supported coding agents

Archflow is files, so the same `.archflow/` state, agents and phases are available on every host it supports. Six hosts have a native adapter, and a generic adapter covers tools that read `AGENTS.md` and Agent Skills.

| Host | What you get | Sub-agents | Hooks |
|---|---|---|---|
| Claude Code | The plugin, via the marketplace. Studio's chat runs the agent in its panel | yes | yes |
| OpenAI Codex | `.codex/` agents and `$archflow-<cmd>` skills | yes | yes |
| GitHub Copilot CLI | `.github/` agents, skills and hooks; VS Code agent mode reads the same tree | yes | yes |
| Cursor | `.cursor/` agents, commands, rules and hooks; also a Cursor Plugin | yes | yes |
| Gemini CLI (enterprise/API) | An extension, installed per user | preview | yes |
| OpenCode | `.opencode/` agents, commands and a plugin for hooks | yes | primary agent only |
| Anything with `AGENTS.md` + Agent Skills | Skills only; roles run serially; the git guard is the safety net | no | no |

Studio runs on every host. What does not port is Studio's companion mode, which forks a Claude Code session, and `memory: user` agent memory, which has no equivalent elsewhere.

Each adapter's README lists that host's limits: [Codex](adapters/codex/README.md), [Copilot CLI](adapters/copilot/README.md), [Cursor](adapters/cursor/README.md), [Gemini CLI](adapters/gemini/README.md), [OpenCode](adapters/opencode/README.md) and [generic](adapters/generic/README.md). Install details per host are in the [installation reference](https://archflowai.dev/reference/installation/#hosts). Something off on your host? [Open an issue](https://github.com/AZidan/archflow/issues).

---

## Compare Archflow

If you already have a codebase, start with one question. What will your next coding session know about the project, and where will it find that information?

| Guide | What to evaluate |
|---|---|
| [Archflow vs BMAD-METHOD](https://archflowai.dev/compare/archflow-vs-bmad/) | When the workflow investigates an existing repository and turns findings into a plan |
| [Archflow vs gstack](https://archflowai.dev/compare/archflow-vs-gstack/) | How plans and decisions move between contributors |
| [Archflow vs GSD](https://archflowai.dev/compare/archflow-vs-gsd/) | How a codebase map informs later implementation and review |
| [Archflow as a Spec Kit alternative](https://archflowai.dev/compare/spec-kit-alternative/) | When to recover a plan from existing code and when to start with a new specification |

---

## Commands

A day of work on one feature, "Add saved addresses", in Claude Code syntax. `S2-11` is an illustrative story ID; use the one Archflow assigns.

```text
/archflow:status
/archflow:feature Add saved addresses
/archflow:groom S2-11
/archflow:feature S2-11
```

`status` reports where the project stands and what to run next. `feature` captures the idea as a story. `groom` adds acceptance criteria, subtasks and gates. `feature` with the story ID pulls it into the active release and starts the branch.

On other hosts the names are the same with that host's prefix, as in the [Quick start table](#quick-start): `$archflow-status` on Codex, `/archflow-status` on Cursor.

The full set, each documented in the [command reference](https://archflowai.dev/reference/commands/):

- **Setting up:** `/archflow:init`, `/archflow:onboard`, `/archflow:design`, `/archflow:setup-mcp`, `/archflow:migrate`
- **Day to day:** `/archflow:status`, `/archflow:help`, `/archflow:feature`, `/archflow:groom`, `/archflow:contract`, `/archflow:issue`, `/archflow:doctor`, `/archflow:studio`
- **Planning and pace:** `/archflow:release`, `/archflow:mode`, `/archflow:autopilot`, `/archflow:telemetry`

---

<a name="what-archflow-runs-on-your-machine"></a>

## Privacy and telemetry

- **Studio runs locally.** It binds to `127.0.0.1`. There is no Archflow cloud service and no account.
- **Anonymous usage telemetry is on by default.** Archflow sends session starts, which Archflow commands run, and the host, project type, version, phase and mode, with a random ID generated on your machine. It does not send project names, file paths, file contents, prompts or command arguments.
- **Turn it off** with `npx archflow telemetry off`, or set `DO_NOT_TRACK=1`. It is off in CI.
- **Your coding agent is separate.** Claude Code, Codex and the other hosts send your prompts and code to their provider under that provider's terms. Archflow does not change that.
- **What runs on your machine.** Archflow works through your coding agent's ordinary tool calls: Git, file writes and your own project commands. It adds guard hooks that protect `main`, and one optional background process.

<a name="supply-chain"></a>

The event fields and exclusions, the hooks, local processes and the pinned supply chain are detailed in [Privacy and security](https://archflowai.dev/reference/privacy-and-security/). Security reports go through [SECURITY.md](SECURITY.md).

---

## Documentation

**Guides**

- [Onboard an existing codebase](https://archflowai.dev/guides/existing-codebase/)
- [Take a prototype to production](https://archflowai.dev/guides/prototype-to-product/)
- [Start a new project](https://archflowai.dev/guides/new-project/)
- [Using Archflow Studio](https://archflowai.dev/guides/studio/)
- [Run stories overnight with Autopilot](https://archflowai.dev/guides/run-claude-code-overnight/)

**Reference**

- [Installation](https://archflowai.dev/reference/installation/): requirements, install options, hosts, upgrades and removal
- [Workflow](https://archflowai.dev/reference/workflow/): phases, agents, modes, project types and Autopilot
- [Onboarding](https://archflowai.dev/reference/onboarding/): the three starting points and what onboarding does
- [Commands](https://archflowai.dev/reference/commands/): every command, and the Studio options
- [Project structure](https://archflowai.dev/reference/project-structure/): Git workflow, key artifacts and the project tree
- [Privacy and security](https://archflowai.dev/reference/privacy-and-security/): telemetry, hooks, local processes and supply chain

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, the mirrored-tree rule, how to add an agent or a command, what is generated rather than authored here, and what an agent must never contain. Participation is covered by our [Code of Conduct](CODE_OF_CONDUCT.md), and security reports go through [SECURITY.md](SECURITY.md). Release history is in [CHANGELOG.md](CHANGELOG.md).

<details>
<summary><strong>Repository layout</strong></summary>

Archflow is distributed as a Claude Code plugin marketplace, and for other hosts as generated adapter packages that `npx archflow@latest install` copies into a project. The plugin contains all framework code; your project only stores state files. The layout of a project that uses Archflow is in [Project structure](https://archflowai.dev/reference/project-structure/).

```
archflow/
├── .claude-plugin/marketplace.json  # Marketplace registry
├── CHANGELOG.md                     # Release history
├── CONTRIBUTING.md                  # How to add an agent, command or schema
├── SECURITY.md                      # Pinning policy, untrusted content, shell surface
├── .github/workflows/ci.yml         # Mirror check, schema validation, tests
├── tests/                           # Framework tests + fixture projects
├── plugin/                          # Installable plugin
│   ├── .claude-plugin/plugin.json   # Plugin manifest
│   ├── hooks/                       # SessionStart, PreToolUse guard, Stop check
│   │   ├── hooks.json               #   registration for both
│   │   └── studio-session-context.mjs #  publishes session id/cwd for Studio companion mode
│   ├── agents/                      # 17 specialized agent definitions (the ONLY agents tree)
│   ├── commands/                    # Slash commands (namespaced /archflow:<name>)
│   │   ├── status.md                # /archflow:status
│   │   ├── help.md                  # /archflow:help
│   │   ├── init.md                  # /archflow:init
│   │   ├── onboard.md               # /archflow:onboard
│   │   ├── migrate.md               # /archflow:migrate
│   │   ├── mode.md                  # /archflow:mode
│   │   ├── release.md               # /archflow:release
│   │   ├── groom.md                 # /archflow:groom
│   │   ├── feature.md               # /archflow:feature
│   │   ├── autopilot.md             # /archflow:autopilot
│   │   ├── design.md                # /archflow:design
│   │   ├── contract.md              # /archflow:contract
│   │   ├── issue.md                 # /archflow:issue
│   │   ├── doctor.md                # /archflow:doctor
│   │   ├── studio.md                # /archflow:studio
│   │   ├── telemetry.md             # /archflow:telemetry
│   │   └── setup-mcp.md             # /archflow:setup-mcp
│   ├── scripts/migrate.py           # v1.0 → v2.0 migration engine (used by /archflow:migrate)
│   ├── server/server.mjs            # Archflow Studio server bundle (built elsewhere, see CONTRIBUTING.md)
│   ├── server/askUserServer.mjs     # Stdio MCP server behind Studio's question cards (built elsewhere)
│   ├── dist/                        # Archflow Studio web UI (built elsewhere, see CONTRIBUTING.md)
│   └── skills/archflow/             # Framework knowledge + assets copied into projects
│       ├── SKILL.md                 # Overview skill (what Archflow is, where things live)
│       ├── instructions.md          # Core instructions (copied to .archflow/, reloaded via hook)
│       ├── workflow.md              # Git branching strategy
│       ├── phases/                  # Phase-specific instruction files (10 files)
│       ├── schemas/                 # roadmap / release / backlog / history / autopilot schemas
│       ├── design-systems/          # One markdown file per design system + examples/ screenshots
│       │                            #   material3 · liquid-glass · shadcn · fluent2 · custom-tokens
│       ├── base-dsl-structure.yaml  # DSL template for design artifacts
│       └── mcp-registry.yaml        # Curated MCP server registry
├── README.md
└── LICENSE
```

</details>

## Community and support

- **Bug reports and feature requests:** [GitHub Issues](https://github.com/AZidan/archflow/issues)
- **Questions:** [GitHub Discussions](https://github.com/AZidan/archflow/discussions)
- **Security reports:** [SECURITY.md](SECURITY.md)

## License

MIT License. See [LICENSE](LICENSE) for details. Archflow is open source; your coding agent and its model usage may incur charges.

[Back to top](#archflow)

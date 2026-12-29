---
layout: guide
title: "Archflow privacy and security"
description: "What Archflow runs on your machine, what its anonymous telemetry sends and how to turn it off, how Studio binds locally, and the pinned supply chain."
permalink: /reference/privacy-and-security/
---

In short: Studio runs locally, anonymous usage telemetry is on by default and can be turned off, and
your coding agent's own provider processes your prompts and code under its own terms, separately from
Archflow.

---

## What Archflow runs on your machine

Archflow drives your coding agent, Claude Code or one of the other hosts, so everything runs as ordinary tool calls you can see and approve:

- **Git** — branch, commit, tag, and read history. It never merges to `main`; that stays yours.
- **File writes** — inside `.archflow/`, `docs/`, `design-artifacts/`, and your source tree.
- **Project commands** — your own test, build and lint scripts.
- **One optional background process** — `codemap watch`, which keeps the index current. It is
  opt-in, it starts only if codemap is installed, and `pkill -f "codemap watch"` stops it.
- **An upgrade notice.** When the plugin updates ahead of your project's `.archflow/`, a
  `SessionStart` hook says so before your first command, names what drifted, and points at
  `/archflow:doctor --fix`. It goes quiet once the project is repaired.
- **Two guard hooks, scoped to Archflow projects.** In a directory with an `.archflow/`, a
  `PreToolUse` hook blocks a force-push to `main`, and any push, checkout or merge touching `main`
  while an unattended `/archflow:autopilot` run is live. In any other repo it exits immediately and
  changes nothing. A `Stop` hook warns when state files have drifted from their schemas. Both fail
  open, so a bug in a guard can never break your session.
- **Anonymous usage telemetry, on by default.** See [Telemetry](#telemetry).

Hooks vary by host. The generic `AGENTS.md` + Agent Skills adapter has no lifecycle hooks; there the
git pre-push guard is the safety net. Each
[adapter README](https://archflowai.dev/reference/installation/#hosts) lists its host's limits.

External code it can install is listed under [Supply chain](#supply-chain), and nothing there
installs without asking you first.

---

## Telemetry

On every host and in `npx archflow install`, Archflow sends session starts, which Archflow commands
run, and the host, project type, version, phase and mode, with a random id generated on your
machine. It never sends project names, file paths, file contents, prompts or command arguments. The
first run says so once.

Turn it off with `/archflow:telemetry off` (your host's spelling of it) or
`npx archflow telemetry off`, or set `DO_NOT_TRACK=1`. It is off in CI. Turning it off with the
command sends one last event recording the opt-out, and nothing after; `DO_NOT_TRACK` and CI send
nothing at all. The setting lives in `~/.archflow/config.json` and applies to every project and
every host.

```bash
npx archflow telemetry off
```

The full field list is in
[SECURITY.md](https://github.com/AZidan/archflow/blob/main/SECURITY.md#telemetry).

---

## Archflow Studio

Studio binds to `127.0.0.1` with an origin allowlist covering the WebSocket upgrade. It is not a
cloud service and needs no account, and Studio itself does not upload your code or your coding
agent's credentials.

The coding-agent sessions Studio drives — Claude Code or any other supported host — send
the same anonymous usage telemetry as any other session (see [Telemetry](#telemetry)). Studio itself
sends its own anonymous events too (which views are opened, by route template only, and which
actions run); on a host without a native adapter, a command copied from Studio and pasted into that
host's own session is reported by that host, not by Studio.

The server is detached on purpose, so it outlives the session that started it. Stop it with
`/archflow:studio stop`.

---

## Your coding agent's provider

Archflow runs inside a coding agent. That agent sends your prompts and the code it reads to its
provider, under that provider's terms and your settings with them. Archflow does not add to that and
cannot reduce it. Tools you connect through `/archflow:setup-mcp` (Jira, Notion, Linear and others)
are likewise reached through your coding agent with the access you grant.

---

## Supply chain

Everything Archflow can install from outside your machine is listed here, pinned to an immutable
ref. Nothing installs without asking you first.

| Artifact | Source | Pin | Used by |
|---|---|---|---|
| codemap | `github.com/AZidan/codemap` | `v1.3.1` (`7e24f23ecbc7`) | Optional token optimization, all phases |
| superdesign-mcp-claude-code | `github.com/AZidan/superdesign-mcp-claude-code` | `1bd2d1766b1e` | Phase 2.25 hi-fi screens (optional phase) |

A `git+https://` or `npx github:` reference without a `@<ref>` or `#<ref>` tracks a moving branch,
which means a compromise upstream reaches every user on their next install. If you edit one of those
lines, keep the pin.

codemap is pinned to a **release tag** because it publishes releases. A tag is readable but mutable,
so the commit it must resolve to is recorded beside it. Verify with:

```bash
git ls-remote https://github.com/AZidan/codemap.git 'refs/tags/v1.3.1^{}'
# expect 7e24f23ecbc74165d5d980b020fb69aa23d6cd95
```

superdesign-mcp-claude-code publishes no releases, so it stays pinned to a raw commit. To move
either to a newer version, update the ref here, at the install site and in `SECURITY.md`, and note
it in the changelog.

Archflow never auto-updates either of these.

---

## Reporting a vulnerability

See [SECURITY.md](https://github.com/AZidan/archflow/blob/main/SECURITY.md). Please do not open a
public issue for anything exploitable.

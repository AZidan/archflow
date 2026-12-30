---
layout: guide
title: "A Spec Kit alternative for existing codebases"
heading: "Looking for a Spec Kit alternative for a codebase you already have?"
eyebrow: "Comparison"
description: "Spec Kit specifies the change you are about to make. Archflow first reconstructs the system you already have: API contract, design system, roadmap and release history. Here is what each does with an existing codebase, and how to pick."
permalink: /compare/spec-kit-alternative/
last_checked: "2026-12-30"
image: "/assets/video/studio-onboard-poster.jpg"
image_width: 1152
image_height: 720
---

Spec Kit is GitHub's spec-driven development toolkit, MIT-licensed, with around 157,000 stars. It
supports existing projects and has an official guide for them. What it does not do, deliberately, is
reconstruct the system you already have. Archflow is built around that step.

**The short answer:** choose Archflow when nobody can describe the codebase from memory, or when you
want a binding API contract, a roadmap and a release history rebuilt from the code before you change
it. Stay with Spec Kit when you know the codebase and the work is a series of bounded changes.

*Written by Archflow's author. Spec Kit's details come from its README and its "existing projects"
guide, read in November and December 2026; its version and star count on 2026-12-30. It changes
often, so check the version you install.*

---

## What Spec Kit does with an existing project

Spec Kit's existing-projects guide opens with: *"You do not need to recreate an existing system from
specifications before using Spec Kit."* The path it describes:

1. Commit or stash your work, branch, and run `specify init --here --force --integration <key>` from
   the repository root. `--force` is needed for a non-empty directory and may replace files at the
   paths Spec Kit manages, so review the diff.
2. Run the constitution command with principles that are already true for your team, using your
   README, architecture decisions, contribution guide and CI configuration as evidence. The guide
   warns: *"Do not invent standards merely to fill the constitution template."*
3. Pick a bounded first change and run it through specify, clarify, plan, tasks, analyze, implement
   and converge.
4. Decide how specs will age: frozen per feature, a living `spec.md`, or reconciled as you learn.

Both `/speckit.specify` and `/speckit-specify` spellings appear in its docs; which one you type
depends on the integration you installed.

The key design choice is in two sentences from that guide. `init` *"does not rewrite your application
or infer specifications for existing behavior."* And the new spec *"defines the change you intend to
make, not a retroactive specification of every existing behavior."* The codebase stays
implementation context, read when a change needs it.

---

## When Spec Kit's approach fits

- **You know the codebase.** You or your team can state its principles, so a good constitution takes
  an afternoon, not an investigation.
- **The work is a series of bounded changes.** A CSV export, a new endpoint, a migration slice. Each
  one gets a spec, a plan and tasks, and you never need a model of the whole system.
- **You want GitHub's toolkit.** It has the community, the integrations and the documentation, plus
  extensions for bug fixing and idea assessment.

If that is you, Spec Kit's per-change specs are enough, and a reconstructed model of the whole
system buys you little.

---

## When you need the system reconstructed first

Spec Kit's approach gets harder when nobody can write the constitution from memory: an inherited
repo, a prototype that became the product, a codebase where the docs stopped matching the code a
year ago. Then the missing step is the one Spec Kit leaves out on purpose, finding out what the
system already is before you change it.

You have three options.

**1. Stay on Spec Kit and add a brownfield extension.** The community Brownfield Bootstrap extension
adds `scan` (read-only analysis of structure, stack and architecture), `bootstrap` (a tailored
constitution, templates and `AGENTS.md`), `validate`, and `migrate`, which writes reverse-engineered
specs for existing features. It is listed as a community extension, "independently maintained", not
part of GitHub's project. There is also an open proposal in the Spec Kit repository for a similar
bootstrap command. If you like Spec Kit's workflow, try this first.

**2. Do the archaeology yourself.** Write the constitution and a short architecture note by reading
the code, with an agent's help. It is slow, but you end up understanding the system, and Spec Kit
works well from there.

**3. Use a framework that reconstructs the system first.** That is what Archflow is built around,
and the rest of this page is about it.

---

## What Archflow does instead

`/archflow:onboard` is the first command you run on an existing repository, and it reads before it
plans. It runs nine analysis passes in three dependency layers:

- **Layer 1:** a codebase audit, a deep-dive on any docs you already have, a design-system
  extraction, and a route and API extraction, in parallel.
- **Layer 2:** `product-strategist` writes the project context; `ux-designer` and
  `api-contract-architect` build on it.
- **Layer 3:** `dsl-generator` produces a styled component spec; `feature-planner` produces the
  roadmap, backlog and release files.

Then it **reconciles the work you have already shipped into a shipped release**, so your history is
filled in rather than empty, and it can import tickets from Jira, Notion or Linear via MCP in the
same pass. You get a gap report of what it could not reconcile. Nothing is written until you approve
it, and everything lands in `.archflow/` in the repo, so the next person who clones it gets the plan.

From there the API contract it extracted is binding: the frontend and backend agents both build
against it, and QA verifies against it. The [onboarding guide]({{ site.baseurl }}/guides/existing-codebase/)
walks through a run.

**The trade-off, on both sides:** Archflow asks for more up front: a slower first run, more files to
review and more files to keep true. Spec Kit asks for almost nothing up front, and leaves the
constitution, and any model of what the system already does, for you to write. Which cost is smaller
depends on how well the repo is understood.

You do not have to read YAML to use the result. `/archflow:studio` opens a local board over the same
files, and can run onboarding from a button. Studio is beta and works with every supported coding
agent.

---

## Side by side

| | Archflow | Spec Kit |
|---|---|---|
| Licence | MIT | MIT |
| Existing code, first step | `/archflow:onboard`: nine passes that reconstruct the system | `specify init --here`, then a constitution you write from evidence |
| Specs for existing behaviour | Reconstructed into a contract, design system, roadmap and release history | Not inferred, by design; a community extension can reverse-engineer them |
| Unit of work | A release of stories with acceptance criteria | One feature: spec, plan, tasks, implement |
| API contract | One binding contract for the whole system | Per-feature plan |
| Unattended runs | `/archflow:autopilot`, see [running Claude Code overnight]({{ site.baseurl }}/guides/run-claude-code-overnight/) | Not covered in its README |
| Visual workspace | Studio (beta), local | None in the README |
| Track record | v2.6.0, first shipped March 2026 | v1.5.1, maintained by GitHub, ~157k stars |

---

## How do I try Archflow?

From your project root:

```
npx archflow@latest install
```

Then, in your coding agent:

```
/archflow:onboard
```

That is the Claude Code spelling. The README lists
[the command for each coding agent](https://github.com/AZidan/archflow#quick-start).

It reads, analyzes and proposes; nothing is written until you approve it. The fair test is to run it
on the repo you were about to write a Spec Kit constitution for, and compare what it finds with what
you would have written.

---

*See also: [Archflow vs GSD]({{ site.baseurl }}/compare/archflow-vs-gsd/) ·
[Archflow vs BMAD-METHOD]({{ site.baseurl }}/compare/archflow-vs-bmad/) ·
[Taking a prototype to production]({{ site.baseurl }}/guides/prototype-to-product/)*

---

*Archflow is MIT and is built with itself — `.archflow/` is in its own repository.*
